#!/usr/bin/env python3
"""PHQ-9 discriminant null + calcium falsification, NHANES 2011-18 (G-J).

These two rows were originally summary-transcribed into this record from
sibling analysis passes; this script reproduces them from the public-use
files so every number is scripted. It reruns each pass under its ORIGINAL
specification (labeled per row in the output), plus one sensitivity row
re-running PHQ-9 under this package's standard cohort/adjustment.

PHQ-9 (origin spec): age >=18, attended session known (PHDSESN 0/1/2),
complete PHQ-9 (DPQ010-DPQ090 each 0-3; refused/don't-know/missing -> NA,
total requires all 9 items). Adjusted: age (linear), sex, race/ethnicity
(RIDRETH3, ref NH White), education (DMDEDUC2 dummies, ref college grad;
refused/don't-know -> NA), income-to-poverty ratio, cycle fixed effects.
MEC weight/4; PSU-cluster sandwich (cluster = cycle x stratum x PSU) with
G/(G-1) correction; t p-values with G-1 df.

Calcium (origin spec = this package's standard): age >=20, nonpregnant,
attended session known. Total calcium LBXSCA, albumin LBXSAL (BIOPRO);
albumin-corrected calcium = LBXSCA + 0.8*(4.0 - LBXSAL). Adjusted:
age + age^2, sex, race/ethnicity, cycle, BMI. MEC weight/4; PSU-cluster
sandwich; normal p-values.

PHQ-9 sensitivity (package-standard): age >=20, nonpregnant, adjusted
age + age^2, sex, race/ethnicity, cycle, BMI; normal p-values.

Data: run download_data.py first (fetches .xpt into scratch outside
this package), or set OPENBIOLOGY_SCRATCH / NHANES_DATA_DIR to a
folder holding the .xpt files. Raw participant-level
data are not redistributed; output is aggregates only:
results/phq_calcium.csv.
"""
import os, tempfile
import numpy as np
import pandas as pd
from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = (os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH") or os.environ.get("NHANES_DATA_DIR")
        or os.path.join(tempfile.gettempdir(), "session-falsification-nulls-scratch"))
OUT = os.path.join(ROOT, "results")
os.makedirs(OUT, exist_ok=True)
os.environ.setdefault("TMPDIR", ROOT)

CYCLES = ["G", "H", "I", "J"]  # 2011-12, 2013-14, 2015-16, 2017-18


def load(files):
    """files: dict stem -> columns to keep. Merges on SEQN per cycle."""
    frames = []
    for cyc, suf in enumerate(CYCLES):
        m = None
        for stem, cols in files.items():
            f = pd.read_sas(os.path.join(DATA, f"{stem}_{suf}.xpt"), format="xport")
            f = f[[c for c in cols if c in f.columns]]
            m = f if m is None else m.merge(f, on="SEQN", how="left")
        m["cycle"] = cyc
        frames.append(m)
    df = pd.concat(frames, ignore_index=True)
    df["PHDSESN"] = df.PHDSESN.round()  # 0=morning (XPORT ~5e-79), 1=aft, 2=eve
    df = df[df.PHDSESN.isin([0, 1, 2])].copy()
    for c in df.columns:
        if c not in ["SEQN", "PHDSESN", "cycle"] and df[c].dtype.kind == "f":
            # XPORT zero quirk: true 0 read as ~5e-79 denormal. Restore 0
            # (valid response for DPQ items; labs/BMI are never truly 0).
            df.loc[df[c].abs() < 1e-30, c] = 0.0
    df["wt"] = df.WTMEC2YR / len(CYCLES)
    df["cluster"] = df.cycle * 10000 + df.SDMVSTRA * 10 + df.SDMVPSU
    return df


DEMO = ["SEQN", "RIAGENDR", "RIDAGEYR", "RIDRETH3", "RIDEXPRG", "DMDEDUC2",
        "INDFMPIR", "WTMEC2YR", "SDMVPSU", "SDMVSTRA"]
ITEMS = [f"DPQ0{i}0" for i in range(1, 10)]

# ---- PHQ-9 frame ----
phq = load({"DEMO": DEMO, "FASTQX": ["SEQN", "PHDSESN"],
            "BMX": ["SEQN", "BMXBMI"], "DPQ": ["SEQN"] + ITEMS})
for c in ITEMS:
    phq.loc[~phq[c].isin([0, 1, 2, 3]), c] = np.nan
phq["PHQ_total"] = phq[ITEMS].sum(axis=1, min_count=9)
phq["PHQ_ge10"] = np.where(phq.PHQ_total.isna(), np.nan, (phq.PHQ_total >= 10).astype(float))
phq["PHQ_ge5"] = np.where(phq.PHQ_total.isna(), np.nan, (phq.PHQ_total >= 5).astype(float))
for v in [1, 2, 3, 4]:  # education dummies, ref 5 = college graduate.
    phq[f"EDU{v}"] = (phq.DMDEDUC2 == v).astype(float)
# Origin-spec quirk, kept for exact reproduction and disclosed in README:
# refused/don't-know (7/9) -> NA (dropped), but education missing entirely
# (DMDEDUC2 is asked at age 20+, so 18-19-year-olds) -> all dummies 0,
# i.e. coded as the college-graduate reference category.
phq.loc[phq.DMDEDUC2.isin([7, 9]), ["EDU1", "EDU2", "EDU3", "EDU4"]] = np.nan

# ---- Calcium frame ----
ca = load({"DEMO": DEMO, "FASTQX": ["SEQN", "PHDSESN"],
           "BMX": ["SEQN", "BMXBMI"], "BIOPRO": ["SEQN", "LBXSCA", "LBXSAL"]})
ca = ca[(ca.RIDAGEYR >= 20) & (ca.RIDEXPRG != 1)].copy()
ca["corrCa"] = ca.LBXSCA + 0.8 * (4.0 - ca.LBXSAL)
ca["corrCa_gt10.5"] = np.where(ca.corrCa.isna(), np.nan, (ca.corrCa > 10.5).astype(float))


def design_phq_origin(d):
    cols = [np.ones(len(d)), (d.PHDSESN == 1).astype(float), (d.PHDSESN == 2).astype(float),
            d.RIDAGEYR.values.astype(float), (d.RIAGENDR == 2).astype(float),
            d.INDFMPIR.values.astype(float)]
    for v in [1, 2, 3, 4]:  # education dummies (see quirk note above)
        cols.append(d[f"EDU{v}"].values.astype(float))
    for v in [1, 2, 4, 6, 7]:  # race/ethnicity, ref 3 = NH White
        cols.append((d.RIDRETH3 == v).astype(float))
    for c in [1, 2, 3]:
        cols.append((d.cycle == c).astype(float))
    return np.column_stack(cols)


def design_standard(d):
    cols = [np.ones(len(d)), (d.PHDSESN == 1).astype(float), (d.PHDSESN == 2).astype(float),
            d.RIDAGEYR / 10, (d.RIDAGEYR / 10) ** 2, (d.RIAGENDR == 2).astype(float)]
    for v in [2, 3, 4, 6, 7]:  # race/ethnicity, ref 1 (as in 01 battery)
        cols.append((d.RIDRETH3 == v).astype(float))
    for c in [1, 2, 3]:
        cols.append((d.cycle == c).astype(float))
    cols.append(d.BMXBMI.values.astype(float))
    return np.column_stack(cols)


def wls(d, ycol, design_fn, need, dof_corr=False, t_p=False):
    d = d.dropna(subset=need + [ycol, "wt", "cluster"])
    X = design_fn(d)
    y = d[ycol].values.astype(float)
    w = d.wt.values
    XtW = X.T * w
    inv = np.linalg.pinv(XtW @ X)
    beta = inv @ (XtW @ y)
    resid = y - X @ beta
    score = X * (w * resid)[:, None]
    meat = np.zeros((X.shape[1], X.shape[1]))
    codes = pd.factorize(d.cluster.values)[0]
    for k in range(codes.max() + 1):
        s = score[codes == k].sum(axis=0)
        meat += np.outer(s, s)
    cov = inv @ meat @ inv
    G = codes.max() + 1
    if dof_corr:
        cov = cov * (G / (G - 1))
    se = np.sqrt(np.diag(cov))

    def pval(est, s):
        z = abs(est / s)
        return float(2 * stats.t.sf(z, G - 1)) if t_p else float(2 * stats.norm.sf(z))

    out = {"adj_n": int(len(d))}
    for i, name in [(1, "aft_morn"), (2, "eve_morn")]:
        out[name] = float(beta[i])
        out[name + "_se"] = float(se[i])
        out[name + "_p"] = pval(beta[i], se[i])
    diff = beta[2] - beta[1]
    dse = float(np.sqrt(max(cov[2, 2] + cov[1, 1] - 2 * cov[1, 2], 0)))
    out["eve_aft"], out["eve_aft_se"], out["eve_aft_p"] = float(diff), dse, pval(diff, dse)
    return out


def row(outcome, spec, unit, df, col, is_label, design_fn, need, **kw):
    scale = 100 if is_label else 1
    r = {"outcome": outcome, "spec": spec, "unit": unit}
    for s, lab in [(0, "morn"), (1, "aft"), (2, "eve")]:
        sub = df[df.PHDSESN == s].dropna(subset=[col])
        r[lab] = float(np.average(sub[col], weights=sub.wt)) * scale
        r["n_" + lab] = int(len(sub))
        r["events_" + lab] = int((sub[col] == 1).sum()) if is_label else ""
    res = wls(df, col, design_fn, need, **kw)
    r["adj_n"] = res["adj_n"]
    for k in ["aft_morn", "eve_morn", "eve_aft"]:
        est, se = res[k] * scale, res[k + "_se"] * scale
        r[f"adj_{k}"] = est
        r[f"adj_{k}_se"] = se
        r[f"adj_{k}_lo"] = est - 1.96 * se
        r[f"adj_{k}_hi"] = est + 1.96 * se
        r[f"adj_{k}_p"] = res[k + "_p"]
    print(outcome, spec, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})
    return r


rows = []
# PHQ-9, origin spec (age >=18; education/PIR adjustment)
phq18 = phq[phq.RIDAGEYR >= 18].copy()
need_phq = ["PHDSESN", "RIDAGEYR", "RIAGENDR", "INDFMPIR", "EDU1", "EDU2", "EDU3", "EDU4", "RIDRETH3", "cycle"]
for name, col, lab in [("PHQ9_total", "PHQ_total", False), ("PHQ9_ge10", "PHQ_ge10", True),
                       ("PHQ9_ge5", "PHQ_ge5", True)] + [(c, c, False) for c in ITEMS]:
    rows.append(row(name, "phq_origin_age18_edu_pir", "pp" if lab else "points",
                    phq18, col, lab, design_phq_origin, need_phq, dof_corr=True, t_p=True))
# PHQ-9 sensitivity, package-standard spec (age >=20 nonpregnant; BMI adjustment)
phq20 = phq[(phq.RIDAGEYR >= 20) & (phq.RIDEXPRG != 1)].copy()
need_std = ["PHDSESN", "RIDAGEYR", "RIAGENDR", "RIDRETH3", "cycle", "BMXBMI"]
for name, col, lab in [("PHQ9_total", "PHQ_total", False), ("PHQ9_ge10", "PHQ_ge10", True)]:
    rows.append(row(name, "package_standard_age20_bmi", "pp" if lab else "points",
                    phq20, col, lab, design_standard, need_std))
# Calcium, package-standard spec (age >=20 nonpregnant; BMI adjustment)
for name, col, lab, unit in [("calcium_total", "LBXSCA", False, "mg/dL"),
                             ("albumin", "LBXSAL", False, "g/dL"),
                             ("calcium_corrected", "corrCa", False, "mg/dL"),
                             ("corrCa_gt10.5", "corrCa_gt10.5", True, "pp")]:
    rows.append(row(name, "package_standard_age20_bmi", unit,
                    ca, col, lab, design_standard, need_std))

pd.DataFrame(rows).to_csv(os.path.join(OUT, "phq_calcium.csv"), index=False)
print("wrote", os.path.join(OUT, "phq_calcium.csv"), len(rows), "rows")
