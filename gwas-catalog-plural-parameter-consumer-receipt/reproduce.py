#!/usr/bin/env python3
"""Reproduce this record. Default: offline check of pinned aggregates.
Optional --live: re-query the public EBI GWAS Catalog API (no key needed)
and compare with the pinned expectations below. Live counts can drift when
EBI releases new data; drift is reported, not hidden.
Usage: python3 reproduce.py [--live]
"""

import csv, json, pathlib, sys, urllib.parse, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
PINNED = {  # verified 2026-12-30 ET; EBI release 2026-12-08, API 2025-08-01
    ("asthma", "associations"): (3236, 4150),
    ("breast cancer", "associations"): (719, 3141),
    ("asthma", "studies"): (305, 372),
    ("breast cancer", "studies"): (134, 398),
}
EFO = {"asthma": "MONDO_0004979", "breast cancer": "MONDO_0007254"}


def offline():
    import subprocess

    expected = {}
    with (HERE / "review/gwas/membership.csv").open(newline="") as data:
        for r in csv.DictReader(data):
            k = r["term"], r["resource"]
            expected[k] = tuple(
                int(r[f])
                for f in ("intersection", "singular_only", "plural_only", "net")
            )
    seen = set()
    with (HERE / "data/aggregates.csv").open(newline="") as data:
        for r in csv.DictReader(data):
            key = r["trait"], r["record_type"]
            plural, singular = PINNED[key]
            common, added, removed, net = expected[key]
            if key in seen or not all(
                [
                    plural == int(r["plural_ignored_count"]) == common + removed,
                    singular == int(r["singular_count"]) == common + added,
                    common == int(r["shared_count"]),
                    added == int(r["singular_only"]),
                    removed == int(r["plural_only"]),
                    net == added - removed == int(r["net_change"]),
                    round(100 * added / singular, 2)
                    == float(r["singular_only_percent"]),
                ]
            ):
                raise ValueError("Aggregate mismatch " + str(key))
            seen.add(key)
    if seen != set(PINNED) or seen != set(expected):
        raise ValueError("Missing comparison")
    return subprocess.call([sys.executable, str(HERE / "review/gwas/verify.py")])


def live_count(record_type, efo_id, param):
    q = urllib.parse.urlencode({"efo_id": efo_id, "size": 1, **param})
    url = f"https://www.ebi.ac.uk/gwas/rest/api/v2/{record_type}?{q}"
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)["page"]["totalElements"]


def live():
    ok = True
    for (trait, rtype), (exp_bug, exp_fix) in PINNED.items():
        bug = live_count(rtype, EFO[trait], {"show_child_traits": "True"})
        fix = live_count(rtype, EFO[trait], {"show_child_trait": "true"})
        match = (bug, fix) == (exp_bug, exp_fix)
        print(
            f"{trait} {rtype}: live plural={bug:,} singular={fix:,} "
            f"pinned=({exp_bug:,}, {exp_fix:,}) {'MATCH' if match else 'DRIFT/FIX?'}"
        )
        ok &= match
    print("LIVE MATCH" if ok else "LIVE DIFFERS — check for a new EBI release or a fix")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(live() if "--live" in sys.argv else offline())
