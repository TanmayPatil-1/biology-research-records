"""Offline, independent transport and selection recheck. Only aggregate output."""
import argparse
import csv
import hashlib
import json
import re
import sys
from decimal import Decimal
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlsplit

API = "https://www.ebi.ac.uk/gwas/rest/api/v2/"
PLURAL, SINGULAR = "show_child_traits", "show_child_trait"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def pages(cache, receipts, resource, key, value, option, size=200):
    query = {key: value}
    if option:
        query[option] = True
    records, page = [], 0
    while True:
        url = API + resource + "?" + urlencode({**query, "size": size, "page": page})
        body = (cache / (sha(url.encode()) + ".json")).read_bytes()
        assert sha(body) == receipts[url], "Unexpected HTTP response bytes"
        data = json.loads(body)
        info = data["page"]
        if not page:
            total = info["totalElements"]
        assert (info["size"], info["number"], info["totalElements"]) == (size, page, total)
        records.extend(data.get("_embedded", {}).get(resource, []))
        page += 1
        if page >= info["totalPages"]:
            assert len(records) == total
            return records


def identifier(row):
    # For this cache, no other lookup field supplies a missing record key.
    for entry in row["snp_allele"]:
        token = re.search(r"rs[0-9]+", str(entry.get("rs_id")), re.I)
        if token:
            return token[0].lower()
    extra = row.get("_links", {}).get("snp")
    fallback = [(row.get("snp_effect_allele") or [""])[0], row.get("rs_id")]
    if isinstance(extra, dict):
        fallback.append(extra.get("href"))
    assert not any(re.search(r"rs[0-9]+", str(v), re.I) for v in fallback)
    return None


def stream(rows):
    return [(key, row["p_value"], Decimal(row["pvalue_mantissa"]).scaleb(row["pvalue_exponent"]))
            for row in rows if (key := identifier(row)) is not None]


def top(rows, score=1):
    # Keep one minimum per key, breaking ties by first insertion.
    minimum = {}
    for row in rows:
        key, value = row[0], row[score]
        if key not in minimum or value < minimum[key]:
            minimum[key] = value
    ranked = sorted(minimum, key=minimum.get)
    return ranked[:25], int(minimum[ranked[24]] == minimum[ranked[25]]), set(minimum)


def audit(cache, results):
    receipts = {}
    for source in ("catalog", "membership", "anchor"):
        for row in read(results / (source + "_sources.csv")):
            key = row["url"]
            assert receipts.setdefault(key, row["sha256"]) == row["sha256"]
    actual = {(r["term"], r["input"], r["variant"]): r for r in read(results / "anchor_runs.csv")}
    limits_table = {(r["term"], r["input"]): r for r in read(results / "cap.csv")}
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["term","input","per_route_cap","plural_rows","singular_rows","text_rows",
                     "retained","replaced","entrants_already_present","plural_cutoff_tie",
                     "singular_cutoff_tie","replaced_after_reversing","reverse_changes_plural",
                     "reverse_changes_singular","plural_order_sha256",
                     "singular_order_sha256"])
    for term in ("asthma", "breast cancer"):
        idx = actual[term, "id", "upstream"]["id_requested"]
        old = actual[term, "name", "upstream"]["id_requested"]

        # Check only the two observed search pages. No claim about unseen hits.
        search = {}
        for url, digest in receipts.items():
            if "/ols4/api/search?" not in url:
                continue
            q = parse_qs(urlsplit(url).query)
            if q["q"] != [term]:
                continue
            body = (cache / (sha(url.encode()) + ".json")).read_bytes()
            assert sha(body) == digest
            search[q["local"][0]] = json.loads(body)["response"]["docs"]
        assert search["true"][0]["obo_id"] == old
        assert not any(hit.get("short_form") == idx for hit in search["true"])
        assert any(hit.get("short_form") == idx for hit in search["false"])

        def records(opt, code=idx, size=200, route="associations"):
            return pages(cache, receipts, route, "efo_id", code, opt, size)

        assert not records(PLURAL, old) and not records(SINGULAR, old)
        left, right = records(PLURAL), records(SINGULAR)
        text = pages(cache, receipts, "associations", "efo_trait", term, None)
        compact = idx.replace("_", ":")
        assert not records(PLURAL, compact) and not records(SINGULAR, compact)
        assert text == left
        assert left == records(PLURAL, size=300) == records(None, size=300)
        assert right == records(SINGULAR, size=300)
        p, s = [{str(r["association_id"]): r for r in batch} for batch in (left, right)]
        assert len(p) == len(left) and len(s) == len(right)
        assert all(p[key] == s[key] for key in p.keys() & s.keys())
        if term == "asthma":
            excess = p.keys() - s.keys()
            assert (len(excess), len(s.keys() - p.keys()), len(s)-len(p)) == (6, 920, 914)
            parents = {p[key]["accession_id"] for key in excess}
            assert len(parents) == 3
            for opt in (PLURAL, SINGULAR):
                assert parents <= {r["accession_id"] for r in records(opt, route="studies")}

        for shape, limits in (("name_and_id", (500,600,800,None)), ("id", (1200,None))):
            reference = limits_table[term, shape]
            for cap in limits:
                add = text[:cap] if shape == "name_and_id" else []
                reports, reversed_sets, hashes = [], [], []
                for variant, batch in zip(("upstream","wire"), (left,right)):
                    subset = stream(batch[:cap] + add)
                    keys, tie, pool = top(subset)
                    assert set(top(subset, score=2)[0]) == set(keys)
                    digest = sha(("\n".join(keys) + "\n").encode())
                    if cap in (600,1200):
                        assert actual[term,shape,variant]["order_sha256"] == digest
                    if cap == 600:
                        exact = "exact" if variant == "upstream" else "combined"
                        assert actual[term,"name",exact]["order_sha256"] == digest
                        assert actual[term,"name",variant]["order_sha256"] == sha(
                            ("\n".join(top(stream(add))[0])+"\n").encode())
                    reports.append((set(keys),tie,pool))
                    reversed_sets.append(set(top(reversed(subset))[0]))
                    hashes.append(digest)
                (a, at, candidates), (b, bt, _) = reports
                if cap in (600, 1200):
                    baseline = a, b
                    assert len(b-a) == int(reference["spelling_only_default"])
                if cap is None:
                    assert len(b-a) == int(reference["spelling_only_full"])
                    assert len(a-baseline[0]) == int(reference["cap_only_plural"])
                    assert len(b-baseline[1]) == int(reference["cap_only_singular"])
                writer.writerow([term,shape,cap or "all",len(left[:cap]),len(right[:cap]),len(add),
                                 len(a&b),len(b-a),len((b-a)&candidates),at,bt,
                                 len(reversed_sets[1]-reversed_sets[0]),
                                 len(a-reversed_sets[0]),len(b-reversed_sets[1]),*hashes])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable interpreter assertions for this verification.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", required=True, type=Path)
    parser.add_argument("--results", type=Path, default=Path(__file__).resolve().parent.parent/"gwas")
    args = parser.parse_args()
    audit(args.cache, args.results)
