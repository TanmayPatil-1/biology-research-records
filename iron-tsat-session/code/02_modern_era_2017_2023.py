#!/usr/bin/env python3
"""Modern-era (2017-Mar2020 + 2021-23 iron-only) replication; preliminary; four named checks run in 03_scientific_checks.py (see README banner).
Reads public NHANES .xpt files from scratch outside this package
(see ../download_data.py);
prints aggregate results to stdout (reproduce.sh saves to results/modern_results.txt).
No raw data are redistributed in this package."""
from pathlib import Path
import os, tempfile
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
            or Path(tempfile.gettempdir()) / "iron-tsat-session-scratch")
import pandas as pd, numpy as np
from scipy import stats
pd.set_option('display.width',200)
def rd(f): 
    df=pd.read_sas(DATA/f"{f}.xpt")
    for c in df.columns:
        if df[c].dtype.kind=='f': df.loc[df[c].abs()<1e-30,c]=0.0
    return df
def wmean(df,y,w="wt"):
    d=df.dropna(subset=[y,w]); return np.average(d[y],weights=d[w])
def lpm(df,y,covs,w="wt"):
    d=df.dropna(subset=[y,w,"SDMVSTRA","SDMVPSU"]+covs).copy()
    X=pd.get_dummies(d[covs],columns=[c for c in covs if c in ("race","sex")],drop_first=True,dtype=float)
    X.insert(0,"const",1.0); Xv=X.values; yv=d[y].values.astype(float); wv=d[w].values
    XtW=Xv.T*wv; beta=np.linalg.solve(XtW@Xv, XtW@yv); resid=yv-Xv@beta
    bread=np.linalg.inv(XtW@Xv)
    # PSU sandwich within strata
    score=Xv*(wv*resid)[:,None]
    d["_s"]=list(score)
    meat=np.zeros((Xv.shape[1],Xv.shape[1]))
    for stra,g in d.groupby("SDMVSTRA"):
        psu=g.groupby("SDMVPSU")["_s"].apply(lambda s: np.sum(np.vstack(s),axis=0))
        if len(psu)<2: continue
        M=np.vstack(psu.values); M=M-M.mean(0)
        meat+= len(psu)/(len(psu)-1)*(M.T@M)
    V=bread@meat@bread; se=np.sqrt(np.diag(V))
    out={}
    for i,name in enumerate(X.columns):
        if name in ("aft","eve","afteve"):
            out[name]=(beta[i],se[i],2*stats.norm.sf(abs(beta[i]/se[i])))
    return len(d),out

def build(prefix,wtname):
    if prefix=="P_":
        demo,fe,fer,fast,bmx,cbc="P_DEMO","P_FETIB","P_FERTIN","P_FASTQX","P_BMX","P_CBC"
    else:
        demo,fe,fer,fast,bmx,cbc="DEMO_J","FETIB_J","FERTIN_J","FASTQX_J","BMX_J","CBC_J"
    df=rd(demo)[["SEQN","RIAGENDR","RIDAGEYR","RIDRETH3","RIDEXPRG",wtname,"SDMVSTRA","SDMVPSU"]]
    df=df.merge(rd(fe)[["SEQN","LBXIRN","LBDTIB","LBDPCT"]],on="SEQN",how="left")
    df=df.merge(rd(fer)[["SEQN","LBXFER"]],on="SEQN",how="left")
    df=df.merge(rd(fast)[["SEQN","PHDSESN","PHAFSTHR","PHAFSTMN","PHQ060","PHASUPHR"]],on="SEQN",how="left")
    df=df.merge(rd(bmx)[["SEQN","BMXBMI"]],on="SEQN",how="left")
    df=df.merge(rd(cbc)[["SEQN","LBXHGB"]],on="SEQN",how="left")
    df=df.rename(columns={wtname:"wt","RIAGENDR":"sex","RIDAGEYR":"age","RIDRETH3":"race","BMXBMI":"bmi","PHDSESN":"sesn"})
    df["fast"]=df.PHAFSTHR+df.PHAFSTMN/60; df["age2"]=df.age**2; df["fast2"]=df.fast**2
    df["aft"]=(df.sesn==1).astype(float); df["eve"]=(df.sesn==2).astype(float)
    df=df[(df.age>=20)&(df.RIDEXPRG!=1)]
    df["tsat20"]=(df.LBDPCT<20).astype(float).where(df.LBDPCT.notna())
    df["tsat16"]=(df.LBDPCT<16).astype(float).where(df.LBDPCT.notna())
    df["tsat45"]=(df.LBDPCT>=45).astype(float).where(df.LBDPCT.notna())
    df["iron60"]=(df.LBXIRN<60).astype(float).where(df.LBXIRN.notna())
    df["fer30"]=(df.LBXFER<30).astype(float).where(df.LBXFER.notna())
    df["idlab"]=(((df.LBXFER<30)|(df.LBDPCT<20)).astype(float)).where(df.LBXFER.notna()&df.LBDPCT.notna())
    df["discord"]=(((df.LBDPCT<20)&(df.LBXFER>=30)).astype(float)).where(df.LBXFER.notna()&df.LBDPCT.notna())
    df["anemia"]=(((df.sex==2)&(df.LBXHGB<12))|((df.sex==1)&(df.LBXHGB<13))).astype(float).where(df.LBXHGB.notna())
    df["ida"]=(df.idlab*df.anemia)
    df["logtsat"]=np.log(df.LBDPCT); df["logiron"]=np.log(df.LBXIRN); df["logfer"]=np.log(df.LBXFER)
    return df

for label,prefix,wt in [("2017-Mar2020 prepandemic","P_","WTMECPRP"),("2017-2018 only","","WTMEC2YR")]:
    df=build(prefix,wt)
    print("\n===",label,"adults>=20 nonpreg n=",len(df),"TSAT nonmiss",df.LBDPCT.notna().sum(),
          "by sesn",df.groupby("sesn").size().to_dict(),"wtpop M",round(df.wt.sum()/1e6,1))
    print("fast mean by sesn",df.groupby("sesn").apply(lambda g: round(wmean(g,"fast"),2)).to_dict(),
          "age",df.groupby("sesn").apply(lambda g: round(wmean(g,"age"),1)).to_dict())
    for y in ["tsat20","tsat16","tsat45","iron60","fer30","idlab","discord","anemia","ida","LBDPCT","LBXIRN","LBDTIB","logtsat","logiron","logfer"]:
        pct=[round(100*wmean(df[df.sesn==s],y),2) if y not in("LBDPCT","LBXIRN","LBDTIB","logtsat","logiron","logfer") else round(wmean(df[df.sesn==s],y),3) for s in (0,1,2)]
        n,o=lpm(df,y,["aft","eve","age","age2","sex","race","bmi"])
        scale=100 if y not in("LBDPCT","LBXIRN","LBDTIB","logtsat","logiron","logfer") else 1
        n2,o2=lpm(df,y,["aft","eve","age","age2","sex","race","bmi","fast","fast2"])
        print(f"{y:8s} M/A/E={pct} adjA={o['aft'][0]*scale:+.2f} adjE={o['eve'][0]*scale:+.2f} (SE {o['eve'][1]*scale:.2f}, p={o['eve'][2]:.2g}) fastadjE={o2['eve'][0]*scale:+.2f} (p={o2['eve'][2]:.2g}) n={n}")
    # subsets
    for name,sub in [("women20-49",df[(df.sex==2)&(df.age<=49)]),("men",df[df.sex==1]),("women",df[df.sex==2]),
                     ("fer>=30",df[df.LBXFER>=30]),("age50+",df[df.age>=50]),("age20-49",df[df.age<=49]),
                     ("no supp since fast (PHQ060=2)",df[df.PHQ060==2])]:
        n,o=lpm(sub,"tsat20",["aft","eve","age","age2","sex","race","bmi"]) if sub.sex.nunique()>1 else lpm(sub,"tsat20",["aft","eve","age","age2","race","bmi"])
        print(f"  subset {name}: n={n} TSAT<20 M/A/E={[round(100*wmean(sub[sub.sesn==s],'tsat20'),1) for s in (0,1,2)]} adjE={o['eve'][0]*100:+.2f}pp SE{o['eve'][1]*100:.2f} p={o['eve'][2]:.2g}")
    # fasting bins
    df["fbin"]=pd.cut(df.fast,[-1,3,6,9,12,100],labels=["<3","3-6","6-9","9-12",">=12"])
    print(df.groupby(["fbin","sesn"],observed=True).apply(lambda g: f"{100*wmean(g,'tsat20'):.1f}% (n={g.tsat20.notna().sum()})").unstack().to_string())
    # supplement timing prevalence by session
    print("supp since fast % by sesn",df.groupby("sesn").apply(lambda g: round(100*wmean(g.assign(s=(g.PHQ060==1).astype(float).where(g.PHQ060.isin([1,2]))),"s"),2)).to_dict())

# 2021-23 iron only
print("\n=== 2021-23 BIOPRO iron (no TIBC/TSAT file), ferritin restricted")
demo=rd("DEMO_L")[["SEQN","RIAGENDR","RIDAGEYR","RIDRETH3","RIDEXPRG","WTMEC2YR","SDMVSTRA","SDMVPSU"]]
df=demo.merge(rd("BIOPRO_L")[["SEQN","LBXSIR","WTPH2YR"]],on="SEQN",how="left")
df=df.merge(rd("FERTIN_L")[["SEQN","LBXFER"]],on="SEQN",how="left")
df=df.merge(rd("FASTQX_L")[["SEQN","PHDSESNZ","PHAFSTHR","PHAFSTMN","PHQ060"]],on="SEQN",how="left")
df=df.merge(rd("BMX_L")[["SEQN","BMXBMI"]],on="SEQN",how="left")
df=df.rename(columns={"WTPH2YR":"wt","RIAGENDR":"sex","RIDAGEYR":"age","RIDRETH3":"race","BMXBMI":"bmi","PHDSESNZ":"sesn"})
df["fast"]=df.PHAFSTHR+df.PHAFSTMN/60; df["age2"]=df.age**2; df["fast2"]=df.fast**2
df["afteve"]=(df.sesn==1).astype(float)
df=df[(df.age>=20)&(df.RIDEXPRG!=1)]
df["iron60"]=(df.LBXSIR<60).astype(float).where(df.LBXSIR.notna()); df["logiron"]=np.log(df.LBXSIR)
df["fer30"]=(df.LBXFER<30).astype(float).where(df.LBXFER.notna())
print("n adults",len(df),"iron nonmiss",df.LBXSIR.notna().sum(),"ferritin nonmiss adults",df.LBXFER.notna().sum(),
      "ferritin by sex",df.groupby("sex").LBXFER.apply(lambda s:s.notna().sum()).to_dict())
for y in ["iron60","logiron","LBXSIR"]:
    pct=[round(100*wmean(df[df.sesn==s],y),2) if y=="iron60" else round(wmean(df[df.sesn==s],y),3) for s in (0,1)]
    n,o=lpm(df,y,["afteve","age","age2","sex","race","bmi"]); n2,o2=lpm(df,y,["afteve","age","age2","sex","race","bmi","fast","fast2"])
    scale=100 if y=="iron60" else 1
    print(f"{y} M/AftEve={pct} adj={o['afteve'][0]*scale:+.2f} SE{o['afteve'][1]*scale:.2f} p={o['afteve'][2]:.2g} fastadj={o2['afteve'][0]*scale:+.2f} p={o2['afteve'][2]:.2g} n={n}")
w=df[(df.sex==2)&(df.age<=49)]
n,o=lpm(w,"fer30",["afteve","age","age2","race","bmi"])
print("women20-49 fer30 M/AE",[round(100*wmean(w[w.sesn==s],'fer30'),1) for s in (0,1)],"adj",round(o['afteve'][0]*100,2),"p",o['afteve'][2],"n",n)
