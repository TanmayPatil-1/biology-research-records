#!/usr/bin/env python3
# Replication/adversarial-check script packaged 2026-12-29 (PRELIMINARY; see ../README.md).
# Data: run download_nhanes.py first, or set NHANES_DATA_DIR to a directory
# holding the NHANES public-use XPTs. No raw NHANES data are redistributed.
# File outputs (where any) go to OUTPUTS_DIR (default ../outputs/).
"""10 — Adversarial spot recomputations on the anaemia candidate.
Healthy() definition identical to script 03. Checks:
heterogeneity (per-cycle, leave-one-out), pooled-weight construction,
effective n / p5 order-stat adequacy, bootstrap discreteness,
age/race composition, ferritin & MCV exclusion decomposition, PSU jackknife.
"""
import os, tempfile, numpy as np, pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH or $NHANES_DATA_DIR) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = (os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
       or os.environ.get("NHANES_DATA_DIR")
       or os.path.join(tempfile.gettempdir(), "anaemia-cutoff-over65-scratch"))
OUTPUTS = os.environ.get("OUTPUTS_DIR", os.path.join(REPO, "outputs"))
os.makedirs(OUTPUTS, exist_ok=True)
SRC = DATA
rng = np.random.default_rng(7)
CYCLES = [("2015-16", "_I", "WTMEC2YR", 2.0), ("2017-20", "P_", "WTMECPRP", 3.2),
          ("2021-23", "_L", "WTMEC2YR", 2.0)]

def load(prefix, comp):
    name = prefix + comp if prefix == "P_" else comp + prefix
    return pd.read_sas(os.path.join(SRC, name + ".xpt"), format="xport")

frames = []
for label, affix, wtcol, dur in CYCLES:
    demo = load(affix, "DEMO")
    cols = ["SEQN","RIAGENDR","RIDAGEYR","SDMVSTRA","SDMVPSU","RIDRETH3"]
    df = demo[[c for c in cols if c in demo.columns]].copy()
    df["wt"] = demo[wtcol]; df["dur"] = dur
    keep = {"CBC":["SEQN","LBXHGB","LBXMCVSI"],"FERTIN":["SEQN","LBXFER"],
            "HSCRP":["SEQN","LBXHSCRP"],"BIOPRO":["SEQN","LBXSCR"],
            "BMX":["SEQN","BMXBMI"],"COT":["SEQN","LBXCOT"],
            "MCQ":["SEQN","MCQ220","MCQ160B"],"KIQ_U":["SEQN","KIQ022"],
            "DIQ":["SEQN","DIQ010"]}
    for comp, cs in keep.items():
        d = load(affix, comp)
        df = df.merge(d[[c for c in cs if c in d.columns]], on="SEQN", how="left")
    df["cycle"] = label
    frames.append(df)
df = pd.concat(frames, ignore_index=True)
df["hb"] = df["LBXHGB"]*10.0
df["male"] = df["RIAGENDR"]==1
scr = df["LBXSCR"]; k = np.where(df["male"],0.9,0.7); a = np.where(df["male"],-0.302,-0.241)
df["egfr"] = (142*np.minimum(scr/k,1)**a*np.maximum(scr/k,1)**-1.200
              *0.9938**df["RIDAGEYR"]*np.where(df["male"],1,1.012))
# duration-scaled pooled weight: each cycle's weights sum to population;
# NCHS-style combined weight scales by years represented / total years
df["wt_dur"] = df["wt"] * df["dur"]/7.2
df["wt_eq"] = df["wt"] / 3.0          # equal-cycle (same ratios as raw within pooled p5? no: raw already equal-sum)
df["wt_1"] = 1.0

def healthy(d, ferritin=False, mcv=False):
    m = (d["hb"].notna() & d["LBXHSCRP"].notna() & (d["LBXHSCRP"]<=5)
         & (d["egfr"]>=60) & (d["LBXCOT"].fillna(0)<3)
         & (d["MCQ220"]!=1) & (d["MCQ160B"]!=1) & (d["KIQ022"]!=1)
         & d["BMXBMI"].between(18.5,29.999))
    if ferritin:
        m &= (d["LBXFER"].notna() & (d["LBXFER"]>=15)
              & np.where(d["male"], d["LBXFER"]<=200, d["LBXFER"]<=150))
    if mcv:
        m &= (d["LBXMCVSI"]>=80)
    return m

def wq(x,w,q=0.05):
    x=np.asarray(x,float); w=np.asarray(w,float)
    i=np.argsort(x); x,w=x[i],w[i]
    return float(np.interp(q,(np.cumsum(w)-0.5*w)/np.sum(w),x))

def boot(d, wt="wt", B=800):
    x=d["hb"].to_numpy(); w=d[wt].to_numpy()
    strata=(d["cycle"]+"_"+d["SDMVSTRA"].astype(str)).to_numpy()
    psu=(strata+"_"+d["SDMVPSU"].astype(str)).to_numpy()
    pidx={p:np.where(psu==p)[0] for p in np.unique(psu)}
    sp={}
    for p,idx in pidx.items(): sp.setdefault(strata[idx[0]],[]).append(p)
    vals=np.empty(B)
    for b in range(B):
        mult=np.zeros(len(x))
        for psus in sp.values():
            for p in rng.choice(psus,size=len(psus),replace=True):
                mult[pidx[p]]+=1
        vals[b]=wq(x,w*mult)
    return vals

def cell(d, label, wt="wt", do_boot=True, **kw):
    out={}
    for sex,sm in [("men",d.male),("women",~d.male)]:
        h=d[sm & healthy(d,**kw)]
        p5=wq(h.hb,h[wt]); med=wq(h.hb,h[wt],0.5)
        if do_boot and len(h)>=40:
            bv=boot(h,wt); lo,hi=np.percentile(bv,[5,95]); sd=bv.std()
        else: lo=hi=sd=np.nan; bv=None
        out[sex]=(len(h),p5,lo,hi,med,bv)
        print(f"{label:34s} {sex:5s} n={len(h):4d} p5={p5:6.1f} 90%CI[{lo:.1f},{hi:.1f}] "
              f"bootSD={sd:.2f} median={med:.0f}")
    if out["men"][5] is not None and out["women"][5] is not None:
        g=out["men"][5]-out["women"][5]
        print(f"{label:34s} GAP  point={out['men'][1]-out['women'][1]:+.1f} "
              f"90%CI[{np.percentile(g,5):+.1f},{np.percentile(g,95):+.1f}] "
              f"P(gap<5)={np.mean(g<5):.2f} P(gap<=0)={np.mean(g<=0):.2f}")
    return out

old = df[df.RIDAGEYR.between(66,80)]
young = df[df.RIDAGEYR.between(18,65)]

print("### 1. PER-CYCLE 66-80, MCV variant (headline variant) and no-ferritin")
for cyc in ["2015-16","2017-20","2021-23"]:
    cell(old[old.cycle==cyc], f"{cyc} MCV", mcv=True)
for cyc in ["2015-16","2017-20","2021-23"]:
    cell(old[old.cycle==cyc], f"{cyc} noferr", do_boot=False)
print("\n### 1b. PER-CYCLE 18-65 MCV (does calibration hold per cycle?)")
for cyc in ["2015-16","2017-20","2021-23"]:
    cell(young[young.cycle==cyc], f"{cyc} 18-65 MCV", do_boot=False, mcv=True)

print("\n### 2. LEAVE-ONE-CYCLE-OUT pooled 66-80 MCV + all-pooled")
cell(old, "ALL pooled MCV raw-wt", mcv=True)
for drop in ["2015-16","2017-20","2021-23"]:
    cell(old[old.cycle!=drop], f"drop {drop} MCV", mcv=True)

print("\n### 3. WEIGHT CONSTRUCTION pooled 66-80 MCV (point only) + 18-65")
for wt,lab in [("wt","raw pooled (script 03)"),("wt_dur","duration-scaled 2/3.2/2"),
               ("wt_1","unweighted")]:
    cell(old, f"66-80 {lab}", wt=wt, do_boot=False, mcv=True)
    cell(young, f"18-65 {lab}", wt=wt, do_boot=False, mcv=True)
# cycle shares of healthy weighted mass, raw vs duration
for sex,sm in [("men",old.male),("women",~old.male)]:
    h=old[sm & healthy(old,mcv=True)]
    print(sex,"healthy wt share by cycle raw:",
          {c:round(h[h.cycle==c].wt.sum()/h.wt.sum(),3) for c in h.cycle.unique()},
          "dur:",{c:round(h[h.cycle==c].wt_dur.sum()/h.wt_dur.sum(),3) for c in h.cycle.unique()},
          "n share:",{c:round((h.cycle==c).mean(),3) for c in h.cycle.unique()})

print("\n### 4. EFFECTIVE N / p5 ADEQUACY pooled MCV 66-80")
for sex,sm in [("men",old.male),("women",~old.male)]:
    h=old[sm & healthy(old,mcv=True)]; w=h.wt.to_numpy()
    kish=w.sum()**2/(w**2).sum(); cv=w.std()/w.mean()
    npsu=h.groupby(["cycle","SDMVSTRA","SDMVPSU"]).ngroups
    nstr=h.groupby(["cycle","SDMVSTRA"]).ngroups
    p5=wq(h.hb,h.wt)
    # local density: weighted share per g/L in [p5-5,p5+5]
    dens=np.average((h.hb>=p5-5)&(h.hb<p5+5),weights=w)/10
    # binomial order-stat ranks for p5, 90% (unweighted benchmark)
    lo_r,hi_r=stats.binom.ppf([0.05,0.95],len(h),0.05)
    hs=np.sort(h.hb.to_numpy())
    print(f"{sex}: n={len(h)} KishEffN={kish:.0f} wtCV={cv:.2f} PSUs={npsu} strata={nstr} "
          f"expected #<=p5={0.05*len(h):.0f} density@~p5={dens*100:.2f}%/gL "
          f"orderstat90% ranks[{lo_r:.0f},{hi_r:.0f}] -> Hb[{hs[int(lo_r)-1]:.0f},{hs[int(hi_r)-1]:.0f}] "
          f"asymptotic SE(p5)~{np.sqrt(0.05*0.95/kish)/dens:.1f} g/L (Kish) "
          f"{np.sqrt(0.05*0.95/len(h))/dens:.1f} (raw n)")
    # mass at integer values near p5
    for v in range(int(p5)-3,int(p5)+4):
        print(f"   Hb={v}: n={int((h.hb==v).sum())} wt%={100*np.average(h.hb==v,weights=w):.2f} "
              f"cumwt%<={100*np.average(h.hb<=v,weights=w):.2f}")

print("\n### 5. BOOTSTRAP DISCRETENESS pooled MCV 66-80 (value counts of boot p5)")
for sex,sm in [("men",old.male),("women",~old.male)]:
    h=old[sm & healthy(old,mcv=True)]; bv=boot(h,B=1000)
    vc=pd.Series(np.round(bv,1)).value_counts(normalize=True).sort_index()
    print(sex, {float(k):round(float(v),3) for k,v in vc.items() if v>=0.02},
          "unique boot values:", len(vc))

print("\n### 6. COMPOSITION: healthy fraction, age, race (RIDRETH3: 3=NHWhite 4=NHBlack 6=NHAsian 1/2=Hisp)")
for cyc in ["2015-16","2017-20","2021-23","ALL"]:
    d = old if cyc=="ALL" else old[old.cycle==cyc]
    for sex,sm in [("men",d.male),("women",~d.male)]:
        h=d[sm & healthy(d,mcv=True)]; alls=d[sm & d.hb.notna()]
        race={int(r):round(float(np.average(h.RIDRETH3==r,weights=h.wt)),3)
              for r in [1,2,3,4,6,7] if (h.RIDRETH3==r).any()}
        print(f"{cyc} {sex}: healthy {len(h)}/{len(alls)}={len(h)/len(alls):.1%} "
              f"wt-age={np.average(h.RIDAGEYR,weights=h.wt):.1f} "
              f"share75-80={np.average(h.RIDAGEYR>=75,weights=h.wt):.2f} race_wt={race}")

print("\n### 7. AGE STRATA + NH-WHITE-ONLY pooled MCV 66-80")
cell(old[old.RIDAGEYR.between(66,74)], "66-74 MCV", mcv=True)
cell(old[old.RIDAGEYR.between(75,80)], "75-80 MCV", mcv=True)
cell(old[old.RIDRETH3==3], "NHWhite 66-80 MCV", mcv=True)
for cyc in ["2015-16","2017-20","2021-23"]:
    cell(old[(old.cycle==cyc)&(old.RIDRETH3==3)], f"{cyc} NHWhite MCV", do_boot=False, mcv=True)
cell(old[old.RIDRETH3!=3], "non-NHWhite 66-80 MCV", do_boot=False, mcv=True)

print("\n### 8. EXCLUSION DECOMPOSITION")
# 8a ferritin within 2017-20: who does ferritin exclusion remove, by sex/age
d17=df[df.cycle=="2017-20"]
for age,am in [("18-65",d17.RIDAGEYR.between(18,65)),("66-80",d17.RIDAGEYR.between(66,80))]:
    for sex,sm in [("men",d17.male),("women",~d17.male)]:
        base=d17[am&sm&healthy(d17)]
        fer=d17[am&sm&healthy(d17,ferritin=True)]
        low=base[base.LBXFER<15]; high=base[np.where(base.male,base.LBXFER>200,base.LBXFER>150)]
        miss=base[base.LBXFER.isna()]
        print(f"2017-20 {age} {sex}: base n={len(base)} p5={wq(base.hb,base.wt):.1f} -> "
              f"ferritin n={len(fer)} p5={wq(fer.hb,fer.wt):.1f} | removed lowFer n={len(low)} "
              f"(medHb {low.hb.median() if len(low) else np.nan:.0f}) highFer n={len(high)} "
              f"(medHb {high.hb.median() if len(high) else np.nan:.0f}) missingFer n={len(miss)}")
# 8b MCV exclusion pooled: fraction removed + their Hb, by sex/age/cycle
for cyc in ["2015-16","2017-20","2021-23","ALL"]:
    d = df if cyc=="ALL" else df[df.cycle==cyc]
    for age,am in [("18-65",d.RIDAGEYR.between(18,65)),("66-80",d.RIDAGEYR.between(66,80))]:
        for sex,sm in [("men",d.male),("women",~d.male)]:
            base=d[am&sm&healthy(d)]; excl=base[base.LBXMCVSI<80]
            print(f"MCV {cyc} {age} {sex}: base n={len(base)} p5={wq(base.hb,base.wt):.1f} "
                  f"MCV<80 removed n={len(excl)} ({len(excl)/max(len(base),1):.1%}, "
                  f"wt {np.average(base.LBXMCVSI<80,weights=base.wt):.1%}, medHb "
                  f"{excl.hb.median() if len(excl) else np.nan:.0f}) -> MCV p5="
                  f"{wq(base[base.LBXMCVSI>=80].hb,base[base.LBXMCVSI>=80].wt):.1f}")

print("\n### 9. PSU JACKKNIFE influence pooled MCV 66-80 (drop one PSU)")
for sex,sm in [("men",old.male),("women",~old.male)]:
    h=old[sm & healthy(old,mcv=True)].copy()
    h["psu"]=h.cycle+"_"+h.SDMVSTRA.astype(str)+"_"+h.SDMVPSU.astype(str)
    base=wq(h.hb,h.wt); vals=[]
    for p,g in h.groupby("psu"):
        vals.append((wq(h[h.psu!=p].hb,h[h.psu!=p].wt),p,len(g)))
    vals.sort()
    print(f"{sex}: base p5={base:.1f} jackknife min={vals[0][0]:.1f} ({vals[0][1]},n={vals[0][2]}) "
          f"max={vals[-1][0]:.1f} ({vals[-1][1]},n={vals[-1][2]}) "
          f"nPSU={len(vals)} range={vals[-1][0]-vals[0][0]:.1f}")

print("\n### 10. HETEROGENEITY FORMAL: per-cycle median + p25 (is shift tail-only or whole dist?)")
for cyc in ["2015-16","2017-20","2021-23"]:
    for sex,sm in [("men",old.male),("women",~old.male)]:
        h=old[(old.cycle==cyc)&sm&healthy(old,mcv=True)]
        print(f"{cyc} {sex}: n={len(h)} p5={wq(h.hb,h.wt):.1f} p25={wq(h.hb,h.wt,.25):.0f} "
              f"med={wq(h.hb,h.wt,.5):.0f} p75={wq(h.hb,h.wt,.75):.0f} "
              f"wtmean={np.average(h.hb,weights=h.wt):.1f}")
# all-participant (no healthy excl) Hb by cycle/sex 66-80: assay/population shift check
print("-- ALL participants 66-80 (Hb observed), weighted median/p5:")
for cyc in ["2015-16","2017-20","2021-23"]:
    for sex,sm in [("men",old.male),("women",~old.male)]:
        h=old[(old.cycle==cyc)&sm&old.hb.notna()]
        print(f"{cyc} {sex}: n={len(h)} p5={wq(h.hb,h.wt):.1f} med={wq(h.hb,h.wt,.5):.0f} "
              f"wtmean={np.average(h.hb,weights=h.wt):.1f} pct<cutoff="
              f"{100*np.average(h.hb<(130 if sex=='men' else 120),weights=h.wt):.1f}%")
print("-- ALL participants 18-65 weighted median:")
for cyc in ["2015-16","2017-20","2021-23"]:
    for sex,sm in [("men",young.male),("women",~young.male)]:
        h=young[(young.cycle==cyc)&sm&young.hb.notna()]
        print(f"{cyc} {sex}: n={len(h)} p5={wq(h.hb,h.wt):.1f} med={wq(h.hb,h.wt,.5):.0f}")
