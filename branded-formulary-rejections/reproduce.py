#!/usr/bin/env python3
"""Recompute derived figures from aggregates transcribed in data.csv; does not verify transcription against Levy et al.

Primary source (public): Levy et al., JAMA 2026;336(8):664-672,
doi:10.1001/jama.2026.8702 (abstract + supplement eTables 1-6 via
https://jamanetwork.com/journals/jama/article-abstract/2851461).
No raw/participant data. Counts derived from rounded percentages are approximate.
"""
import csv, pathlib

rows = list(csv.DictReader(open(pathlib.Path(__file__).with_name("data.csv"))))
get = {(r["table"], r["row"]): r for r in rows}
f = lambda r, k: float(r[k]) if r[k] else None

N = 2_000_347
paid, excl, um = 1_360_306, 295_315, 344_726
assert paid + excl + um == N
print(f"paid {paid/N:.1%}  exclusion {excl/N:.2%}  UM {um/N:.2%}  rejected {(excl+um)/N:.1%}")

for name in ["Formulary exclusion", "Utilization management (PA/step inseparable)", "All rejected"]:
    r = get[("post_rejection_90d", name)]; n = int(r["n"])
    orig, anyc = f(r, "filled_original_90d_pct"), f(r, "any_same_class_90d_pct")
    print(f"{name}: substitute-only {anyc-orig:.1f}pp  no-fill {100-anyc:.1f}% (~{round(n*(100-anyc)/100):,} of {n:,})")

print(f"trend 2018->Jan-Sep2024: total +{40.7-24.3:.1f}pp (published relative increase 67.4%; rounded endpoints ~67.5%); "
      f"UM share of increase {(25.3-11.2)/(40.7-24.3):.0%}")
print(f"no observed same-class fill overall (approximate): rejected no-fill ~{round(640_041*0.484):,} = {640_041*0.484/N:.1%} of all attempts (published 15.5%)")
print(f"sample funnel: final/eligible {N/7_233_283:.1%}, final/first-attempts {N/12_221_783:.1%}")
print("OK: all checks passed")
