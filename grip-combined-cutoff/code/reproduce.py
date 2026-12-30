#!/usr/bin/env python3
"""Grip combined-vs-single-hand cutoff audit, NHANES 2011-2014.
Downloads public CDC XPT files to scratch outside package
(OPENBIOLOGY_SCRATCH or GRIP_SCRATCH, else temp dir), survey-weighted
domain estimates, Taylor linearization strata/PSU. Aggregate outputs only."""
import os, tempfile, urllib.request
import numpy as np, pandas as pd
BASE="https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{yr}/DataFiles/{f}.xpt"
SCRATCH=os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("GRIP_SCRATCH") or tempfile.mkdtemp(prefix="grip-scratch-")
os.makedirs(SCRATCH, exist_ok=True)
def load(f, yr):
    p=os.path.join(SCRATCH,f+".xpt")
    if not os.path.exists(p):
        urllib.request.urlretrieve(BASE.format(yr=yr,f=f), p)
    return pd.read_sas(p)
def est(df,y,domain,w="WTMEC2YR"):
    d=df.copy(); ok=domain & d[y].notna()
    d["_y"]=np.where(ok,d[y],0.0); d["_d"]=ok.astype(float)
    W=(d[w]*d["_d"]).sum(); e=(d[w]*d["_y"]).sum()/W
    d["_u"]=d[w]*d["_d"]*(d["_y"]-e)/W; var=0.0
    for s,g in d.groupby("SDMVSTRA"):
        psu=g.groupby("SDMVPSU")["_u"].sum(); n=len(psu)
        if n>1: var+=n/(n-1)*((psu-psu.mean())**2).sum()
    return float(e), float(np.sqrt(var)), int(ok.sum())
frames=[]
for cyc,yr in [("G",2011),("H",2013)]:
    d=load(f"DEMO_{cyc}",yr).merge(load(f"MGX_{cyc}",yr),on="SEQN",how="left")
    d["WTMEC2YR"]=d["WTMEC2YR"]/2; frames.append(d)
g=pd.concat(frames,ignore_index=True)
trials=["MGXH1T1","MGXH2T1","MGXH1T2","MGXH2T2","MGXH1T3","MGXH2T3"]
g["maxhand"]=g[trials].max(axis=1)
g["first"]=g[["MGXH1T1","MGXH2T1"]].max(axis=1)
# Hand 1 = randomised starting hand (MGATHAND: 1=right, 2=left), not dominant.
g["right_max"]=np.where(g.MGATHAND==1, g[["MGXH1T1","MGXH1T2","MGXH1T3"]].max(axis=1), g[["MGXH2T1","MGXH2T2","MGXH2T3"]].max(axis=1))
g["left_max"]=np.where(g.MGATHAND==1, g[["MGXH2T1","MGXH2T2","MGXH2T3"]].max(axis=1), g[["MGXH1T1","MGXH1T2","MGXH1T3"]].max(axis=1))
# MGD130: 1=right, 2=left, 3=both equally (dominant undefined)
g["dom_max"]=np.where(g.MGD130==1, g.right_max, np.where(g.MGD130==2, g.left_max, np.nan))
g["nondom_max"]=np.where(g.MGD130==1, g.left_max, np.where(g.MGD130==2, g.right_max, np.nan))
g["cut"]=np.where(g.RIAGENDR==1,27,np.where(g.RIAGENDR==2,16,np.nan))
for name,col in [("combined","MGDCGSZ"),("max_single","maxhand"),("first_trial_max","first"),("dominant","dom_max"),("nondominant","nondom_max")]:
    g["low_"+name]=np.where(g[col].notna()&g.cut.notna(), (g[col]<g.cut).astype(float), np.nan)
rows=[]; drows=[]
for age in [50,60,65,70]:
    for sex,lab in [(None,"all"),(1,"men"),(2,"women")]:
        dom=(g.RIDAGEYR>=age)&g.MGDCGSZ.notna()&g.maxhand.notna()
        if sex: dom=dom&(g.RIAGENDR==sex)
        r={"age_min":age,"group":lab}; raw={}
        for name in ["combined","max_single","first_trial_max"]:
            e,se,n=est(g,"low_"+name,dom); raw[name]=100*e; r[name+"_pct"]=round(100*e,3); r[name+"_se"]=round(100*se,3); r["n"]=n
        r["ratio_max_over_combined"]=round(raw["max_single"]/raw["combined"],2) if raw["combined"]>0 else None
        rows.append(r)
    dom=(g.RIDAGEYR>=age)&g.MGDCGSZ.notna()&g.maxhand.notna()
    dr={"age_min":age}
    for name in ["combined","max_single"]:
        e,se,n=est(g,"low_"+name,dom); dr[name+"_pct"]=round(100*e,3); dr[name+"_se"]=round(100*se,3); dr["n"]=n
    for name in ["dominant","nondominant"]:
        e,se,n=est(g,"low_"+name,dom&g.dom_max.notna()); dr[name+"_pct"]=round(100*e,3); dr[name+"_se"]=round(100*se,3); dr["n_dominant"]=n
    drows.append(dr)
out=pd.DataFrame(rows); dout=pd.DataFrame(drows)
here=__import__('pathlib').Path(__file__).resolve().parent.parent
out.to_csv(here/"results"/"grip_cutoff.csv",index=False)
dout.to_csv(here/"results"/"dominance.csv",index=False)
print(out.to_string(index=False)); print(dout.to_string(index=False))
h=out[(out.age_min==60)&(out.group=="all")].iloc[0]
assert h.combined_pct==0.142 and h.max_single_pct==5.606 and h.n==3020, h
d60=dout[dout.age_min==60].iloc[0]
assert abs(d60.dominant_pct-7.354)<0.01, d60
print("MATCH headline age>=60 combined 0.142% max_single 5.606% dominant 7.354%")
