#!/usr/bin/env python3
# Replication/adversarial-check script packaged 2026-12-29 (PRELIMINARY; see ../README.md).
# Data: run download_nhanes.py first, or set NHANES_DATA_DIR to a directory
# holding the NHANES public-use XPTs. No raw NHANES data are redistributed.
# File outputs (where any) go to OUTPUTS_DIR (default ../outputs/).
"""11 — Adversarial follow-ups: ferritin tail influence, age-80 topcode, age-standardized
p5 (reweight to common 66-80 age dist), heterogeneity Q from boot SDs,
tail-count sensitivity (how many weighted men move p5 across 125/130)."""
import os, numpy as np, pandas as pd
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
     "10_attacker_spot_checks.py")).read().split('old = df')[0])
old = df[df.RIDAGEYR.between(66,80)].copy()

print("### A. FERRITIN TAIL INFLUENCE 2017-20 66-80")
d17 = old[old.cycle=="2017-20"]
for sex,sm in [("men",d17.male),("women",~d17.male)]:
    base = d17[sm & healthy(d17)]
    cut = 130 if sex=="men" else 120
    for lab,g in [("all base",base),
                  ("ferritin in-range",base[healthy(base,ferritin=True)]),
                  ("low ferritin",base[base.LBXFER<15]),
                  ("high ferritin",base[np.where(base.male,base.LBXFER>200,base.LBXFER>150)]),
                  ("missing ferritin",base[base.LBXFER.isna()])]:
        if len(g)==0: print(sex,lab,"n=0"); continue
        print(f"{sex} {lab:18s} n={len(g):3d} wtshare_of_base={g.wt.sum()/base.wt.sum():.3f} "
              f"wt% Hb<cutoff={100*np.average(g.hb<cut,weights=g.wt):.1f} "
              f"contrib_to_base_tail_pp={100*g[g.hb<cut].wt.sum()/base.wt.sum():.2f} "
              f"Hb values low tail={sorted(g.hb.nsmallest(6).tolist())}")

print("\n### B. AGE-80 TOPCODE share in healthy MCV 66-80 (80 means 80+)")
for cyc in ["2015-16","2017-20","2021-23","ALL"]:
    d = old if cyc=="ALL" else old[old.cycle==cyc]
    for sex,sm in [("men",d.male),("women",~d.male)]:
        h=d[sm & healthy(d,mcv=True)]
        print(f"{cyc} {sex}: n={len(h)} n_age80={int((h.RIDAGEYR==80).sum())} "
              f"wt% age80={100*np.average(h.RIDAGEYR==80,weights=h.wt):.1f} "
              f"wt% 75-79={100*np.average(h.RIDAGEYR.between(75,79),weights=h.wt):.1f}")

print("\n### C. AGE-STANDARDIZED p5: reweight each sex to pooled healthy age dist (66-69,70-74,75-79,80)")
h_all = old[healthy(old,mcv=True)]
bands=[(66,69),(70,74),(75,79),(80,80)]
target=np.array([np.average(h_all.RIDAGEYR.between(a,b),weights=h_all.wt) for a,b in bands])
print("target age-band wt shares",np.round(target,3))
for sex,sm in [("men",old.male),("women",~old.male)]:
    h=old[sm & healthy(old,mcv=True)].copy()
    w=h.wt.to_numpy().copy()
    for (a,b),t in zip(bands,target):
        m=h.RIDAGEYR.between(a,b).to_numpy()
        cur=np.average(m,weights=h.wt)
        w[m]*= t/cur
    print(f"{sex}: crude p5={wq(h.hb,h.wt):.1f} age-std p5={wq(h.hb,w):.1f} "
          f"crude med={wq(h.hb,h.wt,.5):.0f} std med={wq(h.hb,w,.5):.0f}")

print("\n### D. HETEROGENEITY Q (per-cycle MCV p5, boot SDs from script 10 output)")
# men p5 126.0/120.8/128.0 SD 3.01/3.77/2.80 ; women 123.2/124.0/117.4 SD 1.59/0.52/1.66
# gap +2.8/-3.2/+10.6 ; gap SD approx sqrt(sd_m^2+sd_w^2) (indep sexes)
from scipy import stats
for lab,est,sd in [("men p5",[126.0,120.8,128.0],[3.01,3.77,2.80]),
                   ("women p5",[123.2,124.0,117.4],[1.59,0.52,1.66]),
                   ("gap",[2.8,-3.2,10.6],[np.hypot(3.01,1.59),np.hypot(3.77,0.52),np.hypot(2.80,1.66)])]:
    est=np.array(est); sd=np.array(sd); w=1/sd**2
    mu=np.sum(w*est)/np.sum(w); Q=np.sum(w*(est-mu)**2)
    print(f"{lab}: IV-mean={mu:.1f} Q={Q:.2f} df=2 p={1-stats.chi2.cdf(Q,2):.3f} "
          f"I2={max(0,(Q-2)/Q)*100:.0f}% range={est.max()-est.min():.1f} g/L")

print("\n### E. TAIL FRAGILITY pooled MCV men: cum wt% at cutoffs; # men below")
for sex,sm in [("men",old.male),("women",~old.male)]:
    h=old[sm & healthy(old,mcv=True)]
    for v in [120,122,124,125,127,130]:
        print(f"{sex} Hb<{v}: n={int((h.hb<v).sum())} wt%={100*np.average(h.hb<v,weights=h.wt):.2f}")
    # largest-weight men in tail
    tail=h[h.hb<130].sort_values("wt",ascending=False)
    print(f"{sex} top tail weights share of healthy wt%: "
          f"{[round(float(x/h.wt.sum()),4) for x in tail.wt.head(5)]} "
          f"their Hb={[float(x) for x in tail.hb.head(5)]} cycles={list(tail.cycle.head(5))}")

print("\n### F. 66-74 / 75-80 BY CYCLE MCV point p5")
for cyc in ["2015-16","2017-20","2021-23"]:
    for age,am in [("66-74",old.RIDAGEYR.between(66,74)),("75-80",old.RIDAGEYR.between(75,80))]:
        row=[]
        for sex,sm in [("men",old.male),("women",~old.male)]:
            h=old[(old.cycle==cyc)&am&sm&healthy(old,mcv=True)]
            row.append(f"{sex} n={len(h)} p5={wq(h.hb,h.wt):.1f}")
        print(cyc,age," | ".join(row))
