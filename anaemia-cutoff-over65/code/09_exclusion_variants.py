#!/usr/bin/env python3
# Replication/adversarial-check script packaged 2026-12-29 (PRELIMINARY; see ../README.md).
# Data: run download_nhanes.py first, or set NHANES_DATA_DIR to a directory
# holding the NHANES public-use XPTs. No raw NHANES data are redistributed.
# File outputs (where any) go to OUTPUTS_DIR (default ../outputs/).
"""09 — Plausible-core chronic variants (ever-asthma/arthritis/
thyroid may over-exclude vs Braat 'chronic systemic illness'), bootstrap CIs for
key variants, race-cell effective sample sizes / weight instability."""
import os
import numpy as np, pandas as pd
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "07_strata_exclusion_sensitivity.py")).read()
exec(src.split("# ---------- estimation ----------")[0])
exec(src.split("# ---------- estimation ----------")[1].split("rows = []")[0])

old = df[df.RIDAGEYR.between(66, 80)]

def variant(d, adds, tukey=False, iron="mcv"):
    m = braat_like(d, iron=iron)
    for a in adds:
        if a == "diabetes": m &= d.DIQ010 != 1
        elif a == "cvd": m &= (d.MCQ160C!=1)&(d.MCQ160D!=1)&(d.MCQ160E!=1)&(d.MCQ160F!=1)
        elif a == "liver_resp": m &= (d.MCQ160L!=1) & (~d.resp_chronic)
        elif a == "arthritis_asthma_thyroid": m &= (d.MCQ160A!=1)&(d.MCQ010!=1)&(d.MCQ160M!=1)
        elif a == "cot_obs": m &= d.LBXCOT.notna()
    h = d[m]
    if tukey:
        h = h[tukey_keep(h.hb.to_numpy())]
    return h

VARIANTS = [
 ("braat_like", [], False),
 ("+diabetes", ["diabetes"], False),
 ("+diabetes+cvd", ["diabetes","cvd"], False),
 ("core_chronic(diab+cvd+liver/resp)", ["diabetes","cvd","liver_resp"], False),
 ("core_chronic+tukey", ["diabetes","cvd","liver_resp"], True),
 ("expanded_minus_arthritis/asthma/thyroid", ["diabetes","cvd","liver_resp","cot_obs"], False),
 ("expanded_all_pre_tukey", ["diabetes","cvd","liver_resp","arthritis_asthma_thyroid","cot_obs"], False),
 ("expanded_all+tukey", ["diabetes","cvd","liver_resp","arthritis_asthma_thyroid","cot_obs"], True),
]
print("=== exclusion variants pooled 66-80, bootstrap 90% CI ===")
for name, adds, tk in VARIANTS:
    for sex, sm in [("men", old.male), ("women", ~old.male)]:
        h = variant(old[sm], adds, tukey=tk)
        r, bv = cell(h, f"{name}|{sex}")
        print(name, sex, r)

print("\n=== +diabetes in 2017-20 ferritin set ===")
p = old[old.cycle == "2017-20"]
for sex, sm in [("men", p.male), ("women", ~p.male)]:
    for name, adds in [("braat_like_ferritin", []), ("+diabetes_ferritin", ["diabetes"])]:
        h = variant(p[sm], adds, iron="ferritin")
        r, bv = cell(h, f"{name}|{sex}")
        print(name, sex, r)

print("\n=== race cells: effective sample size (weights) braat-like MCV ===")
RACE = {1:"MexAm",2:"OthHisp",3:"NHWhite",4:"NHBlack",6:"NHAsian",7:"Other"}
for code, rn in RACE.items():
    for sex, sm in [("men", old.male), ("women", ~old.male)]:
        h = old[(old.RIDRETH3==code) & sm & braat_like(old, iron="mcv")]
        ess = h.wt.sum()**2/(h.wt**2).sum() if len(h) else 0
        print(f"{rn} {sex}: n={len(h)} ESS={ess:.0f} wtCV={h.wt.std()/h.wt.mean():.2f} "
              f"max_wt_share={100*h.wt.max()/h.wt.sum():.1f}% p5_wt={wq(h.hb,h.wt):.1f} "
              f"p5_unwt={np.percentile(h.hb,5):.1f} n_below_cutoff_unwt="
              f"{int((h.hb < (130 if sex=='men' else 120)).sum())}")

print("\n=== headline cells ESS ===")
for sex, sm in [("men", old.male), ("women", ~old.male)]:
    h = old[sm & braat_like(old, iron="mcv")]
    print(sex, "n=", len(h), "ESS=", round(h.wt.sum()**2/(h.wt**2).sum()))
