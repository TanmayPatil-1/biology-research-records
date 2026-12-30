#!/usr/bin/env python3
# Replication/adversarial-check script packaged 2026-12-29 (PRELIMINARY; see ../README.md).
# Data: run download_nhanes.py first, or set NHANES_DATA_DIR to a directory
# holding the NHANES public-use XPTs. No raw NHANES data are redistributed.
# File outputs (where any) go to OUTPUTS_DIR (default ../outputs/).
"""04 — Per-cycle heterogeneity of healthy-reference Hb p5, NHANES 2015-23.
Healthy() definition identical to script 03. Criteria were pre-stated
before running (2026-12-29 replication check)."""
import os, tempfile, numpy as np, pandas as pd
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
rng=np.random.default_rng(20261229)
CYCLES=[("2015-16","_I","WTMEC2YR"),("2017-20","P_","WTMECPRP"),("2021-23","_L","WTMEC2YR")]
def load(prefix,comp):
    name=prefix+comp if prefix=="P_" else comp+prefix
    return pd.read_sas(os.path.join(DATA,name+".xpt"),format="xport")
frames=[]
for label,affix,wtcol in CYCLES:
    demo=load(affix,"DEMO")
    df=demo[["SEQN","RIAGENDR","RIDAGEYR","RIDRETH3","SDMVSTRA","SDMVPSU"]].copy()
    df["wt"]=demo[wtcol]
    keep={"CBC":["SEQN","LBXHGB","LBXMCVSI"]+(["WTPH2YR"] if label=="2021-23" else []),
          "FERTIN":["SEQN","LBXFER"],"HSCRP":["SEQN","LBXHSCRP"],
          "BIOPRO":["SEQN","LBXSCR"],"BMX":["SEQN","BMXBMI"],"COT":["SEQN","LBXCOT"],
          "MCQ":["SEQN","MCQ220","MCQ160B"],"KIQ_U":["SEQN","KIQ022"],"DIQ":["SEQN","DIQ010"]}
    for comp,cols in keep.items():
        d=load(affix,comp)
        df=df.merge(d[[c for c in cols if c in d.columns]],on="SEQN",how="left")
    if "WTPH2YR" not in df: df["WTPH2YR"]=np.nan
    df["cycle"]=label; frames.append(df)
df=pd.concat(frames,ignore_index=True)
df["hb"]=df["LBXHGB"]*10.0; df["male"]=df["RIAGENDR"]==1
scr=df["LBXSCR"]; k=np.where(df["male"],0.9,0.7); a=np.where(df["male"],-0.302,-0.241)
df["egfr"]=(142*np.minimum(scr/k,1)**a*np.maximum(scr/k,1)**-1.200
            *0.9938**df["RIDAGEYR"]*np.where(df["male"],1,1.012))
# cycle-normalized weight (each cycle total = pooled/3) for pooled sensitivity
df["wt_norm"]=df["wt"]/df.groupby("cycle")["wt"].transform("sum")*len(df)/3
# corrected weight: WTPH2YR for 2021-23 lab sample, MEC otherwise (rescaled within cycle to MEC total for pooling comparability in per-cycle it cancels)
df["wt_corr"]=df["wt"]
m=df.cycle=="2021-23"
df.loc[m,"wt_corr"]=df.loc[m,"WTPH2YR"]*df.loc[m,"wt"].sum()/df.loc[m,"WTPH2YR"].sum()

def healthy(d,mcv=False):
    mm=(d["hb"].notna() & d["LBXHSCRP"].notna() & (d["LBXHSCRP"]<=5)
        & (d["egfr"]>=60) & (d["LBXCOT"].fillna(0)<3)
        & (d["MCQ220"]!=1) & (d["MCQ160B"]!=1) & (d["KIQ022"]!=1)
        & d["BMXBMI"].between(18.5,29.999))
    if mcv: mm&=(d["LBXMCVSI"]>=80)
    return mm
def wq(x,w,q=0.05):
    x=np.asarray(x,float); w=np.asarray(w,float); ok=np.isfinite(x)&np.isfinite(w)&(w>0)
    x,w=x[ok],w[ok]; i=np.argsort(x); x,w=x[i],w[i]
    return float(np.interp(q,(np.cumsum(w)-0.5*w)/np.sum(w),x))
def wmean(x,w): return float(np.average(x,weights=w))
def boot_p5(d,wtcol="wt",B=2000):
    x=d["hb"].to_numpy(); w=d[wtcol].to_numpy()
    strata=(d["cycle"]+"_"+d["SDMVSTRA"].astype(str)).to_numpy()
    psu=(strata+"_"+d["SDMVPSU"].astype(str)).to_numpy()
    pidx={p:np.where(psu==p)[0] for p in np.unique(psu)}
    sp={}
    for p,idx in pidx.items(): sp.setdefault(strata[idx[0]],[]).append(p)
    vals=np.empty(B)
    for b in range(B):
        mult=np.zeros(len(x))
        for psus in sp.values():
            for p in rng.choice(psus,size=len(psus),replace=True): mult[pidx[p]]+=1
        vals[b]=wq(x,w*mult)
    return vals

print("=== 1. PER-CYCLE p5 + bootstrap (66-80 and 18-65, both variants) ===")
boots={}
for mcv in [False,True]:
    for age,lo,hi in [("66-80",66,80),("18-65",18,65)]:
        for cyc in ["2015-16","2017-20","2021-23"]:
            for sex,sm in [("men",df.male),("women",~df.male)]:
                h=df[(df.cycle==cyc)&df.RIDAGEYR.between(lo,hi)&sm&healthy(df,mcv)]
                bv=boot_p5(h); boots[(mcv,age,cyc,sex)]=bv
                print(f"mcv={int(mcv)} {age} {cyc} {sex}: n={len(h)} p5={wq(h.hb,h.wt):.1f} "
                      f"90%CI[{np.percentile(bv,5):.1f},{np.percentile(bv,95):.1f}] "
                      f"95%CI[{np.percentile(bv,2.5):.1f},{np.percentile(bv,97.5):.1f}] "
                      f"bootSE={bv.std():.2f} median={wq(h.hb,h.wt,.5):.1f} "
                      f"n_below_cutoff={int((h.hb<(130 if sex=='men' else 120)).sum())} "
                      f"ESS={h.wt.sum()**2/(h.wt**2).sum():.0f}")
print("\n=== 2. PAIRWISE DIFFS (bootstrap, independent cycles) ===")
for mcv in [False,True]:
    for age in ["66-80","18-65"]:
        for sex in ["men","women"]:
            early=np.concatenate([boots[(mcv,age,"2015-16",sex)],boots[(mcv,age,"2017-20",sex)]]) # approx pooled-earlier dist via mixture
            # proper: diff vs each earlier + vs average of earlier boots
            avg=(boots[(mcv,age,"2015-16",sex)]+boots[(mcv,age,"2017-20",sex)])/2
            for nm,ref in [("vs2015-16",boots[(mcv,age,"2015-16",sex)]),
                           ("vs2017-20",boots[(mcv,age,"2017-20",sex)]),
                           ("vsEarlierAvg",avg)]:
                d=boots[(mcv,age,"2021-23",sex)]-ref
                print(f"mcv={int(mcv)} {age} {sex} 2021-23 {nm}: diff_mean={d.mean():+.1f} "
                      f"90%CI[{np.percentile(d,5):+.1f},{np.percentile(d,95):+.1f}] "
                      f"95%CI[{np.percentile(d,2.5):+.1f},{np.percentile(d,97.5):+.1f}] "
                      f"P(diff>0)={np.mean(d>0):.3f}")
        # sex gap per cycle + diff-in-diff
        gaps={c:boots[(mcv,age,c,"men")]-boots[(mcv,age,c,"women")] for c in ["2015-16","2017-20","2021-23"]}
        for c,g in gaps.items():
            print(f"mcv={int(mcv)} {age} sexgap {c}: mean={g.mean():+.1f} 95%CI[{np.percentile(g,2.5):+.1f},{np.percentile(g,97.5):+.1f}]")
        did=gaps["2021-23"]-(gaps["2015-16"]+gaps["2017-20"])/2
        print(f"mcv={int(mcv)} {age} DiD sexgap 2021-23 vs earlier avg: {did.mean():+.1f} "
              f"95%CI[{np.percentile(did,2.5):+.1f},{np.percentile(did,97.5):+.1f}] P(>0)={np.mean(did>0):.3f}")

print("\n=== 3. EXCLUSION CASCADE 66-80 (sequential, counts remaining) ===")
steps=[("age66-80+sex",lambda d: pd.Series(True,index=d.index)),
       ("Hb present",lambda d: d.hb.notna()),
       ("hsCRP present &<=5",lambda d: d.LBXHSCRP.notna()&(d.LBXHSCRP<=5)),
       ("eGFR>=60 (scr present)",lambda d: d.egfr>=60),
       ("cotinine<3 (missing=pass)",lambda d: d.LBXCOT.fillna(0)<3),
       ("no cancer MCQ220",lambda d: d.MCQ220!=1),
       ("no HF MCQ160B",lambda d: d.MCQ160B!=1),
       ("no kidney KIQ022",lambda d: d.KIQ022!=1),
       ("BMI 18.5-30",lambda d: d.BMXBMI.between(18.5,29.999)),
       ("+MCV>=80",lambda d: d.LBXMCVSI>=80)]
for cyc in ["2015-16","2017-20","2021-23"]:
    for sex,sm in [("men",df.male),("women",~df.male)]:
        d=df[(df.cycle==cyc)&df.RIDAGEYR.between(66,80)&sm]
        cur=pd.Series(True,index=d.index); out=[]
        for nm,f in steps:
            cur=cur&f(d).fillna(False); out.append(f"{nm}={int(cur.sum())}")
        # missingness of key inputs in starting sample
        miss={c:int(d[c].isna().sum()) for c in ["hb","LBXHSCRP","LBXSCR","LBXCOT","BMXBMI","MCQ220","MCQ160B","KIQ022","LBXMCVSI"]}
        print(cyc,sex," | ".join(out)," missing:",miss)

print("\n=== 4. COMPOSITION healthy (MCV variant) 66-80, weighted % ===")
race={1:"MexAm",2:"OthHisp",3:"NHW",4:"NHB",6:"NHAsian",7:"Other/Multi"}
for cyc in ["2015-16","2017-20","2021-23"]:
    for sex,sm in [("men",df.male),("women",~df.male)]:
        h=df[(df.cycle==cyc)&df.RIDAGEYR.between(66,80)&sm&healthy(df,True)]
        r={race.get(k,k):round(100*h.loc[h.RIDRETH3==k,"wt"].sum()/h.wt.sum(),1) for k in sorted(h.RIDRETH3.dropna().unique())}
        print(f"{cyc} {sex} n={len(h)} age_w={wmean(h.RIDAGEYR,h.wt):.1f} age_unw={h.RIDAGEYR.mean():.1f} "
              f"%75-80_w={100*np.average(h.RIDAGEYR>=75,weights=h.wt):.1f} BMI_w={wmean(h.BMXBMI,h.wt):.1f} "
              f"MCV_w={wmean(h.LBXMCVSI,h.wt):.1f} CRPmed={wq(h.LBXHSCRP,h.wt,.5):.2f} race_w%={r}")

print("\n=== 5. Hb DISTRIBUTION healthy-MCV vs ALL examined, 66-80 ===")
for grp,mask_fn in [("healthyMCV",lambda d: healthy(d,True)),("ALL_hb_present",lambda d: d.hb.notna())]:
    for cyc in ["2015-16","2017-20","2021-23"]:
        for sex,sm in [("men",df.male),("women",~df.male)]:
            h=df[(df.cycle==cyc)&df.RIDAGEYR.between(66,80)&sm&mask_fn(df)]
            qs=[wq(h.hb,h.wt,q) for q in [.05,.10,.25,.5,.75,.95]]
            print(f"{grp} {cyc} {sex} n={len(h)} p5/p10/p25/med/p75/p95={[round(x,1) for x in qs]} "
                  f"mean_w={wmean(h.hb,h.wt):.1f} sd_unw={h.hb.std():.1f} "
                  f"%<cut_w={100*np.average(h.hb<(130 if sex=='men' else 120),weights=h.wt):.1f}")

print("\n=== 6. WEIGHT SENSITIVITY ===")
for sex,sm in [("men",df.male),("women",~df.male)]:
    h=df[(df.cycle=="2021-23")&df.RIDAGEYR.between(66,80)&sm&healthy(df,True)]
    print(f"2021-23 {sex} MCV n={len(h)} p5 MECwt={wq(h.hb,h.wt):.1f} p5 WTPH2YR={wq(h.hb,h.WTPH2YR):.1f} "
          f"p5 unweighted={wq(h.hb,np.ones(len(h))):.1f} corr(MEC,PH)={h.wt.corr(h.WTPH2YR):.3f} "
          f"ratio PH/MEC med={np.median(h.WTPH2YR/h.wt):.3f} range=({(h.WTPH2YR/h.wt).min():.2f},{(h.WTPH2YR/h.wt).max():.2f})")
    h2=df[(df.cycle=="2021-23")&df.RIDAGEYR.between(66,80)&sm&healthy(df,False)]
    print(f"2021-23 {sex} noMCV n={len(h2)} p5 MECwt={wq(h2.hb,h2.wt):.1f} p5 WTPH2YR={wq(h2.hb,h2.WTPH2YR):.1f} p5 unw={wq(h2.hb,np.ones(len(h2))):.1f}")
for wtcol in ["wt","wt_norm","wt_corr"]:
    for sex,sm in [("men",df.male),("women",~df.male)]:
        h=df[df.RIDAGEYR.between(66,80)&sm&healthy(df,True)]
        bv=boot_p5(h,wtcol)
        print(f"POOLED MCV {sex} wt={wtcol} n={len(h)} p5={wq(h.hb,h[wtcol]):.1f} 90%CI[{np.percentile(bv,5):.1f},{np.percentile(bv,95):.1f}]")
# pooled excluding 2021-23
for sex,sm in [("men",df.male),("women",~df.male)]:
    h=df[(df.cycle!="2021-23")&df.RIDAGEYR.between(66,80)&sm&healthy(df,True)]
    bv=boot_p5(h)
    print(f"POOLED 2015-20 only MCV {sex} n={len(h)} p5={wq(h.hb,h.wt):.1f} 90%CI[{np.percentile(bv,5):.1f},{np.percentile(bv,95):.1f}] 95%CI[{np.percentile(bv,2.5):.1f},{np.percentile(bv,97.5):.1f}]")

print("\n=== 7. COMPOSITION STANDARDIZATION (age-band x race -> pooled within sex) ===")
df["ageband"]=pd.cut(df.RIDAGEYR,[65,69,74,80],labels=["66-69","70-74","75-80"])
df["racegrp"]=df.RIDRETH3.map({3:"NHW",4:"NHB",1:"Hisp",2:"Hisp",6:"Other",7:"Other"})
for sex,sm in [("men",df.male),("women",~df.male)]:
    pool=df[df.RIDAGEYR.between(66,80)&sm&healthy(df,True)]
    target=pool.groupby(["ageband","racegrp"],observed=True)["wt"].sum(); target=target/target.sum()
    for cyc in ["2015-16","2017-20","2021-23"]:
        h=df[(df.cycle==cyc)&df.RIDAGEYR.between(66,80)&sm&healthy(df,True)].copy()
        cell=h.groupby(["ageband","racegrp"],observed=True)["wt"].sum(); cell=cell/cell.sum()
        adj=np.array([target.get((r.ageband,r.racegrp),0)/cell.get((r.ageband,r.racegrp),np.nan) for r in h.itertuples()])
        # age-only and race-only
        ta=pool.groupby("ageband",observed=True)["wt"].sum(); ta/=ta.sum()
        ca=h.groupby("ageband",observed=True)["wt"].sum(); ca/=ca.sum()
        adj_a=np.array([ta[r.ageband]/ca[r.ageband] for r in h.itertuples()])
        tr=pool.groupby("racegrp",observed=True)["wt"].sum(); tr/=tr.sum()
        cr=h.groupby("racegrp",observed=True)["wt"].sum(); cr/=cr.sum()
        adj_r=np.array([tr[r.racegrp]/cr[r.racegrp] for r in h.itertuples()])
        print(f"{cyc} {sex} p5 raw={wq(h.hb,h.wt):.1f} age-std={wq(h.hb,h.wt*adj_a):.1f} "
              f"race-std={wq(h.hb,h.wt*adj_r):.1f} ageXrace-std={wq(h.hb,h.wt*adj):.1f} "
              f"(adj factor range {np.nanmin(adj):.2f}-{np.nanmax(adj):.2f})")

print("\n=== 8. TAIL FRAGILITY: leave-one-PSU-out p5 (MCV, 66-80) ===")
for cyc in ["2015-16","2017-20","2021-23"]:
    for sex,sm in [("men",df.male),("women",~df.male)]:
        h=df[(df.cycle==cyc)&df.RIDAGEYR.between(66,80)&sm&healthy(df,True)]
        psus=h.groupby(["SDMVSTRA","SDMVPSU"]).ngroups
        vals=[wq(h.drop(idx).hb,h.drop(idx).wt) for _,idx in h.groupby(["SDMVSTRA","SDMVPSU"]).groups.items()]
        low=h.nsmallest(12,"hb")[["hb","RIDAGEYR","RIDRETH3","BMXBMI","LBXMCVSI","wt"]]
        print(f"{cyc} {sex} n={len(h)} PSUs={psus} LOPO p5 range=[{min(vals):.1f},{max(vals):.1f}] full={wq(h.hb,h.wt):.1f}")
        print("  lowest12 Hb:", [int(x) for x in low.hb], "ages:",[int(x) for x in low.RIDAGEYR],
              "race:",[int(x) for x in low.RIDRETH3])
print("\nDONE")
