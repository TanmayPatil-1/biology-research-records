#!/usr/bin/env python3
"""Self-check regenerated headline values against committed values."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
s = json.load(open(os.path.join(HERE, "..", "results", "summary.json")))
expected = {
    # year: (n_complete, any_pct, union_pct, ratio, ratio_lo, ratio_hi)
    "2023": (156112, 27.49, 42.05, 1.529, 1.508, 1.551),
    "2020": (130054, 26.86, 40.60, 1.511, 1.487, 1.536),
}
ok = True
for year, (n, any_pct, union_pct, ratio, lo, hi) in expected.items():
    y = s["years"][year]
    r = y["ratios"]["history_or_mobility_over_history_only"]
    got = (y["n_complete"], y["pools"]["any_fall"]["pct"],
           y["pools"]["union_fall_or_diffwalk"]["pct"],
           r["ratio"], r["ci95_lo"], r["ci95_hi"])
    want = (n, any_pct, union_pct, ratio, lo, hi)
    match = got == want
    ok &= match
    print(year, "MATCH" if match else f"MISMATCH got={got} want={want}")
print("SELF-CHECK:", "MATCH" if ok else "MISMATCH")
sys.exit(0 if ok else 1)
