#!/usr/bin/env python3
# Replication/adversarial-check script packaged 2026-12-29 (PRELIMINARY; see ../README.md).
# Data: run download_nhanes.py first, or set NHANES_DATA_DIR to a directory
# holding the NHANES public-use XPTs. No raw NHANES data are redistributed.
# File outputs (where any) go to OUTPUTS_DIR (default ../outputs/).
"""08 — Decompose expanded-exclusion jump in men; calibration
18-65 under expanded set; composition; age trend by cycle. No bootstrap except
headline calibration cells (point estimates suffice for decomposition)."""
import os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# reuse loader by exec of top part of 07_strata_exclusion_sensitivity.py (up to exclusion defs)
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "07_strata_exclusion_sensitivity.py")).read()
exec(src.split("# ---------- estimation ----------")[0])

def wq(x, w, q=0.05):
    x = np.asarray(x, float); w = np.asarray(w, float)
    i = np.argsort(x); x, w = x[i], w[i]
    return float(np.interp(q, (np.cumsum(w) - 0.5*w)/np.sum(w), x))

def summ(d, label):
    if len(d) == 0:
        print(label, "n=0"); return
    print(f"{label}: n={len(d)} p5_wt={wq(d.hb,d.wt):.1f} p5_unwt={np.percentile(d.hb,5):.1f} "
          f"median_wt={wq(d.hb,d.wt,0.5):.1f} mean_age={d.RIDAGEYR.mean():.1f} "
          f"pct76_80={100*(d.RIDAGEYR>=76).mean():.0f}%")

old = df[df.RIDAGEYR.between(66, 80)]
young = df[df.RIDAGEYR.between(18, 65)]

print("=== CALIBRATION 18-65 pooled MCV: braat-like vs expanded (Braat: men 134.9 women 119.7) ===")
for name, fn in [("braat_like", braat_like), ("expanded_pre_tukey", braat_closest)]:
    for sex, sm in [("men", young.male), ("women", ~young.male)]:
        h = young[sm & fn(young, iron="mcv")]
        summ(h, f"18-65 {name} {sex}")
        if name == "expanded_pre_tukey":
            summ(h[tukey_keep(h.hb.to_numpy())], f"18-65 expanded+tukey {sex}")
print(f"retention 18-65: braat_like {braat_like(young,iron='mcv').sum()}/{young.hb.notna().sum()} "
      f"expanded {braat_closest(young,iron='mcv').sum()}/{young.hb.notna().sum()} "
      f"(Braat NHANES adults retained 1663/19346=8.6%)")
print(f"retention 66-80: braat_like {braat_like(old,iron='mcv').sum()}/{old.hb.notna().sum()} "
      f"expanded {braat_closest(old,iron='mcv').sum()}/{old.hb.notna().sum()}")

print("\n=== ONE-AT-A-TIME added exclusions on braat-like base, 66-80 pooled ===")
adds = {
 "base_braat_like": lambda d: pd.Series(True, index=d.index),
 "+diabetes(DIQ010=1)": lambda d: d.DIQ010 != 1,
 "+arthritis(MCQ160A)": lambda d: d.MCQ160A != 1,
 "+asthma(MCQ010)": lambda d: d.MCQ010 != 1,
 "+CHD/angina/MI/stroke": lambda d: (d.MCQ160C!=1)&(d.MCQ160D!=1)&(d.MCQ160E!=1)&(d.MCQ160F!=1),
 "+thyroid(MCQ160M)": lambda d: d.MCQ160M != 1,
 "+liver(MCQ160L)": lambda d: d.MCQ160L != 1,
 "+chronic_resp": lambda d: ~d.resp_chronic,
 "+cotinine_observed": lambda d: d.LBXCOT.notna(),
 "+tukey_only": None,
 "ALL_expanded_pre_tukey": None,
 "ALL_expanded+tukey": None,
}
for sex, sm in [("men", old.male), ("women", ~old.male)]:
    base = old[sm & braat_like(old, iron="mcv")]
    for name, f in adds.items():
        if name == "+tukey_only":
            h = base[tukey_keep(base.hb.to_numpy())]
        elif name == "ALL_expanded_pre_tukey":
            h = old[sm & braat_closest(old, iron="mcv")]
        elif name == "ALL_expanded+tukey":
            h = old[sm & braat_closest(old, iron="mcv")]
            h = h[tukey_keep(h.hb.to_numpy())]
        else:
            h = base[f(base)]
        summ(h, f"{sex} {name}")

print("\n=== condition prevalence among braat-like healthy, by Hb<cutoff ===")
for sex, sm, cut in [("men", old.male, 130), ("women", ~old.male, 120)]:
    base = old[sm & braat_like(old, iron="mcv")]
    for c in ["DIQ010","MCQ160A","MCQ010","MCQ160C","MCQ160E","MCQ160F","MCQ160M","MCQ160L"]:
        lo = base[base.hb < cut]; hi = base[base.hb >= cut]
        print(f"{sex} {c}==1: Hb<{cut} {100*(lo[c]==1).mean():.0f}% (n={len(lo)}) vs "
              f"Hb>={cut} {100*(hi[c]==1).mean():.0f}% (n={len(hi)})")
    print(f"{sex} resp_chronic: low {100*base[base.hb<cut].resp_chronic.mean():.0f}% "
          f"high {100*base[base.hb>=cut].resp_chronic.mean():.0f}%")
    print(f"{sex} mean age low {base[base.hb<cut].RIDAGEYR.mean():.1f} high {base[base.hb>=cut].RIDAGEYR.mean():.1f}")

print("\n=== composition braat-like vs expanded 66-80 (weighted shares) ===")
RACE = {1:"MexAm",2:"OthHisp",3:"NHWhite",4:"NHBlack",6:"NHAsian",7:"Other"}
for sex, sm in [("men", old.male), ("women", ~old.male)]:
    for name, fn in [("braat_like", braat_like), ("expanded", braat_closest)]:
        h = old[sm & fn(old, iron="mcv")]
        shares = {RACE[k]: round(100*h[h.RIDRETH3==k].wt.sum()/h.wt.sum()) for k in RACE}
        cyc = {c: round(100*h[h.cycle==c].wt.sum()/h.wt.sum()) for c in ["2015-16","2017-20","2021-23"]}
        print(sex, name, "n=", len(h), "race_wt%=", shares, "cycle_wt%=", cyc,
              "age_wt_mean=", round(float(np.average(h.RIDAGEYR, weights=h.wt)),1))

print("\n=== age bands under expanded set (small n, point only) ===")
for lo, hi in [(66,70),(71,75),(76,80)]:
    for sex, sm in [("men", old.male), ("women", ~old.male)]:
        base = old[old.RIDAGEYR.between(lo,hi) & sm]
        summ(base[braat_closest(base, iron="mcv")], f"expanded {lo}-{hi} {sex}")

print("\n=== age bands braat-like by cycle (heterogeneity check, point only) ===")
for cyc in ["2015-16","2017-20","2021-23"]:
    for lo, hi in [(66,70),(71,75),(76,80)]:
        for sex, sm in [("men", old.male), ("women", ~old.male)]:
            base = old[(old.cycle==cyc) & old.RIDAGEYR.between(lo,hi) & sm]
            h = base[braat_like(base, iron="mcv")]
            if len(h) >= 20:
                print(f"{cyc} {lo}-{hi} {sex}: n={len(h)} p5_wt={wq(h.hb,h.wt):.1f} median={wq(h.hb,h.wt,0.5):.1f}")
            else:
                print(f"{cyc} {lo}-{hi} {sex}: n={len(h)} (too small)")

print("\n=== sex gap by age band / exclusion set (point) ===")
for name, fn in [("braat_like", braat_like), ("expanded", braat_closest)]:
    for lo, hi in [(66,80),(66,70),(71,75),(76,80)]:
        ps = {}
        for sex, sm in [("men", old.male), ("women", ~old.male)]:
            base = old[old.RIDAGEYR.between(lo,hi) & sm]
            h = base[fn(base, iron="mcv")]
            ps[sex] = wq(h.hb, h.wt) if len(h) else np.nan
        print(name, f"{lo}-{hi}", "men", round(ps["men"],1), "women", round(ps["women"],1),
              "gap", round(ps["men"]-ps["women"],1))
