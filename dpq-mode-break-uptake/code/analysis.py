"""Recompute NHANES PHQ-9 (DPQ) headline prevalences from fresh downloads.

Usage: python3 code/analysis.py <scratch-dir-with-xpt-files>
Writes aggregates only to results/dpq-mode-break-uptake_results.csv.
No participant-level data are written or redistributed.
Taylor-linearised SEs; strata SDMVSTRA, PSU SDMVPSU; MEC weights
(WTMECPRP for the 2017-Mar 2020 prepandemic file, WTMEC2YR otherwise).
Complete PHQ-9 = all 9 items answered 0-3; PHQ>=10 is the usual
screening cutoff (a screen, not a diagnosis).
"""
import csv
import os
import sys

import numpy as np
import pandas as pd

SCRATCH = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "results", "dpq-mode-break-uptake_results.csv")

# Headline values asserted after recomputation (estimate %, SE %, n).
EXPECTED = {
    ("PHQ>=10 age18+", "2017-Mar2020"): (8.5408, 0.4782, 8276),
    ("PHQ>=10 age18+", "2021-23"): (12.637, 0.7831, 5455),
    ("PHQ>=10 age20-39", "2017-Mar2020"): (9.0954, 0.9349, 2406),
    ("PHQ>=10 age20-39", "2021-23"): (16.5608, 1.7737, 1338),
    ("DPQ090>0 age18+", "2017-Mar2020"): (3.2966, 0.2, 8296),
    ("DPQ090>0 age18+", "2021-23"): (5.2921, 0.5217, 5501),
}


def read(name):
    d = pd.read_sas(os.path.join(SCRATCH, name), format="xport")
    for c in d.columns:
        if d[c].dtype.kind == "f":
            d.loc[d[c].abs() < 1e-20, c] = 0.0
    return d


def est(df, y, w):
    d = df.dropna(subset=[y, w]).copy()
    total_w = d[w].sum()
    p = (d[w] * d[y]).sum() / total_w
    d["z"] = d[w] * (d[y] - p) / total_w
    var = 0.0
    for _, g in d.groupby("SDMVSTRA"):
        psu = g.groupby("SDMVPSU")["z"].sum()
        if len(psu) > 1:
            var += len(psu) / (len(psu) - 1) * ((psu - psu.mean()) ** 2).sum()
    return round(p * 100, 4), round(float(np.sqrt(var)) * 100, 4), len(d)


rows = []
for cyc, dp, dm in [("2015-16", "DPQ_I.xpt", "DEMO_I.xpt"),
                    ("2017-18", "DPQ_J.xpt", "DEMO_J.xpt"),
                    ("2017-Mar2020", "P_DPQ.xpt", "P_DEMO.xpt"),
                    ("2021-23", "DPQ_L.xpt", "DEMO_L.xpt")]:
    wt = "WTMECPRP" if cyc == "2017-Mar2020" else "WTMEC2YR"
    d = read(dp).merge(read(dm), on="SEQN", suffixes=("", "_dm"))
    items = [f"DPQ0{i}0" for i in range(1, 10)]
    for c in items:
        d.loc[~d[c].isin([0, 1, 2, 3]), c] = np.nan
    d["phq"] = d[items].sum(axis=1, min_count=9)
    d["dep"] = np.where(d["phq"].notna(), (d["phq"] >= 10).astype(float), np.nan)
    a = d[d.RIDAGEYR >= 18].copy()
    specs = [("PHQ>=10 age18+", a, "dep"),
             ("PHQ>=10 age20-39", a[(a.RIDAGEYR >= 20) & (a.RIDAGEYR <= 39)], "dep"),
             ("PHQ>=10 age60+", a[a.RIDAGEYR >= 60], "dep")]
    for it in ["DPQ090", "DPQ030", "DPQ040", "DPQ010", "DPQ020"]:
        a["y_" + it] = np.where(a[it].notna(), (a[it] > 0).astype(float), np.nan)
        specs.append((f"{it}>0 age18+", a, "y_" + it))
    for label, sub, y in specs:
        p, se, n = est(sub, y, wt)
        rows.append([label, cyc, p, se, n])
        print(f"{label} {cyc}: {p:.2f}% (SE {se:.2f}, n={n})")
    print(cyc, "adults in DPQ file:", len(a),
          "complete PHQ-9:", int(a["phq"].notna().sum()),
          f"({a['phq'].notna().mean() * 100:.1f}%)")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["estimand", "cycle", "estimate_pct", "se_pct", "n"])
    w.writerows(rows)
print("wrote", OUT)

got = {(r[0], r[1]): (r[2], r[3], r[4]) for r in rows}
bad = [k for k, v in EXPECTED.items() if got.get(k) != v]
for k, v in EXPECTED.items():
    print(("MATCH " if got.get(k) == v else "MISMATCH ") + f"{k}: got {got.get(k)}, expected {v}")
if bad:
    sys.exit(f"ASSERTION FAILED for {bad}")
print("ALL HEADLINE ASSERTIONS MATCH")
