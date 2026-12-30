#!/usr/bin/env python3
# Replication/adversarial-check script packaged 2026-12-29 (PRELIMINARY; see ../README.md).
# Data: run download_nhanes.py first, or set NHANES_DATA_DIR to a directory
# holding the NHANES public-use XPTs. No raw NHANES data are redistributed.
# File outputs (where any) go to OUTPUTS_DIR (default ../outputs/).
"""12 — Independent recomputation (separate code path from scripts 04-11).
Checks: pooled duration-weighted p5 66-80 by sex (MCV variant), % below
cutoff, per-cycle p5, age bands, +diabetes exclusion sensitivity."""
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
G = DATA
CYCLES = [("2015-16","_I","WTMEC2YR",2/7.2),("2017-20","P_","WTMECPRP",3.2/7.2),("2021-23","_L","WTMEC2YR",2/7.2)]
def load(p,c):
    n = p+c if p=="P_" else c+p
    return pd.read_sas(os.path.join(G,n+".xpt"),format="xport")
frames=[]
for label,affix,wtcol,scale in CYCLES:
    demo=load(affix,"DEMO")
    df=demo[["SEQN","RIAGENDR","RIDAGEYR"]].copy(); df["wt"]=demo[wtcol]*scale
    for comp,cols in {"CBC":["SEQN","LBXHGB","LBXMCVSI"],"HSCRP":["SEQN","LBXHSCRP"],
        "BIOPRO":["SEQN","LBXSCR"],"BMX":["SEQN","BMXBMI"],"COT":["SEQN","LBXCOT"],
        "MCQ":["SEQN","MCQ220","MCQ160B"],"KIQ_U":["SEQN","KIQ022"],"DIQ":["SEQN","DIQ010"]}.items():
        d=load(affix,comp); df=df.merge(d[[c for c in cols if c in d.columns]],on="SEQN",how="left")
    df["cycle"]=label; frames.append(df)
df=pd.concat(frames,ignore_index=True)
df["hb"]=df["LBXHGB"]*10; df["male"]=df["RIAGENDR"]==1
scr=df["LBXSCR"]; k=np.where(df["male"],0.9,0.7); a=np.where(df["male"],-0.302,-0.241)
df["egfr"]=142*np.minimum(scr/k,1)**a*np.maximum(scr/k,1)**-1.2*0.9938**df["RIDAGEYR"]*np.where(df["male"],1,1.012)
base=(df["hb"].notna()&df["LBXHSCRP"].notna()&(df["LBXHSCRP"]<=5)&(df["egfr"]>=60)
      &(df["LBXCOT"].fillna(0)<3)&(df["MCQ220"]!=1)&(df["MCQ160B"]!=1)&(df["KIQ022"]!=1)
      &df["BMXBMI"].between(18.5,29.999)&(df["LBXMCVSI"]>=80))
def wq(d,q=0.05):
    x=d["hb"].to_numpy(float); w=d["wt"].to_numpy(float); i=np.argsort(x); x,w=x[i],w[i]
    return float(np.interp(q,(np.cumsum(w)-0.5*w)/w.sum(),x))
def show(tag,mask):
    for sex,male,cut in [("men",True,130),("women",False,120)]:
        d=df[mask&(df["male"]==male)]
        below=100*np.average(d["hb"]<cut,weights=d["wt"]) if len(d) else float("nan")
        print(f"{tag:28s} {sex:5s} n={len(d):4d} p5={wq(d):6.1f} %below{cut}={below:5.1f}")
old=df["RIDAGEYR"].between(66,80)
show("pooled 66-80 MCV",base&old)
show("pooled +diabetes excl",base&old&(df["DIQ010"]!=1))
for cyc in ["2015-16","2017-20","2021-23"]:
    show(f"cycle {cyc}",base&old&(df["cycle"]==cyc))
for lo,hi in [(66,70),(71,75),(76,80)]:
    show(f"age {lo}-{hi}",base&df["RIDAGEYR"].between(lo,hi))
show("calibration 18-65",base&df["RIDAGEYR"].between(18,65))
