#!/usr/bin/env python3
"""Recompute headline cells from data.csv (ADA June 2026 state sheets, aggregates)."""
import csv, pathlib
rows=list(csv.DictReader(open(pathlib.Path(__file__).with_name("data.csv"))))
assert len(rows)==51
tot=sum(float(r["total_B"]) for r in rows); direct=sum(float(r["direct_B"]) for r in rows); ind=sum(float(r["indirect_B"]) for r in rows)
diag=sum(float(r["diagnosed_adults_k"]) for r in rows)
print(f"rows=51 total=${tot:.2f}B direct=${direct:.2f}B indirect=${ind:.2f}B diagnosed={diag:.1f}k")
assert abs(tot-413.25)<0.01 and abs(direct-306.98)<0.01 and abs(ind-106.47)<0.01
by={r["state"]:r for r in rows}
assert by["NY"]["indirect_per_diagnosed_usd"]=="163" and by["VT"]["indirect_per_diagnosed_usd"]=="68750"
low=[r["state"] for r in rows if float(r["indirect_share_pct"])<10]; high=[r["state"] for r in rows if float(r["indirect_share_pct"])>40]
print("share<10%:",sorted(low),"share>40%:",sorted(high)); assert len(low)==5 and len(high)==9
nat=106.3e9/(diag*1000)
outside=[r["state"] for r in rows if not (0.5*nat <= float(r["indirect_per_diagnosed_usd"]) <= 2*nat)]
print(f"national indirect/diagnosed~${nat:.0f}; outside 0.5-2x: {len(outside)}"); assert len(outside)==18
exp=sorted(float(r["diagnosed_adults_k"])*1000*nat/1e9 for r in rows); printed=sorted(float(r["indirect_B"]) for r in rows)
ratios=[p/e for p,e in zip(printed,exp)]
print(f"sorted printed/expected indirect ratios: {min(ratios):.2f}-{max(ratios):.2f}")
assert min(ratios)>=0.79 and max(ratios)<=1.52
print("ALL HEADLINE CHECKS PASS")
