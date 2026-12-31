"""Summarise literal locator syntax in public trial sharing metadata. No text, IDs, addresses or links are saved or followed."""

import argparse, csv, collections, datetime as dt, json, re, time
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

BASE = "https://clinicaltrials.gov/api/v2/studies"
FIELDS = "NCTId,OverallStatus,CompletionDate,StudyType,HasResults,LeadSponsorClass,IPDSharing,IPDSharingDescription,IPDSharingTimeFrame,IPDSharingAccessCriteria,IPDSharingURL,AvailIPDType,AvailIPDURL"
PERIODS = {
    "through_2020": "RANGE[MIN,2020-12-31]",
    "2021_to_2023": "RANGE[2021-01-01,2023-12-31]",
}
# Deliberately narrow, case-insensitive patterns. No name or address is extracted.
EMAIL = re.compile(
    r"(?<![\w.+-])[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}(?![A-Za-z])"
)
URL = re.compile(r"(?i)\bhttps?://[a-z0-9.-]+\.[a-z]{2,}(?:\b|/)")
WWW = re.compile(r"(?i)\bwww\.[a-z0-9.-]+\.[a-z]{2,}\b")
DOI = re.compile(r"(?i)\b10\.\d{4,9}/[-._;()/:a-z0-9]+")


def analyse(m):
    fields = [
        str(m.get(k) or "") for k in ["description", "timeFrame", "accessCriteria"]
    ]
    combined = "\n".join(fields)
    email = bool(EMAIL.search(combined))
    url = bool(URL.search(combined))
    broad = email or url or bool(WWW.search(combined) or DOI.search(combined))
    return dict(
        email=email,
        http=url,
        both=email and url,
        either=email or url,
        extended=broad,
        criteria=bool(EMAIL.search(fields[2]) or URL.search(fields[2])),
        description=bool(EMAIL.search(fields[0]) or URL.search(fields[0])),
        time_frame=bool(EMAIL.search(fields[1]) or URL.search(fields[1])),
    )


def get(url):
    req = Request(url, headers={"User-Agent": "IPDFieldCoverageCheck/1.0"})
    with urlopen(req, timeout=100) as f:
        return json.load(f)


def run(tag, rng):
    q = f"AREA[IPDSharing]YES AND AREA[OverallStatus]COMPLETED AND AREA[CompletionDate]{rng}"
    par = {
        "format": "json",
        "pageSize": 1000,
        "countTotal": "true",
        "filter.advanced": q,
        "fields": FIELDS,
    }
    first = BASE + "?" + urlencode(par)
    tgt = None
    ids = set()
    npage = 0
    counts = collections.defaultdict(collections.Counter)
    while True:
        r = get(BASE + "?" + urlencode(par))
        npage += 1
        if tgt is None:
            tgt = r["totalCount"]
        assert r.get("totalCount", tgt) == tgt
        for s in r["studies"]:
            ps = s["protocolSection"]
            nid = ps["identificationModule"]["nctId"]
            assert nid not in ids
            ids.add(nid)
            z = ps["statusModule"]
            assert z["overallStatus"] == "COMPLETED"
            y = int(z["completionDateStruct"]["date"][:4])
            assert y <= 2020 if tag == "through_2020" else 2021 <= y <= 2023
            m = ps["ipdSharingStatementModule"]
            assert m["ipdSharing"] == "YES"
            refs = (ps.get("referencesModule") or {}).get("availIpds") or []
            link = bool((m.get("url") or "").strip())
            absent = not (link or refs)
            cl = (
                ps.get("sponsorCollaboratorsModule", {})
                .get("leadSponsor", {})
                .get("class")
                or "unknown"
            )
            group = "industry" if cl == "INDUSTRY" else "other_or_unknown"
            later = (
                "2016_to_2020"
                if 2016 <= y <= 2020
                else "before_2016" if y < 2016 else "2021_to_2023"
            )
            for key in [
                (tag, "any"),
                (tag, group),
                (tag, "results_posted" if s.get("hasResults") else "no_results"),
            ] + ([(later, "any")] if tag != later else []):
                c = counts[key]
                c["total"] += 1
                c["has_url"] += link
                c["listed"] += bool(refs)
                c["neither"] += absent
                if absent:
                    for k, v in analyse(m).items():
                        c[k] += int(v)
        if not r.get("nextPageToken"):
            break
        par["pageToken"] = r["nextPageToken"]
        time.sleep(0.6)
    assert tgt == len(ids)
    return counts, dict(period=tag, first_page_request=first, records=tgt, pages=npage)


def collect(out):
    out.mkdir(exist_ok=False, parents=True)
    version = get("https://clinicaltrials.gov/api/v2/version")
    rows = []
    queries = []
    for tag, rng in PERIODS.items():
        groups, r = run(tag, rng)
        queries.append(r)
        for (period, stratum), c in sorted(groups.items()):
            assert (
                c["email"] + c["http"] - c["both"]
                == c["either"]
                <= c["extended"]
                <= c["neither"]
            )
            rows.append(
                dict(
                    period=period,
                    stratum=stratum,
                    **dict(c),
                    remaining=c["neither"] - c["either"],
                    neither_pct=round(100 * c["neither"] / c["total"], 2),
                    either_pct_of_neither=round(100 * c["either"] / c["neither"], 2),
                    remaining_pct=round(
                        100 * (c["neither"] - c["either"]) / c["total"], 2
                    ),
                )
            )
            if stratum == "any":
                print(rows[-1], flush=True)
    for name, data in [("ipd_text.csv", rows), ("ipd_queries.csv", queries)]:
        with (out / name).open("x", newline="", encoding="utf8") as f:
            w = csv.DictWriter(f, fieldnames=data[0])
            w.writeheader()
            w.writerows(data)
    end = get("https://clinicaltrials.gov/api/v2/version")
    (out / "ipd_version.json").write_text(
        json.dumps(dict(start=version, end=end), indent=2) + "\n"
    )
    assert version.get("dataTimestamp") == end.get("dataTimestamp")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", required=True, type=Path)
    collect(p.parse_args().out)
