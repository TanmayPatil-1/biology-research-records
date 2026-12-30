#!/usr/bin/env python3
"""Falsification battery. Criteria in PRESTATE.md (written before running).
Cohort A 2011-18: HbA1c, Na, MCV, height. Cohort B 2007-12: anti-TPO.
Adjustment matching the sibling session records: age+age2, sex, race,
survey-cycle fixed effects, BMI; MEC wt/ncycles; PSU sandwich."""
import os, json, tempfile, numpy as np, pandas as pd
from scipy import stats
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = (os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH") or os.environ.get("NHANES_DATA_DIR")
        or os.path.join(tempfile.gettempdir(), "session-falsification-nulls-scratch"))
os.makedirs(DATA,exist_ok=True)
OUT=os.path.join(ROOT,"results"); os.makedirs(OUT,exist_ok=True)
os.environ.setdefault("TMPDIR",DATA)  # temp files in scratch, not the package tree

def load(cycles, files):
    """files: dict name->(dir, cols or None). Returns merged df."""
    frames=[]
    for cyc,suf in enumerate(cycles):
        m=None
        for name,(d,cols) in files.items():
            f=pd.read_sas(f"{d}/{name}_{suf}.xpt",format='xport')
            if cols: f=f[[c for c in cols if c in f.columns]]
            m=f if m is None else m.merge(f,on="SEQN",how="left")
        m["cycle"]=cyc; frames.append(m)
    df=pd.concat(frames,ignore_index=True)
    df["PHDSESN"]=df.PHDSESN.round()
    df=df[(df.RIDAGEYR>=20)&(df.RIDEXPRG!=1)&(df.PHDSESN.isin([0,1,2]))].copy()
    for c in df.columns:
        if c not in ["SEQN","PHDSESN","cycle"] and df[c].dtype.kind=='f':
            df.loc[df[c].abs()<1e-4,c]=np.nan
    df["wt"]=df.WTMEC2YR/len(cycles)
    df["cluster"]=df.cycle*10000+df.SDMVSTRA*10+df.SDMVPSU
    return df

demo=["SEQN","RIAGENDR","RIDAGEYR","RIDRETH1","RIDRETH3","RIDEXPRG","WTMEC2YR","SDMVPSU","SDMVSTRA","INDFMPIR"]
A=load(["G","H","I","J"],{"DEMO":(DATA,demo),"FASTQX":(DATA,["SEQN","PHDSESN"]),
  "BMX":(DATA,["SEQN","BMXBMI","BMXHT"]),"GHB":(DATA,["SEQN","LBXGH"]),
  "BIOPRO":(DATA,["SEQN","LBXSNASI"]),"CBC":(DATA,["SEQN","LBXMCVSI"])})
B=load(["E","F","G"],{"DEMO":(DATA,demo),"FASTQX":(DATA,["SEQN","PHDSESN"]),
  "BMX":(DATA,["SEQN","BMXBMI","BMXHT"]),"THYROD":(DATA,["SEQN","LBXTPO"])})
print("A n",len(A),A.PHDSESN.value_counts().sort_index().to_dict(),"race3",A.RIDRETH3.notna().mean())
print("B n",len(B),B.PHDSESN.value_counts().sort_index().to_dict(),"race3",B.RIDRETH3.notna().mean(),"race1",B.RIDRETH1.notna().mean())

for df,src,lab in [(A,"LBXGH","L_hba1c65"),(A,"LBXSNASI","L_na135"),(A,"LBXSNASI","L_na145"),(B,"LBXTPO","L_tpo")]:
    pass
A["L_hba1c65"]=np.where(A.LBXGH.isna(),np.nan,(A.LBXGH>=6.5).astype(float))
A["L_na135"]=np.where(A.LBXSNASI.isna(),np.nan,(A.LBXSNASI<135).astype(float))
A["L_na145"]=np.where(A.LBXSNASI.isna(),np.nan,(A.LBXSNASI>145).astype(float))
B["L_tpo"]=np.where(B.LBXTPO.isna(),np.nan,(B.LBXTPO>9).astype(float))
B["logTPO"]=np.log10(B.LBXTPO.clip(lower=0.1))

def design(d,race_col,ncyc,adj=True):
    cols=[np.ones(len(d)),(d.PHDSESN==1).astype(float),(d.PHDSESN==2).astype(float)]
    if adj:
        cols+=[d.RIDAGEYR/10,(d.RIDAGEYR/10)**2,(d.RIAGENDR==2).astype(float)]
        cats=sorted(d[race_col].dropna().unique())[1:]
        for r in cats: cols.append((d[race_col]==r).astype(float))
        for c in range(1,ncyc): cols.append((d.cycle==c).astype(float))
        cols.append(d.BMXBMI)
    return np.column_stack(cols)

def wls(d,ycol,race_col,ncyc,adj=True):
    need=["PHDSESN","wt","cluster",ycol]+(["RIDAGEYR","RIAGENDR",race_col,"cycle","BMXBMI"] if adj else [])
    d=d.dropna(subset=need)
    if len(d)<200: return None
    X=design(d,race_col,ncyc,adj); y=d[ycol].values.astype(float); w=d.wt.values
    XtW=X.T*w; inv=np.linalg.pinv(XtW@X); beta=inv@(XtW@y); resid=y-X@beta
    score=X*(w*resid)[:,None]; meat=np.zeros((X.shape[1],X.shape[1]))
    for _,idx in pd.Series(np.arange(len(d))).groupby(d.cluster.values):
        s=score[idx.values].sum(axis=0); meat+=np.outer(s,s)
    cov=inv@meat@inv; se=np.sqrt(np.diag(cov))
    out={"n":int(len(d))}
    for i,name in [(1,"aft_morn"),(2,"eve_morn")]:
        out[name]=float(beta[i]); out[name+"_se"]=float(se[i])
        out[name+"_p"]=float(2*stats.norm.sf(abs(beta[i]/se[i])))
    diff=beta[2]-beta[1]; var=cov[2,2]+cov[1,1]-2*cov[1,2]
    out["eve_aft"]=float(diff); out["eve_aft_se"]=float(np.sqrt(max(var,0)))
    out["eve_aft_p"]=float(2*stats.norm.sf(abs(diff/np.sqrt(max(var,1e-18)))))
    return out

def wmean(d,col):
    d=d.dropna(subset=[col]); return float(np.average(d[col],weights=d.wt)),int(len(d))

# outcome: (name, df, col, is_label, bound, race, ncyc, primary?)
OUTCOMES=[
 ("HbA1c_mean_pct",A,"LBXGH",False,0.10,"RIDRETH3",4,True),
 ("HbA1c_ge6.5",A,"L_hba1c65",True,1.0,"RIDRETH3",4,True),
 ("antiTPO_pos_gt9",B,"L_tpo",True,2.0,"RIDRETH1",3,True),
 ("log10_TPO_titer",B,"logTPO",False,0.10,"RIDRETH1",3,False),
 ("sodium_mean",A,"LBXSNASI",False,0.5,"RIDRETH3",4,True),
 ("Na_lt135",A,"L_na135",True,1.0,"RIDRETH3",4,True),
 ("Na_gt145",A,"L_na145",True,0.5,"RIDRETH3",4,True),
 ("MCV_fL_extra",A,"LBXMCVSI",False,1.0,"RIDRETH3",4,False),
 ("height_cm_posctl",A,"BMXHT",False,0.5,"RIDRETH3",4,False),
]
rows=[]
for name,df,col,is_lab,bound,race,ncyc,primary in OUTCOMES:
    scale=100 if is_lab else 1
    r={"outcome":name,"bound":bound,"primary":primary}
    for s,lab in [(0,"morn"),(1,"aft"),(2,"eve")]:
        sub=df[df.PHDSESN==s]; m,n=wmean(sub,col)
        r[lab]=m*scale; r["n_"+lab]=n
        r["events_"+lab]=int((sub[col]==1).sum()) if is_lab else ""
    r["n_total"]=r["n_morn"]+r["n_aft"]+r["n_eve"]
    if is_lab: r["events_total"]=r["events_morn"]+r["events_aft"]+r["events_eve"]
    for pre,adj in [("unadj",False),("adj",True)]:
        res=wls(df,col,race,ncyc,adj)
        r[pre+"_n"]=res["n"]
        for k in ["aft_morn","eve_morn","eve_aft"]:
            est,se=res[k]*scale,res[k+"_se"]*scale
            r[f"{pre}_{k}"]=est; r[f"{pre}_{k}_se"]=se
            r[f"{pre}_{k}_lo"]=est-1.96*se; r[f"{pre}_{k}_hi"]=est+1.96*se
            r[f"{pre}_{k}_p"]=res[k+"_p"]
    # equivalence verdict on adj
    verdicts=[]
    for k in ["aft_morn","eve_morn","eve_aft"]:
        est,lo,hi=r[f"adj_{k}"],r[f"adj_{k}_lo"],r[f"adj_{k}_hi"]
        verdicts.append("MATERIAL" if abs(est)>bound else
                        "EQUIV" if (lo>=-bound and hi<=bound) else "INCONCLUSIVE")
    r["verdicts"]=";".join(verdicts)
    r["outcome_verdict"]=("MATERIAL" if "MATERIAL" in verdicts else
                          "PASS" if all(v=="EQUIV" for v in verdicts) else "INCONCLUSIVE")
    rows.append(r)
    print(name, {k:(round(v,3) if isinstance(v,float) else v) for k,v in r.items()})
res=pd.DataFrame(rows); res.to_csv(f"{OUT}/falsification.csv",index=False)

# Balance table both cohorts
bal=[]
for cname,df,race in [("A_2011-18",A,"RIDRETH3"),("B_2007-12",B,"RIDRETH1")]:
    df=df.copy(); df["female"]=(df.RIAGENDR==2).astype(float)
    df["pir"]=df.INDFMPIR
    vars_=[("age","RIDAGEYR"),("female_pct","female"),("BMI","BMXBMI"),("PIR_income","pir")]
    racecats=sorted(df[race].dropna().unique())
    for rc in racecats:
        df[f"race_{int(rc)}"]=(df[race]==rc).astype(float)
        vars_.append((f"{race}={int(rc)}_pct",f"race_{int(rc)}"))
    for vname,col in vars_:
        pct = vname.endswith("_pct"); scale=100 if pct else 1
        r={"cohort":cname,"var":vname}
        means={}
        for s,lab in [(0,"morn"),(1,"aft"),(2,"eve")]:
            m,n=wmean(df[df.PHDSESN==s],col); r[lab]=m*scale; r["n_"+lab]=n; means[lab]=m
        # unweighted pooled SD for SMD
        sd=df[col].std()
        r["SMD_aft_morn"]=(means["aft"]-means["morn"])/sd
        r["SMD_eve_morn"]=(means["eve"]-means["morn"])/sd
        bal.append(r); print(cname,vname,{k:(round(v,3) if isinstance(v,float) else v) for k,v in r.items()})
pd.DataFrame(bal).to_csv(f"{OUT}/balance.csv",index=False)

primary=res[res.primary]
overall=("MATERIAL-FAILURE" if (primary.outcome_verdict=="MATERIAL").any() else
         "PASS" if (primary.outcome_verdict=="PASS").all() else "INCONCLUSIVE")
json.dump({"overall_verdict":overall,
 "A_n":int(len(A)),"A_session":A.PHDSESN.value_counts().sort_index().to_dict(),
 "B_n":int(len(B)),"B_session":B.PHDSESN.value_counts().sort_index().to_dict(),
 "verdicts":dict(zip(res.outcome,res.outcome_verdict))},
 open(f"{OUT}/meta.json","w"),indent=1,default=str)
print("OVERALL",overall)
