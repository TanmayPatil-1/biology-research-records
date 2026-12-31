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
}
EFO = {"asthma": "MONDO_0004979", "breast cancer": "MONDO_0007254"}

def offline():
    ok = True
    with open(HERE / "data" / "aggregates.csv", newline="") as f:
        for row in csv.DictReader(f):
            key = (row["trait"], row["record_type"])
            bug, fix = int(row["plural_ignored_count"]), int(row["singular_count"])
            missing = fix - bug
            pct = round(100 * missing / fix, 1)
            checks = [
                (bug, fix) == PINNED[key],
                int(row["missing_count"]) == missing,
                float(row["missing_percent_of_singular"]) == pct,
            ]
            print(f"{key[0]} {key[1]}: plural-ignored={bug:,} singular={fix:,} "
                  f"missing={missing:,} ({pct}%) flip={row['locus_flip_at_defaults']} "
                  f"{'OK' if all(checks) else 'MISMATCH'}")
            ok &= all(checks)
    print("OFFLINE PASS" if ok else "OFFLINE FAIL")
    return 0 if ok else 1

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
        print(f"{trait} {rtype}: live plural={bug:,} singular={fix:,} "
              f"pinned=({exp_bug:,}, {exp_fix:,}) {'MATCH' if match else 'DRIFT/FIX?'}")
        ok &= match
    print("LIVE MATCH" if ok else "LIVE DIFFERS — check for a new EBI release or a fix")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(live() if "--live" in sys.argv else offline())
