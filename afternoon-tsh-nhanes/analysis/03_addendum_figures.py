#!/usr/bin/env python3
"""Addendum: sex interaction, employment strata, missingness, figures.
Imports machinery by exec'ing the main script up to results? Simpler: re-derive
sample the same way via importing main module would rerun everything (~60s).
Instead this script loads results JSON for figures and recomputes the few extra
models with a compact copy of the survey machinery."""
import json, os, tempfile
import numpy as np
import pandas as pd
from scipy import stats
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent.parent  # repository root
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
            or Path(tempfile.gettempdir()) / "afternoon-tsh-nhanes-scratch")
OUT, FIG = BASE / "results", BASE / "figures"
FIG.mkdir(exist_ok=True)
R = json.loads((OUT / "results_robustness.json").read_text())

a = pd.read_csv(DATA / "analytic_sample.csv.gz")
frames = []
for suf, lab in [("E", "2007-08"), ("F", "2009-10"), ("G", "2011-12")]:
    demo = pd.read_sas(DATA / f"DEMO_{suf}.xpt", format="xport")[["SEQN", "DMDEDUC2", "INDFMPIR", "DMDMARTL"]]
    ocq = pd.read_sas(DATA / f"OCQ_{suf}.xpt", format="xport")[["SEQN", "OCD150", "OCQ380"]]
    smq = pd.read_sas(DATA / f"SMQ_{suf}.xpt", format="xport")[["SEQN", "SMQ020", "SMQ040"]]
    d = demo.merge(ocq, on="SEQN", how="left").merge(smq, on="SEQN", how="left"); d["cycle"] = lab
    frames.append(d)
a = a.merge(pd.concat(frames), on=["SEQN", "cycle"], how="left")
for c in ["DMDEDUC2", "DMDMARTL", "OCD150", "OCQ380", "SMQ020", "SMQ040"]:
    a[c] = a[c].round()
a["employed"] = np.where(a.OCD150.isin([1, 2, 3, 4]), a.OCD150.isin([1, 2]).astype(float), np.nan)
a["pir_miss"] = a.INDFMPIR.isna().astype(float)
a["educ_miss"] = (~a.DMDEDUC2.isin([1, 2, 3, 4, 5])).astype(float)
a["smoke_miss"] = a.SMQ020.isna().astype(float)

def design_df(df): return int(df.groupby("stratum")["psu"].nunique().sum() - df["stratum"].nunique())
def var_of_total(z, stratum, psu):
    s = pd.DataFrame({"z": z, "h": stratum, "p": psu}).groupby(["h", "p"])["z"].sum().reset_index()
    var = 0.0
    for _, g in s.groupby("h"):
        if len(g) > 1: var += len(g) / (len(g) - 1) * float(((g["z"] - g["z"].mean()) ** 2).sum())
    return var
def wmean(df, y, domain):
    ok = np.asarray(domain, bool) & df[y].notna().values
    sub = df.loc[ok]; W = sub.w6.sum(); mu = float((sub.w6 * sub[y]).sum() / W)
    z = np.zeros(len(df)); z[np.where(ok)[0]] = (sub.w6 * (sub[y] - mu) / W).values
    se = float(np.sqrt(var_of_total(z, df.stratum.values, df.psu.values)))
    return dict(n=int(ok.sum()), est=mu, se=se)
def sandwich(df, X, u):
    S = pd.DataFrame(u); S["h"] = df.stratum.values; S["p"] = df.psu.values
    psu = S.groupby(["h", "p"]).sum(numeric_only=True)
    meat = np.zeros((X.shape[1], X.shape[1]))
    for _, g in psu.groupby(level=0):
        if len(g) > 1:
            c = g.values - g.values.mean(0); meat += len(g) / (len(g) - 1) * (c.T @ c)
    return meat
def fit(df, y, X, names, logistic=True):
    df = df.reset_index(drop=True); yv = df[y].values.astype(float); w = df.w6.values.astype(float)
    if logistic:
        beta = np.zeros(X.shape[1]); beta[0] = np.log(yv.mean() / (1 - yv.mean()))
        for _ in range(100):
            p = 1 / (1 + np.exp(-X @ beta)); W = w * p * (1 - p)
            step = np.linalg.solve((X * W[:, None]).T @ X, X.T @ (w * (yv - p))); beta += step
            if np.max(np.abs(step)) < 1e-10: break
        p = 1 / (1 + np.exp(-X @ beta)); W = w * p * (1 - p)
        bread = np.linalg.inv((X * W[:, None]).T @ X); u = X * (w * (yv - p))[:, None]
    else:
        bread = np.linalg.inv((X * w[:, None]).T @ X)
        beta = bread @ (X.T @ (w * yv)); u = X * (w * (yv - X @ beta))[:, None]
    cov = bread @ sandwich(df, X, u) @ bread
    dfree = max(design_df(df), 1); tc = stats.t.ppf(0.975, dfree); se = np.sqrt(np.diag(cov))
    out = {nm: dict(ratio=float(np.exp(beta[i])), lo=float(np.exp(beta[i] - tc * se[i])),
                    hi=float(np.exp(beta[i] + tc * se[i])),
                    p=float(2 * stats.t.sf(abs(beta[i] / se[i]), dfree)))
           for i, nm in enumerate(names)}
    est = beta[2] - beta[1]; cse = float(np.sqrt(cov[2, 2] + cov[1, 1] - 2 * cov[1, 2]))
    out["evening_vs_afternoon"] = dict(ratio=float(np.exp(est)), lo=float(np.exp(est - tc * cse)),
        hi=float(np.exp(est + tc * cse)), p=float(2 * stats.t.sf(abs(est / cse), dfree)))
    return dict(n=int(len(df)), events=int(yv.sum()) if logistic else None, terms=out)
def Xdemo(df):
    age_c = (df.age.values - 50) / 10
    cols = [np.ones(len(df)), (df.session == 1).astype(float).values, (df.session == 2).astype(float).values,
            age_c, age_c ** 2, df.female.values.astype(float)]
    names = ["intercept", "afternoon_vs_morning", "evening_vs_morning", "age10_c", "age10_c2", "female"]
    for r in [1, 2, 4, 5]:
        cols.append((df.race == r).astype(float).values); names.append(f"race{r}")
    cols.append((df.season == 2).astype(float).values); names.append("season")
    for c in ["2009-10", "2011-12"]:
        cols.append((df.cycle == c).astype(float).values); names.append(c)
    X = np.column_stack(cols)
    keep = [i for i in range(X.shape[1]) if i < 3 or np.std(X[:, i]) > 1e-12]
    return X[:, keep], [names[i] for i in keep]

add = {}
# sex interaction
X, names = Xdemo(a)
inter = np.column_stack([((a.session == 1) * a.female).values, ((a.session == 2) * a.female).values])
add["sex_interaction_sch"] = fit(a, "sch45", np.hstack([X, inter]), names + ["aft_x_female", "eve_x_female"])
add["sex_interaction_logtsh"] = fit(a, "logtsh", np.hstack([X, inter]), names + ["aft_x_female", "eve_x_female"], False)
# age interaction (continuous, per decade) logTSH
age_c = ((a.age.values - 50) / 10)
inter2 = np.column_stack([(a.session == 1).values * age_c, (a.session == 2).values * age_c])
add["age_interaction_logtsh"] = fit(a, "logtsh", np.hstack([X, inter2]), names + ["aft_x_age10", "eve_x_age10"], False)
# employment strata
for lab, dom in [("employed", a.employed == 1), ("not_employed", a.employed == 0),
                 ("age20_64_employed", (a.employed == 1) & a.age.between(20, 64)),
                 ("age20_64_not_employed", (a.employed == 0) & a.age.between(20, 64))]:
    sub = a[dom]; Xs, ns = Xdemo(sub)
    add[lab] = dict(n=int(len(sub)),
        sch_by_session={s: wmean(a, "sch45", dom & (a.session == i)) for i, s in enumerate(["morning", "afternoon", "evening"])},
        sch_model=fit(sub, "sch45", Xs, ns), logtsh_model=fit(sub, "logtsh", Xs, ns, False))
# missingness by session
add["missingness_by_session"] = {v: {s: wmean(a, v, a.session == i) for i, s in enumerate(["morning", "afternoon", "evening"])}
                                 for v in ["pir_miss", "educ_miss", "smoke_miss"]}
with open(OUT / "results_addendum.json", "w") as f: json.dump(add, f, indent=1, default=float)
def fmt(m, t="afternoon_vs_morning"):
    x = m["terms"][t]; return f"{x['ratio']:.3f} ({x['lo']:.3f}-{x['hi']:.3f}) p={x['p']:.4f}"
print("sex interaction SCH aft_x_female", fmt(add["sex_interaction_sch"], "aft_x_female"),
      "eve_x_female", fmt(add["sex_interaction_sch"], "eve_x_female"))
print("sex interaction logTSH aft_x_female", fmt(add["sex_interaction_logtsh"], "aft_x_female"),
      "eve_x_female", fmt(add["sex_interaction_logtsh"], "eve_x_female"))
print("age interaction logTSH aft_x_age10", fmt(add["age_interaction_logtsh"], "aft_x_age10"),
      "eve_x_age10", fmt(add["age_interaction_logtsh"], "eve_x_age10"))
for lab in ["employed", "not_employed", "age20_64_employed", "age20_64_not_employed"]:
    d = add[lab]
    print(lab, "n", d["n"], "SCH%", {k: round(100 * v["est"], 2) for k, v in d["sch_by_session"].items()},
          "OR aft", fmt(d["sch_model"]), "eve/aft", fmt(d["sch_model"], "evening_vs_afternoon"),
          "| logTSH aft", fmt(d["logtsh_model"]), "eve/aft", fmt(d["logtsh_model"], "evening_vs_afternoon"))
print("missingness % by session", {v: {s: round(100 * x["est"], 1) for s, x in d.items()}
                                   for v, d in add["missingness_by_session"].items()})

# ---- figures ----
sess = ["morning", "afternoon", "evening"]; xlab = ["Morning\n(~08:30 start)", "Afternoon\n(~13:30 start)", "Evening\n(~17:30 start)"]
cols = ["#c0392b", "#2471a3", "#7d3c98"]
fig, axes = plt.subplots(1, 2, figsize=(9, 3.6))
p = R["burden"]["sch_prevalence"]
axes[0].bar(range(3), [100 * p[s]["est"] for s in sess], color=cols, alpha=.85)
axes[0].errorbar(range(3), [100 * p[s]["est"] for s in sess],
                 yerr=[[100 * (p[s]["est"] - p[s]["lo"]) for s in sess],
                       [100 * (p[s]["hi"] - p[s]["est"]) for s in sess]], fmt="none", ecolor="k", capsize=4)
axes[0].set_xticks(range(3)); axes[0].set_xticklabels(xlab, fontsize=8)
axes[0].set_ylabel("SCH (TSH>4.5, normal FT4) %"); axes[0].set_title("A. Subclinical hypothyroidism label by attended session", fontsize=10)
for i, s in enumerate(sess): axes[0].text(i, 100 * p[s]["hi"] + .15, f"{100*p[s]['est']:.2f}%", ha="center", fontsize=9)
qs = ["0.5", "0.75", "0.9", "0.95"]
for i, s in enumerate(sess):
    est = [R["tsh_quantiles"][s][q]["est"] for q in qs]
    lo = [R["tsh_quantiles"][s][q]["lo"] for q in qs]; hi = [R["tsh_quantiles"][s][q]["hi"] for q in qs]
    axes[1].errorbar([50, 75, 90, 95], est, yerr=[[e - l for e, l in zip(est, lo)], [h - e for e, h in zip(est, hi)]],
                     marker="o", color=cols[i], label=s.capitalize(), capsize=3)
axes[1].axhline(4.5, ls="--", color="gray"); axes[1].text(51, 4.58, "SCH threshold 4.5", fontsize=8, color="gray")
axes[1].set_xlabel("TSH percentile"); axes[1].set_ylabel("TSH (mIU/L)")
axes[1].set_title("B. Whole TSH distribution shifts", fontsize=10); axes[1].legend(fontsize=8)
fig.tight_layout(); fig.savefig(FIG / "fig1_session_sch_quantiles.png", dpi=200); plt.close(fig)

fig, ax = plt.subplots(figsize=(7.5, 3.8))
thr = [float(t) for t in R["exceedance"]]
for i, s in enumerate(sess):
    ax.plot(thr, [100 * R["exceedance"][str(t)][s]["est"] for t in thr], marker="o", color=cols[i], label=s.capitalize())
ax.set_xscale("log"); ax.set_xticks(thr); ax.set_xticklabels([str(t) for t in thr])
ax.set_xlabel("TSH threshold (mIU/L), FT4 normal required"); ax.set_ylabel("% above threshold")
ax.set_title("Exceedance by attended session: gap at 2.5-7; >10 too imprecise (20 events)"); ax.legend()
fig.tight_layout(); fig.savefig(FIG / "fig2_exceedance.png", dpi=200); plt.close(fig)

rows = [("Overall (demographic-adj.)", R["models_sch45"]["demo"]), ("+SES/employment/health", R["models_sch45"]["all"]),
        ("Anti-TPO positive", R["tpo_strata"]["tpo_pos"]["sch_model_demo"]),
        ("Anti-TPO negative", R["tpo_strata"]["tpo_neg"]["sch_model_demo"]),
        ("Women 20-44", R["subgroups"]["women_20_44"]["sch_model_demo"]),
        ("Men 20-44", R["subgroups"]["men_20_44"]["sch_model_demo"]),
        ("Age >=70", R["subgroups"]["age_ge70"]["sch_model_demo"]),
        ("Exclude diabetes", R["robustness"]["exclude_diabetes"]["model"]),
        ("SCH >5.6", R["robustness"]["sch56_full"]["model"]),
        ("Subclin. hyper TSH<0.4", R["robustness"]["subclin_hyper_tsh_lt04_ft4nl"]["model"])]
fig, ax = plt.subplots(figsize=(8, 4.2))
for j, (lab, m) in enumerate(rows):
    t = m["terms"]["afternoon_vs_morning"]
    ax.errorbar(t["ratio"], len(rows) - j, xerr=[[t["ratio"] - t["lo"]], [t["hi"] - t["ratio"]]],
                fmt="o", color="#2471a3", capsize=3)
    ax.text(t["hi"] * 1.06, len(rows) - j, f"{t['ratio']:.2f} ({t['lo']:.2f}-{t['hi']:.2f})", va="center", fontsize=8)
ax.axvline(1, ls="--", color="gray"); ax.set_xscale("log"); ax.set_xlim(.08, 6)
ax.set_yticks(range(1, len(rows) + 1)); ax.set_yticklabels([r[0] for r in rows][::-1], fontsize=9)
ax.set_xlabel("Attended-afternoon vs morning OR (demographic-adjusted, except +SES row)")
ax.set_title("Attended-afternoon dip by stratum (anti-TPO+ imprecise); hyperthyroid")
fig.tight_layout(); fig.savefig(FIG / "fig3_forest.png", dpi=200); plt.close(fig)
print("figures written")
