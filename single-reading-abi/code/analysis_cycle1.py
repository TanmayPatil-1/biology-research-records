import pandas as pd, numpy as np, json, os, tempfile
from scipy import stats
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
SCRATCH = (os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
           or os.path.join(tempfile.gettempdir(), "single-reading-abi-scratch"))
D=os.path.join(SCRATCH,"data"); OUT=os.path.join(BASE,"results"); os.makedirs(OUT,exist_ok=True)
frames=[]
for cyc,lex,dem in [(1999,"LEXABPI","DEMO"),(2001,"LEXAB_B","DEMO_B"),(2003,"LEXAB_C","DEMO_C")]:
    l=pd.read_sas(os.path.join(D,lex+".xpt"))
    d=pd.read_sas(os.path.join(D,dem+".xpt"))
    cols=["SEQN","RIDAGEYR","RIAGENDR","RIDRETH1","WTMEC2YR"]+(["WTMEC4YR"] if "WTMEC4YR" in d else [])
    m=l.merge(d[cols],on="SEQN",how="left"); m["cycle"]=cyc; frames.append(m)
df=pd.concat(frames,ignore_index=True)
for c in ["RIDAGEYR","WTMEC2YR","WTMEC4YR"]:
    if c in df: df.loc[df[c]<0.001,c]=np.nan
# 6-year MEC weight approx standard: 1999-2002 (2/3)*WTMEC4YR, 2003-04 (1/3)*WTMEC2YR
df["wt6"]=np.where(df.cycle<=2001,(2/3)*df.WTMEC4YR,(1/3)*df.WTMEC2YR)
df=df[df.RIDAGEYR>=40].copy()
# ABIs computed from pressures (provided LEXLABPI is truncated to 2dp)
for side in ["L","R"]:
    df[f"abi1_{side}"]=df[f"LEX{side}PTS1"]/df.LEXBRP1
    df[f"abi2_{side}"]=df[f"LEX{side}PTS2"]/df.LEXBRP2
    df[f"abim_{side}"]=((df[f"LEX{side}PTS1"]+df[f"LEX{side}PTS2"])/2)/((df.LEXBRP1+df.LEXBRP2)/2)
    # protocol ABI: mean if 2 readings else single (use provided mean vars ratio)
    df[f"abip_{side}"]=df[f"LEX{side}PTSM"]/df.LEXBRPM
def classify(minabi,maxabi):
    out=np.full(len(minabi),"normal",dtype=object)
    out[(minabi>0.90)&(minabi<1.00)]="borderline"
    out[maxabi>=1.40]="high"
    out[minabi<=0.90]="PAD"  # PAD takes precedence
    out[~np.isfinite(minabi)]=None
    return out
def add_class(dat,prefix,suffix):
    mn=dat[[f"{prefix}_L",f"{prefix}_R"]].min(axis=1,skipna=False).values
    mx=dat[[f"{prefix}_L",f"{prefix}_R"]].max(axis=1,skipna=False).values
    dat["min"+suffix]=mn; dat["max"+suffix]=mx; dat["cat"+suffix]=classify(mn,mx)
    return dat
df=add_class(df,"abi1","1"); df=add_class(df,"abim","m"); df=add_class(df,"abip","p")

def ols(y,X,names):
    m=np.isfinite(y)&np.all(np.isfinite(X),axis=1); y,X=y[m],X[m]
    beta,_,_,_=np.linalg.lstsq(X,y,rcond=None); r=y-X@beta; dof=len(y)-X.shape[1]
    XtXinv=np.linalg.pinv(X.T@X); meat=X.T@(X*(r**2)[:,None]); cov=XtXinv@meat@XtXinv
    se=np.sqrt(np.diag(cov)); p=2*stats.t.sf(np.abs(beta/se),dof)
    return {"n":int(len(y)),**{names[i]:{"beta":float(beta[i]),"se":float(se[i]),"ci95":[float(beta[i]-1.96*se[i]),float(beta[i]+1.96*se[i])],"p":float(p[i])} for i in range(len(names))}}
def wpct(mask,w): return 100*float(np.average(mask.astype(float),weights=w))

out={"n_age40plus":int(len(df)),"by_cycle":{str(k):int(v) for k,v in df.cycle.value_counts().items()},
 "reading2_pct_by_age60":{c:{str(k):100*float(v) for k,v in df.groupby(df.RIDAGEYR>=60)[c].apply(lambda s:s.notna().mean()).items()} for c in ["LEXBRP2","LEXLPTS2","LEXRPTS2"]},
 "age_topcode_max":float(df.RIDAGEYR.max())}
# anomaly check ankle mean
both=df[df.LEXLPTS1.notna()&df.LEXLPTS2.notna()]
out["ankle_mean_anomaly"]={"n_both":int(len(both)),"n_absdiff_gt0.51":int(((both.LEXLPTSM-(both.LEXLPTS1+both.LEXLPTS2)/2).abs()>0.51).sum())}

# --- duplicates 40-59 complete both legs both readings ---
dup=df[(df.RIDAGEYR.between(40,59))&df.cat1.notna()&df.catm.notna()].copy()
cats=["PAD","borderline","normal","high"]
ct=pd.crosstab(dup.cat1,dup.catm).reindex(index=cats,columns=cats,fill_value=0)
dup["reclass"]=dup.cat1!=dup.catm
out["dup_40_59"]={"n_complete":int(len(dup)),"crosstab_single_rows_mean_cols":{r:{c:int(ct.loc[r,c]) for c in cats} for r in cats},
 "reclass_n":int(dup.reclass.sum()),"reclass_pct":100*float(dup.reclass.mean()),"reclass_weighted_pct":wpct(dup.reclass,dup.wt6)}
for lab,sub in [("single_PAD_or_borderline",dup[dup.cat1.isin(["PAD","borderline"])]),
                ("mean_PAD_or_borderline",dup[dup.catm.isin(["PAD","borderline"])]),
                ("either_PAD_or_borderline",dup[dup.cat1.isin(["PAD","borderline"])|dup.catm.isin(["PAD","borderline"])]),
                ("single_PAD",dup[dup.cat1=="PAD"]),("single_borderline",dup[dup.cat1=="borderline"])]:
    out["dup_40_59"][lab]={"n":int(len(sub)),"reclass_n":int(sub.reclass.sum()),"reclass_pct":100*float(sub.reclass.mean()) if len(sub) else None}
for c in cats:
    out["dup_40_59"][f"prev_single_{c}_pct"]=100*float((dup.cat1==c).mean())
    out["dup_40_59"][f"prev_mean_{c}_pct"]=100*float((dup.catm==c).mean())
    out["dup_40_59"][f"prev_single_{c}_wpct"]=wpct(dup.cat1==c,dup.wt6)
    out["dup_40_59"][f"prev_mean_{c}_wpct"]=wpct(dup.catm==c,dup.wt6)
# within-person SD per leg
wp={}
for side in ["L","R"]:
    d=(dup[f"abi1_{side}"]-dup[f"abi2_{side}"]).dropna()
    wp[side]={"n":int(len(d)),"mean_diff_1minus2":float(d.mean()),"sd_diff":float(d.std()),"within_person_sd_est":float(d.std()/np.sqrt(2)),
              "mean_abs_diff":float(d.abs().mean()),"pct_absdiff_gt0.10":100*float((d.abs()>0.10).mean())}
    d2=(dup[f"abi1_{side}"]-dup[f"abim_{side}"]).dropna()
    wp[side].update({"sd_abi1_minus_abimean":float(d2.std()),"mean_abi1_minus_abimean":float(d2.mean())})
# pressure-level: reading1 vs 2 systematic
for v1,v2 in [("LEXBRP1","LEXBRP2"),("LEXLPTS1","LEXLPTS2"),("LEXRPTS1","LEXRPTS2")]:
    d=(dup[v1]-dup[v2]).dropna(); wp[v1]={"mean_1minus2_mmHg":float(d.mean()),"sd_diff":float(d.std())}
out["within_person"]=wp
# age subgroups reclass
for lo,hi in [(40,49),(50,59),(55,59)]:
    s=dup[dup.RIDAGEYR.between(lo,hi)]
    out["dup_40_59"][f"reclass_{lo}_{hi}"]={"n":int(len(s)),"pct":100*float(s.reclass.mean()),
      "PADbord_single_n":int(s.cat1.isin(["PAD","borderline"]).sum()),
      "PADbord_reclass_pct":100*float(s.loc[s.cat1.isin(["PAD","borderline"]),"reclass"].mean())}

# --- single year 55-65 protocol ABI ---
sy={}
for age in range(55,66):
    s=df[(df.RIDAGEYR==age)&df.catp.notna()]
    sy[str(age)]={"n":int(len(s)),"minABI_mean":float(s.minp.mean()),"minABI_sd":float(s.minp.std()),"minABI_var":float(s.minp.var()),
      "PAD_pct":100*float((s.catp=="PAD").mean()),"borderline_pct":100*float((s.catp=="borderline").mean()),
      "PADbord_pct":100*float(s.catp.isin(["PAD","borderline"]).mean()),"high_pct":100*float((s.catp=="high").mean()),
      "PAD_wpct":wpct(s.catp=="PAD",s.wt6),"borderline_wpct":wpct(s.catp=="borderline",s.wt6)}
out["single_year_55_65"]=sy

# --- jump at 60 OLS ---
def jump(lo,hi,adj=False):
    s=df[df.RIDAGEYR.between(lo,hi)&df.catp.notna()].copy()
    age_c=s.RIDAGEYR.values-60; post=(s.RIDAGEYR.values>=60).astype(float)
    base=[np.ones(len(s)),post,age_c]; names=["intercept","post60","age_c"]
    if adj:
        base+=[(s.RIAGENDR.values==2).astype(float),(s.cycle.values==2001).astype(float),(s.cycle.values==2003).astype(float)]
        names+=["female","cyc2001","cyc2003"]
    X=np.column_stack(base); res={}
    outcomes={"PAD":(s.catp=="PAD").astype(float).values,"borderline":(s.catp=="borderline").astype(float).values,
      "PAD_or_borderline":s.catp.isin(["PAD","borderline"]).astype(float).values,"high":(s.catp=="high").astype(float).values,
      "minABI":s.minp.values}
    # variance outcome: squared residual from minABI ~ age+post (mean model), then regress sq resid on same X
    b,_,_,_=np.linalg.lstsq(X,s.minp.values,rcond=None); resid=s.minp.values-X@b
    outcomes["sq_resid_minABI"]=resid**2; outcomes["abs_resid_minABI"]=np.abs(resid)
    for k,y in outcomes.items(): res[k]=ols(y,X,names)
    # also raw variance ratio 60-64 vs 55-59 etc handled outside
    return res
out["jump_55_65"]=jump(55,65); out["jump_50_70"]=jump(50,70)
out["jump_55_65_adj_sex_cycle"]=jump(55,65,adj=True); out["jump_50_70_adj_sex_cycle"]=jump(50,70,adj=True)
for lo,hi in [(55,59),(60,64),(50,59),(60,69)]:
    s=df[df.RIDAGEYR.between(lo,hi)&df.catp.notna()]
    out[f"band_{lo}_{hi}"]={"n":int(len(s)),"minABI_sd":float(s.minp.std()),"minABI_var":float(s.minp.var()),
      "PAD_pct":100*float((s.catp=="PAD").mean()),"borderline_pct":100*float((s.catp=="borderline").mean()),
      "PADbord_pct":100*float(s.catp.isin(["PAD","borderline"]).mean())}

# --- transport to >=60 ---
old=df[(df.RIDAGEYR>=60)&df.catp.notna()].copy()  # protocol = single reading
out["age60plus"]={"n":int(len(old)),"cat_pct":{c:100*float((old.catp==c).mean()) for c in cats},
                  "cat_wpct":{c:wpct(old.catp==c,old.wt6) for c in cats}}
for lab,src in [("from_40_59",dup),("from_50_59",dup[dup.RIDAGEYR.between(50,59)]),("from_55_59",dup[dup.RIDAGEYR.between(55,59)])]:
    # category-conditional reclassification + transition matrix applied to old distribution (unweighted + weighted old dist)
    trans={}; cond_reclass={}
    for c in cats:
        s=src[src.cat1==c]; cond_reclass[c]=float(s.reclass.mean()) if len(s) else 0
        trans[c]={c2:float((s.catm==c2).mean()) if len(s) else 0 for c2 in cats}
    exp_reclass=sum(cond_reclass[c]*(old.catp==c).mean() for c in cats)
    exp_reclass_w=sum(cond_reclass[c]*(wpct(old.catp==c,old.wt6)/100) for c in cats)
    exp_mean_dist={c2:sum(trans[c][c2]*(old.catp==c).mean() for c in cats) for c2 in cats}
    out[f"transport_{lab}"]={"src_n":int(len(src)),"cond_reclass_pct_by_single_cat":{c:100*cond_reclass[c] for c in cats},
      "expected_reclass_pct_age60plus":100*float(exp_reclass),"expected_reclass_wpct_age60plus":100*float(exp_reclass_w),
      "expected_meanreading_dist_pct":{c:100*exp_mean_dist[c] for c in cats},
      "excess_PAD_pp_single_minus_expected_mean":100*float((old.catp=="PAD").mean()-exp_mean_dist["PAD"]),
      "excess_PADbord_pp":100*float(old.catp.isin(["PAD","borderline"]).mean()-(exp_mean_dist["PAD"]+exp_mean_dist["borderline"])),
      "crude_src_reclass_pct":100*float(src.reclass.mean())}
with open(os.path.join(OUT,"results_B2.json"),"w") as f: json.dump(out,f,indent=1,default=str)
print(json.dumps(out,indent=1,default=str))
