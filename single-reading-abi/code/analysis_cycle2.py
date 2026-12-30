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
D=os.path.join(SCRATCH,"data"); D2=os.path.join(SCRATCH,"data_cycle2"); OUT=os.path.join(BASE,"results"); os.makedirs(OUT,exist_ok=True)
rng=np.random.default_rng(20261229)
# Mortality files come from NCHS (auto-downloaded by download_nhanes.py;
# manual fallback in DATA_PROVENANCE.md). If any is missing, run
# everything else and skip mortality gracefully instead of failing;
# the output then gets a _no_mortality suffix (see end of file).
MORT_FILES=["NHANES_1999_2000_MORT_2019_PUBLIC.dat",
            "NHANES_2001_2002_MORT_2019_PUBLIC.dat",
            "NHANES_2003_2004_MORT_2019_PUBLIC.dat"]
MISSING_MORT=[f for f in MORT_FILES
              if not (os.path.exists(os.path.join(D2,f))
                      and os.path.getsize(os.path.join(D2,f))>0)]
MORT_AVAILABLE=not MISSING_MORT
if not MORT_AVAILABLE:
    print("WARNING: NCHS mortality files missing from scratch data_cycle2/: "
          +", ".join(MISSING_MORT)
          +" - mortality section will be skipped, other results still run.")

# ---------- load ----------
frames=[]
for cyc,lex,dem,diq,lab,a1c,mort in [
 (1999,"LEXABPI","DEMO","DIQ","LAB18","LAB10","NHANES_1999_2000_MORT_2019_PUBLIC"),
 (2001,"LEXAB_B","DEMO_B","DIQ_B","L40_B","L10_B","NHANES_2001_2002_MORT_2019_PUBLIC"),
 (2003,"LEXAB_C","DEMO_C","DIQ_C","L40_C","L10_C","NHANES_2003_2004_MORT_2019_PUBLIC")]:
    l=pd.read_sas(os.path.join(D,lex+".xpt"))
    d=pd.read_sas(os.path.join(D,dem+".xpt"))[["SEQN","RIDAGEYR","RIDAGEEX","RIAGENDR","RIDRETH1","WTMEC2YR","SDMVSTRA","SDMVPSU"]+(["WTMEC4YR"] if cyc<2003 else [])]
    m=l.merge(d,on="SEQN",how="left")
    q=pd.read_sas(os.path.join(D2,diq+".xpt"))[["SEQN","DIQ010"]]; m=m.merge(q,on="SEQN",how="left")
    lb=pd.read_sas(os.path.join(D2,lab+".xpt")); scr=[c for c in lb.columns if c in("LBXSCR","LBDSCR")][0]
    m=m.merge(lb[["SEQN",scr]].rename(columns={scr:"SCR"}),on="SEQN",how="left")
    m=m.merge(pd.read_sas(os.path.join(D2,a1c+".xpt"))[["SEQN","LBXGH"]],on="SEQN",how="left")
    # mortality fixed width: SEQN 1-6 ELIGSTAT 15 MORTSTAT 16 UCOD 17-19 PERMTH_EXM 46-48
    rows=[]
    for line in (open(os.path.join(D2,mort+".dat")) if MORT_AVAILABLE else []):
        if not line.strip(): continue
        def f(a,b):
            s=line[a-1:b].strip(); return np.nan if s in("",".") else float(s)
        rows.append((f(1,6),f(15,15),f(16,16),f(17,19),f(46,48)))
    mo=pd.DataFrame(rows,columns=["SEQN","ELIGSTAT","MORTSTAT","UCOD","PERMTH_EXM"])
    m=m.merge(mo,on="SEQN",how="left"); m["cycle"]=cyc; frames.append(m)
df=pd.concat(frames,ignore_index=True)
df["wt6"]=np.where(df.cycle<=2001,(2/3)*df.WTMEC4YR,(1/3)*df.WTMEC2YR)
df=df[df.RIDAGEYR>=40].copy().reset_index(drop=True)
df["female"]=(df.RIAGENDR==2).astype(float)
df["diabetes"]=np.where((df.DIQ010==1)|(df.LBXGH>=6.5),1.0,np.where(df.DIQ010.isin([2,3])|(df.LBXGH<6.5),0.0,np.nan))
# CKD-EPI 2021 race-free eGFR, creatinine uncalibrated except 1999-2000 correction 0.960*scr-0.184
scr=np.where(df.cycle==1999,0.960*df.SCR-0.184,df.SCR); df["SCRc"]=scr
k=np.where(df.female==1,0.7,0.9); al=np.where(df.female==1,-0.241,-0.302)
df["eGFR"]=142*np.minimum(scr/k,1)**al*np.maximum(scr/k,1)**-1.200*0.9938**df.RIDAGEYR*np.where(df.female==1,1.012,1.0)
df["ckd"]=np.where(df.eGFR.notna(),(df.eGFR<60).astype(float),np.nan)

# ABI variants per leg
br1,br2=df.LEXBRP1,df.LEXBRP2; brm=(br1+br2)/2
for s in["L","R"]:
    a1,a2=df[f"LEX{s}PTS1"],df[f"LEX{s}PTS2"]; am=(a1+a2)/2
    df[f"abi1_{s}"]=a1/br1; df[f"abi2_{s}"]=a2/br2; df[f"abim_{s}"]=am/brm
    df[f"abip_{s}"]=df[f"LEX{s}PTSM"]/df.LEXBRPM
    df[f"abi_brfix_{s}"]=a1/brm          # ankle1 only, brachial averaged (kill alerting+brach noise)
    df[f"abi_anfix_{s}"]=am/br1          # ankle averaged, brachial1 only
    df[f"abi_maxank_{s}"]=np.maximum(a1,a2)/brm
    df[f"abi_maxabi_{s}"]=np.maximum(df[f"abi1_{s}"],df[f"abi2_{s}"])
    df[f"abi_meanabi_{s}"]=(df[f"abi1_{s}"]+df[f"abi2_{s}"])/2
    df[f"abi_debias_{s}"]=a1/(br1-1.83)  # remove mean brachial alerting only
CATS=["PAD","borderline","normal","high"]
def classify(mn,mx):
    out=np.full(len(mn),"normal",dtype=object)
    out[(mn>0.90)&(mn<1.00)]="borderline"; out[mx>=1.40]="high"; out[mn<=0.90]="PAD"
    out[~np.isfinite(mn)]=None; return out
def addcat(dat,prefix,suf):
    mn=dat[[f"{prefix}_L",f"{prefix}_R"]].min(axis=1,skipna=False).values
    mx=dat[[f"{prefix}_L",f"{prefix}_R"]].max(axis=1,skipna=False).values
    dat["min"+suf]=mn; dat["max"+suf]=mx; dat["cat"+suf]=classify(mn,mx); return dat
for p,s in[("abi1","1"),("abi2","2"),("abim","m"),("abip","p"),("abi_brfix","brfix"),("abi_anfix","anfix"),
           ("abi_maxank","maxank"),("abi_maxabi","maxabi"),("abi_meanabi","meanabi"),("abi_debias","debias")]:
    df=addcat(df,p,s)
# mean-of-legs person ABI (no min selection)
for p,s in[("abi1","1"),("abim","m")]:
    v=df[[f"{p}_L",f"{p}_R"]].mean(axis=1,skipna=False).values
    df["legmean"+s]=v; df["catlegmean"+s]=classify(v,v)

# ---------- survey machinery (Taylor, strata SDMVSTRA 1-43 pooled-unique, PSU nested) ----------
def psu_meat(scores,strata,psu):
    """scores n x k linearized/score contributions; returns meat matrix and df."""
    k=scores.shape[1]; meat=np.zeros((k,k)); npsu=0; nstra=0
    key=pd.DataFrame({"h":strata,"i":psu})
    for h,g in key.groupby("h").groups.items():
        idx=np.array(list(g)); ps=np.unique(psu[idx]); nstra+=1; npsu+=len(ps)
        if len(ps)<2: continue
        tots=np.array([scores[idx[psu[idx]==p]].sum(axis=0) for p in ps])
        cen=tots-tots.mean(axis=0)
        meat+=len(ps)/(len(ps)-1)*(cen.T@cen)
    return meat,npsu-nstra
def domain_ratio(dat,y,domain):
    """weighted mean of y over domain (bool array over dat), Taylor SE, t CI."""
    w=dat.wt6.values.astype(float); dom=domain.astype(float); yy=np.where(np.isfinite(y),y,0.0)
    W=np.sum(w*dom); R=np.sum(w*dom*yy)/W
    lin=w*dom*(yy-R)/W
    meat,dof=psu_meat(lin[:,None],dat.SDMVSTRA.values,dat.SDMVPSU.values)
    se=float(np.sqrt(meat[0,0])); t=stats.t.ppf(0.975,dof)
    return {"est":float(R),"se":se,"ci95":[float(R-t*se),float(R+t*se)],"df":int(dof),
            "n_domain":int(dom.sum()),"p_vs0":float(2*stats.t.sf(abs(R/se),dof)) if se>0 else None}
def survey_wls(dat,y,X,names):
    m=np.isfinite(y)&np.all(np.isfinite(X),axis=1)
    d=dat[m]; y,X=y[m],X[m]; w=d.wt6.values.astype(float)
    XtWX=X.T@(X*w[:,None]); bread=np.linalg.pinv(XtWX)
    beta=bread@(X.T@(w*y)); r=y-X@beta
    scores=X*(w*r)[:,None]
    meat,dof=psu_meat(scores,d.SDMVSTRA.values,d.SDMVPSU.values)
    cov=bread@meat@bread; se=np.sqrt(np.diag(cov)); t=stats.t.ppf(0.975,dof)
    return {"n":int(len(y)),"df":int(dof),**{names[i]:{"beta":float(beta[i]),"se":float(se[i]),
      "ci95":[float(beta[i]-t*se[i]),float(beta[i]+t*se[i])],
      "p":float(2*stats.t.sf(abs(beta[i]/se[i]),dof))} for i in range(len(names))}}

out={}
dup_mask=(df.RIDAGEYR.between(40,59)&df.cat1.notna()&df.catm.notna()).values
dup=df[dup_mask].copy(); dup["reclass"]=(dup.cat1!=dup.catm).astype(float)
out["n_dup"]=int(len(dup))

# ---------- 1. survey SEs headline ----------
H={}
H["reclass_overall_pct"]={k:(v*100 if k in("est","se") else [x*100 for x in v] if k=="ci95" else v)
    for k,v in domain_ratio(df,(df.cat1!=df.catm).astype(float).values,dup_mask).items()}
pb=(dup_mask&(df.cat1.isin(["PAD","borderline"])).values)
H["reclass_among_single_PADbord_pct"]={k:(v*100 if k in("est","se") else [x*100 for x in v] if k=="ci95" else v)
    for k,v in domain_ratio(df,(df.cat1!=df.catm).astype(float).values,pb).items()}
for c in CATS:
    for lab,col in[("single","cat1"),("mean","catm")]:
        r=domain_ratio(df,(df[col]==c).astype(float).values,dup_mask)
        H[f"prev_{lab}_{c}_wpct"]={"est":100*r["est"],"se":100*r["se"],"ci95":[100*x for x in r["ci95"]],"df":r["df"]}
    # paired difference single-mean via domain ratio of diff
    r=domain_ratio(df,((df.cat1==c).astype(float)-(df.catm==c).astype(float)).values,dup_mask)
    H[f"prev_diff_single_minus_mean_{c}_pp"]={"est":100*r["est"],"se":100*r["se"],"ci95":[100*x for x in r["ci95"]],"p":r["p_vs0"],"df":r["df"]}
r=domain_ratio(df,((df.cat1.isin(["PAD","borderline"])).astype(float)-(df.catm.isin(["PAD","borderline"])).astype(float)).values,dup_mask)
H["prev_diff_PADbord_pp"]={"est":100*r["est"],"se":100*r["se"],"ci95":[100*x for x in r["ci95"]],"p":r["p_vs0"]}
# brachial bias survey
for lab,y in[("brach1_minus_brach2_mmHg",(df.LEXBRP1-df.LEXBRP2).values),
             ("ankleL1_minus_2",(df.LEXLPTS1-df.LEXLPTS2).values),("ankleR1_minus_2",(df.LEXRPTS1-df.LEXRPTS2).values),
             ("minABI_mean_minus_single",(df.minm-df.min1).values)]:
    H[lab]=domain_ratio(df,y,dup_mask&np.isfinite(y))
out["1_survey_headline"]=H

# ---------- 2. decomposition ----------
Dec={}
for lab,suf in[("reading1","1"),("reading2","2"),("mean","m"),("brachfix_ankle1_brmean","brfix"),
                ("ankfix_ankmean_brach1","anfix"),("maxankle","maxank"),("maxabi","maxabi"),
                ("meanabi","meanabi"),("debias_brach_minus1.83","debias")]:
    c=dup["cat"+suf]
    Dec[lab]={"prev_pct":{x:100*float((c==x).mean()) for x in CATS},
              "prev_wpct":{x:100*float(np.average((c==x).astype(float),weights=dup.wt6)) for x in CATS},
              "reclass_vs_mean_pct":100*float((c!=dup.catm).mean()),
              "reclass_vs_reading1_pct":100*float((c!=dup.cat1).mean())}
# sequential attribution of PAD excess: r1 -> brfix -> mean ; r1 -> anfix -> mean ; r1 -> debias
def padprev(suf): return 100*float((dup["cat"+suf]=="PAD").mean())
def pbprev(suf): return 100*float(dup["cat"+suf].isin(["PAD","borderline"]).mean())
Dec["attribution"]={
 "PAD_excess_r1_minus_mean_pp":padprev("1")-padprev("m"),
 "PAD_after_brachfix_pp":padprev("brfix"),"share_excess_removed_by_brachfix":(padprev("1")-padprev("brfix"))/(padprev("1")-padprev("m")),
 "PAD_after_ankfix_pp":padprev("anfix"),"share_removed_by_ankfix":(padprev("1")-padprev("anfix"))/(padprev("1")-padprev("m")),
 "PAD_after_debias_pp":padprev("debias"),"share_removed_by_mean_bias_only":(padprev("1")-padprev("debias"))/(padprev("1")-padprev("m")),
 "PAD_reading2_pp":padprev("2"),
 "PADbord_excess_pp":pbprev("1")-pbprev("m"),"PADbord_r2":pbprev("2"),"PADbord_brfix":pbprev("brfix"),
 "PADbord_anfix":pbprev("anfix"),"PADbord_debias":pbprev("debias"),"PADbord_mean":pbprev("m"),"PADbord_r1":pbprev("1")}
# leg-level (no min-leg): pool legs
legs=[]
for s in["L","R"]:
    t=pd.DataFrame({"abi1":dup[f"abi1_{s}"].values,"abi2":dup[f"abi2_{s}"].values,"abim":dup[f"abim_{s}"].values,"leg":s})
    legs.append(t)
legs=pd.concat(legs,ignore_index=True).dropna()
for col in["abi1","abi2","abim"]: legs["cat_"+col]=classify(legs[col].values,legs[col].values)
Dec["leg_level"]={"n_legs":int(len(legs)),
  "prev_pct":{lab:{x:100*float((legs["cat_"+col]==x).mean()) for x in CATS} for lab,col in[("r1","abi1"),("r2","abi2"),("mean","abim")]},
  "reclass_r1_vs_mean_pct":100*float((legs.cat_abi1!=legs.cat_abim).mean()),
  "reclass_r2_vs_mean_pct":100*float((legs.cat_abi2!=legs.cat_abim).mean()),
  "reclass_among_r1_PADbord_pct":100*float((legs.loc[legs.cat_abi1.isin(["PAD","borderline"]),"cat_abi1"]!=legs.loc[legs.cat_abi1.isin(["PAD","borderline"]),"cat_abim"]).mean()),
  "mean_abi_mean_minus_r1":float((legs.abim-legs.abi1).mean()),"sd_abi_mean_minus_r1":float((legs.abim-legs.abi1).std())}
# min-leg vs alternatives person-level
Dec["selection"]={
 "minleg_reclass_pct":100*float((dup.cat1!=dup.catm).mean()),
 "legmean_reclass_pct":100*float((dup.catlegmean1!=dup.catlegmeanm).mean()),
 "legmean_PAD_r1_pct":100*float((dup.catlegmean1=="PAD").mean()),"legmean_PAD_mean_pct":100*float((dup.catlegmeanm=="PAD").mean()),
 "leftleg_only_reclass_pct":100*float((classify(dup.abi1_L.values,dup.abi1_L.values)!=classify(dup.abim_L.values,dup.abim_L.values)).mean()),
 "rightleg_only_reclass_pct":100*float((classify(dup.abi1_R.values,dup.abi1_R.values)!=classify(dup.abim_R.values,dup.abim_R.values)).mean()),
 "minABI_delta_mean_minus_r1_mean":float((dup.minm-dup.min1).mean()),"minABI_delta_sd":float((dup.minm-dup.min1).std()),
 "legmeanABI_delta_mean":float((dup.legmeanm-dup.legmean1).mean()),
 "E_delta_given_r1_PADbord":float((dup.loc[dup.cat1.isin(["PAD","borderline"]),"minm"]-dup.loc[dup.cat1.isin(["PAD","borderline"]),"min1"]).mean()),
 "E_delta_given_r1_normal":float((dup.loc[dup.cat1=="normal","minm"]-dup.loc[dup.cat1=="normal","min1"]).mean()),
 "which_leg_is_min_r1_L_pct":100*float((dup.abi1_L<=dup.abi1_R).mean()),
 "min_leg_switches_r1_to_mean_pct":100*float(((dup.abi1_L<=dup.abi1_R)!=(dup.abim_L<=dup.abim_R)).mean())}
# noise variances: brachial vs ankle contributions to ABI diff variance (delta method, leg L)
v={}
for s in["L","R"]:
    db=(dup.LEXBRP1-dup.LEXBRP2); da=(dup[f"LEX{s}PTS1"]-dup[f"LEX{s}PTS2"])
    abi=dup[f"abim_{s}"]; br=brm.loc[dup.index]
    # abi1-abi2 approx da/br - abi*db/br
    comp_a=da/br; comp_b=-abi*db/br
    v[s]={"var_abi_diff":float((dup[f"abi1_{s}"]-dup[f"abi2_{s}"]).var()),
          "var_ankle_component":float(comp_a.var()),"var_brach_component":float(comp_b.var()),
          "cov_components":float(np.cov(comp_a.dropna(),comp_b.loc[comp_a.dropna().index])[0,1]),
          "sd_brach_diff":float(db.std()),"sd_ankle_diff":float(da.std()),
          "corr_brach_ankle_diff":float(np.corrcoef(db,da)[0,1])}
Dec["variance_components"]=v
out["2_decomposition"]=Dec

# ---------- 3. age gradient 40-59 ----------
bands=[]
for lo in range(40,60,5):
    s=dup[dup.RIDAGEYR.between(lo,lo+4)]
    dleg=np.concatenate([(s.abi1_L-s.abi2_L).values,(s.abi1_R-s.abi2_R).values]); dleg=dleg[np.isfinite(dleg)]
    pb_s=s[s.cat1.isin(["PAD","borderline"])]
    bands.append({"band":f"{lo}-{lo+4}","n":int(len(s)),
      "within_person_abi_sd":float(np.std(dleg,ddof=1)/np.sqrt(2)),"mean_abs_abi_diff":float(np.mean(np.abs(dleg))),
      "brach1_minus_2":float((s.LEXBRP1-s.LEXBRP2).mean()),"ankle1_minus_2_L":float((s.LEXLPTS1-s.LEXLPTS2).mean()),
      "reclass_pct":100*float(s.reclass.mean()),
      "reclass_PADbord_pct":100*float(pb_s.reclass.mean()) if len(pb_s) else None,"n_PADbord_r1":int(len(pb_s)),
      "PAD_r1_pct":100*float((s.cat1=="PAD").mean()),"PAD_mean_pct":100*float((s.catm=="PAD").mean()),
      "PADbord_r1_pct":100*float(s.cat1.isin(["PAD","borderline"]).mean()),
      "minABI_r1_sd":float(s.min1.std()),"minABI_mean_sd":float(s.minm.std())})
# trend regressions survey WLS on dup domain
trend={}
age=dup.RIDAGEYR.values.astype(float)
X=np.column_stack([np.ones(len(dup)),age-50,(dup.female.values),
                   (dup.cycle.values==2001).astype(float),(dup.cycle.values==2003).astype(float)])
names=["const","age_per_yr","female","cyc2001","cyc2003"]
absdiff=np.nanmean(np.column_stack([np.abs(dup.abi1_L-dup.abi2_L),np.abs(dup.abi1_R-dup.abi2_R)]),axis=1)
for lab,y in[("abs_abi_diff",absdiff),("sq_abi_diff_L",(dup.abi1_L-dup.abi2_L).values**2),
             ("brach1_minus_2",(dup.LEXBRP1-dup.LEXBRP2).values),
             ("reclass",dup.reclass.values),
             ("minABI_mean_minus_r1",(dup.minm-dup.min1).values)]:
    trend[lab]=survey_wls(dup,y,X,names)
out["3_age_gradient"]={"bands":bands,"trend_survey_wls":trend}

# ---------- 4. RD months ----------
def rd(cutoff,bw,label):
    s=df[df.RIDAGEEX.between(cutoff-bw,cutoff+bw-1)&df.catp.notna()].copy()
    x=(s.RIDAGEEX.values-cutoff)/12.0; post=(s.RIDAGEEX.values>=cutoff).astype(float)
    X=np.column_stack([np.ones(len(s)),post,x,x*post,(s.cycle.values==2001).astype(float),(s.cycle.values==2003).astype(float)])
    names=["const","jump","age_slope_below","slope_change","cyc2001","cyc2003"]
    res={"n":int(len(s)),"n_below":int((post==0).sum()),"n_above":int((post==1).sum())}
    outcomes={"PAD":(s.catp=="PAD").astype(float).values,"borderline":(s.catp=="borderline").astype(float).values,
      "PADbord":s.catp.isin(["PAD","borderline"]).astype(float).values,"high":(s.catp=="high").astype(float).values,
      "minABI":s.minp.values}
    # variance: sq resid from minABI model (same X), then WLS
    w=s.wt6.values; b=np.linalg.pinv(X.T@(X*w[:,None]))@(X.T@(w*s.minp.values)); resid=s.minp.values-X@b
    outcomes["sq_resid_minABI"]=resid**2; outcomes["abs_resid_minABI"]=np.abs(resid)
    for k,y in outcomes.items():
        r=survey_wls(s,y,X,names)["jump"]
        if k in("PAD","borderline","PADbord","high"):
            r={"jump_pp":100*r["beta"],"se_pp":100*r["se"],"ci95_pp":[100*z for z in r["ci95"]],"p":r["p"]}
        res[k]=r
    # raw means either side (weighted)
    for k in["PAD","borderline","PADbord"]:
        y=outcomes[k]; res[k+"_raw_wmean_below_pct"]=100*float(np.average(y[post==0],weights=w[post==0]))
        res[k+"_raw_wmean_above_pct"]=100*float(np.average(y[post==1],weights=w[post==1]))
    res["minABI_sd_below"]=float(s.loc[post==0,"minp"].std()); res["minABI_sd_above"]=float(s.loc[post==1,"minp"].std())
    return res
RD={}
for bw in[36,60]:
    RD[f"cut720_bw{bw}"]=rd(720,bw,"60")
    RD[f"placebo600_bw{bw}"]=rd(600,bw,"50")
    RD[f"placebo840_bw{bw}"]=rd(840,bw,"70")
# also years-based 55-65 / 50-70 survey-weighted for comparability with the first version
def rd_years(lo,hi):
    s=df[df.RIDAGEYR.between(lo,hi)&df.catp.notna()].copy()
    x=s.RIDAGEYR.values-60; post=(s.RIDAGEYR.values>=60).astype(float)
    X=np.column_stack([np.ones(len(s)),post,x,x*post,(s.cycle.values==2001).astype(float),(s.cycle.values==2003).astype(float)])
    names=["const","jump","slope_below","slope_change","cyc2001","cyc2003"]; res={"n":int(len(s))}
    for k,y in[("PAD",(s.catp=="PAD").astype(float).values),("borderline",(s.catp=="borderline").astype(float).values),
               ("PADbord",s.catp.isin(["PAD","borderline"]).astype(float).values),("minABI",s.minp.values)]:
        r=survey_wls(s,y,X,names)["jump"]
        res[k]={"jump_pp":100*r["beta"],"se_pp":100*r["se"],"ci95_pp":[100*z for z in r["ci95"]],"p":r["p"]} if k!="minABI" else r
    return res
RD["years_55_65_survey"]=rd_years(55,65); RD["years_50_70_survey"]=rd_years(50,70)
out["4_RD"]=RD

# ---------- 5. mortality ----------
def cox(dat,time,event,X,names,weights=None):
    """Breslow Cox, Newton; Lin-Wei robust sandwich clustered by PSU/strata if weights given else model SE + robust."""
    m=np.isfinite(time)&np.isfinite(event)&np.all(np.isfinite(X),axis=1)&(time>0)
    d=dat[m]; t,e,X=time[m],event[m],X[m]
    w=np.ones(len(t)) if weights is None else weights[m].astype(float)
    w=w/np.mean(w)
    beta=np.zeros(X.shape[1])
    order=np.argsort(-t); ts,es,Xs,ws=t[order],e[order],X[order],w[order]
    for it in range(50):
        xb=Xs@beta; ex=np.exp(xb)*ws
        S0=np.cumsum(ex); S1=np.cumsum(Xs*ex[:,None],axis=0)
        # risk set for event at position i = all with t>=t_i : in desc order, prefix up to last index with same t
        # build index of last position for each distinct time
        grad=np.zeros_like(beta); hess=np.zeros((len(beta),len(beta)))
        # group by time
        uniq,starts=np.unique(ts,return_index=True)
        # S0 at risk set = cumsum up to end of group; compute via searchsorted on -ts
        ends=np.searchsorted(-ts,-uniq,side="right")-1
        for ui,u in enumerate(uniq):
            if es[ts==u].sum()==0: continue
            j=ends[ui]; s0=S0[j]; xbar=S1[j]/s0
            ev=(ts==u)&(es==1)
            grad+=np.sum(ws[ev,None]*(Xs[ev]-xbar),axis=0)
            S2=(Xs[:j+1]*ex[:j+1,None]).T@Xs[:j+1]
            hess-=np.sum(ws[ev])*(S2/s0-np.outer(xbar,xbar))
        step=np.linalg.pinv(hess)@grad; beta=beta-step
        if np.max(np.abs(step))<1e-9: break
    cov_model=np.linalg.pinv(-hess)
    # score residuals (Lin-Wei): U_i = w_i[ d_i(x_i-xbar(t_i)) - exp(xb_i) * sum_{event times u<=t_i} dN(u) w? ]
    # weighted version: U_i = w_i*d_i*(x_i-xbar) - w_i*exp(xb_i)*sum_{u<=t_i} (sum_{events at u} w_j)/S0(u) * (x_i - xbar(u))
    xb=X@beta; ex=np.exp(xb)
    U=np.zeros_like(X)
    for u in np.unique(t[e==1]):
        risk=t>=u; s0=np.sum(w[risk]*ex[risk]); xbar=np.sum((w[risk]*ex[risk])[:,None]*X[risk],axis=0)/s0
        ev=(t==u)&(e==1); dW=np.sum(w[ev])
        U[ev]+=w[ev,None]*(X[ev]-xbar)
        U[risk]-=(w[risk]*ex[risk]*dW/s0)[:,None]*(X[risk]-xbar)
    meat,dof=psu_meat(U,d.SDMVSTRA.values,d.SDMVPSU.values)
    cov_rob=cov_model@meat@cov_model
    se=np.sqrt(np.diag(cov_rob)); tt=stats.t.ppf(0.975,dof)
    return {"n":int(len(t)),"events":int(e.sum()),"df":int(dof),
      **{names[i]:{"HR":float(np.exp(beta[i])),"beta":float(beta[i]),"se_robust":float(se[i]),
        "ci95_HR":[float(np.exp(beta[i]-tt*se[i])),float(np.exp(beta[i]+tt*se[i]))],
        "p":float(2*stats.t.sf(abs(beta[i]/se[i]),dof))} for i in range(len(names))}},beta
def harrell_c(time,event,risk):
    m=np.isfinite(time)&np.isfinite(event)&np.isfinite(risk); t,e,r=time[m],event[m],risk[m]
    conc=disc=tie=0.0
    ev_idx=np.where(e==1)[0]
    for i in ev_idx:
        later=t>t[i]
        conc+=np.sum(r[later]<r[i]); disc+=np.sum(r[later]>r[i]); tie+=np.sum(r[later]==r[i])
    return float((conc+0.5*tie)/(conc+disc+tie)) if conc+disc+tie>0 else None
if MORT_AVAILABLE:
    Mort={}
    elig=df.ELIGSTAT==1
    dupM=dup[elig.loc[dup.index]].copy()
    Mort["dup_eligible_n"]=int(len(dupM)); Mort["dup_deaths"]=int(dupM.MORTSTAT.sum())
    Mort["dup_cvd_deaths"]=int(((dupM.MORTSTAT==1)&dupM.UCOD.isin([1,5])).sum())
    for lab,mask in[("PAD_single",dupM.cat1=="PAD"),("PAD_mean",dupM.catm=="PAD"),
                    ("PADbord_single",dupM.cat1.isin(["PAD","borderline"])),("PADbord_mean",dupM.catm.isin(["PAD","borderline"])),
                    ("single_PADbord_reclass_down",dupM.cat1.isin(["PAD","borderline"])&~dupM.catm.isin(["PAD","borderline"])),
                    ("mean_PADbord_only",~dupM.cat1.isin(["PAD","borderline"])&dupM.catm.isin(["PAD","borderline"]))]:
        s=dupM[mask]; Mort[lab]={"n":int(len(s)),"deaths":int(s.MORTSTAT.sum()),
          "cvd_deaths":int(((s.MORTSTAT==1)&s.UCOD.isin([1,5])).sum()),
          "crude_mort_pct":100*float(s.MORTSTAT.mean()) if len(s) else None,
          "median_followup_mo":float(s.PERMTH_EXM.median()) if len(s) else None}
    def mort_models(dat,cat_single,cat_mean,min_single,min_mean,label):
        res={}
        base=np.column_stack([(dat.RIDAGEYR.values-50)/10,dat.female.values,
            (dat.RIDRETH1.values==4).astype(float),(dat.RIDRETH1.values==1).astype(float),
            (dat.cycle.values==2001).astype(float),(dat.cycle.values==2003).astype(float)])
        bnames=["age10","female","NHB","MexAm","cyc2001","cyc2003"]
        for outcome,ev in[("allcause",dat.MORTSTAT.values.astype(float)),
                          ("cvd",((dat.MORTSTAT==1)&dat.UCOD.isin([1,5])).astype(float).values)]:
            for expname,expo in[("PAD_single",(cat_single=="PAD").astype(float)),
                                ("PAD_mean",(cat_mean=="PAD").astype(float)),
                                ("PADbord_single",np.isin(cat_single,["PAD","borderline"]).astype(float)),
                                ("PADbord_mean",np.isin(cat_mean,["PAD","borderline"]).astype(float)),
                                ("minABI_single_per_minus0.1",-min_single/0.1),
                                ("minABI_mean_per_minus0.1",-min_mean/0.1)]:
                X=np.column_stack([expo,base])
                r,beta=cox(dat,dat.PERMTH_EXM.values.astype(float),ev,X,[expname]+bnames,weights=dat.wt6.values)
                res[f"{outcome}_{expname}"]={"n":r["n"],"events":r["events"],**r[expname]}
            # C-statistic: base vs base+PAD single vs base+PAD mean (in-sample, unweighted risk score)
            risks={}
            for expname,expo in[("base",None),("base+PAD_single",(cat_single=="PAD").astype(float)),
                                ("base+PAD_mean",(cat_mean=="PAD").astype(float)),
                                ("base+minABI_single",-min_single/0.1),("base+minABI_mean",-min_mean/0.1)]:
                X=base if expo is None else np.column_stack([expo,base])
                nm=bnames if expo is None else [expname]+bnames
                r,beta=cox(dat,dat.PERMTH_EXM.values.astype(float),ev,X,nm,weights=dat.wt6.values)
                risks[expname]=harrell_c(dat.PERMTH_EXM.values.astype(float),ev,X@beta)
            res[f"{outcome}_C"]=risks
        # concordance groups HR (PADbord definition), all-cause
        if np.array_equal(cat_single,cat_mean):
            return res
        grp=np.full(len(dat),"neither",dtype=object)
        s_pb=np.isin(cat_single,["PAD","borderline"]); m_pb=np.isin(cat_mean,["PAD","borderline"])
        grp[s_pb&m_pb]="both_PADbord"; grp[s_pb&~m_pb]="single_only"; grp[~s_pb&m_pb]="mean_only"
        X=np.column_stack([(grp=="both_PADbord").astype(float),(grp=="single_only").astype(float),
                           (grp=="mean_only").astype(float),base])
        r,_=cox(dat,dat.PERMTH_EXM.values.astype(float),dat.MORTSTAT.values.astype(float),X,
                ["both_PADbord","single_only_reclass_down","mean_only"]+bnames,weights=dat.wt6.values)
        res["allcause_concordance_groups"]={k:r[k] for k in["both_PADbord","single_only_reclass_down","mean_only"]}
        res["group_counts"]={g:{"n":int((grp==g).sum()),"deaths":int(dat.MORTSTAT.values[grp==g].sum())} for g in np.unique(grp)}
        return res
    Mort["dup_40_59_models"]=mort_models(dupM,dupM.cat1.values,dupM.catm.values,dupM.min1.values,dupM.minm.values,"dup")
    old=df[(df.RIDAGEYR>=60)&df.catp.notna()&elig].copy()
    Mort["age60plus"]={"n":int(len(old)),"deaths":int(old.MORTSTAT.sum()),
      "PAD_n":int((old.catp=="PAD").sum()),"PAD_deaths":int(old.loc[old.catp=="PAD","MORTSTAT"].sum())}
    Mort["age60plus_models"]=mort_models(old,old.catp.values,old.catp.values,old.minp.values,old.minp.values,"old")
    out["5_mortality"]=Mort
else:
    Mort = {"status": "skipped_missing_manual_mortality_files",
            "missing_files": MISSING_MORT,
            "note": "Mortality results were NOT regenerated in this run. "
                    "Run code/download_nhanes.py (public CDC/NCHS URLs, no account; "
                    "manual fallback in DATA_PROVENANCE.md), "
                    "place them in <scratch>/data_cycle2/ (set OPENBIOLOGY_SCRATCH), and re-run for the full record."}
    print("WARNING: mortality section skipped - missing NCHS mortality files: "
          + ", ".join(MISSING_MORT))
    out["5_mortality"]=Mort

# ---------- 6. subgroups ----------
Sub={}
def subgroup(mask_series,label):
    s=dup[mask_series.loc[dup.index].fillna(False).astype(bool)]
    if len(s)<30: return {"n":int(len(s))}
    pb_s=s[s.cat1.isin(["PAD","borderline"])]
    dleg=np.concatenate([(s.abi1_L-s.abi2_L).values,(s.abi1_R-s.abi2_R).values]); dleg=dleg[np.isfinite(dleg)]
    return {"n":int(len(s)),"reclass_pct":100*float(s.reclass.mean()),
      "n_PADbord_r1":int(len(pb_s)),"reclass_PADbord_pct":100*float(pb_s.reclass.mean()) if len(pb_s) else None,
      "PAD_r1_pct":100*float((s.cat1=="PAD").mean()),"PAD_mean_pct":100*float((s.catm=="PAD").mean()),
      "PADbord_r1_pct":100*float(s.cat1.isin(["PAD","borderline"]).mean()),
      "PADbord_mean_pct":100*float(s.catm.isin(["PAD","borderline"]).mean()),
      "within_person_sd":float(np.std(dleg,ddof=1)/np.sqrt(2)),
      "brach1_minus_2":float((s.LEXBRP1-s.LEXBRP2).mean())}
Sub["diabetes_yes"]=subgroup(df.diabetes==1,"dm"); Sub["diabetes_no"]=subgroup(df.diabetes==0,"nodm")
Sub["ckd_yes"]=subgroup(df.ckd==1,"ckd"); Sub["ckd_no"]=subgroup(df.ckd==0,"nockd")
Sub["female"]=subgroup(df.female==1,"f"); Sub["male"]=subgroup(df.female==0,"m")
for code,lab in[(1,"MexicanAmerican"),(2,"OtherHispanic"),(3,"NHWhite"),(4,"NHBlack"),(5,"Other")]:
    Sub["race_"+lab]=subgroup(df.RIDRETH1==code,lab)
Sub["age50_59_diabetes"]=subgroup((df.diabetes==1)&df.RIDAGEYR.between(50,59),"x")
out["6_subgroups"]=Sub

_outname="results_cycle2.json" if MORT_AVAILABLE else "results_cycle2_no_mortality.json"
with open(os.path.join(OUT,_outname),"w") as f: json.dump(out,f,indent=1,default=str)
print("wrote results/"+_outname)
print(json.dumps(out,indent=1,default=str))
