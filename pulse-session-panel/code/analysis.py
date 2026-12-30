#!/usr/bin/env python3
"""NHANES 2011-2018 attended examination session (PHDSESN) and pulse.

Methods-panel record: does the session (morning / afternoon / evening) at
which an adult attended the NHANES mobile examination center shift measured
pulse and the share crossing round-number pulse thresholds (>=90, >=100 bpm)?
Anthropometry is carried as a bounded-null / negative-control panel.

Survey-weighted least squares with Taylor linearization (cycle-nested
strata/PSU), MEC weight/4. Threshold outcomes use a linear-probability
model, so coefficients are prevalence differences in percentage points.
Adjusted for age + age^2, sex, race/ethnicity, and cycle. Fasting hours are
NOT adjusted for in headline models (see README: fasting is a session
mediator / selection collider; fasting-adjusted anthropometry models are
written out only as a cautionary exhibit and must not be claimed).

Inputs: {DEMO,BPX,BMX,FASTQX}_{G,H,I,J}.xpt in scratch outside this
package (see download_nhanes.py).
Outputs: ../results/*.csv, ../results/summary.json, ../figures/*.png.
No participant-level rows are written.
"""
import json
import os
import tempfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = (os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
        or os.path.join(tempfile.gettempdir(), "pulse-session-panel-scratch"))

frames = []
for cyc, sfx in [(2011, "G"), (2013, "H"), (2015, "I"), (2017, "J")]:
    demo = pd.read_sas(f"{DATA}/DEMO_{sfx}.xpt")[
        ["SEQN", "RIAGENDR", "RIDAGEYR", "RIDRETH3", "RIDEXPRG",
         "WTMEC2YR", "SDMVPSU", "SDMVSTRA"]]
    bmx0 = pd.read_sas(f"{DATA}/BMX_{sfx}.xpt")
    bmx = bmx0[[c for c in ["SEQN", "BMXWT", "BMXHT", "BMXBMI", "BMXWAIST",
                            "BMXARMC", "BMDAVSAD"] if c in bmx0.columns]]
    bpx = pd.read_sas(f"{DATA}/BPX_{sfx}.xpt")[["SEQN", "BPXPLS"]]
    fx = pd.read_sas(f"{DATA}/FASTQX_{sfx}.xpt")[
        ["SEQN", "PHDSESN", "PHAFSTHR", "PHAFSTMN"]]
    d = (demo.merge(bmx, on="SEQN", how="left")
             .merge(bpx, on="SEQN", how="left")
             .merge(fx, on="SEQN", how="left"))
    d["cycle"] = cyc
    frames.append(d)
df = pd.concat(frames, ignore_index=True)
# Adults >=20, non-pregnant, attended session recorded, positive MEC weight.
df = df[(df.RIDAGEYR >= 20) & (df.RIDEXPRG != 1)
        & df.PHDSESN.notna() & (df.WTMEC2YR > 0)].copy()
# XPT encodes 0 as ~5e-79; categorical variables must be rounded or the
# PM indicator (PHDSESN > 0) breaks.
for c in ["PHDSESN", "RIAGENDR", "RIDRETH3", "RIDEXPRG", "SDMVPSU", "SDMVSTRA"]:
    df[c] = df[c].round()
df["wt"] = df.WTMEC2YR / 4
df["wt"] = df.wt / df.wt.mean()  # rescaled; no effect on estimates/SEs
df["fast_hr"] = df.PHAFSTHR + df.PHAFSTMN / 60
df.loc[(df.fast_hr < 0) | (df.fast_hr > 48), "fast_hr"] = np.nan
df["strata"] = df.cycle.astype(str) + "_" + df.SDMVSTRA.astype(str)
df["psu"] = df.strata + "_" + df.SDMVPSU.astype(str)
for c, lo, hi in [("BPXPLS", 30, 180), ("BMXWT", 25, 350), ("BMXHT", 120, 220),
                  ("BMXBMI", 10, 90), ("BMXWAIST", 40, 220)]:
    df.loc[(df[c] < lo) | (df[c] > hi), c] = np.nan
df["obese"] = (df.BMXBMI >= 30).astype(float)
df.loc[df.BMXBMI.isna(), "obese"] = np.nan
df["waist_hi"] = np.where(df.RIAGENDR == 1, df.BMXWAIST >= 102,
                          df.BMXWAIST >= 88).astype(float)
df.loc[df.BMXWAIST.isna(), "waist_hi"] = np.nan
for thr in (90, 100):
    df[f"pulse{thr}"] = (df.BPXPLS >= thr).astype(float)
    df.loc[df.BPXPLS.isna(), f"pulse{thr}"] = np.nan
df["whtr"] = df.BMXWAIST / df.BMXHT


def design(d, mode="pm", adj=True, fast=False, sexstrat=False):
    cols = {"const": np.ones(len(d))}
    if mode == "pm":
        cols["PM_vs_AM"] = (d.PHDSESN > 0).astype(float).values
    else:
        cols["Aft_vs_AM"] = (d.PHDSESN == 1).astype(float).values
        cols["Eve_vs_AM"] = (d.PHDSESN == 2).astype(float).values
    if adj:
        cols["age"] = d.RIDAGEYR.values - 50
        cols["age2"] = (d.RIDAGEYR.values - 50) ** 2 / 100
        if not sexstrat:
            cols["female"] = (d.RIAGENDR == 2).astype(float).values
        for r in [2, 3, 4, 6, 7]:
            cols[f"race{r}"] = (d.RIDRETH3 == r).astype(float).values
        for c in sorted(d.cycle.unique())[1:]:
            cols[f"cyc{int(c)}"] = (d.cycle == c).astype(float).values
    if fast:
        cols["fast_hr"] = d.fast_hr.values
    X = pd.DataFrame(cols, index=d.index)
    return X.loc[:, [c for c in X.columns if c == "const" or X[c].std() > 0]]


def survey_wls(d, y, X):
    m = d[y].notna() & X.notna().all(axis=1)
    d = d[m]
    X = X[m]
    X = X.loc[:, [c for c in X.columns if c == "const" or X[c].std() > 0]]
    yv = d[y].values.astype(float)
    Xv = X.values.astype(float)
    w = d.wt.values
    bread = np.linalg.inv(Xv.T @ (Xv * w[:, None]))
    beta = bread @ (Xv.T @ (w * yv))
    e = yv - Xv @ beta
    score = Xv * (w * e)[:, None]
    sdf = pd.DataFrame(score)
    sdf["strata"] = d.strata.values
    sdf["psu"] = d.psu.values
    psu_tot = sdf.groupby(["strata", "psu"]).sum(numeric_only=True)
    meat = np.zeros((Xv.shape[1], Xv.shape[1]))
    npsu = nstr = 0
    for _, g in psu_tot.groupby(level=0):
        n = len(g)
        npsu += n
        nstr += 1
        if n < 2:
            continue
        dev = g.values - g.values.mean(axis=0)
        meat += (n / (n - 1)) * (dev.T @ dev)
    var = bread @ meat @ bread
    se = np.sqrt(np.diag(var))
    dof = npsu - nstr
    out = {}
    for i, name in enumerate(X.columns):
        t = beta[i] / se[i]
        out[name] = dict(
            est=float(beta[i]), se=float(se[i]),
            lo=float(beta[i] - stats.t.ppf(.975, dof) * se[i]),
            hi=float(beta[i] + stats.t.ppf(.975, dof) * se[i]),
            p=float(2 * stats.t.sf(abs(t), dof)))
    return dict(n=int(m.sum()), dof=int(dof), coef=out)


def wmean(d, y):
    s = d[y].dropna()
    return float(np.average(s, weights=d.loc[s.index, "wt"]))


OUTCOMES = ["BPXPLS", "pulse90", "pulse100", "BMXWT", "BMXBMI", "BMXWAIST",
            "BMXHT", "BMDAVSAD", "BMXARMC", "whtr", "obese", "waist_hi"]
LABELS = {"BPXPLS": "Pulse (bpm)", "pulse90": "Pulse >=90 bpm (%)",
          "pulse100": "Pulse >=100 bpm (%)", "BMXWT": "Weight (kg)",
          "BMXBMI": "BMI (kg/m^2)", "BMXWAIST": "Waist (cm)",
          "BMXHT": "Height (cm)", "BMDAVSAD": "Sagittal abdominal diameter (cm)",
          "BMXARMC": "Arm circumference (cm)", "whtr": "Waist-to-height ratio",
          "obese": "Obesity BMI>=30 (%)", "waist_hi": "Waist >=102M/88F cm (%)"}
PCT = {"pulse90", "pulse100", "obese", "waist_hi"}
SESSIONS = {0: "morning", 1: "afternoon", 2: "evening"}

sample = {
    "adults_nonpreg_with_session": int(len(df)),
    "by_session": {SESSIONS[int(k)]: int(v)
                   for k, v in df.PHDSESN.value_counts().sort_index().items()},
    "fast_hr_median_by_session": {
        SESSIONS[int(k)]: float(v)
        for k, v in df.groupby("PHDSESN").fast_hr.median().items()},
    "age_wmean_by_session": {
        SESSIONS[int(k)]: float(np.average(g.RIDAGEYR, weights=g.wt))
        for k, g in df.groupby("PHDSESN")},
    "female_wshare_by_session": {
        SESSIONS[int(k)]: float(np.average(g.RIAGENDR == 2, weights=g.wt))
        for k, g in df.groupby("PHDSESN")},
}
models, wmeans = {}, {}
for y in OUTCOMES:
    wmeans[y] = {SESSIONS[int(k)]: wmean(g, y) for k, g in df.groupby("PHDSESN")}
    models[y] = {
        "adj_PM": survey_wls(df, y, design(df, "pm")),
        "adj_3session": survey_wls(df, y, design(df, "3")),
        # Cautionary exhibit only -- do not claim (mediator/collider).
        "adj_PM_plusfast_DO_NOT_CLAIM": survey_wls(df, y, design(df, "pm", fast=True)),
        "adj_PM_2011_14": survey_wls(df[df.cycle <= 2013], y,
                                     design(df[df.cycle <= 2013], "pm")),
        "adj_PM_2015_18": survey_wls(df[df.cycle >= 2015], y,
                                     design(df[df.cycle >= 2015], "pm")),
        "adj_PM_male": survey_wls(df[df.RIAGENDR == 1], y,
                                  design(df[df.RIAGENDR == 1], "pm", sexstrat=True)),
        "adj_PM_female": survey_wls(df[df.RIAGENDR == 2], y,
                                    design(df[df.RIAGENDR == 2], "pm", sexstrat=True)),
    }
# Per-cycle pulse contrasts + pooled 2011-16 (effect must not depend on 2017-18).
per_cycle = {}
for cyc in [2011, 2013, 2015, 2017]:
    sub = df[df.cycle == cyc]
    per_cycle[str(cyc)] = {y: survey_wls(sub, y, design(sub, "pm"))
                           for y in ["BPXPLS", "pulse90", "pulse100"]}
sub = df[df.cycle <= 2015]
per_cycle["2011-16_pooled"] = {y: survey_wls(sub, y, design(sub, "pm"))
                               for y in ["BPXPLS", "pulse90", "pulse100"]}
# Fasting-restricted sensitivity: >=8 h fasters in both sessions
# (selects unusual afternoon/evening attendees -- interpret cautiously).
fast_ge8 = {y: survey_wls(df[df.fast_hr >= 8], y, design(df[df.fast_hr >= 8], "pm"))
            for y in ["BPXPLS", "pulse90", "pulse100", "BMXWT", "BMXBMI", "BMXWAIST"]}
sample["fast_ge8_by_session"] = {
    SESSIONS[int(k)]: int(v)
    for k, v in df[df.fast_hr >= 8].PHDSESN.value_counts().sort_index().items()}
quantiles = {SESSIONS[int(k)]: {str(q): float(g.BPXPLS.quantile(q))
                                for q in [0.10, 0.25, 0.50, 0.75, 0.90, 0.95]}
             for k, g in df.groupby("PHDSESN")}

os.makedirs(f"{BASE}/results", exist_ok=True)
os.makedirs(f"{BASE}/figures", exist_ok=True)
with open(f"{BASE}/results/summary.json", "w") as f:
    json.dump({"sample": sample, "weighted_means": wmeans, "models": models,
               "per_cycle_pulse": per_cycle, "fast_ge8": fast_ge8,
               "pulse_quantiles_unweighted": quantiles}, f, indent=1, default=str)


def row(y, model, coef, scale=None):
    scale = (100 if y in PCT else 1) if scale is None else scale
    c = models[y][model]["coef"][coef]
    return dict(outcome=LABELS[y], n=models[y][model]["n"],
                morning=round(wmeans[y]["morning"] * scale, 3),
                afternoon=round(wmeans[y]["afternoon"] * scale, 3),
                evening=round(wmeans[y]["evening"] * scale, 3),
                adj_est=round(c["est"] * scale, 3),
                ci_lo=round(c["lo"] * scale, 3), ci_hi=round(c["hi"] * scale, 3),
                p=c["p"])


# Table 1: pulse by session. Table 2: headline adjusted contrasts.
pd.DataFrame([row(y, "adj_PM", "PM_vs_AM")
              for y in ["BPXPLS", "pulse90", "pulse100"]]).to_csv(
    f"{BASE}/results/table1_pulse_by_session.csv", index=False)
t2 = []
for y in ["BPXPLS", "pulse90", "pulse100"]:
    scale = 100 if y in PCT else 1
    for contrast, model, coef in [
            ("PM (aft+eve) vs morning", "adj_PM", "PM_vs_AM"),
            ("afternoon vs morning", "adj_3session", "Aft_vs_AM"),
            ("evening vs morning", "adj_3session", "Eve_vs_AM")]:
        c = models[y][model]["coef"][coef]
        t2.append(dict(outcome=LABELS[y], contrast=contrast,
                       n=models[y][model]["n"], adj_est=round(c["est"] * scale, 3),
                       ci_lo=round(c["lo"] * scale, 3),
                       ci_hi=round(c["hi"] * scale, 3), p=c["p"]))
pd.DataFrame(t2).to_csv(f"{BASE}/results/table2_adjusted_contrasts.csv", index=False)
# Table 3: per-cycle + sensitivities for pulse (bpm).
t3 = []
for cyc, res in per_cycle.items():
    c = res["BPXPLS"]["coef"]["PM_vs_AM"]
    t3.append(dict(subset=f"cycle {cyc}", n=res["BPXPLS"]["n"],
                   adj_pm_minus_am_bpm=round(c["est"], 3),
                   ci_lo=round(c["lo"], 3), ci_hi=round(c["hi"], 3), p=c["p"]))
for name, model in [("2011-14", "adj_PM_2011_14"), ("2015-18", "adj_PM_2015_18"),
                    ("men", "adj_PM_male"), ("women", "adj_PM_female")]:
    c = models["BPXPLS"][model]["coef"]["PM_vs_AM"]
    t3.append(dict(subset=name, n=models["BPXPLS"][model]["n"],
                   adj_pm_minus_am_bpm=round(c["est"], 3),
                   ci_lo=round(c["lo"], 3), ci_hi=round(c["hi"], 3), p=c["p"]))
c = fast_ge8["BPXPLS"]["coef"]["PM_vs_AM"]
t3.append(dict(subset=">=8h fasters only", n=fast_ge8["BPXPLS"]["n"],
               adj_pm_minus_am_bpm=round(c["est"], 3),
               ci_lo=round(c["lo"], 3), ci_hi=round(c["hi"], 3), p=c["p"]))
pd.DataFrame(t3).to_csv(
    f"{BASE}/results/table3_per_cycle_and_sensitivities.csv", index=False)
# Table 4: anthropometry bounded nulls (+ fasting-adjusted cautionary column).
t4 = []
for y in OUTCOMES[3:]:
    r = row(y, "adj_PM", "PM_vs_AM")
    scale = 100 if y in PCT else 1
    cf = models[y]["adj_PM_plusfast_DO_NOT_CLAIM"]["coef"]["PM_vs_AM"]
    r["fasting_adjusted_DO_NOT_CLAIM"] = round(cf["est"] * scale, 3)
    t4.append(r)
pd.DataFrame(t4).to_csv(f"{BASE}/results/table4_anthropometry_nulls.csv", index=False)

# Figure: weighted mean pulse and threshold shares by session.
fig, axes = plt.subplots(1, 2, figsize=(9, 3.6))
sess = ["morning", "afternoon", "evening"]
axes[0].bar(sess, [wmeans["BPXPLS"][s] for s in sess], color="#4C72B0")
axes[0].set_ylim(0, 82)
axes[0].set_ylabel("Weighted mean pulse (bpm)")
axes[0].set_title("Mean pulse by attended session")
for i, s in enumerate(sess):
    axes[0].text(i, wmeans["BPXPLS"][s] + 0.2, f"{wmeans['BPXPLS'][s]:.1f}",
                 ha="center", fontsize=9)
x = np.arange(3)
axes[1].bar(x - 0.2, [wmeans["pulse90"][s] * 100 for s in sess], 0.4,
            label=">=90 bpm", color="#DD8452")
axes[1].bar(x + 0.2, [wmeans["pulse100"][s] * 100 for s in sess], 0.4,
            label=">=100 bpm", color="#C44E52")
axes[1].set_xticks(x, sess)
axes[1].set_ylabel("Weighted share (%)")
axes[1].set_title("Share crossing pulse thresholds")
axes[1].legend(frameon=False, fontsize=9)
for ax in axes:
    ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(f"{BASE}/figures/fig1_pulse_by_session.png", dpi=200)
plt.close(fig)

print(json.dumps(sample, indent=1))
for y in OUTCOMES:
    r = row(y, "adj_PM", "PM_vs_AM")
    print(f"{LABELS[y]:38s} n={r['n']:6d} "
          f"{r['morning']:.2f}/{r['afternoon']:.2f}/{r['evening']:.2f} "
          f"adj PM-AM {r['adj_est']:+.3f} [{r['ci_lo']:+.3f},{r['ci_hi']:+.3f}] "
          f"p={r['p']:.3g}")
for t in t3:
    print(f"pulse subset {t['subset']:18s} n={t['n']:6d} "
          f"{t['adj_pm_minus_am_bpm']:+.3f} [{t['ci_lo']:+.3f},{t['ci_hi']:+.3f}] "
          f"p={t['p']:.3g}")
