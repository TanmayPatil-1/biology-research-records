"""FIB-4 pathway performance in prediabetes — NHANES 2017-Mar 2020.

Question: ADA Standards recommend FIB-4 screening for liver fibrosis in
prediabetes as well as type 2 diabetes. Does the guideline pathway
(flag FIB-4 >= 1.3 for elastography/referral) actually sort fibrosis risk
in prediabetes, and what referral burden does it create?

Design: cross-sectional detection analysis in the NHANES 2017-Mar 2020
pre-pandemic pooled file (P_*), adults >= 18, non-pregnant, valid
vibration-controlled transient elastography (>= 10 measures, LSM
IQR/median < 30%). Survey-weighted throughout (MEC weights, WTMECPRP).

Definitions (pre-specified before outcome numbers were computed):
  Prediabetes    HbA1c 5.7-6.4% and no diagnosed diabetes (DIQ010 != 1;
                 note: missing DIQ010 counts as not diagnosed)
  T2D (contrast) DIQ010 == 1 or HbA1c >= 6.5%
  Normoglycemia  HbA1c < 5.7% (and not T2D by the rule above)
  Outcome        liver stiffness LSM >= 8 kPa (primary; >= 9.7 and
                 >= 12 kPa as sensitivities). LSM is a surrogate
                 reference standard, not biopsy.
  Scores         FIB-4 = age*AST / (platelets * sqrt(ALT))
                 SAFE  = 2.97*age + 5.99*min(BMI, 40) + 154.85*ln(AST)
                         (published SAFE caps the BMI term at 40; an
                         earlier version of this package omitted the cap
                         and overstated SAFE AUC -- see METHODS_NOTE.md)
                         - 58.23*ln(ALT) + 195.48*ln(globulin)
                         - 141.61*ln(platelets) + 62.85*diabetes - 75
                         (published SAFE formula, Sripongpun et al.,
                         Hepatology 2023: BMI is capped at 40;
                         diabetes = diagnosed or HbA1c >= 6.5%)
                 NFS   = -1.675 + 0.037*age + 0.094*BMI + 1.13*IFG_DM
                         + 0.99*AST/ALT - 0.013*platelets - 0.66*albumin
                         (IFG_DM fixed at 1, correct for the prediabetes
                         and T2D arms; it overstates NFS slightly in the
                         normoglycemia contrast arm — see README limits)
  Flag rules     >= 1.3 (guideline), age-adjusted (>= 1.3 if < 65 y,
                 >= 2.0 if >= 65 y), >= 2.67 (rule-in band)
  Bands          pd.cut right-inclusive: (0, 1.30], (1.30, 2.67], > 2.67,
                 labelled <1.30 / 1.30-2.67 / >2.67 as in the guideline

FIB-4 has no published absolute-risk equation, so "calibration" here is
guideline-category yield (observed LSM >= 8 prevalence per band), not a
calibration intercept/slope. This is detection of prevalent elastography
abnormality, not prediction of incident cirrhosis.

AUCs are survey-weighted Mann-Whitney statistics computed on the raw
scores. (An earlier internal pipeline clipped scores to [0, 1] before
computing AUCs, distorting them; see ../METHODS_NOTE.md. This script
never clips scores. Band yields and threshold metrics were unaffected.)

CIs for the headline prediabetes AUCs use a PSU-within-strata cluster
bootstrap (B = 2000, seed 20261229). The paired SAFE-minus-FIB-4 AUC
difference (complete cases with both scores) uses the same PSU resamples
for both scores within each replicate (B = 2000, fresh rng at seed
20261229, separate from the headline/ADA rng so it does not perturb
that bootstrap stream) and is written
to results/table9_paired_safe_fib4.csv and results.json. A sensitivity
ADA-prioritized definition adding the triglyceride CMRF where available
(fasting-subsample P_TRIGLY LBXTR >= 150 mg/dL or lipid-lowering Rx;
MEC weights retained -- a where-available sensitivity, not a
fasting-subsample-weighted estimate) is a row of
results/table7_ada_prioritized.csv; the primary definition excludes the
triglyceride criterion. Undefined operating characteristics (e.g. NPV
when a rule flags everyone, so nobody is unflagged) are emitted as
null in results.json, never as bare NaN.

Usage:
  python3 code/download_nhanes.py            # fetch P_*.xpt into scratch outside the package
  python3 code/analysis.py                   # writes results/*.csv + .json
  python3 code/analysis.py --data-dir DIR --out-dir DIR

Requires: Python 3.10+, numpy, pandas. No other dependencies.
"""
import argparse
import json
import math
import os
import tempfile

import numpy as np
import pandas as pd

SEED = 20261229


# ---------------------------------------------------------------- metrics
def weighted_auc(y, score, w):
    """Survey-weighted AUC (Mann-Whitney with tie correction).

    Computed on raw scores via ranks — scores are never clipped to [0, 1].
    """
    y = np.asarray(y, dtype=float)
    s = np.asarray(score, dtype=float)
    w = np.asarray(w, dtype=float)
    m = np.isfinite(y) & np.isfinite(s) & np.isfinite(w) & (w > 0)
    y, s, w = y[m], s[m], w[m]
    uniq, inv = np.unique(s, return_inverse=True)
    wp = np.bincount(inv, weights=w * y, minlength=len(uniq))
    wn = np.bincount(inv, weights=w * (1 - y), minlength=len(uniq))
    wn_below = np.cumsum(wn) - wn
    den = wp.sum() * wn.sum()
    return float((wp * (wn_below + 0.5 * wn)).sum() / den) if den > 0 else np.nan


def psu_cluster_bootstrap_ci(d, score_col, y_col="lsm8", B=2000, rng=None):
    """Resample PSUs within strata (SDMVSTRA/SDMVPSU); percentile 95% CI."""
    rng = rng or np.random.default_rng(SEED)
    # Multiplicity-weight form of PSU resampling: a PSU drawn k times
    # contributes its rows with weight x k (equivalent to concatenating
    # k copies, without materializing them).
    psu_key = list(zip(d.SDMVSTRA.values, d.SDMVPSU.values))
    strata = {}
    for k in psu_key:
        strata.setdefault(k[0], set()).add(k)
    strata = {s: sorted(v) for s, v in strata.items()}
    y = d[y_col].values.astype(float)
    score = d[score_col].values.astype(float)
    w0 = d.WTMECPRP.values.astype(float)
    aucs = []
    for _ in range(B):
        mult = {}
        for s, keys in strata.items():
            for idx in rng.integers(0, len(keys), size=len(keys)):
                mult[keys[idx]] = mult.get(keys[idx], 0) + 1
        w = w0 * np.array([mult.get(k, 0) for k in psu_key], dtype=float)
        if len(np.unique(y[w > 0])) < 2:
            continue
        aucs.append(weighted_auc(y, score, w))
    aucs = np.array(aucs)
    return {"B": int(len(aucs)),
            "ci_lo": float(np.percentile(aucs, 2.5)),
            "ci_hi": float(np.percentile(aucs, 97.5)),
            "se": float(aucs.std(ddof=1))}


def paired_auc_difference_ci(d, score_a, score_b, y_col="lsm8", B=2000,
                               rng=None):
    """Paired AUC difference (score_a - score_b) on the same rows.

    PSU-within-strata cluster bootstrap; both AUCs are recomputed on the
    same resample in each replicate, so the CI is for the paired
    difference, not a difference of independent CIs. The caller passes a
    separately seeded rng so this does not shift the headline/ADA
    bootstrap stream.
    """
    rng = rng if rng is not None else np.random.default_rng(SEED)
    psu_key = list(zip(d.SDMVSTRA.values, d.SDMVPSU.values))
    strata = {}
    for k in psu_key:
        strata.setdefault(k[0], set()).add(k)
    strata = {s: sorted(v) for s, v in strata.items()}
    y = d[y_col].values.astype(float)
    a = d[score_a].values.astype(float)
    b = d[score_b].values.astype(float)
    w0 = d.WTMECPRP.values.astype(float)
    diffs = []
    for _ in range(B):
        mult = {}
        for s, keys in strata.items():
            for idx in rng.integers(0, len(keys), size=len(keys)):
                mult[keys[idx]] = mult.get(keys[idx], 0) + 1
        w = w0 * np.array([mult.get(k, 0) for k in psu_key], dtype=float)
        if len(np.unique(y[w > 0])) < 2:
            continue
        diffs.append(weighted_auc(y, a, w) - weighted_auc(y, b, w))
    diffs = np.array(diffs)
    return {"B": int(len(diffs)),
            "ci_lo": float(np.percentile(diffs, 2.5)),
            "ci_hi": float(np.percentile(diffs, 97.5)),
            "se": float(diffs.std(ddof=1))}


def flag_metrics(d, flag, y_col="lsm8"):
    """Weighted operating characteristics of a binary flag rule."""
    y, w, f = d[y_col].values, d.WTMECPRP.values, np.asarray(flag, dtype=float)
    tp = w[(f == 1) & (y == 1)].sum()
    fp = w[(f == 1) & (y == 0)].sum()
    fn = w[(f == 0) & (y == 1)].sum()
    tn = w[(f == 0) & (y == 0)].sum()
    # Undefined ratios (zero denominator, e.g. NPV when everyone is
    # flagged) are None -> null in JSON / empty in CSV, never NaN.
    return {
        "frac_flagged_w": float((tp + fp) / w.sum()) if w.sum() else None,
        "sens_w": float(tp / (tp + fn)) if tp + fn else None,
        "spec_w": float(tn / (tn + fp)) if tn + fp else None,
        "ppv_w": float(tp / (tp + fp)) if tp + fp else None,
        "npv_w": float(tn / (tn + fn)) if tn + fn else None,
        "flagged_per_true_case_w": float((tp + fp) / tp) if tp else None,
        "missed_frac_of_cases_w": float(fn / (tp + fn)) if tp + fn else None,
    }


def band_yield(d):
    bands = pd.cut(d.FIB4, [0, 1.30, 2.67, 100],
                   labels=["<1.30", "1.30-2.67", ">2.67"])
    rows = []
    for b, g in d.groupby(bands, observed=True):
        rows.append({
            "band": str(b), "n": int(len(g)),
            "events_lsm8": int(g.lsm8.sum()),
            "obs_lsm8_w": float(np.average(g.lsm8, weights=g.WTMECPRP)),
            "obs_lsm12_w": float(np.average(g.lsm12, weights=g.WTMECPRP)),
        })
    order = {"<1.30": 0, "1.30-2.67": 1, ">2.67": 2}
    return sorted(rows, key=lambda r: order[r["band"]])


# ------------------------------------------------------------------- data
def load_cohort(data_dir):
    def load(name, cols):
        return pd.read_sas(os.path.join(data_dir, name + ".xpt"),
                           format="xport")[cols]

    demo = load("P_DEMO", ["SEQN", "RIAGENDR", "RIDAGEYR", "RIDRETH3",
                           "RIDEXPRG", "WTMECPRP", "SDMVSTRA", "SDMVPSU"])
    parts = [
        load("P_BMX", ["SEQN", "BMXBMI", "BMXWAIST"]),
        load("P_LUX", ["SEQN", "LUANMVGP", "LUXSMED", "LUXSIQRM", "LUXCAPM"]),
        # LBXSATSI = ALT, LBXSASSI = AST, LBXSAL = albumin, LBXSGB = globulin
        load("P_BIOPRO", ["SEQN", "LBXSATSI", "LBXSASSI", "LBXSAL", "LBXSGB"]),
        load("P_CBC", ["SEQN", "LBXPLTSI"]),
        load("P_DIQ", ["SEQN", "DIQ010", "DIQ160"]),
        load("P_GHB", ["SEQN", "LBXGH"]),
        load("P_ALQ", ["SEQN", "ALQ151", "ALQ130"]),
        load("P_HEQ", ["SEQN", "HEQ010", "HEQ030"]),
        load("P_HDL", ["SEQN", "LBDHDD"]),
        load("P_BPQ", ["SEQN", "BPQ020", "BPQ050A", "BPQ080", "BPQ100D"]),
        load("P_MCQ", ["SEQN", "MCQ160B", "MCQ160C", "MCQ160D",
                       "MCQ160E", "MCQ160F"]),
        load("P_BPXO", ["SEQN", "BPXOSY1", "BPXODI1", "BPXOSY2", "BPXODI2",
                        "BPXOSY3", "BPXODI3"]),
        # LBXTR = fasting triglycerides (mg/dL), fasting subsample only;
        # used only for the where-available triglyceride-CMRF sensitivity
        # ADA-prioritized definition (primary definition excludes it).
        load("P_TRIGLY", ["SEQN", "LBXTR"]),
    ]
    df = demo
    for p in parts:
        df = df.merge(p, on="SEQN", how="left")
    flow = [f"merged {len(df)}"]

    df = df[(df.RIDAGEYR >= 18) & (df.RIDEXPRG != 1)].copy()
    flow.append(f"adults >=18, non-pregnant: {len(df)}")

    # elastography selection (before restricting to valid exams)
    df["valid_lux"] = (df.LUANMVGP >= 10) & (df.LUXSIQRM < 30) & df.LUXSMED.notna()
    sel = df.dropna(subset=["BMXBMI"])
    selection = {
        "n_adult_bmi": int(len(sel)),
        "frac_valid_w": float(np.average(sel.valid_lux, weights=sel.WTMECPRP)),
        "bmi_valid_w": float(np.average(sel[sel.valid_lux].BMXBMI,
                                        weights=sel[sel.valid_lux].WTMECPRP)),
        "bmi_invalid_w": float(np.average(sel[~sel.valid_lux].BMXBMI,
                                          weights=sel[~sel.valid_lux].WTMECPRP)),
        "frac_valid_bmi_ge40_w": float(np.average(
            sel[sel.BMXBMI >= 40].valid_lux,
            weights=sel[sel.BMXBMI >= 40].WTMECPRP)),
        "frac_valid_bmi_lt25_w": float(np.average(
            sel[sel.BMXBMI < 25].valid_lux,
            weights=sel[sel.BMXBMI < 25].WTMECPRP)),
    }

    df = df[df.valid_lux].copy()
    flow.append(f"valid elastography: {len(df)}")

    df["FIB4"] = df.RIDAGEYR * df.LBXSASSI / (df.LBXPLTSI * np.sqrt(df.LBXSATSI))
    df["diab_ind"] = ((df.DIQ010 == 1) | (df.LBXGH >= 6.5)).astype(float)
    # Published SAFE caps BMI at 40 (Sripongpun et al., Hepatology 2023).
    df["SAFE"] = (2.97 * df.RIDAGEYR + 5.99 * df.BMXBMI.clip(upper=40)
                  + 154.85 * np.log(df.LBXSASSI) - 58.23 * np.log(df.LBXSATSI)
                  + 195.48 * np.log(df.LBXSGB) - 141.61 * np.log(df.LBXPLTSI)
                  + 62.85 * df.diab_ind - 75)
    df["NFS"] = (-1.675 + 0.037 * df.RIDAGEYR + 0.094 * df.BMXBMI + 1.13 * 1
                 + 0.99 * df.LBXSASSI / df.LBXSATSI
                 - 0.013 * df.LBXPLTSI - 0.66 * df.LBXSAL)
    for t in (8, 9.7, 10, 12):
        df[f"lsm{t}"] = (df.LUXSMED >= t).astype(float)
    df["glycemic"] = np.where(
        df.diab_ind == 1, "T2D",
        np.where((df.LBXGH >= 5.7) & (df.LBXGH <= 6.4) & (df.DIQ010 != 1),
                 "Prediabetes",
                 np.where(df.LBXGH < 5.7, "Normoglycemia", np.nan)))
    df["race"] = df.RIDRETH3.map({1: "Mexican American", 2: "Other Hispanic",
                                  3: "NH White", 4: "NH Black", 6: "NH Asian",
                                  7: "Other/multiracial"})
    df["sex"] = df.RIAGENDR.map({1: "Male", 2: "Female"})
    df["age65"] = np.where(df.RIDAGEYR >= 65, "65+", "<65")
    df["flag13"] = (df.FIB4 >= 1.3).astype(float)
    df["ada_flag"] = np.where(df.RIDAGEYR >= 65, df.FIB4 >= 2.0,
                              df.FIB4 >= 1.3).astype(float)
    df["flag267"] = (df.FIB4 >= 2.67).astype(float)
    return df, flow, selection


def arm_frame(df, arm):
    d = df[df.glycemic == arm].dropna(subset=["FIB4", "WTMECPRP"])
    return d[d.WTMECPRP > 0].copy()


# ------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=(
        os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
        or os.path.join(tempfile.gettempdir(), "fib4-prediabetes-scratch")),
        help="scratch dir holding raw XPTs, outside this package")
    ap.add_argument("--out-dir", default="results")
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    rng = np.random.default_rng(SEED)

    df, flow, selection = load_cohort(args.data_dir)
    res = {"flow": flow, "elastography_selection": selection}
    print("\n".join(flow))

    # Table 1: cohort by glycemic arm
    t1, t2, t3, t4 = [], [], [], []
    for arm in ["Prediabetes", "T2D", "Normoglycemia"]:
        d = arm_frame(df, arm)
        entry = {"n": int(len(d))}
        for t in (8, 9.7, 10, 12):
            entry[f"lsm{t}_events"] = int(d[f"lsm{t}"].sum())
            entry[f"lsm{t}_prev_w"] = float(np.average(d[f"lsm{t}"],
                                                       weights=d.WTMECPRP))
            for score in ["FIB4", "SAFE", "NFS"]:
                dd = d.dropna(subset=[score])
                entry[f"{score}_auc_lsm{t}_w"] = weighted_auc(
                    dd[f"lsm{t}"].values, dd[score].values, dd.WTMECPRP.values)
                entry[f"{score}_n"] = int(len(dd))
                t2.append({"arm": arm, "outcome": f"LSM>={t}", "score": score,
                           "n": int(len(dd)),
                           "events": int(dd[f"lsm{t}"].sum()),
                           "auc_w": entry[f"{score}_auc_lsm{t}_w"],
                           "auc_ci_lo": None, "auc_ci_hi": None,
                           "ci_method": None})
        entry["band_yield"] = band_yield(d)
        for flag in ["flag13", "ada_flag", "flag267"]:
            entry[flag] = flag_metrics(d, d[flag].values)
            t4.append({"arm": arm, "rule": flag, **entry[flag]})
        for r in entry["band_yield"]:
            t3.append({"arm": arm, **r})
        # net benefit of the flag rules (decision-curve form for a rule)
        nb = []
        y, w = d.lsm8.values, d.WTMECPRP.values
        prev = float(np.average(y, weights=w))
        for pt in (0.02, 0.05, 0.08, 0.10, 0.15, 0.20):
            row = {"arm": arm, "threshold_prob": pt}
            for flag in ["flag13", "ada_flag", "flag267"]:
                f = d[flag].values
                tp = w[(f == 1) & (y == 1)].sum() / w.sum()
                fp = w[(f == 1) & (y == 0)].sum() / w.sum()
                row[f"NB_{flag}"] = float(tp - fp * pt / (1 - pt))
            row["NB_flag_all"] = float(prev - (1 - prev) * pt / (1 - pt))
            row["NB_flag_none"] = 0.0
            nb.append(row)
        entry["net_benefit"] = nb
        res[arm] = entry
        t1.append({"arm": arm, "n": entry["n"],
                   "lsm8_events": entry["lsm8_events"],
                   "lsm8_prev_w": entry["lsm8_prev_w"],
                   "lsm9.7_events": entry["lsm9.7_events"],
                   "lsm12_events": entry["lsm12_events"]})
        print(f"{arm}: n={entry['n']} LSM>=8 events={entry['lsm8_events']} "
              f"prev_w={entry['lsm8_prev_w']:.3f} "
              f"FIB4 AUC={entry['FIB4_auc_lsm8_w']:.3f} "
              f"SAFE AUC={entry['SAFE_auc_lsm8_w']:.3f} "
              f"NFS AUC={entry['NFS_auc_lsm8_w']:.3f}")
        print("  bands", [(r["band"], r["n"], r["events_lsm8"],
                           round(r["obs_lsm8_w"], 3))
                          for r in entry["band_yield"]])
        print("  flag>=1.3", {k: round(v, 3) for k, v in entry["flag13"].items()})

    # Headline CIs: PSU cluster bootstrap, prediabetes, LSM >= 8
    pre = arm_frame(df, "Prediabetes")
    cis = {}
    for score in ["FIB4", "SAFE", "NFS"]:
        cis[score] = psu_cluster_bootstrap_ci(pre.dropna(subset=[score]),
                                              score, rng=rng)
        print(f"Prediabetes {score} AUC PSU-bootstrap 95% CI: "
              f"{cis[score]['ci_lo']:.3f}-{cis[score]['ci_hi']:.3f}")
    res["prediabetes_auc_psu_ci"] = cis

    # Table 5: pre-specified sensitivities (prediabetes, LSM >= 8)
    def stats(d, label):
        bands = {r["band"]: r["obs_lsm8_w"] for r in band_yield(d)}
        fm = flag_metrics(d, (d.FIB4 >= 1.3).astype(float).values)
        dd = d.dropna(subset=["SAFE"])
        return {"label": label, "n": int(len(d)),
                "events": int(d.lsm8.sum()),
                "prev_w": float(np.average(d.lsm8, weights=d.WTMECPRP)),
                "FIB4_auc_w": weighted_auc(d.lsm8.values, d.FIB4.values,
                                           d.WTMECPRP.values),
                "SAFE_auc_w": weighted_auc(dd.lsm8.values, dd.SAFE.values,
                                           dd.WTMECPRP.values),
                "band_lt1.30_w": bands.get("<1.30"),
                "band_1.30-2.67_w": bands.get("1.30-2.67"),
                "band_gt2.67_w": bands.get(">2.67"),
                "flag13_frac_flagged_w": fm["frac_flagged_w"],
                "flag13_sens_w": fm["sens_w"], "flag13_ppv_w": fm["ppv_w"],
                "flag13_npv_w": fm["npv_w"]}

    t5 = [
        stats(pre, "primary"),
        stats(pre[(pre.ALQ151 != 1) & (pre.HEQ010 != 1) & (pre.HEQ030 != 1)],
              "exclude ever-heavy alcohol (ALQ151=1) or self-reported hepatitis B/C (HEQ010/HEQ030=1)"),
        stats(pre[(pre.HEQ010 != 1) & (pre.HEQ030 != 1)],
              "exclude self-reported hepatitis B/C only"),
        stats(pre[pre.RIDAGEYR >= 20], "age >= 20"),
        stats(pre[pre.LUXCAPM >= 274], "CAP >= 274 dB/m subset (steatosis present)"),
    ]
    res["sensitivities"] = t5
    for r in t5:
        print(f"sens [{r['label'][:40]}] n={r['n']} ev={r['events']} "
              f"FIB4 AUC={r['FIB4_auc_w']:.3f} SAFE AUC={r['SAFE_auc_w']:.3f}")

    # Table 6: prediabetes subgroups. Reporting floor: >= 50 events;
    # cells below the floor are listed with events only, AUCs suppressed
    # in the README (kept here flagged, not claimable).
    t6 = []
    for col in ["sex", "age65", "race"]:
        for gval, g in pre.dropna(subset=[col]).groupby(col):
            fm = flag_metrics(g, g.flag13.values)
            t6.append({
                "subgroup_var": col, "subgroup": gval, "n": int(len(g)),
                "events": int(g.lsm8.sum()),
                "obs_prev_w": float(np.average(g.lsm8, weights=g.WTMECPRP)),
                "FIB4_auc_w": weighted_auc(g.lsm8.values, g.FIB4.values,
                                           g.WTMECPRP.values),
                "frac_flagged13_w": fm["frac_flagged_w"],
                "sens13_w": fm["sens_w"], "npv13_w": fm["npv_w"],
                "meets_50_event_floor": bool(g.lsm8.sum() >= 50),
            })
    res["prediabetes_subgroups"] = t6


    # Table 7: ADA-prioritized subgroup (Rec 4.22a "particularly those with
    # obesity or other cardiometabolic risk factors or established CVD").
    # Operationalization (stated before subgroup results):
    # non-glycemic MASLD CMRFs -- adiposity (BMI>=25, >=23 if NH Asian, or
    # waist >94 cm M / >80 cm F), BP >=130/85 (mean readings 2-3, else 1st)
    # or antihypertensive Rx, HDL <=40 M / <=50 F or cholesterol Rx -- plus
    # obesity (BMI>=30) and established CVD (MCQ160B-F any). Triglyceride
    # criterion is fasting-subsample-only and excluded from the primary
    # definition. A component is positive if any part is positive, negative
    # only if all parts observed negative (BPQ skip-patterns recoded);
    # prioritized=1 if any component positive, =0 only if all observed
    # negative, else unclassifiable.
    def tri(cond, observed):
        cond = pd.Series(np.asarray(cond, dtype=object)).fillna(False)
        cond = cond.astype(bool).values
        return np.where(cond, 1.0,
                        np.where(np.asarray(observed, dtype=bool), 0.0, np.nan))

    def any_tri(*arrs):
        A = np.vstack(arrs)
        return np.where((A == 1).any(0), 1.0,
                        np.where((~np.isnan(A)).all(0), 0.0, np.nan))

    pre = pre.copy()
    male = pre.RIAGENDR == 1
    bmi_thr = np.where(pre.RIDRETH3 == 6, 23.0, 25.0)
    cmrf_adip = any_tri(tri(pre.BMXBMI >= bmi_thr, pre.BMXBMI.notna()),
                        tri(np.where(male, pre.BMXWAIST > 94,
                                     pre.BMXWAIST > 80),
                            pre.BMXWAIST.notna()))
    sbp = pre[["BPXOSY2", "BPXOSY3"]].mean(axis=1).fillna(pre.BPXOSY1)
    dbp = pre[["BPXODI2", "BPXODI3"]].mean(axis=1).fillna(pre.BPXODI1)
    cmrf_bp = any_tri(tri((sbp >= 130) | (dbp >= 85),
                          sbp.notna() & dbp.notna()),
                      tri(pre.BPQ050A == 1,
                          pre.BPQ050A.isin([1, 2]) | (pre.BPQ020 == 2)))
    lipid_rx = tri(pre.BPQ100D == 1,
                   pre.BPQ100D.isin([1, 2]) | (pre.BPQ080 == 2))
    cmrf_hdl = any_tri(tri(np.where(male, pre.LBDHDD <= 40,
                                    pre.LBDHDD <= 50), pre.LBDHDD.notna()),
                       lipid_rx)
    obesity = tri(pre.BMXBMI >= 30, pre.BMXBMI.notna())
    cvd = any_tri(*[tri(pre[c] == 1, pre[c].isin([1, 2]))
                    for c in ["MCQ160B", "MCQ160C", "MCQ160D",
                              "MCQ160E", "MCQ160F"]])
    cmrf_count = np.where(np.isnan(cmrf_adip) | np.isnan(cmrf_bp)
                          | np.isnan(cmrf_hdl), np.nan,
                          cmrf_adip + cmrf_bp + cmrf_hdl)
    # Triglyceride CMRF (sensitivity only): LBXTR >= 150 mg/dL or
    # lipid-lowering Rx, tri-state like the other components. LBXTR is
    # fasting-subsample-only, so it is missing for about half the cohort;
    # adding it can only move people into prioritized (or into
    # unclassifiable when TG is unmeasured and every other component is
    # observed negative). MEC weights are retained: this is a
    # where-available sensitivity, not a fasting-weighted estimate.
    cmrf_tg = any_tri(tri(pre.LBXTR >= 150, pre.LBXTR.notna()), lipid_rx)
    pre["ada_prioritized"] = any_tri(obesity, cmrf_adip, cmrf_bp, cmrf_hdl, cvd)
    pre["ada_prioritized_incl_tg"] = any_tri(
        obesity, cmrf_adip, cmrf_bp, cmrf_hdl, cmrf_tg, cvd)
    pre["obesity_only"] = obesity
    pre["ge2cmrf_or_cvd"] = any_tri(
        tri(cmrf_count >= 2, ~np.isnan(cmrf_count)), cvd)
    pre["prio_alt_no_adiposity"] = any_tri(obesity, cmrf_bp, cmrf_hdl, cvd)

    def subgroup_row(label, d):
        bands = {r["band"]: r for r in band_yield(d)} if len(d) else {}
        fm = flag_metrics(d, d.flag13.values) if len(d) else {}
        # ADA-prioritized AUC CI (headline subgroup only, B=2000)
        ci = (psu_cluster_bootstrap_ci(d, "FIB4", rng=rng)
              if label == "ada_prioritized" else {})
        return {"group": label, "n": int(len(d)),
                "events": int(d.lsm8.sum()),
                "share_of_prediabetes_w": float(
                    d.WTMECPRP.sum() / pre.WTMECPRP.sum()),
                "share_of_lsm8_cases_w": float(
                    d.loc[d.lsm8 == 1, "WTMECPRP"].sum()
                    / pre.loc[pre.lsm8 == 1, "WTMECPRP"].sum()),
                "prev_w": float(np.average(d.lsm8, weights=d.WTMECPRP)),
                "FIB4_auc_w": weighted_auc(d.lsm8.values, d.FIB4.values,
                                           d.WTMECPRP.values),
                "auc_ci_lo": ci.get("ci_lo"), "auc_ci_hi": ci.get("ci_hi"),
                "band_lt1.30_n": bands.get("<1.30", {}).get("n"),
                "band_lt1.30_yield_w": bands.get("<1.30", {}).get("obs_lsm8_w"),
                "band_1.30-2.67_n": bands.get("1.30-2.67", {}).get("n"),
                "band_1.30-2.67_yield_w": bands.get("1.30-2.67", {}).get("obs_lsm8_w"),
                "band_gt2.67_n": bands.get(">2.67", {}).get("n"),
                "band_gt2.67_yield_w": bands.get(">2.67", {}).get("obs_lsm8_w"),
                "flag13_frac_flagged_w": fm.get("frac_flagged_w"),
                "flag13_sens_w": fm.get("sens_w"),
                "flag13_ppv_w": fm.get("ppv_w"),
                "flag13_npv_w": fm.get("npv_w"),
                "flag13_missed_frac_w": fm.get("missed_frac_of_cases_w"),
                "flag13_flagged_per_true_w": fm.get("flagged_per_true_case_w")}

    t7 = [subgroup_row("full_prediabetes", pre),
          subgroup_row("ada_prioritized", pre[pre.ada_prioritized == 1]),
          subgroup_row("not_prioritized", pre[pre.ada_prioritized == 0]),
          subgroup_row("prioritized_unclassifiable",
                       pre[pre.ada_prioritized.isna()]),
          subgroup_row("obesity_only", pre[pre.obesity_only == 1]),
          subgroup_row("ge2cmrf_or_cvd", pre[pre.ge2cmrf_or_cvd == 1]),
          subgroup_row("prio_alt_no_adiposity",
                       pre[pre.prio_alt_no_adiposity == 1]),
          subgroup_row("ada_prioritized_incl_triglyceride_sensitivity",
                       pre[pre.ada_prioritized_incl_tg == 1])]
    res["ada_prioritized_subgroup"] = t7
    res["ada_triglyceride_sensitivity"] = {
        "definition": ("primary ADA-prioritized definition plus "
                       "triglyceride CMRF (LBXTR >= 150 mg/dL or "
                       "lipid-lowering Rx) where available; tri-state "
                       "missingness as for the other components"),
        "n_prediabetes": int(len(pre)),
        "n_triglyceride_measured": int(pre.LBXTR.notna().sum()),
        "events_triglyceride_measured": int(
            pre.loc[pre.LBXTR.notna(), "lsm8"].sum()),
        "weights": ("MEC weights (WTMECPRP) retained; where-available "
                    "sensitivity, not a fasting-subsample-weighted "
                    "estimate"),
        "row": "ada_prioritized_incl_triglyceride_sensitivity in "
               "table7_ada_prioritized.csv",
    }
    for r in t7[:3]:
        print(f"ADA subgroup [{r['group']}] n={r['n']} ev={r['events']} "
              f"share_w={r['share_of_prediabetes_w']:.3f} "
              f"AUC={r['FIB4_auc_w']:.3f}")

    # Per-1,000 strategy comparison: screen all prediabetes vs screen only
    # the ADA-prioritized subgroup (denominator: 1,000 with prediabetes).
    def per1000_strategy(label, screened):
        w_all = pre.WTMECPRP.sum()
        flagged = screened[screened.flag13 == 1]
        caught = flagged[flagged.lsm8 == 1]
        cases = pre[pre.lsm8 == 1].WTMECPRP.sum() / w_all * 1000
        return {"strategy": label,
                "tested_per1000_prediabetes": float(
                    screened.WTMECPRP.sum() / w_all * 1000),
                "flagged_per1000_prediabetes": float(
                    flagged.WTMECPRP.sum() / w_all * 1000),
                "caught_per1000_prediabetes": float(
                    caught.WTMECPRP.sum() / w_all * 1000),
                "missed_per1000_prediabetes": float(
                    cases - caught.WTMECPRP.sum() / w_all * 1000),
                "cases_per1000_prediabetes": float(cases)}

    t7b = [per1000_strategy("screen_all_prediabetes", pre),
           per1000_strategy("screen_ada_prioritized_only",
                            pre[pre.ada_prioritized == 1])]
    res["ada_strategy_per1000"] = t7b

    # Table 8: pathway burden per 1,000, common complete-case denominator
    # (FIB-4, SAFE and NFS all computable). Cross-pathway comparison only;
    # headline FIB-4 numbers use the full n=1,911 (see README).
    cc = pre.dropna(subset=["FIB4", "SAFE", "NFS"]).copy()
    pathway_rules = [
        ("flag_none", "Flag none (reference)", np.zeros(len(cc))),
        ("flag_all", "Flag all (reference)", np.ones(len(cc))),
        ("fib4_ge13", "FIB-4 >=1.30", (cc.FIB4 >= 1.30).astype(float).values),
        ("fib4_ageadj", "FIB-4 age-adjusted (>=1.30 if <65; >=2.00 if >=65)",
         cc.ada_flag.values),
        ("fib4_gt267", "FIB-4 >2.67 only", (cc.FIB4 > 2.67).astype(float).values),
        ("safe_ge0", "SAFE >=0 (capped BMI)", (cc.SAFE >= 0).astype(float).values),
        ("safe_ge100", "SAFE >=100 (capped BMI)",
         (cc.SAFE >= 100).astype(float).values),
        ("nfs_ge_low", "NFS >=-1.455", (cc.NFS >= -1.455).astype(float).values),
        ("nfs_gt_high", "NFS >0.676", (cc.NFS > 0.676).astype(float).values),
        ("seq_fib4_safe0", "Sequential FIB-4 >=1.30 then SAFE >=0 (capped)",
         ((cc.FIB4 >= 1.30) & (cc.SAFE >= 0)).astype(float).values),
        ("seq_fib4_safe100",
         "Sequential FIB-4 >=1.30 then SAFE >=100 (capped)",
         ((cc.FIB4 >= 1.30) & (cc.SAFE >= 100)).astype(float).values),
    ]
    t8 = []
    for pid, label, f in pathway_rules:
        fm = flag_metrics(cc, f)
        cases1000 = float(np.average(cc.lsm8, weights=cc.WTMECPRP) * 1000)
        t8.append({"pathway_id": pid, "pathway": label,
                   "n_complete_case": int(len(cc)),
                   "events_lsm8": int(cc.lsm8.sum()),
                   "cases_per1000": cases1000,
                   "flagged_per1000": fm["frac_flagged_w"] * 1000,
                   "caught_per1000": fm["sens_w"] * cases1000,
                   "missed_per1000": fm["missed_frac_of_cases_w"] * cases1000,
                   "sens_pct": (fm["sens_w"] * 100
                                if fm["sens_w"] is not None else None),
                   "ppv_pct": (fm["ppv_w"] * 100
                               if fm["ppv_w"] is not None else None),
                   # flag_all NPV is undefined (nobody unflagged) -> null
                   "npv_pct": (fm["npv_w"] * 100
                               if fm["npv_w"] is not None else None),
                   "flagged_per_true": fm["flagged_per_true_case_w"]})
    res["pathway_per1000_complete_case"] = t8

    # Paired SAFE - FIB-4 AUC difference, prediabetes LSM >= 8, on the
    # complete-case denominator with both scores (same rows for both
    # AUCs; headline FIB-4 0.522 uses the full n=1,911, so the FIB-4 AUC
    # here differs slightly). Paired PSU bootstrap, separately seeded.
    cc_pair = pre.dropna(subset=["FIB4", "SAFE"]).copy()
    fib4_cc = weighted_auc(cc_pair.lsm8.values, cc_pair.FIB4.values,
                           cc_pair.WTMECPRP.values)
    safe_cc = weighted_auc(cc_pair.lsm8.values, cc_pair.SAFE.values,
                           cc_pair.WTMECPRP.values)
    pair_ci = paired_auc_difference_ci(
        cc_pair, "SAFE", "FIB4", rng=np.random.default_rng(SEED))
    paired = {
        "arm": "Prediabetes", "outcome": "LSM>=8",
        "comparison": "SAFE (BMI capped at 40) minus FIB-4, paired",
        "n_complete_case": int(len(cc_pair)),
        "events_lsm8": int(cc_pair.lsm8.sum()),
        "fib4_auc_w_complete_case": fib4_cc,
        "safe_auc_w_complete_case": safe_cc,
        "auc_difference_safe_minus_fib4": safe_cc - fib4_cc,
        "ci_lo": pair_ci["ci_lo"], "ci_hi": pair_ci["ci_hi"],
        "se": pair_ci["se"], "B": pair_ci["B"], "seed": SEED,
        "ci_method": ("paired PSU-within-strata cluster bootstrap, "
                      "B=2000, seed 20261229 (same resample for both "
                      "scores in each replicate)"),
    }
    res["prediabetes_paired_safe_minus_fib4"] = paired
    print(f"Paired SAFE-FIB4 AUC difference (complete-case "
          f"n={paired['n_complete_case']}): "
          f"{paired['auc_difference_safe_minus_fib4']:+.3f} "
          f"(95% CI {paired['ci_lo']:.3f}-{paired['ci_hi']:.3f})")

    # ------------------------------------------------------------- output
    pd.DataFrame(t1).to_csv(os.path.join(args.out_dir, "table1_cohort.csv"),
                            index=False)
    t2df = pd.DataFrame(t2)
    for score, ci in cis.items():
        m = ((t2df.arm == "Prediabetes") & (t2df.outcome == "LSM>=8")
             & (t2df.score == score))
        t2df.loc[m, "auc_ci_lo"] = ci["ci_lo"]
        t2df.loc[m, "auc_ci_hi"] = ci["ci_hi"]
        t2df.loc[m, "ci_method"] = "PSU-within-strata cluster bootstrap, B=2000"
    t2df.to_csv(os.path.join(args.out_dir, "table2_discrimination.csv"),
                index=False)
    pd.DataFrame(t3).to_csv(os.path.join(args.out_dir, "table3_band_yield.csv"),
                            index=False)
    pd.DataFrame(t4).to_csv(
        os.path.join(args.out_dir, "table4_operating_characteristics.csv"),
        index=False)
    pd.DataFrame(t5).to_csv(os.path.join(args.out_dir, "table5_sensitivities.csv"),
                            index=False)
    pd.DataFrame(t6).to_csv(os.path.join(args.out_dir, "table6_subgroups.csv"),
                            index=False)
    pd.DataFrame(t7).to_csv(
        os.path.join(args.out_dir, "table7_ada_prioritized.csv"), index=False)
    pd.DataFrame(t7b).to_csv(
        os.path.join(args.out_dir, "table7b_ada_strategy_per1000.csv"),
        index=False)
    pd.DataFrame(t8).to_csv(
        os.path.join(args.out_dir, "table8_pathway_per1000.csv"), index=False)
    nb_all = [r for arm in ["Prediabetes", "T2D", "Normoglycemia"]
              for r in res[arm]["net_benefit"]]
    pd.DataFrame(nb_all).to_csv(os.path.join(args.out_dir, "net_benefit.csv"),
                                index=False)
    pd.DataFrame([paired]).to_csv(
        os.path.join(args.out_dir, "table9_paired_safe_fib4.csv"),
        index=False)
    pd.DataFrame([selection]).to_csv(
        os.path.join(args.out_dir, "elastography_selection.csv"), index=False)
    def json_safe(obj):
        """Recursively map non-finite floats to None (JSON null).

        Undefined quantities (e.g. flag-all NPV) must serialize as null;
        bare NaN/Infinity tokens are not valid strict JSON.
        """
        if isinstance(obj, dict):
            return {k: json_safe(v) for k, v in obj.items()}
        if isinstance(obj, (list, tuple)):
            return [json_safe(v) for v in obj]
        if isinstance(obj, float) and not math.isfinite(obj):
            return None
        return obj

    with open(os.path.join(args.out_dir, "results.json"), "w") as f:
        json.dump(json_safe(res), f, indent=1, default=float,
                  allow_nan=False)
    print(f"Wrote tables + results.json to {args.out_dir}/")


if __name__ == "__main__":
    main()
