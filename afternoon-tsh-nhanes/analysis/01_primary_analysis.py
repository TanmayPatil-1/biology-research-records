#!/usr/bin/env python3
"""Primary analysis: NHANES 2007-2012 exam session (morning/afternoon/evening) vs TSH.
pandas/numpy/scipy only.
Design-based SEs: Taylor linearization over masked strata/PSU (strata nested in cycle).
Adjusted models: weighted logistic via IRLS + survey sandwich (PSU score totals);
weighted linear model for log TSH / log FT4 with same sandwich.
Weights (primary, design-correct): 2007-08 THYROD was all age>=12 -> WTMEC2YR;
2009-10 & 2011-12 THYROD was 1/3 subsample -> WTSA2YR (in THYROD file).
6-yr weight = 2-yr weight / 3. Sensitivity: WTMEC2YR/3 for all cycles .
Variables verified from CDC codebooks (downloaded alongside data; see download_data.py):
 LBXTSH1 TSH uIU/mL (=mIU/L), LBXT4F free T4 ng/dL, LBXTPO anti-TPO IU/mL,
 PHDSESN 0=morning 1=afternoon 2=evening, PHAFSTHR/PHAFSTMN fasting,
 RIDAGEYR (topcoded 80), RIAGENDR 1=M 2=F, RIDRETH1 1=MexAm 2=OthHisp 3=NHW 4=NHB 5=Other,
 RIDEXMON 1=Nov-Apr 2=May-Oct, RIDEXPRG 1=pregnant 2=not 3=cannot ascertain (F 20-44 only),
 WTMEC2YR, SDMVSTRA, SDMVPSU, RXDDRUG generic drug name (past month).
FT4 normal: 0.6-1.6 ng/dL (CDC NHANES reference interval for this assay; Jain RB,
 Thyroid profile of reference US population NHANES 2007-2012; used in NHANES SCH papers).
 Codebook itself gives no reference range.
"""
import json, os, re, tempfile
import numpy as np
import pandas as pd
from scipy import stats
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent  # repository root
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
            or Path(tempfile.gettempdir()) / "afternoon-tsh-nhanes-scratch")
OUT = BASE / "results"
OUT.mkdir(exist_ok=True); DATA.mkdir(parents=True, exist_ok=True)
rng_note = []
CYCLES = [("E", "2007-08"), ("F", "2009-10"), ("G", "2011-12")]
THY_MED = re.compile(r"LEVOTHYROXINE|LIOTHYRONINE|THYROID DESICCATED|THYROID HORMONES|"
                     r"THYROID DRUGS|METHIMAZOLE|PROPYLTHIOURACIL", re.I)

# ---------- load & merge ----------
frames, flow = [], {}
for suf, lab in CYCLES:
    thy = pd.read_sas(DATA / f"THYROD_{suf}.xpt", format="xport")
    demo = pd.read_sas(DATA / f"DEMO_{suf}.xpt", format="xport")[
        ["SEQN","RIDAGEYR","RIAGENDR","RIDRETH1","RIDEXMON","RIDEXPRG",
         "WTMEC2YR","SDMVSTRA","SDMVPSU"]]
    fast = pd.read_sas(DATA / f"FASTQX_{suf}.xpt", format="xport")[
        ["SEQN","PHAFSTHR","PHAFSTMN","PHDSESN"]]
    rx = pd.read_sas(DATA / f"RXQ_RX_{suf}.xpt", format="xport")[["SEQN","RXDDRUG"]]
    rx["thy_med"] = rx["RXDDRUG"].fillna("").astype(str).str.contains(THY_MED).astype(int)
    rxflag = rx.groupby("SEQN")["thy_med"].max().rename("thy_med")
    df = thy.merge(demo, on="SEQN", how="left").merge(fast, on="SEQN", how="left") \
            .merge(rxflag, on="SEQN", how="left")
    df["cycle"] = lab
    df["thy_med"] = df["thy_med"].fillna(0)
    if "WTSA2YR" not in df: df["WTSA2YR"] = np.nan
    flow[lab] = {"thyrod_rows": int(len(thy))}
    frames.append(df)
d = pd.concat(frames, ignore_index=True)
flow["pooled_thyrod_rows"] = int(len(d))

d = d.rename(columns={"LBXTSH1":"tsh","LBXT4F":"ft4","LBXTPO":"tpo","PHDSESN":"session",
                      "RIDAGEYR":"age","RIAGENDR":"sex","RIDRETH1":"race","RIDEXMON":"season"})
d["session"] = d["session"].round()  # pandas XPORT reads SAS 0 as ~5e-79
d["psu_raw"] = d["SDMVPSU"].round()
for _c in ["WTMEC2YR","WTSA2YR"]: d.loc[d[_c] < 1e-3, _c] = np.nan  # SAS-zero artifact
d["fast_hrs"] = d["PHAFSTHR"] + d["PHAFSTMN"].fillna(0)/60.0
d["w6"] = np.where(d["cycle"]=="2007-08", d["WTMEC2YR"], d["WTSA2YR"]) / 3.0
d["w6_mec"] = d["WTMEC2YR"] / 3.0
d["stratum"] = d["cycle"] + "_" + d["SDMVSTRA"].astype(str)
d["psu"] = d["psu_raw"]

def step(name, mask):
    flow[name] = int(mask.sum()); return mask
m = step("age_ge18", d["age"] >= 18)
m &= step("tsh_ft4_session_nonmiss_cum", m & d["tsh"].notna() & d["ft4"].notna() & d["session"].isin([0,1,2]))
flow["pregnant_RIDEXPRG1_in_cum"] = int((m & (d["RIDEXPRG"]==1)).sum())
flow["preg_cannot_ascertain_RIDEXPRG3_in_cum"] = int((m & (d["RIDEXPRG"]==3)).sum())
m &= step("exclude_pregnant_cum", m & ~(d["RIDEXPRG"]==1))
flow["thyroid_med_users_in_cum"] = int((m & (d["thy_med"]==1)).sum())
m &= step("exclude_thyroid_meds_cum_FINAL", m & (d["thy_med"]==0))
flow["final_by_cycle"] = d.loc[m].groupby("cycle").size().astype(int).to_dict()
flow["final_by_session"] = d.loc[m].groupby("session").size().astype(int).to_dict()
flow["final_weight_missing_or_zero"] = int((m & ~(d["w6"]>0)).sum())
a = d.loc[m & (d["w6"]>0)].copy()
flow["analytic_n"] = int(len(a))
a["ft4_normal"] = a["ft4"].between(0.6, 1.6).astype(int)
for thr, nm in [(4.5,"sch45"),(5.6,"sch56")]:
    a[nm] = ((a["tsh"]>thr) & (a["ft4_normal"]==1)).astype(int)
a["sch10"] = ((a["tsh"]>=10) & (a["ft4_normal"]==1)).astype(int)
a["logtsh"] = np.log(a["tsh"]); a["logft4"] = np.log(a["ft4"])
a["tpo_pos9"] = (a["tpo"]>9).astype(float); a.loc[a["tpo"].isna(),"tpo_pos9"] = np.nan
a["female"] = (a["sex"]==2).astype(int)
SESS = {0:"morning",1:"afternoon",2:"evening"}

# ---------- design-based estimation ----------
def design_df(df):
    return df.groupby("stratum")["psu"].nunique().sum() - df["stratum"].nunique()

def var_of_total(z, stratum, psu):
    """Taylor variance of sum(z) under stratified PSU design (with-replacement)."""
    s = pd.DataFrame({"z":z,"h":stratum,"p":psu}).groupby(["h","p"])["z"].sum().reset_index()
    var = 0.0
    for _, g in s.groupby("h"):
        n = len(g)
        if n > 1: var += n/(n-1) * float(((g["z"]-g["z"].mean())**2).sum())
    return var

def wmean(df, y, domain=None, w="w6"):
    """Weighted mean of y in domain (bool Series/None=all) + Taylor SE/CI."""
    dom = np.ones(len(df), bool) if domain is None else np.asarray(domain, bool)
    ok = dom & df[y].notna().values & (df[w]>0).values
    sub = df.loc[ok]
    W = sub[w].sum(); mu = float((sub[w]*sub[y]).sum()/W)
    z = np.zeros(len(df))
    z[np.where(ok)[0]] = (sub[w]*(sub[y]-mu)/W).values
    se = float(np.sqrt(var_of_total(z, df["stratum"].values, df["psu"].values)))
    dfree = int(design_df(df)); tc = stats.t.ppf(0.975, dfree)
    return dict(n=int(ok.sum()), events=(float(sub[y].sum()) if set(sub[y].unique())<= {0,1,0.0,1.0} else None),
                est=mu, se=se, lo=mu-tc*se, hi=mu+tc*se, df=dfree)

def wmean_diff(df, y, dom1, dom0, w="w6"):
    """Difference of domain weighted means (dom1 - dom0) with joint linearization."""
    ests, zs = [], []
    for dom in (dom1, dom0):
        ok = np.asarray(dom,bool) & df[y].notna().values & (df[w]>0).values
        sub = df.loc[ok]; W = sub[w].sum(); mu = float((sub[w]*sub[y]).sum()/W)
        z = np.zeros(len(df)); z[np.where(ok)[0]] = (sub[w]*(sub[y]-mu)/W).values
        ests.append(mu); zs.append(z)
    diff = ests[0]-ests[1]
    se = float(np.sqrt(var_of_total(zs[0]-zs[1], df["stratum"].values, df["psu"].values)))
    dfree = int(design_df(df)); tc = stats.t.ppf(0.975, dfree)
    p = float(2*stats.t.sf(abs(diff/se), dfree)) if se>0 else np.nan
    return dict(est1=ests[0], est0=ests[1], diff=diff, se=se, lo=diff-tc*se, hi=diff+tc*se, p=p, df=dfree)

def gm(df, ylog, domain=None, w="w6"):
    r = wmean(df, ylog, domain, w)
    return dict(n=r["n"], gm=float(np.exp(r["est"])), lo=float(np.exp(r["lo"])),
                hi=float(np.exp(r["hi"])), se_log=r["se"])

# ---------- weighted logistic IRLS + survey sandwich / WLS ----------
def sandwich(df, X, u):
    """u: (n,k) score/residual contributions already incl. weights; returns meat."""
    S = pd.DataFrame(u); S["h"]=df["stratum"].values; S["p"]=df["psu"].values
    psu = S.groupby(["h","p"]).sum(numeric_only=True)
    meat = np.zeros((X.shape[1], X.shape[1]))
    for _, g in psu.groupby(level=0):
        n = len(g)
        if n > 1:
            c = (g.values - g.values.mean(0))
            meat += n/(n-1) * (c.T @ c)
    return meat

def wlogit(df, y, X, names):
    yv = df[y].values.astype(float); w = df["w6"].values.astype(float)
    beta = np.zeros(X.shape[1]); beta[0] = np.log(max(yv.mean(),1e-6)/(1-yv.mean()))
    for it in range(100):
        p = 1/(1+np.exp(-X@beta)); W = w*p*(1-p)
        H = (X*W[:,None]).T @ X; g = X.T @ (w*(yv-p))
        stepv = np.linalg.solve(H, g); beta += stepv
        if np.max(np.abs(stepv)) < 1e-10: break
    p = 1/(1+np.exp(-X@beta)); W = w*p*(1-p)
    Hinv = np.linalg.inv((X*W[:,None]).T @ X)
    u = X * (w*(yv-p))[:,None]
    cov = Hinv @ sandwich(df, X, u) @ Hinv
    dfree = int(design_df(df)); tc = stats.t.ppf(0.975, dfree)
    se = np.sqrt(np.diag(cov))
    out = {}
    for i, nm in enumerate(names):
        out[nm] = dict(beta=float(beta[i]), se=float(se[i]), OR=float(np.exp(beta[i])),
                       lo=float(np.exp(beta[i]-tc*se[i])), hi=float(np.exp(beta[i]+tc*se[i])),
                       p=float(2*stats.t.sf(abs(beta[i]/se[i]), dfree)))
    return out, beta, cov, dfree

def wls(df, y, X, names):
    yv = df[y].values.astype(float); w = df["w6"].values.astype(float)
    XtWX = (X*w[:,None]).T @ X; XtWXinv = np.linalg.inv(XtWX)
    beta = XtWXinv @ (X.T @ (w*yv)); resid = yv - X@beta
    u = X * (w*resid)[:,None]
    cov = XtWXinv @ sandwich(df, X, u) @ XtWXinv
    dfree = int(design_df(df)); tc = stats.t.ppf(0.975, dfree); se = np.sqrt(np.diag(cov))
    out = {nm: dict(beta=float(beta[i]), se=float(se[i]),
                    pct=float(100*(np.exp(beta[i])-1)),
                    lo_pct=float(100*(np.exp(beta[i]-tc*se[i])-1)),
                    hi_pct=float(100*(np.exp(beta[i]+tc*se[i])-1)),
                    p=float(2*stats.t.sf(abs(beta[i]/se[i]), dfree)))
           for i, nm in enumerate(names)}
    return out, beta, cov, dfree

def design_matrix(df, adjust="full"):
    cols = [np.ones(len(df)), (df["session"]==1).astype(float).values,
            (df["session"]==2).astype(float).values]
    names = ["intercept","afternoon_vs_morning","evening_vs_morning"]
    if adjust in ("demo","full"):
        age_c = (df["age"].values-50)/10.0
        cols += [age_c, age_c**2, df["female"].values.astype(float)]
        names += ["age10_c","age10_c2","female"]
        for r in [1,2,4,5]:  # ref NH White=3
            cols.append((df["race"]==r).astype(float).values); names.append(f"race{r}")
        cols.append((df["season"]==2).astype(float).values); names.append("season_MayOct")
        for c in ["2009-10","2011-12"]:
            cols.append((df["cycle"]==c).astype(float).values); names.append(f"cycle_{c}")
    if adjust == "full":
        cols.append(np.clip(df["fast_hrs"].values, 0, 24)); names.append("fast_hrs_clip24")
    return np.column_stack(cols), names

def contrast(beta, cov, i, j, dfree, exp=True):
    est = beta[i]-beta[j]; se = float(np.sqrt(cov[i,i]+cov[j,j]-2*cov[i,j]))
    tc = stats.t.ppf(0.975, dfree)
    r = dict(est=float(np.exp(est)) if exp else float(est), se_log=se,
             lo=float(np.exp(est-tc*se)) if exp else float(est-tc*se),
             hi=float(np.exp(est+tc*se)) if exp else float(est+tc*se),
             p=float(2*stats.t.sf(abs(est/se), dfree)))
    return r

# ---------- results ----------
R = {"flow": flow, "design_df": int(design_df(a)),
     "n_strata": int(a["stratum"].nunique()),
     "fast_hrs_raw_quantiles": {str(q): float(a["fast_hrs"].quantile(q)) for q in [0,.25,.5,.75,.9,.99,1]},
     "ft4_normal_pct_weighted": wmean(a, "ft4_normal"),
     "tsh_quantiles_unweighted": {str(q): float(a["tsh"].quantile(q)) for q in [.5,.9,.95,.975,.99]}}

R["by_session"] = {}
for s, lab in SESS.items():
    dom = a["session"]==s
    R["by_session"][lab] = dict(
        n=int(dom.sum()), tsh_gm=gm(a,"logtsh",dom), ft4_gm=gm(a,"logft4",dom),
        sch45=wmean(a,"sch45",dom), sch56=wmean(a,"sch56",dom), sch10=wmean(a,"sch10",dom),
        tsh_gt45_anyft4=wmean(a.assign(x=(a["tsh"]>4.5).astype(int)),"x",dom),
        tpo_pos9=wmean(a,"tpo_pos9",dom))

R["diffs"] = {}
for y in ["sch45","sch56","sch10"]:
    for s, lab in [(1,"afternoon-morn"),(2,"evening-morn")]:
        R["diffs"][f"{y} {lab} pp"] = {k:(v*100 if k in("est1","est0","diff","se","lo","hi") else v)
                                       for k,v in wmean_diff(a,y,a["session"]==s,a["session"]==0).items()}
    R["diffs"][f"{y} evening-afternoon pp"] = {k:(v*100 if k in("est1","est0","diff","se","lo","hi") else v)
                                               for k,v in wmean_diff(a,y,a["session"]==2,a["session"]==1).items()}
for y, nm in [("logtsh","TSH GM ratio"),("logft4","FT4 GM ratio")]:
    for s, lab in [(1,"afternoon/morn"),(2,"evening/morn")]:
        dd = wmean_diff(a,y,a["session"]==s,a["session"]==0)
        R["diffs"][f"{nm} {lab}"] = dict(ratio=float(np.exp(dd["diff"])),
            lo=float(np.exp(dd["lo"])), hi=float(np.exp(dd["hi"])), p=dd["p"])
    dd = wmean_diff(a,y,a["session"]==2,a["session"]==1)
    R["diffs"][f"{nm} evening/afternoon"] = dict(ratio=float(np.exp(dd["diff"])),
        lo=float(np.exp(dd["lo"])), hi=float(np.exp(dd["hi"])), p=dd["p"])

# sensitivity: task-specified WTMEC2YR/3 weights for headline
R["sensitivity_wmec_weights"] = {
    lab: dict(tsh_gm=gm(a,"logtsh",a["session"]==s,w="w6_mec"),
              sch45=wmean(a,"sch45",a["session"]==s,w="w6_mec")) for s,lab in SESS.items()}
# sensitivity: denominator restricted to FT4-normal
af = a[a["ft4_normal"]==1].copy()
R["sensitivity_ft4normal_denominator"] = {
    lab: wmean(af,"sch45",af["session"]==s) for s,lab in SESS.items()}

# balance table
bal_vars = {"age":"age","female":"female","fast_hrs":"fast_hrs"}
a["nhw"]=(a["race"]==3).astype(int); a["nhb"]=(a["race"]==4).astype(int)
a["hisp"]=(a["race"].isin([1,2])).astype(int); a["season_novapr"]=(a["season"]==1).astype(int)
a["age_ge70"]=(a["age"]>=70).astype(int)
for v in ["nhw","nhb","hisp","season_novapr","age_ge70"]: bal_vars[v]=v
R["balance"] = {lab: {v: wmean(a, v, a["session"]==s) for v in bal_vars} for s,lab in SESS.items()}
R["balance"]["cycle_mix_unweighted_pct"] = {
    lab: (a.loc[a["session"]==s,"cycle"].value_counts(normalize=True)*100).round(1).to_dict()
    for s,lab in SESS.items()}

# adjusted models (complete cases for covariates)
cc = a.dropna(subset=["age","sex","race","season","fast_hrs"]).copy()
R["model_n"] = int(len(cc)); R["model_events_sch45"] = int(cc["sch45"].sum())
R["logistic"] = {}
for outcome in ["sch45","sch56","sch10"]:
    R["logistic"][outcome] = {}
    for adj in ["none","demo","full"]:
        X, names = design_matrix(cc, adj)
        out, beta, cov, dfree = wlogit(cc, outcome, X, names)
        out["evening_vs_afternoon"] = contrast(beta, cov, 2, 1, dfree)
        R["logistic"][outcome][adj] = out
R["linear_log"] = {}
for y in ["logtsh","logft4"]:
    R["linear_log"][y] = {}
    for adj in ["none","demo","full"]:
        X, names = design_matrix(cc, adj)
        out, beta, cov, dfree = wls(cc, y, X, names)
        c = contrast(beta, cov, 2, 1, dfree)
        out["evening_vs_afternoon"] = dict(ratio=c["est"], lo=c["lo"], hi=c["hi"], p=c["p"],
                                           pct=100*(c["est"]-1))
        R["linear_log"][y][adj] = out

# age strata
R["age_strata"] = {}
for lab, lo, hi in [("<50",18,49),("50-69",50,69),(">=70",70,200)]:
    sub = a[(a["age"]>=lo)&(a["age"]<=hi)].copy()
    entry = {"n": int(len(sub)),
             "sch45_by_session": {SESS[s]: wmean(sub,"sch45",sub["session"]==s) for s in SESS},
             "tsh_gm_by_session": {SESS[s]: gm(sub,"logtsh",sub["session"]==s) for s in SESS}}
    scc = sub.dropna(subset=["age","sex","race","season","fast_hrs"]).copy()
    entry["events_sch45"] = int(scc["sch45"].sum())
    try:
        X, names = design_matrix(scc, "full")
        out, beta, cov, dfree = wlogit(scc, "sch45", X, names)
        entry["adj_OR"] = {k: out[k] for k in ["afternoon_vs_morning","evening_vs_morning"]}
        entry["adj_OR"]["evening_vs_afternoon"] = contrast(beta, cov, 2, 1, dfree)
    except Exception as e:
        entry["adj_OR_error"] = str(e)
    R["age_strata"][lab] = entry

# per-cycle headline (assay/session consistency check)
R["by_cycle_session"] = {}
for cyc in ["2007-08","2009-10","2011-12"]:
    sub = a[a["cycle"]==cyc].copy()
    R["by_cycle_session"][cyc] = {SESS[s]: dict(n=int((sub["session"]==s).sum()),
        tsh_gm=gm(sub,"logtsh",sub["session"]==s), sch45=wmean(sub,"sch45",sub["session"]==s))
        for s in SESS}

with open(OUT/"results_primary.json","w") as f: json.dump(R, f, indent=1, default=float)

# flat CSVs
rows=[]
for lab,v in R["by_session"].items():
    rows.append(dict(session=lab,n=v["n"],tsh_gm=v["tsh_gm"]["gm"],tsh_gm_lo=v["tsh_gm"]["lo"],
        tsh_gm_hi=v["tsh_gm"]["hi"],ft4_gm=v["ft4_gm"]["gm"],
        sch45_pct=100*v["sch45"]["est"],sch45_se_pp=100*v["sch45"]["se"],
        sch45_events=v["sch45"]["events"],
        sch56_pct=100*v["sch56"]["est"],sch10_pct=100*v["sch10"]["est"],
        sch10_events=v["sch10"]["events"],tpo_pos9_pct=100*v["tpo_pos9"]["est"]))
pd.DataFrame(rows).to_csv(OUT/"by_session.csv", index=False)
a.to_csv(DATA/"analytic_sample.csv.gz", index=False, compression="gzip")
print(json.dumps(R, indent=1, default=float))

# ---------- supplement: fasting collinearity checks ----------
# Morning session was instructed to fast: fast>=8h shares are 93.1/7.0/3.2%
# survey-weighted (91.6/7.7/4.1% unweighted), so linear fasting adjustment
# extrapolates. NOTE on naming: adjust="full" in this script means
# demographic + fasting hours only; the demographic + SES + health model
# lives in 02_robustness.py (models_sch45.all), and demographic +
# SES/health + fasting hours is models_sch45.all_fast there. Label every
# model by its exact adjustment set in write-ups. Checks that do not
# extrapolate:
S = {}
S["fast_ge8_share_unweighted"] = a.assign(f=(a["fast_hrs"]>=8).astype(int)) \
    .groupby("session")["f"].mean().round(4).to_dict()
nf = a[a["fast_hrs"] < 8].copy()   # non-fasting restricted sample
S["nonfasting_lt8h"] = {"n": int(len(nf)),
    "n_by_session": nf.groupby("session").size().astype(int).to_dict(),
    "sch45_by_session": {SESS[s]: wmean(nf,"sch45",nf["session"]==s) for s in SESS},
    "tsh_gm_by_session": {SESS[s]: gm(nf,"logtsh",nf["session"]==s) for s in SESS}}
for adj in ["none","demo","full"]:
    X, names = design_matrix(nf, adj)
    out, beta, cov, dfree = wlogit(nf, "sch45", X, names)
    S["nonfasting_lt8h"][f"logistic_{adj}"] = {
        k: out[k] for k in ["afternoon_vs_morning","evening_vs_morning"]}
    S["nonfasting_lt8h"][f"logistic_{adj}"]["evening_vs_afternoon"] = contrast(beta,cov,2,1,dfree)
# binned-fasting adjustment on full sample
Xb, namesb = design_matrix(cc, "demo")
fb = pd.cut(cc["fast_hrs"], [-1,2,4,6,9,12,100])
for cat in list(fb.cat.categories)[1:]:
    Xb = np.column_stack([Xb, (fb==cat).astype(float).values]); namesb.append(f"fastbin_{cat}")
out, beta, cov, dfree = wlogit(cc, "sch45", Xb, namesb)
S["logistic_sch45_demo_plus_fasting_bins"] = {k: out[k] for k in
    ["afternoon_vs_morning","evening_vs_morning"]}
S["logistic_sch45_demo_plus_fasting_bins"]["evening_vs_afternoon"] = contrast(beta,cov,2,1,dfree)
# age strata, demographic-adjusted (no fasting; fasting collinearity destabilizes strata)
S["age_strata_demo_adj_OR"] = {}
for lab, lo, hi in [("<50",18,49),("50-69",50,69),(">=70",70,200)]:
    scc = a[(a["age"]>=lo)&(a["age"]<=hi)].dropna(
        subset=["age","sex","race","season","fast_hrs"]).copy()
    X, names = design_matrix(scc, "demo")
    out, beta, cov, dfree = wlogit(scc, "sch45", X, names)
    S["age_strata_demo_adj_OR"][lab] = {k: out[k] for k in
        ["afternoon_vs_morning","evening_vs_morning"]}
    S["age_strata_demo_adj_OR"][lab]["evening_vs_afternoon"] = contrast(beta,cov,2,1,dfree)
R["supplement_fasting_checks"] = S
with open(OUT/"results_primary.json","w") as f: json.dump(R, f, indent=1, default=float)
print("\nSUPPLEMENT\n", json.dumps(S, indent=1, default=float))
