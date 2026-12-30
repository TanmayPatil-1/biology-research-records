#!/usr/bin/env python3
"""Assert README headlines against packaged aggregates + census. Stdlib only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
agg = {}
with open(os.path.join(ROOT, "results/aggregates.csv")) as f:
    for r in csv.DictReader(f):
        agg[(r["section"], r["cycle"], r["measure"])] = float(r["estimate_pct"]) if r["estimate_pct"] else float("nan")
checks = [
    (("pop_crude","F","naive_RA_earlymap_code1"), 3.85),
    (("pop_crude","G","naive_RA_earlymap_code1"), 11.34),
    (("pop_crude","F","harmonised_RA"), 3.85),
    (("pop_crude","G","harmonised_RA"), 3.62),
    (("pop_ageadj3","F","harmonised_OA"), 9.26),
    (("pop_ageadj3","G","harmonised_OA"), 12.03),
    (("pop_ageadj3","F","harmonised_DK"), 8.40),
    (("pop_ageadj3","G","harmonised_DK"), 5.90),
    (("cond_inclDK","F","naive_OA_latemap_code1"), 16.11),
    (("cond_inclDK","G","naive_OA_latemap_code1"), 49.38),
    (("cond_inclDK","G","harmonised_RA"), 15.77),
]
for key, want in checks:
    got = agg[key]
    assert abs(got - want) < 0.01, f"{key}: {got} != {want}"
with open(os.path.join(ROOT, "results/census.csv")) as f:
    rows = list(csv.DictReader(f))
from collections import Counter
c = Counter(r["code"] for r in rows)
assert len(rows) == 32 and c["naive"] == 15 and c["harmonised"] == 1, c
assert c["acknowledged-only"] == 2 and c["unstated"] == 14, c
assert round(100*15/16, 1) == 93.8
print("HEADLINES_OK census=32 naive=15/16=93.8% stated-definition frame-enriched")
