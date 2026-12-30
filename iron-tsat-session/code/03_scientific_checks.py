#!/usr/bin/env python3
"""Iron 4 checks (1-3 numeric; 4 is literature search, separate).
Pass criteria stated before running (2026-12-29):
1 Modern balance/IPW: post-IPW max |SMD|<0.10 on propensity covariates;
  IPW eve-morn TSAT<20 >=10pp, 95%CI excl 0; ferritin<30 CI incl 0.
2 Low-CRP modern: primary hsCRP<=10 mg/L (=1.0 mg/dL, parallel to 1999-2002 sens),
  stricter <3 and <=1 mg/L; TSAT adj eve >=10pp CI excl 0, ferritin CI incl 0.
3 Era difference: modern-old adj eve TSAT<20 95%CI incl 0 (consistency, not equivalence).
Aggregates only printed (reproduce.sh saves to results/scientific_checks.txt).
"""
import numpy as np, pandas as pd
from scipy import stats
from pathlib import Path
import os, tempfile
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
            or Path(tempfile.gettempdir()) / "iron-tsat-session-scratch")  # public NHANES .xpt, fetched by ../download_data.py; never redistributed
def rd(f,cols=None):
    df=pd.read_sas(DATA/f"{f}.xpt",format="xport")
    for c in df.columns:
        if df[c].dtype.kind=='f': df.loc[df[c].abs()<1e-30,c]=0.0
    return df[cols] if cols else df

# ---------- generic PSU-sandwich WLS ----------
def wls(df,y,X,names,wcol="wt"):
    d=df.copy(); Xv=np.column_stack(X); yv=d[y].values.astype(float); w=d[wcol].values.astype(float)
    XtW=Xv.T*w; bread=np.linalg.inv(XtW@Xv); beta=bread@(XtW@yv); resid=yv-Xv@beta
    score=Xv*(w*resid)[:,None]
    S=pd.DataFrame(score); S["h"]=d["stratum"].values; S["p"]=d["psu"].values
    tot=S.groupby(["h","p"]).sum(numeric_only=True); meat=np.zeros((Xv.shape[1],)*2)
    for h,g in tot.groupby(level=0):
        G=g.values
        if len(G)>1:
            Gc=G-G.mean(0); meat+=len(G)/(len(G)-1)*(Gc.T@Gc)
    V=bread@meat@bread; se=np.sqrt(np.diag(V))
    return {nm:(float(beta[i]),float(se[i]),float(2*stats.norm.sf(abs(beta[i]/se[i])))) for i,nm in enumerate(names)},len(d)

def adj_model(df,y,extra=(),wcol="wt",ses=False):
    cols=["age","female","race","bmi"]+list(extra)
    if ses: cols+=["educ","pir"]
    d=df[df[y].notna()&df[cols].notna().all(axis=1)&df.session.isin([0,1,2])].copy()
    X=[np.ones(len(d))]; names=["int"]
    if (d.session==1).any(): X.append((d.session==1).astype(float).values); names.append("aft")
    X += [(d.session==2).astype(float).values, d.age.values/10,(d.age.values/10)**2,d.bmi.values/10]
    names += ["eve","age10","age10sq","bmi10"]
    if d.female.nunique()>1: X.append(d.female.values.astype(float)); names.append("female")
    for v in sorted(d.race.dropna().unique())[1:]:
        X.append((d.race==v).astype(float).values); names.append(f"race{int(v)}")
    if "cycle" in extra:
        for v in sorted(d.cycle.unique())[1:]:
            X.append((d.cycle==v).astype(float).values); names.append(f"cyc{v}")
    if ses:
        for v in sorted(d.educ.unique())[1:]:
            X.append((d.educ==v).astype(float).values); names.append(f"educ{int(v)}")
        X.append(d.pir.values.astype(float)); names.append("pir")
    out,n=wls(d,y,X,names,wcol)
    return n,out

def wmean(df,y,dom,wcol="wt"):
    d=df[dom & df[y].notna()]
    return float(np.average(d[y],weights=d[wcol])),len(d)

# ---------- modern build ----------
demo=rd("P_DEMO",["SEQN","RIAGENDR","RIDAGEYR","RIDRETH3","RIDEXPRG","WTMECPRP","SDMVSTRA","SDMVPSU","DMDEDUC2","INDFMPIR"])
m=demo.merge(rd("P_FETIB",["SEQN","LBXIRN","LBDTIB","LBDPCT"]),on="SEQN",how="left")
m=m.merge(rd("P_FERTIN",["SEQN","LBXFER"]),on="SEQN",how="left")
m=m.merge(rd("P_FASTQX",["SEQN","PHDSESN","PHAFSTHR","PHAFSTMN"]),on="SEQN",how="left")
m=m.merge(rd("P_BMX",["SEQN","BMXBMI"]),on="SEQN",how="left")
m=m.merge(rd("P_CBC",["SEQN","LBXHGB"]),on="SEQN",how="left")
hscrp=rd("P_HSCRP"); m=m.merge(hscrp[["SEQN","LBXHSCRP"]],on="SEQN",how="left")
m=m.rename(columns={"WTMECPRP":"wt","RIAGENDR":"sex","RIDAGEYR":"age","RIDRETH3":"race","BMXBMI":"bmi","PHDSESN":"session"})
m["session"]=m.session.round(); m["psu"]=m.SDMVPSU.round(); m["stratum"]="P_"+m.SDMVSTRA.astype(str)
m["female"]=(m.sex==2).astype(float); m["fast"]=m.PHAFSTHR+m.PHAFSTMN.fillna(0)/60
m["educ"]=m.DMDEDUC2.where(m.DMDEDUC2.isin([1,2,3,4,5])); m["pir"]=m.INDFMPIR.clip(upper=5)
m=m[(m.age>=20)&(m.RIDEXPRG!=1)&m.session.isin([0,1,2])&(m.wt>0)].copy()
def add_out(a,tsat,fer,hb):
    a=a.copy()
    a["tsat20"]=np.where(a[tsat].notna(),(a[tsat]<20).astype(float),np.nan)
    a["fer30"]=np.where(a[fer].notna(),(a[fer]<30).astype(float),np.nan)
    both=a[tsat].notna()&a[fer].notna()
    a["idlab"]=np.where(both,((a[fer]<30)|(a[tsat]<20)).astype(float),np.nan)
    a["discord"]=np.where(both,((a[tsat]<20)&(a[fer]>=30)).astype(float),np.nan)
    anemia=np.where(a.female==1,a[hb]<12,a[hb]<13)
    a["ida"]=np.where(both&a[hb].notna(),(((a[fer]<30)|(a[tsat]<20))&anemia).astype(float),np.nan)
    return a
m=add_out(m,"LBDPCT","LBXFER","LBXHGB")
print(f"\nMODERN n={len(m)} by session {m.session.value_counts().sort_index().to_dict()} TSAT nonmiss {m.LBDPCT.notna().sum()} hsCRP nonmiss {m.LBXHSCRP.notna().sum()} hsCRP by session {m.groupby('session').LBXHSCRP.apply(lambda s:int(s.notna().sum())).to_dict()}")
print("hsCRP quantiles mg/L",m.LBXHSCRP.quantile([0,.25,.5,.75,.9,.99,1]).round(3).to_dict())
for y in ["tsat20","fer30","idlab","discord","ida"]:
    n,o=adj_model(m,y); e=o["eve"]
    print(f"replicate modern {y}: adjE {e[0]*100:+.3f}pp SE {e[1]*100:.3f} p {e[2]:.3g} n={n} M/A/E {[round(100*wmean(m,y,m.session==s)[0],2) for s in (0,1,2)]}")

# ---------- CHECK 1 balance + IPW (eve vs morn) ----------
def design(df,ses=False):
    X=[np.ones(len(df)),df.age.values/10,(df.age.values/10)**2,df.bmi.values/10,df.female.values.astype(float)]
    names=["int","age10","age10sq","bmi10","female"]
    for v in sorted(df.race.dropna().unique())[1:]:
        X.append((df.race==v).astype(float).values); names.append(f"race{int(v)}")
    if ses:
        for v in sorted(df.educ.dropna().unique())[1:]:
            X.append((df.educ==v).astype(float).values); names.append(f"educ{int(v)}")
        X.append(df.pir.values.astype(float)); names.append("pir")
    return np.column_stack(X),names

def wlogit(X,y,w,iters=100):
    beta=np.zeros(X.shape[1])
    for _ in range(iters):
        eta=np.clip(X@beta,-30,30); p=1/(1+np.exp(-eta))
        W=w*p*(1-p); g=X.T@(w*(y-p)); H=(X.T*W)@X
        step=np.linalg.solve(H,g); beta+=step
        if np.max(np.abs(step))<1e-10: break
    eta=np.clip(X@beta,-30,30); return beta,1/(1+np.exp(-eta))

def smd(df,var,wcol):
    a=df[df.session==2]; b=df[df.session==0]
    ma=np.average(a[var],weights=a[wcol]); mb=np.average(b[var],weights=b[wcol])
    va=np.average((a[var]-ma)**2,weights=a[wcol]); vb=np.average((b[var]-mb)**2,weights=b[wcol])
    return ma,mb,(ma-mb)/np.sqrt((va+vb)/2)

for ses in [False,True]:
    covs=["age","female","bmi","race"]+(["educ","pir"] if ses else [])
    d=m[m.session.isin([0,2])&m.tsat20.notna()&m[covs].notna().all(axis=1)].copy()
    # balance vars incl race/educ dummies as separate rows
    d["age2_100"]=(d.age/10)**2
    balvars=["age","female","bmi"]+[f"race{int(v)}" for v in sorted(d.race.unique())]
    for v in sorted(d.race.unique()): d[f"race{int(v)}"]=(d.race==v).astype(float)
    if ses:
        for v in sorted(d.educ.unique()): d[f"educ{int(v)}"]=(d.educ==v).astype(float)
        balvars+=[f"educ{int(v)}" for v in sorted(d.educ.unique())]+["pir"]
    X,names=design(d,ses); y=(d.session==2).astype(float).values; w=d.wt.values
    beta,e=wlogit(X,y,w); d["e"]=e
    p_eve=np.average(y,weights=w)
    d["ipw"]=d.wt*np.where(y==1,p_eve/np.clip(e,1e-6,1), (1-p_eve)/np.clip(1-e,1e-6,1))
    print(f"\nCHECK1 ses={ses} n={len(d)} (morn {(d.session==0).sum()}, eve {(d.session==2).sum()}) weighted eve share {p_eve:.4f}")
    print(f" propensity eve: min {d.loc[d.session==2,'e'].min():.4f} p1 {d.loc[d.session==2,'e'].quantile(.01):.4f} med {d.loc[d.session==2,'e'].median():.4f} p99 {d.loc[d.session==2,'e'].quantile(.99):.4f} max {d.loc[d.session==2,'e'].max():.4f}")
    print(f" propensity morn: min {d.loc[d.session==0,'e'].min():.4f} p1 {d.loc[d.session==0,'e'].quantile(.01):.4f} med {d.loc[d.session==0,'e'].median():.4f} p99 {d.loc[d.session==0,'e'].quantile(.99):.4f} max {d.loc[d.session==0,'e'].max():.4f}")
    for s in (0,2):
        ww=d.loc[d.session==s,"ipw"].values; ess=ww.sum()**2/(ww**2).sum()
        ws=d.loc[d.session==s,"wt"].values; ess0=ws.sum()**2/(ws**2).sum()
        fac=(d.loc[d.session==s,'ipw']/d.loc[d.session==s,'wt']).values
        print(f"  session {s} ESS survey {ess0:.0f} -> IPW {ess:.0f} of n {(d.session==s).sum()}; stabilized factor min {fac.min():.2f} med {np.median(fac):.2f} max {fac.max():.2f}")
    print(" balance var: eve_mean morn_mean SMD_survey SMD_ipw")
    maxpre=maxpost=0
    for v in balvars:
        ma,mb,s0=smd(d,v,"wt"); _,_,s1=smd(d,v,"ipw")
        maxpre=max(maxpre,abs(s0)); maxpost=max(maxpost,abs(s1))
        print(f"  {v:8s} {ma:.4f} {mb:.4f} {s0:+.3f} {s1:+.3f}")
    print(f"  MAX |SMD| pre {maxpre:.3f} post {maxpost:.3f}")
    # fasting descriptive (not in propensity)
    print(f"  fast hrs eve {wmean(d,'fast',d.session==2)[0]:.2f} morn {wmean(d,'fast',d.session==0)[0]:.2f} (descriptive, not balanced by design)")
    for yv in ["tsat20","fer30","idlab","discord","ida"]:
        dd=d[d[yv].notna()].copy()
        # IPW diff via WLS y~eve with ipw weights, PSU sandwich, weights treated fixed
        Xd=[np.ones(len(dd)),(dd.session==2).astype(float).values]
        o,n=wls(dd,yv,Xd,["int","eve"],"ipw"); est,se,p=o["eve"]
        crude_m=wmean(dd,yv,dd.session==0)[0]; crude_e=wmean(dd,yv,dd.session==2)[0]
        ipw_m=wmean(dd,yv,dd.session==0,"ipw")[0]; ipw_e=wmean(dd,yv,dd.session==2,"ipw")[0]
        print(f"  IPW {yv}: morn {ipw_m*100:.2f}% eve {ipw_e*100:.2f}% diff {est*100:+.2f}pp SE {se*100:.2f} 95%CI [{(est-1.96*se)*100:+.2f},{(est+1.96*se)*100:+.2f}] p {p:.3g} n={n} (crude diff {(crude_e-crude_m)*100:+.2f})")
    # doubly-robust-ish: IPW-weighted regression adj (core covs) for tsat/fer
    for yv in ["tsat20","fer30"]:
        n,o=adj_model(d,yv,wcol="ipw",ses=ses); e=o["eve"]
        print(f"  IPW+regression {yv}: adjE {e[0]*100:+.2f}pp SE {e[1]*100:.2f} p {e[2]:.3g} n={n}")

# ---------- CHECK 2 low CRP ----------
print("\nCHECK2 hsCRP by session: median/IQR, %<=10, %<3, %<=1 mg/L")
for s in (0,1,2):
    sub=m[(m.session==s)&m.LBXHSCRP.notna()]
    print(f" s={s} n={len(sub)} med {sub.LBXHSCRP.median():.2f} q25 {sub.LBXHSCRP.quantile(.25):.2f} q75 {sub.LBXHSCRP.quantile(.75):.2f} "
          f"wtd %<=10 {100*np.average(sub.LBXHSCRP<=10,weights=sub.wt):.1f} %<3 {100*np.average(sub.LBXHSCRP<3,weights=sub.wt):.1f} %<=1 {100*np.average(sub.LBXHSCRP<=1,weights=sub.wt):.1f}")
for label,mask in [("all with hsCRP",m.LBXHSCRP.notna()),("hsCRP<=10 mg/L",m.LBXHSCRP<=10),
                   ("hsCRP<3 mg/L",m.LBXHSCRP<3),("hsCRP<=1 mg/L",m.LBXHSCRP<=1),
                   ("hsCRP>10 (excluded group)",m.LBXHSCRP>10)]:
    sub=m[mask.fillna(False)]
    print(f" {label}: n={len(sub)} by session {sub.session.value_counts().sort_index().to_dict()}")
    for yv in ["tsat20","fer30","idlab","discord","ida"]:
        n,o=adj_model(sub,yv); e=o["eve"]
        print(f"   {yv}: M/A/E {[round(100*wmean(sub,yv,sub.session==s)[0],2) for s in (0,1,2)]} adjE {e[0]*100:+.2f}pp SE {e[1]*100:.2f} 95%CI [{(e[0]-1.96*e[1])*100:+.2f},{(e[0]+1.96*e[1])*100:+.2f}] p {e[2]:.3g} n={n}")

# ---------- old era rebuild for CHECK 3 ----------
frames=[]
for lab,demof,phf,fef,ferf,cbcf,bmxf,tib,pct in [
 ("1999-2000","DEMO","PH","LAB06","LAB06","LAB25","BMX","LBXTIB","LBXPCT"),
 ("2001-2002","DEMO_B","PH_B","L40FE_B","L06_B","L25_B","BMX_B","LBDTIB","LBDPCT")]:
    d=rd(demof,["SEQN","RIDAGEYR","RIAGENDR","RIDRETH1","RIDEXPRG","WTMEC2YR","SDMVSTRA","SDMVPSU","DMDEDUC2","INDFMPIR"])
    d=d.merge(rd(phf,["SEQN","PHAFSTHR","PHAFSTMN","PHDSESN"]),on="SEQN",how="left")
    d=d.merge(rd(fef,["SEQN","LBXIRN",tib,pct]).rename(columns={tib:"tibc",pct:"tsat"}),on="SEQN",how="left")
    d=d.merge(rd(ferf,["SEQN","LBXFER"]).rename(columns={"LBXFER":"ferritin"}),on="SEQN",how="left")
    d=d.merge(rd(cbcf,["SEQN","LBXHGB"]),on="SEQN",how="left")
    d=d.merge(rd(bmxf,["SEQN","BMXBMI"]),on="SEQN",how="left")
    d["cycle"]=lab; frames.append(d)
o=pd.concat(frames,ignore_index=True)
for c in ["tsat","ferritin","LBXHGB"]:
    o.loc[o[c].abs()<1e-4,c]=np.nan
o=o.rename(columns={"RIDAGEYR":"age","RIAGENDR":"sex","RIDRETH1":"race","PHDSESN":"session","BMXBMI":"bmi"})
o["session"]=o.session.round(); o["psu"]=o.SDMVPSU.round(); o["stratum"]=o.cycle+"_"+o.SDMVSTRA.astype(str)
o["female"]=(o.sex==2).astype(float); o["wt"]=o.WTMEC2YR/2
o=o[(o.age>=20)&o.session.isin([0,1,2])&(o.RIDEXPRG!=1)&(o.WTMEC2YR>0)].copy()
o=add_out(o,"tsat","ferritin","LBXHGB")
print(f"\nOLD n={len(o)} by session {o.session.value_counts().sort_index().to_dict()} TSAT nonmiss {o.tsat.notna().sum()}")
print("\nCHECK3 era difference (modern - 1999-2002), independent samples")
for yv in ["tsat20","fer30","idlab","discord","ida"]:
    n1,o1=adj_model(o,yv,extra=("cycle",)); n2,o2=adj_model(m,yv)
    for term in ["eve","aft"]:
        a,sa,_=o1[term]; b,sb,_=o2[term]; diff=b-a; sed=np.sqrt(sa**2+sb**2)
        z=diff/sed; p=2*stats.norm.sf(abs(z))
        print(f" {yv} {term}: old {a*100:+.3f} (SE {sa*100:.3f}, n={n1}) modern {b*100:+.3f} (SE {sb*100:.3f}, n={n2}) "
              f"diff {diff*100:+.3f}pp SE {sed*100:.3f} 95%CI [{(diff-1.96*sed)*100:+.2f},{(diff+1.96*sed)*100:+.2f}] z {z:+.3f} p {p:.3g}")
