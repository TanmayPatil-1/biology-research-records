#!/usr/bin/env python3
"""Discovery analysis: serum potassium by attended exam session, NHANES 2011-2018.

Adults >=20, nonpregnant, attended session PHDSESN 0/1/2 = morning/afternoon/
evening. MEC weights/4; survey-weighted means/prevalences; weighted linear
probability / linear models adjusted for age+age^2, sex, race/ethnicity
(RIDRETH3), cycle, BMI, with PSU-cluster sandwich variance (cluster =
cycle-stratum-PSU). Sensitivities: +fasting hours; per-cycle evening contrast.

This is the potassium-focused extract of the original multi-analyte session
screen (kill criteria were pre-stated there: a label survived only if the
adjusted session contrast was >=1pp, p<.01, same sign in >=3/4 cycles, and
persisted after fasting adjustment). Model code and covariate set are
unchanged from that screen, so the potassium numbers reproduce exactly.

Claim discipline: attended != assigned session (switching allowed);
morning session is bundled with overnight fasting; no clock time in public
files (session only); a single K<3.5 value is a label, not a diagnosis.

Reads scratch/*.xpt outside the package (see ../download_data.py); writes aggregate results only to
../results/discovery_2011_2018.csv and .json. No participant-level output.
"""
import json
import os
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

BASE = Path(__file__).resolve().parent.parent
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
            or Path(tempfile.gettempdir()) / "evening-hypokalemia-session-scratch")
OUT = BASE / "results"
OUT.mkdir(exist_ok=True)

frames = []
for cyc, suf in enumerate(["G", "H", "I", "J"]):
    d = pd.read_sas(DATA / f"DEMO_{suf}.xpt", format="xport")[
        ["SEQN", "RIAGENDR", "RIDAGEYR", "RIDRETH3", "RIDEXPRG", "WTMEC2YR", "SDMVPSU", "SDMVSTRA"]]
    f = pd.read_sas(DATA / f"FASTQX_{suf}.xpt", format="xport")[["SEQN", "PHDSESN", "PHAFSTHR", "PHAFSTMN"]]
    b = pd.read_sas(DATA / f"BIOPRO_{suf}.xpt", format="xport")[["SEQN", "LBXSKSI"]]
    x = pd.read_sas(DATA / f"BMX_{suf}.xpt", format="xport")[["SEQN", "BMXBMI"]]
    m = d.merge(f, on="SEQN").merge(b, on="SEQN").merge(x, on="SEQN")
    m["cycle"] = cyc
    frames.append(m)
df = pd.concat(frames, ignore_index=True)
df["PHDSESN"] = df.PHDSESN.round()  # 0=morning (XPORT reads as ~5e-79), 1=aft, 2=eve
df = df[(df.RIDAGEYR >= 20) & (df.RIDEXPRG != 1) & (df.PHDSESN.isin([0, 1, 2]))].copy()
for c in df.columns:
    if c not in ["SEQN", "PHDSESN", "cycle"]:
        df.loc[df[c].abs() < 1e-4, c] = np.nan
df["wt"] = df.WTMEC2YR / 4
df["fast_hr"] = df.PHAFSTHR + df.PHAFSTMN / 60
df["cluster"] = df.cycle * 10000 + df.SDMVSTRA * 10 + df.SDMVPSU
df["stra_id"] = df.cycle.astype(str) + "_" + df.SDMVSTRA.astype(str)
df["psu_id"] = df.stra_id + "_" + df.SDMVPSU.astype(str)
for name, cond in [("K_lt_3.5", df.LBXSKSI < 3.5), ("K_gt_5.0", df.LBXSKSI > 5.0),
                   ("K_gt_5.5", df.LBXSKSI > 5.5)]:
    df[name] = np.where(df.LBXSKSI.isna(), np.nan, cond.astype(float))


def design(d, extra_fast=False, use_cycle=True):
    cols = [np.ones(len(d)), (d.PHDSESN == 1).astype(float), (d.PHDSESN == 2).astype(float),
            d.RIDAGEYR / 10, (d.RIDAGEYR / 10) ** 2, (d.RIAGENDR == 2).astype(float)]
    for r in [2, 3, 4, 6, 7]:
        cols.append((d.RIDRETH3 == r).astype(float))
    if use_cycle:
        for c in [1, 2, 3]:
            cols.append((d.cycle == c).astype(float))
    cols.append(d.BMXBMI)
    if extra_fast:
        cols.append(d.fast_hr)
    return np.column_stack(cols)


def wls(d, ycol, extra_fast=False, use_cycle=True):
    cols_needed = ["PHDSESN", "RIDAGEYR", "RIAGENDR", "RIDRETH3", "cycle", "BMXBMI",
                   "wt", "cluster", ycol] + (["fast_hr"] if extra_fast else [])
    d = d.dropna(subset=cols_needed)
    if len(d) < 200:
        return None
    X = design(d, extra_fast, use_cycle)
    y = d[ycol].values.astype(float)
    w = d.wt.values
    XtW = X.T * w
    inv = np.linalg.pinv(XtW @ X)
    beta = inv @ (XtW @ y)
    resid = y - X @ beta
    score = X * (w * resid)[:, None]  # PSU cluster sandwich
    meat = np.zeros((X.shape[1], X.shape[1]))
    for _, idx in pd.Series(np.arange(len(d))).groupby(d.cluster.values):
        s = score[idx.values].sum(axis=0)
        meat += np.outer(s, s)
    cov = inv @ meat @ inv
    se = np.sqrt(np.diag(cov))
    out = {"n": int(len(d))}
    for i, name in [(1, "aft"), (2, "eve")]:
        out[name] = float(beta[i])
        out[name + "_se"] = float(se[i])
        out[name + "_p"] = float(2 * stats.norm.sf(abs(beta[i] / se[i])))
    diff = beta[2] - beta[1]
    var = cov[2, 2] + cov[1, 1] - 2 * cov[1, 2]
    out["eve_minus_aft"] = float(diff)
    out["eve_minus_aft_se"] = float(np.sqrt(max(var, 0)))
    out["eve_minus_aft_p"] = float(2 * stats.norm.sf(abs(diff / np.sqrt(max(var, 1e-18)))))
    return out


def wmean_se(d, col):
    """Survey-weighted mean with Taylor-linearized SE (strata/PSU)."""
    d = d.dropna(subset=[col, "wt"])
    w, y = d.wt.values, d[col].values.astype(float)
    mu = np.average(y, weights=w)
    infl = w * (y - mu) / w.sum()
    sdf = pd.DataFrame({"infl": infl, "stra": d.stra_id.values, "psu": d.psu_id.values})
    pt = sdf.groupby(["stra", "psu"]).infl.sum()
    var = 0.0
    for _, grp in pt.groupby(level=0):
        nh = len(grp)
        if nh > 1:
            var += nh / (nh - 1) * ((grp - grp.mean()) ** 2).sum()
    events = int((y == 1).sum()) if set(np.unique(y)) <= {0.0, 1.0} else None
    return float(mu), float(np.sqrt(var)), int(len(d)), events


OUTCOMES = [("potassium_mmol_L", "LBXSKSI", False), ("K_lt_3.5", "K_lt_3.5", True),
            ("K_gt_5.0", "K_gt_5.0", True), ("K_gt_5.5", "K_gt_5.5", True)]
rows, per_cycle = [], []
for name, col, is_lab in OUTCOMES:
    scale = 100 if is_lab else 1
    r = {"outcome": name, "type": "label_pct" if is_lab else "continuous"}
    for s, lab in [(0, "morn"), (1, "aft"), (2, "eve")]:
        mu, se, n, ev = wmean_se(df[df.PHDSESN == s], col)
        r[lab] = mu * scale
        r[lab + "_se"] = se * scale
        r["n_" + lab] = n
        r["events_" + lab] = ev
    for pre, res in [("adj", wls(df, col)), ("fastadj", wls(df, col, True))]:
        if res:
            for k in ["aft", "eve", "eve_minus_aft"]:
                r[f"{pre}_{k}"] = res[k] * scale
                r[f"{pre}_{k}_se"] = res[k + "_se"] * scale
                r[f"{pre}_{k}_lo"] = (res[k] - 1.96 * res[k + "_se"]) * scale
                r[f"{pre}_{k}_hi"] = (res[k] + 1.96 * res[k + "_se"]) * scale
                r[f"{pre}_{k}_p"] = res[k + "_p"]
            r[pre + "_n"] = res["n"]
    rows.append(r)
    for c, cyc_lab in enumerate(["2011-2012", "2013-2014", "2015-2016", "2017-2018"]):
        res = wls(df[df.cycle == c], col, use_cycle=False)
        if res:
            per_cycle.append({"outcome": name, "cycle": cyc_lab, "n": res["n"],
                              "adj_aft": res["aft"] * scale, "adj_aft_se": res["aft_se"] * scale,
                              "adj_eve": res["eve"] * scale, "adj_eve_se": res["eve_se"] * scale,
                              "adj_eve_lo": (res["eve"] - 1.96 * res["eve_se"]) * scale,
                              "adj_eve_hi": (res["eve"] + 1.96 * res["eve_se"]) * scale,
                              "adj_eve_p": res["eve_p"]})

res_df = pd.DataFrame(rows)
res_df.to_csv(OUT / "discovery_2011_2018.csv", index=False)
pd.DataFrame(per_cycle).to_csv(OUT / "discovery_per_cycle.csv", index=False)
meta = {
    "era": "2011-2018", "n_total_session_cohort": int(len(df)),
    "n_session": {str(int(k)): int(v) for k, v in df.PHDSESN.value_counts().sort_index().items()},
    "fast_hr_wmean": {str(s): wmean_se(df[df.PHDSESN == s], "fast_hr")[0] for s in [0, 1, 2]},
    "age_wmean": {str(s): wmean_se(df[df.PHDSESN == s], "RIDAGEYR")[0] for s in [0, 1, 2]},
    "model": "weighted LPM/OLS adj age+age^2, sex, race/ethnicity (RIDRETH3), cycle, BMI; "
             "MEC weights/4; PSU-cluster sandwich",
}
json.dump({"meta": meta, "results": rows, "per_cycle": per_cycle},
          open(OUT / "discovery_2011_2018.json", "w"), indent=1, default=str)
print(res_df.to_string(index=False))
print(json.dumps(meta, indent=1))
