#!/usr/bin/env python3
"""Independent rerun: rural compression of the Black-White county health gap.

Preliminary descriptive replication/extension record. County aggregates only;
no participant-level data are used or written. The CHR 2025 analytic CSV is
downloaded to scratch OUTSIDE this package (OPENBIOLOGY_SCRATCH) or read from
a path given as argv[1]; only aggregate tables/figures are written in-package.

Estimator note (independence): state fixed effects are fit by within-state
(weighted) demeaning, not dummy-variable OLS; standard errors are clustered
by state with a G/(G-1) correction and t_{G-1} reference distribution.
"""
import hashlib, json, os, sys, urllib.request
import numpy as np, pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

URL = "https://www.countyhealthrankings.org/sites/default/files/media/document/analytic_data2025_v3.csv"
EXPECTED_SHA256 = "5a129b856489fe6646013d7fcf85397dd576f6d67a65f5db72738a1df29643de"
PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTS, FIGURES = os.path.join(PKG, "results"), os.path.join(PKG, "figures")
os.makedirs(RESULTS, exist_ok=True); os.makedirs(FIGURES, exist_ok=True)

def source_path():
    if len(sys.argv) > 1 and os.path.isfile(sys.argv[1]):
        return sys.argv[1]
    scratch = os.environ.get("OPENBIOLOGY_SCRATCH") or os.path.join("/tmp", "rural-gap-scratch")
    os.makedirs(scratch, exist_ok=True)
    path = os.path.join(scratch, "analytic_data2025_v3.csv")
    if not os.path.isfile(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (research reproduction)"})
        with urllib.request.urlopen(req, timeout=180) as r, open(path, "wb") as f:
            while True:
                chunk = r.read(1 << 20)
                if not chunk: break
                f.write(chunk)
    return path

path = source_path()
sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
assert sha == EXPECTED_SHA256, f"CHR file hash changed: {sha} != {EXPECTED_SHA256} (re-audit before use)"

OUTCOMES = {  # key: CHR label; core first, appendix after prev_hosp
    "ypll": "Premature Death", "life_exp": "Life Expectancy",
    "prem_mort": "Premature Age-Adjusted Mortality", "prev_hosp": "Preventable Hospital Stays",
    "child_mort": "Child Mortality", "infant_mort": "Infant Mortality",
    "injury": "Injury Deaths", "suicide": "Suicides", "overdose": "Drug Overdose Deaths",
    "homicide": "Homicides", "mvc": "Motor Vehicle Crash Deaths",
    "firearm": "Firearm Fatalities", "low_bw": "Low Birth Weight"}
BASE = {"state": "State Abbreviation", "fips": "County FIPS Code",
        "rural": "% Rural raw value", "pop": "Population raw value",
        "pct_black": "% Non-Hispanic Black raw value", "pct_white": "% Non-Hispanic White raw value",
        "segregation": "Residential Segregation - Black/White raw value",
        "income_black": "Median Household Income (Black)", "income_white": "Median Household Income (White)"}
cols = list(BASE.values())
for label in OUTCOMES.values():
    cols += [f"{label} (Black)", f"{label} (White)"]
cols += ["Premature Death (Hispanic)",
         "Premature Death flag (Black) (. = No Flag/1=Unreliable/2=Suppressed)",
         "Premature Death flag (White) (. = No Flag/1=Unreliable/2=Suppressed)"]
raw = pd.read_csv(path, low_memory=False, skiprows=[1], usecols=lambda c: c in cols)
df = pd.DataFrame({k: raw[v] for k, v in BASE.items()})
for k, label in OUTCOMES.items():
    for race in ("black", "white"):
        df[f"{k}_{race}"] = pd.to_numeric(raw[f"{label} ({race.capitalize()})"], errors="coerce")
df["ypll_hispanic"] = pd.to_numeric(raw["Premature Death (Hispanic)"], errors="coerce")
df["flag_black"] = pd.to_numeric(raw[cols[-2]], errors="coerce")
df["flag_white"] = pd.to_numeric(raw[cols[-1]], errors="coerce")
for c in df.columns:
    if c != "state": df[c] = pd.to_numeric(df[c], errors="coerce")
df = df[df.fips > 0].copy()  # drop US/state summary rows
df["black_pop"] = df["pop"] * df.pct_black
df["white_pop"] = df["pop"] * df.pct_white
df["log_pop"] = np.log(df["pop"])
df["income_ratio"] = df.income_black / df.income_white
SOUTH = {"AL","AR","DE","FL","GA","KY","LA","MD","MS","NC","OK","SC","TN","TX","VA","WV","DC"}
df["south"] = df.state.isin(SOUTH).astype(float)
assert len(df) == 3152, len(df)

def wmed(x, w):
    m = np.isfinite(x) & np.isfinite(w) & (w > 0)
    x, w = np.asarray(x, float)[m], np.asarray(w, float)[m]
    i = np.argsort(x); x, w = x[i], w[i]
    return float(x[min(np.searchsorted(np.cumsum(w), 0.5 * w.sum()), len(x) - 1)])

def fit(y, X, clusters, weights=None, fe=None):
    """OLS/WLS, optional state FE by (weighted) demeaning, state-cluster SE.
    X column 0 is the coefficient of interest (rural). No intercept column:
    demeaning/intercept handled internally."""
    y = np.asarray(y, float); X = np.asarray(X, float)
    if X.ndim == 1: X = X[:, None]
    w = np.ones(len(y)) if weights is None else np.asarray(weights, float)
    m = np.isfinite(y) & np.all(np.isfinite(X), axis=1) & np.isfinite(w) & (w > 0)
    y, X, w = y[m], X[m], w[m]
    cl = np.asarray(clusters)[m]
    if fe is not None:
        g = np.asarray(fe)[m]
        for arr in (y,):
            pass
        yd = y.copy(); Xd = X.copy()
        for v in np.unique(g):
            s = g == v
            yd[s] -= np.average(y[s], weights=w[s])
            Xd[s] -= np.average(X[s], weights=w[s], axis=0)
        y_c, X_c = yd, Xd
    else:
        y_c = y - np.average(y, weights=w)
        X_c = X - np.average(X, weights=w, axis=0)
    sw = np.sqrt(w)
    XtWX = (X_c * w[:, None]).T @ X_c
    beta = np.linalg.solve(XtWX, (X_c * w[:, None]).T @ y_c)
    resid = y_c - X_c @ beta
    bread = np.linalg.inv(XtWX)
    meat = np.zeros_like(XtWX)
    for v in np.unique(cl):
        s = cl == v
        score = (X_c[s] * (w[s] * resid[s])[:, None]).sum(axis=0)
        meat += np.outer(score, score)
    G = len(np.unique(cl))
    cov = bread @ meat @ bread * (G / (G - 1))
    se = np.sqrt(np.diag(cov)); t = beta / se
    p = 2 * stats.t.sf(np.abs(t), G - 1)
    crit = stats.t.ppf(0.975, G - 1)
    return dict(n=int(len(y)), n_states=int(G), coef=float(beta[0]), se_cluster_state=float(se[0]),
                ci_low=float(beta[0] - crit * se[0]), ci_high=float(beta[0] + crit * se[0]),
                p=float(p[0]))

def analytic(k, extra=()):
    d = df.dropna(subset=[f"{k}_black", f"{k}_white", "rural", *extra]).copy()
    return d[(d[f"{k}_white"] > 0) & (d[f"{k}_black"] > 0)]

def logratio_reg(k, d=None, fe=False, weights=None, controls=()):
    d = analytic(k) if d is None else d
    X = np.column_stack([d.rural.values] + [d[c].values for c in controls])
    return fit(np.log(d[f"{k}_black"] / d[f"{k}_white"]).values, X, d.state.values,
               weights=d[weights].values if weights else None,
               fe=d.state.values if fe else None)

def gap_reg(k, d=None, fe=False, weights=None):
    d = analytic(k) if d is None else d
    return fit((d[f"{k}_black"] - d[f"{k}_white"]).values, d.rural.values, d.state.values,
               weights=d[weights].values if weights else None,
               fe=d.state.values if fe else None)

R = {"meta": {"source_url": URL, "source_sha256": sha, "n_counties_file": int(len(df)),
              "status": "Preliminary", "se": "clustered by state, G/(G-1), t_{G-1}",
              "fe_estimator": "within-state (weighted) demeaning"}}

# ---- Table 1: absolute levels lead, ratio/gap second (tertiles within outcome)
rows = []
for k in ("ypll", "life_exp", "prem_mort", "prev_hosp"):
    d = analytic(k).copy()
    d["ratio"] = d[f"{k}_black"] / d[f"{k}_white"]; d["gap"] = d[f"{k}_black"] - d[f"{k}_white"]
    d["tert"] = pd.qcut(d.rural, 3, labels=["low", "mid", "high"])
    for t, g in d.groupby("tert", observed=True):
        rows.append(dict(outcome=k, tertile=str(t), n=len(g), rural_median=float(g.rural.median()),
            black_median=float(g[f"{k}_black"].median()), white_median=float(g[f"{k}_white"].median()),
            ratio_median=float(g.ratio.median()), gap_median=float(g.gap.median()),
            ratio_wmed_blackpop=wmed(g.ratio.values, g.black_pop.values),
            ratio_wmed_totalpop=wmed(g.ratio.values, g["pop"].values),
            gap_wmed_blackpop=wmed(g.gap.values, g.black_pop.values),
            black_wmed_blackpop=wmed(g[f"{k}_black"].values, g.black_pop.values),
            white_wmed_whitepop=wmed(g[f"{k}_white"].values, g.white_pop.values)))
t1 = pd.DataFrame(rows); t1.to_csv(os.path.join(RESULTS, "table1_absolute_levels.csv"), index=False)
R["table1"] = rows

# ---- Table 2: headline regressions + driver slopes + absolute-gap null
regs = {}
for k in ("ypll", "prem_mort", "prev_hosp"):
    regs[k] = {
        "logratio_unadj": logratio_reg(k), "logratio_state_FE": logratio_reg(k, fe=True),
        "logratio_state_FE_pctblack": logratio_reg(k, fe=True, controls=("pct_black",)),
        # South omitted from full controls: collinear with state FE
        "logratio_state_FE_full_controls": logratio_reg(k, fe=True, controls=("pct_black", "log_pop", "segregation", "income_ratio")),
        "logratio_blackpop_weighted": logratio_reg(k, weights="black_pop"),
        "logratio_totalpop_weighted": logratio_reg(k, weights="pop"),
        "logratio_state_FE_blackpop_weighted": logratio_reg(k, fe=True, weights="black_pop"),
        "absgap_unadj": gap_reg(k), "absgap_state_FE": gap_reg(k, fe=True)}
regs["life_exp_gap"] = {"unadj": gap_reg("life_exp"), "state_FE": gap_reg("life_exp", fe=True),
                        "blackpop_weighted": gap_reg("life_exp", weights="black_pop"),
                        "state_FE_blackpop_weighted": gap_reg("life_exp", fe=True, weights="black_pop")}
# driver: log level slopes on paired sample
slopes = {}
for k in ("ypll", "prem_mort", "prev_hosp"):
    d = analytic(k)
    for race in ("black", "white"):
        y = np.log(d[f"{k}_{race}"]).values
        slopes[f"{k}_{race}"] = {"unadj": fit(y, d.rural.values, d.state.values),
                                 "state_FE": fit(y, d.rural.values, d.state.values, fe=d.state.values)}
R["regressions"], R["level_slopes"] = regs, slopes
pd.DataFrame([dict(outcome=k, spec=s, **v) for k, dd in regs.items() for s, v in dd.items()]
             ).to_csv(os.path.join(RESULTS, "table2_regressions.csv"), index=False)
pd.DataFrame([dict(series=k, spec=s, **v) for k, dd in slopes.items() for s, v in dd.items()]
             ).to_csv(os.path.join(RESULTS, "table2b_level_slopes.csv"), index=False)

# ---- Table 3: sensitivities (definitions, regions, suppression, samples)
d = analytic("ypll").copy(); d["ratio"] = d.ypll_black / d.ypll_white
sens = {}
for name, q in (("quartile", 4), ("quintile", 5)):
    grp = pd.qcut(d.rural, q, duplicates="drop")
    sens[name] = [dict(bin=str(b), n=int(len(g)), ratio_median=float(g.ratio.median()),
                       ratio_wmed_blackpop=wmed(g.ratio.values, g.black_pop.values))
                  for b, g in d.groupby(grp, observed=True)]
for name, mask in (("rural_lt20", d.rural < 0.2), ("rural_lt50", d.rural < 0.5),
                   ("rural_ge50", d.rural >= 0.5), ("rural_ge80", d.rural >= 0.8),
                   ("rural_eq100", d.rural >= 0.999)):
    g = d[mask]
    sens[name] = dict(n=int(len(g)), ratio_median=float(g.ratio.median()),
                      ratio_wmed_blackpop=wmed(g.ratio.values, g.black_pop.values),
                      gap_median=float((g.ypll_black - g.ypll_white).median()))
sens["south_only"] = logratio_reg("ypll", d=d[d.south == 1])
sens["nonsouth_only"] = logratio_reg("ypll", d=d[d.south == 0])
sens["exclude_unreliable_flag1"] = logratio_reg("ypll", d=d[(d.flag_black != 1) & (d.flag_white != 1)])
sens["blackpop_ge1000"] = logratio_reg("ypll", d=d[d.black_pop >= 1000])
sens["blackpop_ge5000"] = logratio_reg("ypll", d=d[d.black_pop >= 5000])
sens["pop_ge10000"] = logratio_reg("ypll", d=d[d["pop"] >= 10000])
# leave-one-state-out state-FE range
loso = [logratio_reg("ypll", d=d[d.state != s], fe=True)["coef"] for s in sorted(d.state.unique())]
sens["leave_one_state_out_FE_coef"] = dict(min=float(np.min(loso)), max=float(np.max(loso)),
                                           n_states=len(loso))
# common sample: counties with both YPLL and LE; YPLL tertile cutpoints reused for LE
common = df.dropna(subset=["ypll_black", "ypll_white", "life_exp_black", "life_exp_white", "rural"]).copy()
common = common[(common.ypll_white > 0) & (common.life_exp_white > 0)]
cuts = np.quantile(d.rural, [1/3, 2/3])
common["tert"] = pd.cut(common.rural, [-np.inf, cuts[0], cuts[1], np.inf], labels=["low", "mid", "high"])
sens["common_sample"] = dict(n=int(len(common)), tertile_cuts=[float(c) for c in cuts],
    ypll_ratio_median=[float((g.ypll_black / g.ypll_white).median()) for _, g in common.groupby("tert", observed=True)],
    life_exp_gap_median=[float((g.life_exp_black - g.life_exp_white).median()) for _, g in common.groupby("tert", observed=True)],
    black_ypll_median=[float(g.ypll_black.median()) for _, g in common.groupby("tert", observed=True)],
    white_ypll_median=[float(g.ypll_white.median()) for _, g in common.groupby("tert", observed=True)])
# LE implausible-value sensitivity (small-county life tables can exceed 90y)
le = analytic("life_exp")
sens["life_exp_exclude_gt90_either"] = dict(
    n_excluded=int(((le.life_exp_black > 90) | (le.life_exp_white > 90)).sum()),
    gap_state_FE=gap_reg("life_exp", d=le[(le.life_exp_black <= 90) & (le.life_exp_white <= 90)], fe=True))
R["sensitivities"] = sens
flat = []
for name, v in sens.items():
    if isinstance(v, list):
        flat += [dict(sensitivity=name, **r) for r in v]
    elif isinstance(v, dict) and "coef" in v:
        flat.append(dict(sensitivity=name, **v))
pd.DataFrame(flat).to_csv(os.path.join(RESULTS, "table3_sensitivities.csv"), index=False)

# ---- Appendix: cause/age decomposition + negative controls
app = {}
for k in ("child_mort", "infant_mort", "injury", "suicide", "overdose", "homicide", "mvc", "firearm", "low_bw"):
    dd = analytic(k).copy()
    if len(dd) < 50: continue
    dd["ratio"] = dd[f"{k}_black"] / dd[f"{k}_white"]
    dd["tert"] = pd.qcut(dd.rural, 3, labels=["low", "mid", "high"])
    app[k] = dict(n=int(len(dd)),
        tertile_ratio_median=[float(g.ratio.median()) for _, g in dd.groupby("tert", observed=True)],
        tertile_black_median=[float(g[f"{k}_black"].median()) for _, g in dd.groupby("tert", observed=True)],
        tertile_white_median=[float(g[f"{k}_white"].median()) for _, g in dd.groupby("tert", observed=True)],
        logratio_unadj=logratio_reg(k), logratio_state_FE=logratio_reg(k, fe=True))
hd = df.dropna(subset=["ypll_hispanic", "ypll_white", "rural"]).copy()
hd = hd[hd.ypll_white > 0]; hd["ratio"] = hd.ypll_hispanic / hd.ypll_white
hd["tert"] = pd.qcut(hd.rural, 3, labels=["low", "mid", "high"])
app["hispanic_white_ypll"] = dict(n=int(len(hd)),
    tertile_ratio_median=[float(g.ratio.median()) for _, g in hd.groupby("tert", observed=True)],
    logratio_unadj=fit(np.log(hd.ratio).values, hd.rural.values, hd.state.values))
R["appendix_cause_age"] = app
pd.DataFrame([dict(outcome=k, n=v["n"],
                   ratio_low=v["tertile_ratio_median"][0], ratio_mid=v["tertile_ratio_median"][1],
                   ratio_high=v["tertile_ratio_median"][2],
                   black_low=v["tertile_black_median"][0] if "tertile_black_median" in v else np.nan,
                   black_high=v["tertile_black_median"][2] if "tertile_black_median" in v else np.nan,
                   white_low=v["tertile_white_median"][0] if "tertile_white_median" in v else np.nan,
                   white_high=v["tertile_white_median"][2] if "tertile_white_median" in v else np.nan,
                   fe_coef=v["logratio_state_FE"]["coef"] if "logratio_state_FE" in v else np.nan,
                   fe_p=v["logratio_state_FE"]["p"] if "logratio_state_FE" in v else np.nan)
              for k, v in app.items()]).to_csv(os.path.join(RESULTS, "appendix_cause_age.csv"), index=False)

# ---- Selection / coverage (inseparable caveat, quantified)
tot_black, tot_pop = df.black_pop.sum(), df["pop"].sum()
sel = {}
for name, mask in (("black_ypll_present", df.ypll_black.notna()),
                   ("both_ypll_present", df.ypll_black.notna() & df.ypll_white.notna()),
                   ("both_ypll_and_rural_analytic", df.ypll_black.notna() & df.ypll_white.notna() & df.rural.notna()),
                   ("black_ypll_missing", df.ypll_black.isna())):
    g = df[mask]
    sel[name] = dict(n_counties=int(len(g)), share_counties=float(len(g) / len(df)),
        share_black_pop=float(g.black_pop.sum() / tot_black),
        share_total_pop=float(g["pop"].sum() / tot_pop),
        median_pop=float(g["pop"].median()), median_rural=float(g.rural.median()),
        median_pct_black=float(g.pct_black.median()))
sel["unreliable_flag1_share_among_black_present"] = float((df.flag_black == 1).sum() / df.ypll_black.notna().sum())
dd = df.dropna(subset=["rural"]).copy()
dd["band"] = pd.cut(dd.rural, [-0.01, 0.2, 0.8, 1.01], labels=["<20% rural", "20-80%", ">=80% rural"])
sel["availability_by_rural_band"] = [
    dict(band=str(t), n=int(len(g)), share_black_ypll_present=float(g.ypll_black.notna().mean()),
         share_of_band_black_pop_covered=float(g.loc[g.ypll_black.notna(), "black_pop"].sum() / g.black_pop.sum()))
    for t, g in dd.groupby("band", observed=True)]
sel["ct_rural_missing_note"] = "8 Connecticut counties have both-race YPLL but no %rural; excluded from analytic n=1,433"
R["selection"] = sel
sel_rows = [dict(group=k, **v) for k, v in sel.items() if isinstance(v, dict)]
sel_rows += [dict(group=f"availability_{r['band']}", n_counties=r["n"],
                  share_black_ypll_present=r["share_black_ypll_present"],
                  share_of_band_black_pop_covered=r["share_of_band_black_pop_covered"])
             for r in sel["availability_by_rural_band"]]
sel_rows.append(dict(group="unreliable_flag1_share_among_black_present",
                     share_black_ypll_present=sel["unreliable_flag1_share_among_black_present"]))
pd.DataFrame(sel_rows).to_csv(os.path.join(RESULTS, "selection_coverage.csv"), index=False)

# ---- Figure: absolute levels lead (A), ratio (B), life expectancy levels+gap (C)
y = t1[t1.outcome == "ypll"]; le_t = t1[t1.outcome == "life_exp"]
x = np.arange(3); labels = ["Low rural\n(median 11% rural)", "Mid rural\n(median 43%)", "High rural\n(median 99%)"]
fig, axes = plt.subplots(1, 3, figsize=(11, 3.6))
axes[0].plot(x, y.black_median, "o-", color="#8c2d04", label="Black median")
axes[0].plot(x, y.white_median, "s-", color="#08519c", label="White median")
axes[0].set_xticks(x, labels, fontsize=8); axes[0].set_ylabel("YPLL-75 per 100,000")
axes[0].set_title("A. Absolute levels worsen rural\nfor both groups (core)", fontsize=10)
axes[0].legend(fontsize=8, frameon=False)
for xi, v in zip(x, y.black_median): axes[0].annotate(f"{v:,.0f}", (xi, v), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=8)
for xi, v in zip(x, y.white_median): axes[0].annotate(f"{v:,.0f}", (xi, v), textcoords="offset points", xytext=(0, -14), ha="center", fontsize=8)
axes[1].plot(x, y.ratio_median, "o-", color="#333333", label="Median county ratio")
axes[1].plot(x, y.ratio_wmed_blackpop, "^--", color="#666666", label="Black-pop-weighted median")
axes[1].axhline(1.0, color="#999999", lw=0.8)
axes[1].set_xticks(x, labels, fontsize=8); axes[1].set_ylabel("Black / White YPLL ratio")
axes[1].set_title("B. Ratio compresses rural\n(leveling down, core)", fontsize=10)
axes[1].legend(fontsize=8, frameon=False)
for xi, v in zip(x, y.ratio_median): axes[1].annotate(f"{v:.2f}", (xi, v), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=8)
axes[2].plot(x, le_t.black_median, "o-", color="#8c2d04", label="Black median")
axes[2].plot(x, le_t.white_median, "s-", color="#08519c", label="White median")
axes[2].set_xticks(x, ["Low rural", "Mid rural", "High rural"], fontsize=8)
axes[2].set_ylabel("Life expectancy (years)")
axes[2].set_title("C. Life expectancy falls rural;\ngap -4.5 to -3.1 y (core)", fontsize=10)
axes[2].legend(fontsize=8, frameon=False)
for xi, v in zip(x, le_t.gap_median):
    axes[2].annotate(f"gap {v:.1f}y", (xi, le_t.black_median.iloc[xi] + 0.35), ha="center", fontsize=8)
axes[0].set_ylim(7000, 17500); axes[2].set_ylim(68.5, 78.5)
for ax in axes: ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="y", alpha=0.25)
fig.tight_layout()
fig.savefig(os.path.join(FIGURES, "fig1_absolute_levels_ratio_lifeexp.png"), dpi=300)
fig.savefig(os.path.join(FIGURES, "fig1_absolute_levels_ratio_lifeexp.pdf"))
t1[t1.outcome.isin(["ypll", "life_exp"])].to_csv(os.path.join(RESULTS, "figure1_data.csv"), index=False)

# ---- Assertions against the worker claims under audit (tolerances stated)
checks = []
def check(name, cond, detail):
    checks.append(dict(check=name, passed=bool(cond), detail=str(detail)))
    assert cond, f"ASSERT FAILED {name}: {detail}"
yr = list(y.ratio_median); leg = list(le_t.gap_median)
check("ypll_ratio_tertiles_1.62_1.45_1.35", all(abs(a-b) < 0.01 for a, b in zip(yr, [1.62, 1.45, 1.35])), yr)
check("le_gap_tertiles_-4.5_-3.9_-3.1", all(abs(a-b) < 0.06 for a, b in zip(leg, [-4.5, -3.9, -3.1])), leg)
fe = regs["ypll"]["logratio_state_FE"]
check("state_FE_coef_-0.162_p~1.5e-5", abs(fe["coef"] + 0.162) < 0.005 and fe["p"] < 1e-4, fe)
check("weighting_strengthens", regs["ypll"]["logratio_blackpop_weighted"]["coef"] < regs["ypll"]["logratio_unadj"]["coef"] - 0.1
      and list(y.ratio_wmed_blackpop)[0] > yr[0], list(y.ratio_wmed_blackpop))
check("absolute_levels_worsen_both", y.black_median.iloc[2] > y.black_median.iloc[0]
      and y.white_median.iloc[2] > y.white_median.iloc[0]
      and y.black_median.iloc[2] == y.black_median.max(), list(y.black_median))
check("leveling_down_white_slope_gt_black", slopes["ypll_white"]["unadj"]["coef"] > slopes["ypll_black"]["unadj"]["coef"] + 0.15
      and slopes["ypll_black"]["unadj"]["coef"] > 0, {k: slopes[k]["unadj"]["coef"] for k in ("ypll_black", "ypll_white")})
check("abs_gap_state_FE_null", regs["ypll"]["absgap_state_FE"]["p"] > 0.1, regs["ypll"]["absgap_state_FE"])
check("regions_both_negative", sens["south_only"]["coef"] < 0 and sens["nonsouth_only"]["coef"] < 0,
      (sens["south_only"]["coef"], sens["nonsouth_only"]["coef"]))
check("definitions_monotone_quartiles", all(a > b for a, b in zip([r["ratio_median"] for r in sens["quartile"]],
      [r["ratio_median"] for r in sens["quartile"][1:]])), sens["quartile"])
check("selection_45.8pct_counties_97.7pct_blackpop",
      abs(sel["black_ypll_present"]["share_counties"] - 0.458) < 0.005
      and abs(sel["black_ypll_present"]["share_black_pop"] - 0.977) < 0.005, sel["black_ypll_present"])
check("negative_control_low_bw_null", app["low_bw"]["logratio_state_FE"]["p"] > 0.5, app["low_bw"]["logratio_state_FE"])
check("analytic_n", regs["ypll"]["logratio_unadj"]["n"] == 1433 and regs["life_exp_gap"]["unadj"]["n"] == 1267,
      (regs["ypll"]["logratio_unadj"]["n"], regs["life_exp_gap"]["unadj"]["n"]))
R["assertions"] = checks
json.dump(R, open(os.path.join(RESULTS, "results.json"), "w"), indent=1)
for c in checks: print("PASS", c["check"], c["detail"][:160])
print(f"YPLL ratio {yr}  LE gap {leg}  state-FE {fe}")
print("WROTE", RESULTS, FIGURES)
print("REPRODUCE_STATUS=FULL")
