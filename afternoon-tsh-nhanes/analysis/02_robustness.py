#!/usr/bin/env python3
"""Robustness/deepening analyses: NHANES 2007-2012 session vs TSH/SCH.
Reuses the primary analytic sample (analytic_sample.csv.gz in scratch
outside this package, n=8,534;
produced by 01_primary_analysis.py) and merges
DEMO extra (education/PIR/marital), OCQ (work), BMX (BMI), SMQ (smoking),
DIQ (diabetes), HUQ (self-rated health) from the same scratch directory.
Survey methods identical to the primary analysis: Taylor linearization, strata nested in cycle,
weighted logistic IRLS + survey sandwich, WLS for log outcomes.
Variables (CDC codebooks downloaded alongside data; see download_data.py):
 DMDEDUC2 1<9th 2=9-11th 3=HS/GED 4=some college/AA 5=college+ (7/9=miss)
 INDFMPIR family income-to-poverty ratio (topcoded 5)
 OCD150 1=working 2=with job not at work 3=looking 4=not working
 OCQ380 main reason not working: 1 house/family 2 school 3 retired 4 unable-health
        5 layoff 6 disabled 7 other
 OCQ180 hours worked last week; BMXBMI; SMQ020 ever100cig 1/2; SMQ040 now smoke
        1=every day 2=some days 3=not at all; DIQ010 diabetes 1=yes 2=no 3=borderline
 HUQ010 self-rated health 1=excellent..5=poor
"""
import json, os, tempfile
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
OUT.mkdir(exist_ok=True)
rng = np.random.default_rng(20261229)

a = pd.read_csv(DATA / "analytic_sample.csv.gz")
print("analytic n", len(a), "sessions", a.session.value_counts().sort_index().to_dict())

# ---- merge extra covariates ----
CYC = [("E", "2007-08"), ("F", "2009-10"), ("G", "2011-12")]
frames = []
for suf, lab in CYC:
    demo = pd.read_sas(DATA / f"DEMO_{suf}.xpt", format="xport")[
        ["SEQN", "DMDEDUC2", "INDFMPIR", "DMDMARTL"]]
    ocq = pd.read_sas(DATA / f"OCQ_{suf}.xpt", format="xport")
    ocq = ocq[[c for c in ["SEQN", "OCD150", "OCQ180", "OCQ380"] if c in ocq.columns]]
    bmx = pd.read_sas(DATA / f"BMX_{suf}.xpt", format="xport")[["SEQN", "BMXBMI"]]
    smq = pd.read_sas(DATA / f"SMQ_{suf}.xpt", format="xport")[["SEQN", "SMQ020", "SMQ040"]]
    diq = pd.read_sas(DATA / f"DIQ_{suf}.xpt", format="xport")[["SEQN", "DIQ010"]]
    huq = pd.read_sas(DATA / f"HUQ_{suf}.xpt", format="xport")[["SEQN", "HUQ010"]]
    d = demo.merge(ocq, on="SEQN", how="left").merge(bmx, on="SEQN", how="left") \
            .merge(smq, on="SEQN", how="left").merge(diq, on="SEQN", how="left") \
            .merge(huq, on="SEQN", how="left")
    d["cycle"] = lab
    frames.append(d)
extra = pd.concat(frames, ignore_index=True)
a = a.merge(extra, on=["SEQN", "cycle"], how="left")
assert len(a) == 8534, len(a)

for c in ["DMDEDUC2", "DMDMARTL", "OCD150", "OCQ380", "SMQ020", "SMQ040", "DIQ010", "HUQ010"]:
    a[c] = a[c].round()
a.loc[~a.DMDEDUC2.isin([1, 2, 3, 4, 5]), "DMDEDUC2"] = np.nan
a.loc[a.INDFMPIR < 0.01, "INDFMPIR"] = np.nan  # SAS-zero artifact guard (PIR min ~0)
a["pir"] = a.INDFMPIR
a["college"] = np.where(a.DMDEDUC2.notna(), (a.DMDEDUC2 == 5).astype(float), np.nan)
a["hs_or_less"] = np.where(a.DMDEDUC2.notna(), (a.DMDEDUC2 <= 3).astype(float), np.nan)
a["employed"] = np.where(a.OCD150.isin([1, 2, 3, 4]), a.OCD150.isin([1, 2]).astype(float), np.nan)
a["looking"] = np.where(a.OCD150.isin([1, 2, 3, 4]), (a.OCD150 == 3).astype(float), np.nan)
# work status: 0 employed, 1 looking, 2 retired, 3 disabled/unable, 4 other not working
def work_status(r):
    if r.OCD150 in (1, 2): return 0
    if r.OCD150 == 3: return 1
    if r.OCD150 == 4:
        if r.OCQ380 == 3: return 2
        if r.OCQ380 in (4, 6): return 3
        return 4
    return np.nan
a["work_status"] = a.apply(work_status, axis=1)
a["bmi"] = a.BMXBMI.where(a.BMXBMI.between(10, 80))
a["obese"] = np.where(a.bmi.notna(), (a.bmi >= 30).astype(float), np.nan)
a["smoke_now"] = np.where(a.SMQ020 == 2, 0.0,
                  np.where(a.SMQ040.isin([1, 2]), 1.0,
                  np.where(a.SMQ040 == 3, 0.0, np.nan)))
a["smoke_former"] = np.where((a.SMQ020 == 1) & (a.SMQ040 == 3), 1.0,
                     np.where(a.smoke_now.notna(), 0.0, np.nan))
a["diabetes"] = np.where(a.DIQ010 == 1, 1.0, np.where(a.DIQ010.isin([2, 3]), 0.0, np.nan))
a["srh"] = a.HUQ010.where(a.HUQ010.isin([1, 2, 3, 4, 5]))
a["srh_fairpoor"] = np.where(a.srh.notna(), (a.srh >= 4).astype(float), np.nan)
a["married"] = np.where(a.DMDMARTL.isin([1, 2, 3, 4, 5, 6]), (a.DMDMARTL == 1).astype(float), np.nan)
# outcomes extra
a["overt_hypo"] = ((a.tsh > 4.5) & (a.ft4 < 0.6)).astype(int)
a["tsh_ge10_any"] = (a.tsh >= 10).astype(int)
a["subclin_hyper04"] = ((a.tsh < 0.4) & (a.ft4_normal == 1)).astype(int)
a["tsh_lt04"] = (a.tsh < 0.4).astype(int)
a["tsh_lt01"] = (a.tsh < 0.1).astype(int)
a["overt_hyper"] = ((a.tsh < 0.4) & (a.ft4 > 1.6)).astype(int)
a["tsh_gt25"] = (a.tsh > 2.5).astype(int)
a["logtt4"] = np.log(a.LBXTT4.where(a.LBXTT4 > 0))
a["logft3"] = np.log(a.LBXT3F.where(a.LBXT3F > 0))
a["logtpo"] = np.log1p(a.tpo.where(a.tpo >= 0))

# ---- survey machinery (copied/adapted from primary analysis) ----
def design_df(df):
    return int(df.groupby("stratum")["psu"].nunique().sum() - df["stratum"].nunique())

def var_of_total(z, stratum, psu):
    s = pd.DataFrame({"z": z, "h": stratum, "p": psu}).groupby(["h", "p"])["z"].sum().reset_index()
    var = 0.0
    for _, g in s.groupby("h"):
        n = len(g)
        if n > 1: var += n / (n - 1) * float(((g["z"] - g["z"].mean()) ** 2).sum())
    return var

def wmean(df, y, domain=None):
    dom = np.ones(len(df), bool) if domain is None else np.asarray(domain, bool)
    ok = dom & df[y].notna().values & (df["w6"] > 0).values
    sub = df.loc[ok]; W = sub["w6"].sum()
    mu = float((sub["w6"] * sub[y]).sum() / W)
    z = np.zeros(len(df)); z[np.where(ok)[0]] = (sub["w6"] * (sub[y] - mu) / W).values
    se = float(np.sqrt(var_of_total(z, df["stratum"].values, df["psu"].values)))
    dfree = design_df(df); tc = stats.t.ppf(0.975, dfree)
    return dict(n=int(ok.sum()), est=mu, se=se, lo=mu - tc * se, hi=mu + tc * se)

def wmean_diff(df, y, dom1, dom0):
    ests, zs = [], []
    for dom in (dom1, dom0):
        ok = np.asarray(dom, bool) & df[y].notna().values & (df["w6"] > 0).values
        sub = df.loc[ok]; W = sub["w6"].sum()
        mu = float((sub["w6"] * sub[y]).sum() / W)
        z = np.zeros(len(df)); z[np.where(ok)[0]] = (sub["w6"] * (sub[y] - mu) / W).values
        ests.append(mu); zs.append(z)
    diff = ests[0] - ests[1]
    se = float(np.sqrt(var_of_total(zs[0] - zs[1], df["stratum"].values, df["psu"].values)))
    dfree = design_df(df); tc = stats.t.ppf(0.975, dfree)
    return dict(est1=ests[0], est0=ests[1], diff=diff, se=se, lo=diff - tc * se,
                hi=diff + tc * se, p=float(2 * stats.t.sf(abs(diff / se), dfree)) if se > 0 else np.nan)

def sandwich(df, X, u):
    S = pd.DataFrame(u); S["h"] = df["stratum"].values; S["p"] = df["psu"].values
    psu = S.groupby(["h", "p"]).sum(numeric_only=True)
    meat = np.zeros((X.shape[1], X.shape[1]))
    for _, g in psu.groupby(level=0):
        n = len(g)
        if n > 1:
            c = g.values - g.values.mean(0); meat += n / (n - 1) * (c.T @ c)
    return meat

def fit(df, y, X, names, logistic=True):
    df = df.reset_index(drop=True)
    yv = df[y].values.astype(float); w = df["w6"].values.astype(float)
    if logistic:
        beta = np.zeros(X.shape[1]); beta[0] = np.log(max(yv.mean(), 1e-6) / (1 - yv.mean()))
        for _ in range(100):
            p = 1 / (1 + np.exp(-X @ beta)); W = w * p * (1 - p)
            H = (X * W[:, None]).T @ X; g = X.T @ (w * (yv - p))
            step = np.linalg.solve(H, g); beta += step
            if np.max(np.abs(step)) < 1e-10: break
        p = 1 / (1 + np.exp(-X @ beta)); W = w * p * (1 - p)
        bread = np.linalg.inv((X * W[:, None]).T @ X)
        u = X * (w * (yv - p))[:, None]
    else:
        XtWXinv = np.linalg.inv((X * w[:, None]).T @ X)
        beta = XtWXinv @ (X.T @ (w * yv)); resid = yv - X @ beta
        bread = XtWXinv; u = X * (w * resid)[:, None]
    cov = bread @ sandwich(df, X, u) @ bread
    dfree = max(design_df(df), 1); tc = stats.t.ppf(0.975, dfree)
    se = np.sqrt(np.diag(cov))
    out = {}
    for i, nm in enumerate(names):
        out[nm] = dict(beta=float(beta[i]), se=float(se[i]),
                       ratio=float(np.exp(beta[i])),
                       lo=float(np.exp(beta[i] - tc * se[i])), hi=float(np.exp(beta[i] + tc * se[i])),
                       p=float(2 * stats.t.sf(abs(beta[i] / se[i]), dfree)) if se[i] > 0 else np.nan)
    # evening vs afternoon contrast (cols 2 vs 1 by construction)
    est = beta[2] - beta[1]
    cse = float(np.sqrt(cov[2, 2] + cov[1, 1] - 2 * cov[1, 2]))
    out["evening_vs_afternoon"] = dict(beta=float(est), se=cse, ratio=float(np.exp(est)),
        lo=float(np.exp(est - tc * cse)), hi=float(np.exp(est + tc * cse)),
        p=float(2 * stats.t.sf(abs(est / cse), dfree)) if cse > 0 else np.nan)
    return dict(n=int(len(df)), events=int(yv.sum()) if logistic else None,
                design_df=int(dfree), terms=out)

def Xmat(df, spec):
    cols = [np.ones(len(df)), (df.session == 1).astype(float).values,
            (df.session == 2).astype(float).values]
    names = ["intercept", "afternoon_vs_morning", "evening_vs_morning"]
    if spec == "none":
        return np.column_stack(cols), names
    age_c = (df.age.values - 50) / 10.0
    cols += [age_c, age_c ** 2, df.female.values.astype(float)]
    names += ["age10_c", "age10_c2", "female"]
    for r in [1, 2, 4, 5]:
        cols.append((df.race == r).astype(float).values); names.append(f"race{r}")
    cols.append((df.season == 2).astype(float).values); names.append("season_MayOct")
    for c in ["2009-10", "2011-12"]:
        cols.append((df.cycle == c).astype(float).values); names.append(f"cycle_{c}")
    if spec in ("ses", "all", "all_fast"):
        for e in [1, 2, 4, 5]:  # ref HS=3
            cols.append((df.DMDEDUC2 == e).astype(float).values); names.append(f"educ{e}")
        cols.append(df.pir.values.astype(float)); names.append("pir")
        for ws in [1, 2, 3, 4]:  # ref employed=0
            cols.append((df.work_status == ws).astype(float).values); names.append(f"work{ws}")
        cols.append(df.married.values.astype(float)); names.append("married")
    if spec in ("health", "all", "all_fast"):
        cols.append(((df.bmi.values - 28) / 5.0)); names.append("bmi5_c")
        cols.append(df.smoke_now.values.astype(float)); names.append("smoke_now")
        cols.append(df.smoke_former.values.astype(float)); names.append("smoke_former")
        cols.append(df.diabetes.values.astype(float)); names.append("diabetes")
        for s in [2, 3, 4, 5]:  # ref excellent=1
            cols.append((df.srh == s).astype(float).values); names.append(f"srh{s}")
    if spec == "all_fast":
        cols.append(np.clip(df.fast_hrs.values, 0, 24)); names.append("fast_hrs_clip24")
    X = np.column_stack(cols)
    keep = [i for i in range(X.shape[1]) if i < 3 or np.std(X[:, i]) > 1e-12]
    return X[:, keep], [names[i] for i in keep]

SES_VARS = ["DMDEDUC2", "pir", "work_status", "married"]
HEALTH_VARS = ["bmi", "smoke_now", "smoke_former", "diabetes", "srh"]
def complete(df, spec):
    if spec == "none": return df
    v = []
    if spec in ("ses", "all", "all_fast"): v += SES_VARS
    if spec in ("health", "all", "all_fast"): v += HEALTH_VARS
    return df.dropna(subset=v) if v else df

def model(df, y, spec, logistic=True):
    d = complete(df, spec)
    X, names = Xmat(d, spec)
    return fit(d, y, X, names, logistic)

R = {}
SESS = {0: "morning", 1: "afternoon", 2: "evening"}

# ---- 2. balance ----
bal_vars = ["age", "female", "employed", "looking", "pir", "college", "hs_or_less",
            "married", "bmi", "obese", "smoke_now", "smoke_former", "diabetes",
            "srh", "srh_fairpoor", "fast_hrs"]
R["balance"] = {}
for v in bal_vars:
    R["balance"][v] = {SESS[s]: wmean(a, v, a.session == s) for s in SESS}
    R["balance"][v]["aft_minus_morn"] = wmean_diff(a, v, a.session == 1, a.session == 0)
    R["balance"][v]["eve_minus_aft"] = wmean_diff(a, v, a.session == 2, a.session == 1)
for ws, lab in [(0, "employed"), (1, "looking"), (2, "retired"), (3, "disabled_unable"), (4, "other_notworking")]:
    a[f"ws_{lab}"] = np.where(a.work_status.notna(), (a.work_status == ws).astype(float), np.nan)
    R["balance"][f"work_{lab}"] = {SESS[s]: wmean(a, f"ws_{lab}", a.session == s) for s in SESS}
R["missing_by_var"] = {v: int(a[v].isna().sum()) for v in
                       SES_VARS + HEALTH_VARS + ["OCD150", "tpo_pos9"]}

# ---- 2b. adjusted models SCH + logTSH, same-sample comparisons ----
R["models_sch45"] = {}
for spec in ["none", "demo", "ses", "health", "all", "all_fast"]:
    R["models_sch45"][spec] = model(a, "sch45", spec)
# demo refit on all-spec complete-case sample (isolates adjustment from sample change)
d_all = complete(a, "all")
R["models_sch45"]["demo_on_all_sample"] = model(d_all, "sch45", "demo")
R["models_sch45"]["none_on_all_sample"] = model(d_all, "sch45", "none")
R["models_logtsh"] = {spec: model(a, "logtsh", spec, logistic=False)
                      for spec in ["none", "demo", "ses", "all"]}

# ---- 3. anti-TPO ----
R["tpo_pos_by_session"] = {SESS[s]: wmean(a, "tpo_pos9", a.session == s) for s in SESS}
R["tpo_pos_adj"] = model(a.dropna(subset=["tpo_pos9"]), "tpo_pos9", "demo")
R["tpo_strata"] = {}
for lab, dom in [("tpo_pos", a.tpo_pos9 == 1), ("tpo_neg", a.tpo_pos9 == 0)]:
    sub = a[dom]
    R["tpo_strata"][lab] = dict(
        n=int(len(sub)), sch_events=int(sub.sch45.sum()),
        sch_by_session={SESS[s]: wmean(a, "sch45", dom & (a.session == s)) for s in SESS},
        sch_events_by_session={SESS[s]: int(sub[sub.session == s].sch45.sum()) for s in SESS},
        n_by_session={SESS[s]: int((sub.session == s).sum()) for s in SESS},
        tsh_gm_by_session={SESS[s]: float(np.exp(wmean(a, "logtsh", dom & (a.session == s))["est"])) for s in SESS},
        sch_model_demo=model(sub, "sch45", "demo"),
        sch_model_none=model(sub, "sch45", "none"),
        logtsh_model_demo=model(sub, "logtsh", "demo", logistic=False))
# interaction model: demo + tpo + session x tpo
d = a.dropna(subset=["tpo_pos9"]).copy()
X, names = Xmat(d, "demo")
inter = np.column_stack([d.tpo_pos9.values,
                         ((d.session == 1) * d.tpo_pos9).values,
                         ((d.session == 2) * d.tpo_pos9).values])
R["tpo_interaction_sch"] = fit(d, "sch45", np.hstack([X, inter]),
                               names + ["tpo_pos", "aft_x_tpo", "eve_x_tpo"])
R["tpo_interaction_logtsh"] = fit(d, "logtsh", np.hstack([X, inter]),
                                  names + ["tpo_pos", "aft_x_tpo", "eve_x_tpo"], logistic=False)

# ---- 4. distribution: weighted quantiles + PSU bootstrap; exceedance ----
def wquantile(vals, w, qs):
    o = np.argsort(vals); v, ww = vals[o], w[o]
    cw = np.cumsum(ww); cw = (cw - 0.5 * ww) / cw[-1]
    return np.interp(qs, cw, v)

QS = [0.5, 0.75, 0.9, 0.95, 0.975]
R["tsh_quantiles"] = {}
psu_keys = a.groupby(["stratum", "psu"]).ngroup()
a["_psu_id"] = psu_keys
strata_psus = a.groupby("stratum")["_psu_id"].unique().to_dict()
for s, lab in SESS.items():
    sub = a[a.session == s]
    point = wquantile(sub.tsh.values, sub.w6.values, QS)
    boots = []
    idx_by_psu = sub.groupby("_psu_id").indices
    # bootstrap over full design PSUs, domain = session
    all_psu = list(strata_psus.items())
    for _ in range(500):
        mult = {}
        for h, psus in all_psu:
            draw = rng.choice(psus, size=len(psus), replace=True)
            for p in draw: mult[p] = mult.get(p, 0) + 1
        m = sub["_psu_id"].map(mult).fillna(0).values.astype(float)
        if (m > 0).sum() < 50: continue
        boots.append(wquantile(sub.tsh.values, sub.w6.values * m, QS))
    boots = np.array(boots)
    R["tsh_quantiles"][lab] = {str(q): dict(est=float(point[i]),
        lo=float(np.percentile(boots[:, i], 2.5)), hi=float(np.percentile(boots[:, i], 97.5)))
        for i, q in enumerate(QS)}
R["exceedance"] = {}
for thr in [2.5, 3.0, 3.5, 4.0, 4.5, 5.6, 7.0, 10.0]:
    a["_x"] = ((a.tsh > thr) & (a.ft4_normal == 1)).astype(int)
    R["exceedance"][str(thr)] = {SESS[s]: wmean(a, "_x", a.session == s) for s in SESS}
    R["exceedance"][str(thr)]["events"] = {SESS[s]: int(a[(a.session == s)]._x.sum()) for s in SESS}

# subgroups logTSH + SCH
R["subgroups"] = {}
subs = {"age_lt50": a.age < 50, "age_50_69": a.age.between(50, 69), "age_ge70": a.age >= 70,
        "female": a.female == 1, "male": a.female == 0,
        "women_20_44": (a.female == 1) & a.age.between(20, 44),
        "men_20_44": (a.female == 0) & a.age.between(20, 44),
        "women_ge50": (a.female == 1) & (a.age >= 50)}
for lab, dom in subs.items():
    sub = a[dom]
    R["subgroups"][lab] = dict(
        n=int(len(sub)), n_by_session={SESS[s]: int((sub.session == s).sum()) for s in SESS},
        sch_by_session={SESS[s]: wmean(a, "sch45", dom & (a.session == s)) for s in SESS},
        sch_events_by_session={SESS[s]: int(sub[sub.session == s].sch45.sum()) for s in SESS},
        tsh_gt25_by_session={SESS[s]: wmean(a, "tsh_gt25", dom & (a.session == s)) for s in SESS},
        tsh_gm_by_session={SESS[s]: float(np.exp(wmean(a, "logtsh", dom & (a.session == s))["est"])) for s in SESS},
        tsh_mean_by_session={SESS[s]: wmean(a, "tsh", dom & (a.session == s)) for s in SESS},
        sch_model_demo=model(sub, "sch45", "demo") if sub.sch45.sum() >= 20 else None,
        logtsh_model_demo=model(sub, "logtsh", "demo", logistic=False))

# ---- 5. robustness ----
R["robustness"] = {}
def rob(lab, df, y="sch45", spec="demo"):
    R["robustness"][lab] = dict(
        n=int(len(df)), events=int(df[y].sum()),
        prev_by_session={SESS[s]: wmean(df.assign(_y=df[y]), "_y", df.session == s) for s in SESS},
        events_by_session={SESS[s]: int(df[df.session == s][y].sum()) for s in SESS},
        model=model(df, y, spec) if df[y].sum() >= 15 else None,
        model_none=model(df, y, "none") if df[y].sum() >= 15 else None)
rob("exclude_tpo_pos", a[a.tpo_pos9 == 0])
rob("exclude_diabetes", a[a.diabetes == 0])
rob("exclude_tpo_pos_and_diabetes", a[(a.tpo_pos9 == 0) & (a.diabetes == 0)])
rob("sch56_full", a, y="sch56")
rob("overt_hypo_tsh45_ft4low", a, y="overt_hypo")
rob("tsh_ge10_any_ft4", a, y="tsh_ge10_any")
rob("subclin_hyper_tsh_lt04_ft4nl", a, y="subclin_hyper04")
rob("tsh_lt04_any", a, y="tsh_lt04")
rob("tsh_lt01_any", a, y="tsh_lt01")
rob("overt_hyper", a, y="overt_hyper")
for cyc in ["2007-08", "2009-10", "2011-12"]:
    rob(f"cycle_{cyc}", a[a.cycle == cyc])
# fasting strata
a["fast_cat"] = pd.cut(a.fast_hrs, [-0.01, 4, 8, 100], labels=["lt4", "4to8", "ge8"])
R["fasting_strata"] = {}
for fc in ["lt4", "4to8", "ge8"]:
    dom = a.fast_cat == fc
    R["fasting_strata"][fc] = dict(
        n_by_session={SESS[s]: int((dom & (a.session == s)).sum()) for s in SESS},
        sch_by_session={SESS[s]: wmean(a, "sch45", dom & (a.session == s)) for s in SESS},
        events_by_session={SESS[s]: int(a[dom & (a.session == s)].sch45.sum()) for s in SESS})
rob("fast_lt8_only", a[a.fast_hrs < 8])
rob("fast_lt4_only", a[a.fast_hrs < 4])
# negative/positive control analytes log models
R["controls_log"] = {y: model(a.dropna(subset=[y]), y, "demo", logistic=False)
                     for y in ["logft4", "logtt4", "logft3", "logtpo"]}
R["controls_gm"] = {}
for y in ["logft4", "logtt4", "logft3"]:
    R["controls_gm"][y] = {SESS[s]: float(np.exp(wmean(a, y, a.session == s)["est"])) for s in SESS}

# ---- 6. population burden ----
tot_w = float(a.w6.sum())
sess_w = {SESS[s]: float(a[a.session == s].w6.sum()) for s in SESS}
p = {SESS[s]: wmean(a, "sch45", a.session == s) for s in SESS}
diff_ma = wmean_diff(a, "sch45", a.session == 0, a.session == 1)  # morn - aft
diff_ea = wmean_diff(a, "sch45", a.session == 2, a.session == 1)
R["burden"] = dict(
    represented_population_analytic_universe=tot_w,
    session_weighted_population=sess_w,
    session_weighted_share={k: v / tot_w for k, v in sess_w.items()},
    sch_prevalence=p,
    morn_minus_aft_pp={k: (v * 100 if k in ("est1", "est0", "diff", "se", "lo", "hi") else v)
                       for k, v in diff_ma.items()},
    eve_minus_aft_pp={k: (v * 100 if k in ("est1", "est0", "diff", "se", "lo", "hi") else v)
                      for k, v in diff_ea.items()},
    # afternoon attendees who would exceed threshold at morning prevalence
    excess_labels_among_afternoon_attendees=dict(
        est=diff_ma["diff"] * sess_w["afternoon"],
        lo=diff_ma["lo"] * sess_w["afternoon"], hi=diff_ma["hi"] * sess_w["afternoon"]),
    excess_labels_among_evening_vs_afternoon_rate=dict(
        est=diff_ea["diff"] * sess_w["evening"],
        lo=diff_ea["lo"] * sess_w["evening"], hi=diff_ea["hi"] * sess_w["evening"]),
    # if entire analytic-universe population tested afternoon vs morning
    all_tested_aft_vs_morn=dict(est=diff_ma["diff"] * tot_w,
                                lo=diff_ma["lo"] * tot_w, hi=diff_ma["hi"] * tot_w),
    observed_sch_cases_weighted=float((a.w6 * a.sch45).sum()),
    counterfactual_all_morning_cases=p["morning"]["est"] * tot_w,
    counterfactual_all_afternoon_cases=p["afternoon"]["est"] * tot_w,
    counterfactual_all_evening_cases=p["evening"]["est"] * tot_w)

with open(OUT / "results_robustness.json", "w") as f:
    json.dump(R, f, indent=1, default=float)

# ---- summary print ----
def fmt(m, term="afternoon_vs_morning"):
    t = m["terms"][term]
    return f"{t['ratio']:.3f} ({t['lo']:.3f}-{t['hi']:.3f}) p={t['p']:.4f} n={m['n']} ev={m['events']}"
print("\n== BALANCE (weighted) morn/aft/eve ==")
for v in bal_vars:
    b = R["balance"][v]
    print(f"{v:14s} {b['morning']['est']:.3f} {b['afternoon']['est']:.3f} {b['evening']['est']:.3f}"
          f"  aft-morn p={b['aft_minus_morn']['p']:.3f} eve-aft p={b['eve_minus_aft']['p']:.3f}")
for v in [k for k in R["balance"] if k.startswith("work_")]:
    b = R["balance"][v]
    print(f"{v:22s} {b['morning']['est']:.3f} {b['afternoon']['est']:.3f} {b['evening']['est']:.3f}")
print("missing", R["missing_by_var"])
print("\n== SCH models: aft vs morn | eve vs aft ==")
for spec, m in R["models_sch45"].items():
    print(f"{spec:22s} {fmt(m)} | eve/aft {fmt(m,'evening_vs_afternoon')}")
print("\n== logTSH models aft | eve/aft (ratio) ==")
for spec, m in R["models_logtsh"].items():
    print(f"{spec:10s} {fmt(m)} | {fmt(m,'evening_vs_afternoon')}")
print("\n== TPO ==")
print("pos% by session", {k: round(100 * v["est"], 2) for k, v in R["tpo_pos_by_session"].items()})
print("pos adj OR aft", fmt(R["tpo_pos_adj"]), "eve/aft", fmt(R["tpo_pos_adj"], "evening_vs_afternoon"))
for lab, t in R["tpo_strata"].items():
    print(lab, "n", t["n"], "n_sess", t["n_by_session"], "ev_sess", t["sch_events_by_session"],
          "SCH%", {k: round(100 * v["est"], 2) for k, v in t["sch_by_session"].items()},
          "GM", {k: round(v, 3) for k, v in t["tsh_gm_by_session"].items()})
    print("  demo OR aft", fmt(t["sch_model_demo"]), "| eve/aft", fmt(t["sch_model_demo"], "evening_vs_afternoon"))
    print("  logTSH demo aft", fmt(t["logtsh_model_demo"]), "| eve/aft", fmt(t["logtsh_model_demo"], "evening_vs_afternoon"))
print("interaction SCH aft_x_tpo", R["tpo_interaction_sch"]["terms"]["aft_x_tpo"],
      "eve_x_tpo", R["tpo_interaction_sch"]["terms"]["eve_x_tpo"])
print("interaction logTSH aft_x_tpo", R["tpo_interaction_logtsh"]["terms"]["aft_x_tpo"])
print("\n== quantiles ==")
for lab, q in R["tsh_quantiles"].items():
    print(lab, {k: f"{v['est']:.2f}({v['lo']:.2f}-{v['hi']:.2f})" for k, v in q.items()})
print("\n== exceedance % (FT4 normal) morn/aft/eve [events] ==")
for thr, e in R["exceedance"].items():
    print(thr, [round(100 * e[s]["est"], 2) for s in SESS.values()], e["events"])
print("\n== subgroups ==")
for lab, s in R["subgroups"].items():
    print(lab, "n", s["n"], s["n_by_session"], "SCH%",
          {k: round(100 * v["est"], 2) for k, v in s["sch_by_session"].items()},
          "ev", s["sch_events_by_session"], "GM", {k: round(v, 3) for k, v in s["tsh_gm_by_session"].items()},
          ">2.5%", {k: round(100 * v["est"], 1) for k, v in s["tsh_gt25_by_session"].items()},
          "meanTSH", {k: round(v["est"], 3) for k, v in s["tsh_mean_by_session"].items()})
    if s["sch_model_demo"]: print("   SCH demo OR aft", fmt(s["sch_model_demo"]), "| eve/aft", fmt(s["sch_model_demo"], "evening_vs_afternoon"))
    print("   logTSH demo aft", fmt(s["logtsh_model_demo"]), "| eve/aft", fmt(s["logtsh_model_demo"], "evening_vs_afternoon"))
print("\n== robustness ==")
for lab, r in R["robustness"].items():
    print(lab, "n", r["n"], "ev", r["events"], "prev%",
          {k: round(100 * v["est"], 2) for k, v in r["prev_by_session"].items()}, r["events_by_session"])
    if r["model"]: print("   demo OR aft", fmt(r["model"]), "| eve/aft", fmt(r["model"], "evening_vs_afternoon"))
print("\nfasting strata", json.dumps(R["fasting_strata"], default=float)[:1200])
print("\n== controls log ratio aft | eve/aft ==")
for y, m in R["controls_log"].items():
    print(y, fmt(m), "|", fmt(m, "evening_vs_afternoon"), "GM", R["controls_gm"].get(y))
print("\n== burden ==")
print(json.dumps(R["burden"], indent=1, default=float))
