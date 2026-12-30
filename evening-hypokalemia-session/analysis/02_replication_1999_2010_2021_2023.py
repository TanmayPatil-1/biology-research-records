#!/usr/bin/env python3
"""Held-out replication: K<3.5 by attended session, NHANES 1999-2010 + Aug 2021-Aug 2023.

Gate pre-stated before computing held-out K-by-session results: PASS iff
1999-2010 pooled adjusted evening-morning K<3.5 difference >0 with 95% CI
excluding 0 AND 2021-23 adjusted afternoon/evening(PM)-morning point >0
(2021-23 public session coding is binary morning vs afternoon/evening, so no
evening-specific test exists there). No grand pooling across eras.

Adults >=20, nonpregnant; survey-weighted LPM adj age+age^2, sex, race
(RIDRETH1 harmonized), cycle (1999-2010), BMI; Taylor-linearized strata/PSU
variance. Weights: 1999-2010 CDC combined MEC (WTMEC4YR*2/6 for 1999-2002,
WTMEC2YR/6 after); 2021-23 phlebotomy weight WTPH2YR primary, MEC sensitivity.
Also: fasting-adjusted, per-cycle, continuous K, K>5.0/>5.5 tails, strata
(diuretic / RAAS inhibitor / CKD eGFR2021<60 / sex), hemolysis-proxy labs
(LDH/AST/bilirubin), and threshold/quantile sensitivity (K<3.3..3.7).

Reads scratch/*.xpt outside the package (see ../download_data.py); writes aggregate results only
to ../results/. No participant-level output is written.
"""
import os, json, tempfile, numpy as np, pandas as pd
from scipy import stats
from pathlib import Path
BASE=Path(__file__).resolve().parent.parent
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA=str(Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
              or Path(tempfile.gettempdir()) / "evening-hypokalemia-session-scratch"))
OUT=str(BASE/"results"); os.makedirs(OUT,exist_ok=True)

CYCLES=[ # label, demo, bmx, biopro, fast, rx, era
 ("1999-2000","DEMO","BMX","LAB18","PH","RXQ_RX","old"),
 ("2001-2002","DEMO_B","BMX_B","L40_B","PH_B","RXQ_RX_B","old"),
 ("2003-2004","DEMO_C","BMX_C","L40_C","PH_C","RXQ_RX_C","old"),
 ("2005-2006","DEMO_D","BMX_D","BIOPRO_D","FASTQX_D","RXQ_RX_D","old"),
 ("2007-2008","DEMO_E","BMX_E","BIOPRO_E","FASTQX_E","RXQ_RX_E","old"),
 ("2009-2010","DEMO_F","BMX_F","BIOPRO_F","FASTQX_F","RXQ_RX_F","old"),
 ("2021-2023","DEMO_L","BMX_L","BIOPRO_L","FASTQX_L","RXQ_RX_L","new"),
]
def rd(f): return pd.read_sas(f"{DATA}/{f}.xpt",format='xport')
def clean(s): # SAS xport zero ~5e-79
    s=pd.to_numeric(s,errors='coerce'); return s.mask(s.abs()<1e-4,0.0)
def pick(d,names):
    for n in names:
        if n in d.columns: return clean(d[n])
    return pd.Series(np.nan,index=d.index)

DIURETIC=["HYDROCHLOROTHIAZIDE","CHLORTHALIDONE","INDAPAMIDE","METOLAZONE","CHLOROTHIAZIDE",
 "FUROSEMIDE","BUMETANIDE","TORSEMIDE","ETHACRYNIC","SPIRONOLACTONE","EPLERENONE","TRIAMTERENE",
 "AMILORIDE","BENDROFLUMETHIAZIDE","HYDROFLUMETHIAZIDE","POLYTHIAZIDE","QUINETHAZONE","CHLORTHALIDONE"]
RAAS=["LISINOPRIL","ENALAPRIL","BENAZEPRIL","RAMIPRIL","QUINAPRIL","FOSINOPRIL","CAPTOPRIL",
 "PERINDOPRIL","TRANDOLAPRIL","MOEXIPRIL","LOSARTAN","VALSARTAN","IRBESARTAN","CANDESARTAN",
 "OLMESARTAN","TELMISARTAN","AZILSARTAN","EPROSARTAN","ALISKIREN","SPIRONOLACTONE","EPLERENONE","SACUBITRIL"]

def med_flags(rxfile):
    d=rd(rxfile)
    if "RXDDRUG" not in d.columns and "RXD240B" not in d.columns:
        return None  # 2021-23: no drug names collected
    namecol="RXDDRUG" if "RXDDRUG" in d.columns else "RXD240B"
    usecol="RXDUSE" if "RXDUSE" in d.columns else "RXD030"
    names=d[namecol].apply(lambda x: x.decode('utf-8','ignore').upper() if isinstance(x,bytes) else str(x).upper())
    use=clean(d[usecol])
    out=pd.DataFrame({"SEQN":clean(d.SEQN)})
    for lab,keys in [("diuretic",DIURETIC),("raas",RAAS)]:
        hit=names.apply(lambda s: any(k in s for k in keys)) & (use==1)
        out[lab]=hit.astype(float)
    g=out.groupby("SEQN").max().reset_index()
    # persons whose only rows are refused/dk (use 7/9) -> NaN
    bad=clean(d.SEQN)[use.isin([7,9])].unique()
    g.loc[g.SEQN.isin(bad) & (g.diuretic==0) & (g.raas==0),["diuretic","raas"]]=np.nan
    return g

frames=[]; avail=[]
for i,(lab,demo,bmx,bio,fast,rx,era) in enumerate(CYCLES):
    d=rd(demo); f=rd(fast); b=rd(bio); x=rd(bmx)
    m=pd.DataFrame({"SEQN":clean(d.SEQN),"cycle":lab,"cyc_i":i,"era":era,
        "sex":clean(d.RIAGENDR),"age":clean(d.RIDAGEYR),"race":clean(d.RIDRETH1),
        "preg":pick(d,["RIDEXPRG"]),"stra":clean(d.SDMVSTRA),"psu":clean(d.SDMVPSU),
        "wtmec":clean(d.WTMEC2YR)})
    if "WTMEC4YR" in d.columns: m["wtmec4"]=clean(d.WTMEC4YR)
    else: m["wtmec4"]=np.nan
    ff=pd.DataFrame({"SEQN":clean(f.SEQN),
        "session":clean(f["PHDSESN"] if "PHDSESN" in f.columns else f["PHDSESNZ"]).round(),
        "fast_hr":pick(f,["PHAFSTHR"])+pick(f,["PHAFSTMN"])/60})
    bb=pd.DataFrame({"SEQN":clean(b.SEQN),"K":pick(b,["LBXSKSI"]),"creat":pick(b,["LBXSCR","LBDSCR"]),
        "ldh":pick(b,["LBXSLDSI","LBDSLDSI"]),"ast":pick(b,["LBXSASSI"]),
        "bili":pick(b,["LBXSTB","LBDSTB"]),"na":pick(b,["LBXSNASI"]),"alb":pick(b,["LBXSAL"])})
    if "WTPH2YR" in b.columns: bb["wtph"]=clean(b.WTPH2YR)
    xx=pd.DataFrame({"SEQN":clean(x.SEQN),"bmi":pick(x,["BMXBMI"])})
    m=m.merge(ff,on="SEQN",how="left").merge(bb,on="SEQN",how="left").merge(xx,on="SEQN",how="left")
    if "wtph" not in m.columns: m["wtph"]=np.nan
    mf=med_flags(rx)
    if mf is not None: m=m.merge(mf,on="SEQN",how="left")
    else: m["diuretic"]=np.nan; m["raas"]=np.nan
    avail.append({"cycle":lab,"n_demo":len(d),"session_vals":sorted(m.session.dropna().unique().tolist()),
        "n_K":int(m.K.notna().sum()),"med_names":mf is not None,"wtph":bool(m.wtph.notna().any())})
    frames.append(m)
df=pd.concat(frames,ignore_index=True)
df=df[(df.age>=20)&(df.preg!=1)].copy()
# weights
df["wt"]=np.nan
old=df.era=="old"
df.loc[old & df.cyc_i.isin([0,1]),"wt"]=df.wtmec4*2/6
df.loc[old & ~df.cyc_i.isin([0,1]),"wt"]=df.wtmec/6
df.loc[df.era=="new","wt"]=df.wtph          # phlebotomy weight primary 2021-23
df["wt_mec_new"]=np.where(df.era=="new",df.wtmec,df.wt)
scr=df.creat; fem=(df.sex==2); k=np.where(fem,0.7,0.9); a=np.where(fem,-0.241,-0.302)
df["eGFR"]=142*np.minimum(scr/k,1)**a*np.maximum(scr/k,1)**-1.200*0.9938**df.age*np.where(fem,1.012,1.0)
df["ckd"]=(df.eGFR<60).astype(float).where(df.eGFR.notna())
df["hypoK"]=np.where(df.K.notna(),(df.K<3.5).astype(float),np.nan)
df["hyperK50"]=np.where(df.K.notna(),(df.K>5.0).astype(float),np.nan)
df["hyperK55"]=np.where(df.K.notna(),(df.K>5.5).astype(float),np.nan)
df["logLDH"]=np.log(df.ldh); df["logAST"]=np.log(df.ast); df["logBili"]=np.log(df.bili)
df["stra_id"]=df.cycle+"_"+df.stra.astype(str); df["psu_id"]=df.stra_id+"_"+df.psu.astype(str)

# ---- survey WLS with Taylor linearization (strata/PSU) ----
def wls(d,y,extra_fast=False,wtcol="wt",interact=None):
    """interact: column name for binary stratum; adds stratum + session x stratum (old era 3-session)."""
    cols=["session","age","sex","race","bmi","stra_id","psu_id",wtcol,y]+(["fast_hr"] if extra_fast else [])+([interact] if interact else [])
    d=d.dropna(subset=cols).copy()
    sessions=sorted(d.session.unique())
    if len(d)<100 or len(sessions)<2: return None
    X=[np.ones(len(d))]; names=["const"]
    for s in sessions[1:]:
        X.append((d.session==s).astype(float).values); names.append(f"sess{int(s)}")
    X += [(d.age/10).values,((d.age/10)**2).values,(d.sex==2).astype(float).values]
    names += ["age10","age10sq","female"]
    for r in [2,3,4,5]:
        X.append((d.race==r).astype(float).values); names.append(f"race{r}")
    cycs=sorted(d.cycle.unique())
    for c in cycs[1:]:
        X.append((d.cycle==c).astype(float).values); names.append(f"cyc{c}")
    X.append(d.bmi.values); names.append("bmi")
    if extra_fast: X.append(d.fast_hr.values); names.append("fast_hr")
    if interact:
        X.append(d[interact].values.astype(float)); names.append(interact)
        for s in sessions[1:]:
            X.append(((d.session==s)&(d[interact]==1)).astype(float).values); names.append(f"sess{int(s)}x{interact}")
    X=np.column_stack(X); yv=d[y].values.astype(float); w=d[wtcol].values
    XtW=X.T*w; inv=np.linalg.pinv(XtW@X); beta=inv@(XtW@yv); resid=yv-X@beta
    score=X*(w*resid)[:,None]
    sdf=pd.DataFrame(score); sdf["stra"]=d.stra_id.values; sdf["psu"]=d.psu_id.values
    psu_tot=sdf.groupby(["stra","psu"]).sum(numeric_only=True)
    meat=np.zeros((X.shape[1],X.shape[1])); dfree=0
    for stra,grp in psu_tot.groupby(level=0):
        G=grp.values; nh=len(G); dfree+=nh-1
        if nh<2: continue
        dev=G-G.mean(axis=0); meat+=nh/(nh-1)*(dev.T@dev)
    cov=inv@meat@inv; se=np.sqrt(np.maximum(np.diag(cov),0))
    out={"n":int(len(d)),"df":int(dfree),"beta":{n:float(beta[i]) for i,n in enumerate(names)},
         "se":{n:float(se[i]) for i,n in enumerate(names)},"names":names,"cov":cov,"bvec":beta}
    def contrast(weights): # dict name->coef
        v=np.zeros(len(names))
        for n,c in weights.items(): v[names.index(n)]=c
        est=float(v@beta); s=float(np.sqrt(max(v@cov@v,0)))
        t=est/s if s>0 else np.nan
        return {"est":est,"se":s,"lo":est-1.96*s,"hi":est+1.96*s,
                "p":float(2*stats.t.sf(abs(t),max(dfree,1))) if s>0 else np.nan}
    out["contrast"]=contrast
    return out

def summ(res,scale=100):
    if res is None: return {}
    o={"n":res["n"]}
    for s,lab in [(1,"aft_or_PM"),(2,"eve")]:
        if f"sess{s}" in res["names"]:
            c=res["contrast"]({f"sess{s}":1})
            o[lab]=c["est"]*scale; o[lab+"_lo"]=c["lo"]*scale; o[lab+"_hi"]=c["hi"]*scale; o[lab+"_p"]=c["p"]
    if "sess1" in res["names"] and "sess2" in res["names"]:
        c=res["contrast"]({"sess2":1,"sess1":-1})
        o["eve_minus_aft"]=c["est"]*scale; o["eve_minus_aft_lo"]=c["lo"]*scale
        o["eve_minus_aft_hi"]=c["hi"]*scale; o["eve_minus_aft_p"]=c["p"]
    return o

def wprev(d,col,wtcol="wt"):
    """weighted mean/prevalence by session with Taylor SE (ratio linearization via WLS on session dummies only, no covars -> use wls-like manual)"""
    rows=[]
    for s in sorted(d.session.dropna().unique()):
        dd=d[(d.session==s)].dropna(subset=[col,wtcol])
        w=dd[wtcol].values; y=dd[col].values
        mu=np.average(y,weights=w)
        # linearization: influence = w*(y-mu)/sum(w)
        infl=w*(y-mu)/w.sum()
        sdf=pd.DataFrame({"infl":infl,"stra":dd.stra_id.values,"psu":dd.psu_id.values})
        pt=sdf.groupby(["stra","psu"]).infl.sum(); var=0
        for stra,grp in pt.groupby(level=0):
            nh=len(grp)
            if nh>1: var+=nh/(nh-1)*((grp-grp.mean())**2).sum()
        rows.append({"session":int(s),"n":len(dd),"events":int((y==1).sum()) if set(np.unique(y))<= {0,1} else None,
                     "wmean":float(mu),"se":float(np.sqrt(var))})
    return rows

results={}
old=df[df.era=="old"]; new=df[df.era=="new"]
for era_name,d in [("1999-2010",old),("2021-2023",new)]:
    r={}
    r["prev_hypoK"]=wprev(d,"hypoK"); r["meanK"]=wprev(d,"K")
    r["fast_hr"]=wprev(d,"fast_hr"); r["age"]=wprev(d,"age")
    r["adj_hypoK"]=summ(wls(d,"hypoK"))
    r["fastadj_hypoK"]=summ(wls(d,"hypoK",extra_fast=True))
    r["adj_K"]=summ(wls(d,"K"),scale=1)
    r["fastadj_K"]=summ(wls(d,"K",extra_fast=True),scale=1)
    r["adj_hyperK50"]=summ(wls(d,"hyperK50")); r["adj_hyperK55"]=summ(wls(d,"hyperK55"))
    r["prev_hyperK50"]=wprev(d,"hyperK50")
    for proxy in ["logLDH","logAST","logBili"]:
        r[f"adj_{proxy}"]=summ(wls(d,proxy),scale=1)
    if era_name=="2021-2023":
        r["adj_hypoK_mecwt"]=summ(wls(d,"hypoK",wtcol="wt_mec_new"))
        r["prev_hypoK_mecwt"]=wprev(d,"hypoK",wtcol="wt_mec_new")
    results[era_name]=r

# per-cycle (old)
percyc=[]
for c in sorted(old.cycle.unique()):
    d=old[old.cycle==c]; s=summ(wls(d,"hypoK")); s["cycle"]=c
    s["prev"]=wprev(d,"hypoK"); percyc.append(s)
results["per_cycle_old"]=percyc

# strata
strata_rows=[]
def strata(d,era_name,var):
    for val in [0,1]:
        dd=d[d[var]==val]; s=summ(wls(dd,"hypoK"))
        s.update({"era":era_name,"stratum":var,"value":val,
                  "n_sess":{int(k):int(v) for k,v in dd.dropna(subset=["hypoK"]).session.value_counts().sort_index().items()},
                  "events_sess":{int(k):int(v) for k,v in dd.dropna(subset=["hypoK"]).groupby("session").hypoK.sum().items()},
                  "prev":wprev(dd,"hypoK")})
        strata_rows.append(s)
    # interaction (old: eve x stratum; new: PM x stratum)
    res=wls(d,"hypoK",interact=var)
    if res:
        key="sess2x"+var if "sess2x"+var in res["names"] else "sess1x"+var
        c=res["contrast"]({key:1})
        strata_rows.append({"era":era_name,"stratum":var,"value":"interaction_"+key,
            "est_pp":c["est"]*100,"lo":c["lo"]*100,"hi":c["hi"]*100,"p":c["p"],"n":res["n"]})
for var in ["diuretic","raas","ckd"]:
    strata(old,"1999-2010",var)
old_sex=old.assign(female=(old.sex==2).astype(float)); strata(old_sex,"1999-2010","female")
new_sex=new.assign(female=(new.sex==2).astype(float)); strata(new_sex,"2021-2023","female")
strata(new,"2021-2023","ckd")
results["strata"]=strata_rows
results["availability"]=avail
results["n_analytic"]={"old":int(old.hypoK.notna().sum()),"new":int(new.hypoK.notna().sum())}
json.dump(results,open(f"{OUT}/replication_results.json","w"),indent=1,default=str)
# flat CSVs
pd.DataFrame([{"era":e,**{k:v for k,v in results[e]["adj_hypoK"].items()}} for e in ["1999-2010","2021-2023"]]).to_csv(f"{OUT}/replication_primary.csv",index=False)
pd.DataFrame([{k:v for k,v in s.items() if not isinstance(v,(dict,list))} for s in strata_rows]).to_csv(f"{OUT}/replication_strata.csv",index=False)
pd.DataFrame([{k:v for k,v in s.items() if k!="prev"} for s in percyc]).to_csv(f"{OUT}/replication_per_cycle.csv",index=False)
print(json.dumps(results,indent=1,default=str))


# ---- threshold / distribution sensitivity (aggregate only) ----
sens={}
for era_name,d in [("1999-2010",old),("2021-2023",new)]:
    r={}
    for s_ in sorted(d.session.dropna().unique()):
        dd=d[d.session==s_].dropna(subset=['K','wt'])
        w=dd.wt.values; y=dd.K.values; mu=np.average(y,weights=w)
        sd=np.sqrt(np.average((y-mu)**2,weights=w))
        qs={}; o=np.argsort(y); cw=np.cumsum(w[o])/w.sum()
        for q in [0.01,0.025,0.05,0.1,0.25,0.5,0.75,0.95]:
            qs[str(q)]=float(y[o][np.searchsorted(cw,q)])
        r[f"sess{int(s_)}"]={"mean":float(mu),"sd":float(sd),"quantiles":qs}
    for thr in [3.3,3.4,3.5,3.6,3.7]:
        d2=d.assign(lab=np.where(d.K.notna(),(d.K<thr).astype(float),np.nan))
        r[f"K<{thr}"]=summ(wls(d2,"lab")); r[f"K<{thr}_prev"]=[round(x['wmean']*100,2) for x in wprev(d2,"lab")]
    sens[era_name]=r
json.dump(sens,open(f"{OUT}/replication_sensitivity.json","w"),indent=1,default=str)
print("sensitivity:",json.dumps(sens,indent=1,default=str)[:2000])
