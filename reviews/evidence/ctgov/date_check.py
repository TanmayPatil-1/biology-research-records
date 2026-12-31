"""Independent aggregate check of actual-date heaping. No patient data or saved trial IDs."""

import argparse, collections, datetime as dt, calendar, csv, json, time, math
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode

BASE = "https://clinicaltrials.gov/api/v2/"
FILTER = "AREA[StudyType]INTERVENTIONAL AND AREA[StartDateType]ACTUAL AND AREA[PrimaryCompletionDateType]ACTUAL"
FIELDS = "NCTId,StudyType,StartDate,StartDateType,PrimaryCompletionDate,PrimaryCompletionDateType"


def get(url):
    req = Request(url, headers={"User-Agent": "RegistryDateAudit/1.0"})
    for attempt in range(3):
        try:
            with urlopen(req, timeout=65) as s:
                return json.load(s)
        except OSError as e:
            if getattr(e, "code", 0) in (403, 429) or attempt == 2:
                raise
            time.sleep(2 + attempt)


def load():
    p = {
        "filter.advanced": FILTER,
        "fields": FIELDS,
        "pageSize": 1000,
        "countTotal": "true",
    }
    total = None
    seen = set()
    pairs = []
    ct = collections.Counter()
    while True:
        try:
            r = get(BASE + "studies?" + urlencode(p))
        except Exception as e:
            raise
        ct["pages"] += 1
        if total is None:
            total = r["totalCount"]
        assert r.get("totalCount", total) == total
        for s in r["studies"]:
            pr = s["protocolSection"]
            z = pr["statusModule"]
            a, b = z["startDateStruct"], z["primaryCompletionDateStruct"]
            idx = pr["identificationModule"]["nctId"]
            assert (
                idx not in seen
                and a["type"] == b["type"] == "ACTUAL"
                and pr["designModule"]["studyType"] == "INTERVENTIONAL"
            )
            seen.add(idx)
            if len(a["date"]) != 10 or len(b["date"]) != 10:
                ct["incomplete"] += 1
                continue
            x, y = map(dt.date.fromisoformat, (a["date"], b["date"]))
            if y < x:
                ct["reversed"] += 1
                continue
            pairs.append((x, y))
        if ct["pages"] % 30 == 0:
            print("Fetched metadata", len(seen), "of", total, flush=True)
        if not r.get("nextPageToken"):
            break
        p["pageToken"] = r["nextPageToken"]
        time.sleep(0.3)
    assert len(seen) == total == len(pairs) + ct["incomplete"] + ct["reversed"]
    return total, pairs, dict(ct)


def group(sub, level):
    bins = collections.defaultdict(list)
    for x, y in sub:
        k = (x.year * 12 + x.month, y.year * 12 + y.month)
        if level == "weekdays":
            k += (x.weekday(), y.weekday())
        elif level == "calendar_layout":
            k = (
                calendar.monthrange(x.year, x.month),
                calendar.monthrange(y.year, y.month),
                x.weekday(),
                y.weekday(),
            )
        elif level == "pooled":
            k = ()
        elif level != "month_pair":
            raise ValueError(level)
        bins[k].append((x.day, y.day))
    n = s = w = single_hits = 0
    pred = []
    min2 = 0
    for pairs in bins.values():
        a = collections.Counter(x for x, y in pairs)
        b = collections.Counter(y for x, y in pairs)
        n += len(pairs)
        s += len(pairs) == 1
        w += sum(i == j for i, j in pairs)
        if len(pairs) > 1:
            min2 += len(pairs)
        elif pairs[0][0] == pairs[0][1]:
            single_hits += 1
        pred.append(sum(a[j] * b[j] for j in a) / len(pairs))
    e = math.fsum(pred)
    return dict(
        strata=level,
        n=n,
        singleton_rows=s,
        singleton_matches=single_hits,
        in_strata_ge2=min2,
        equal_days=w,
        expected_matches=round(e, 4),
        observed_pct=round(100 * w / n, 4),
        expected_pct=round(100 * e / n, 4),
        excess_pp=round(100 * (w - e) / n, 4),
        excess_pp_non_singletons=round(100 * (w - e) / min2, 4) if min2 else None,
    )


def summarize(pairs):
    future = [(x, y) for x, y in pairs if (x.year, x.month) < (y.year, y.month)]
    m = [(x, y) for x, y in future if x.day == y.day]
    stats = dict(
        day_precision_nonnegative=len(pairs),
        same_calendar_month=len(pairs) - len(future),
        equal_day_later_month=len(m),
        both_first_all=sum(x.day == y.day == 1 for x, y in pairs),
        both_day_1=sum(x.day == 1 for x, y in m),
        primary_2023=sum(y.year == 2023 for x, y in pairs),
        first_to_last=sum(
            x.day == 1 and y.day == calendar.monthrange(y.year, y.month)[1]
            for x, y in pairs
        ),
    )

    def interior(t):
        return 2 <= t.day <= 27

    check = []
    for name, sub in [
        ("later_month", future),
        ("neither_first", [(x, y) for x, y in future if min(x.day, y.day) > 1]),
        (
            "both_days_2_to_27",
            [(x, y) for x, y in future if interior(x) and interior(y)],
        ),
    ]:
        for kind in ["pooled", "month_pair", "calendar_layout", "weekdays"]:
            check.append(dict(subset=name, **group(sub, kind)))
    return stats, check


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True, type=Path)
    out = p.parse_args().out
    start = get(BASE + "version")
    total, pairs, ct = load()
    end = get(BASE + "version")
    assert start == end, "Review data refresh during query"
    a, rows = summarize(pairs)
    out.mkdir(parents=True, exist_ok=False)
    info = dict(
        registry_version=start, filter=FILTER, fields=FIELDS, typed=total, **ct, **a
    )
    print(info)
    (out / "summary.json").write_text(json.dumps(info, indent=2) + "\n")
    with (out / "calendar_baselines.csv").open("x", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0])
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
