#!/usr/bin/env python3
"""Pooled CKD screening-eligibility frontier, NHANES 2011-Aug 2023.

Extends analyze_ckd.py (2015-2018, point estimates only) with:
 1. Pooled 2011-Aug 2023 estimates with design-based 95% CIs
    (Taylor linearization, masked strata/PSU nested within cycle).
 2. Diagnosed-only co-primary rules (self-reported diabetes/hypertension/CVD
    only; no exam-day HbA1c or measured BP in the flag).
 3. Treatment-use layer (ACE inhibitor/ARB, SGLT2 inhibitor, statin from
    prescription-medication generic names). Medication names were NOT
    collected in Aug 2021-Aug 2023 (RXQ_RX_L has use/count only), so this
    layer covers 2011-Mar 2020 only.

Pooling / weights (NCHS unequal-period guidance): non-overlapping periods
2011-12 (G), 2013-14 (H), 2015-16 (I), 2017-Mar 2020 pre-pandemic (P,
3.2 y; contains 2017-18 so cycle J is never pooled with P), Aug 2021-
Aug 2023 (L). Pooled MEC weight = cycle MEC weight x (years/11.2), with
years = 2,2,2,3.2,2. There is a Mar 2020-Aug 2021 data gap; pooled
estimates are period averages, not a 2023 estimate. NCHS cautions on
combining 2021-23 (design change) with earlier cycles; per-period
estimates are reported alongside.

Population: adults >=18, not pregnant (RIDEXPRG=1 excluded), with eGFR
(CKD-EPI 2021 race-free, serum creatinine) and UACR; known kidney disease
(KIQ022=1) excluded from frontier analyses (kept for one treatment row).
Single-measure CKD != CKD (persistence >=3 months not observable).

Endpoints: E1 any (UACR>=30 or eGFR<60); E2 high-risk (UACR>=300 or
eGFR<45); E3 EMPA-KIDNEY-like (eGFR 20-<45, or eGFR 45-<90 & UACR>=200).
Exam rules replicate analyze_ckd.py definitions exactly (incl. mean of
available BP readings; BPQ050A antihypertensive use unavailable in
2021-23, where exam hypertension = told hypertension or measured
>=140/90). Diagnosed rules: diabetes=DIQ010=1, hypertension=BPQ020=1,
CVD=any MCQ160B-F=1. Missing questionnaire items count as not flagged
(as in the original); missingness is reported.

Usage: CKD_SCRATCH=/path/to/xpts python3 code/analyze_pooled.py
       [--data-dir DIR] [--out results/results_pooled.json]
"""
import argparse
import json
import os
import tempfile

import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
ACE = ["BENAZEPRIL", "CAPTOPRIL", "CILAZAPRIL", "ENALAPRIL", "FOSINOPRIL",
       "LISINOPRIL", "MOEXIPRIL", "PERINDOPRIL", "QUINAPRIL", "RAMIPRIL",
       "TRANDOLAPRIL"]
ARB = ["AZILSARTAN", "CANDESARTAN", "EPROSARTAN", "IRBESARTAN", "LOSARTAN",
       "OLMESARTAN", "TELMISARTAN", "VALSARTAN"]
SGLT2 = ["CANAGLIFLOZIN", "DAPAGLIFLOZIN", "EMPAGLIFLOZIN", "ERTUGLIFLOZIN",
         "BEXAGLIFLOZIN", "SOTAGLIFLOZIN"]
STATIN = ["ATORVASTATIN", "ROSUVASTATIN", "SIMVASTATIN", "PRAVASTATIN",
          "LOVASTATIN", "FLUVASTATIN", "PITAVASTATIN"]
DRUGS = {"ace_arb": ACE + ARB, "ace": ACE, "arb": ARB,
         "sglt2": SGLT2, "statin": STATIN}
UNKNOWN_DRUG = {"55555", "77777", "99999", ""}


def load(data_dir, name, cols):
    df = pd.read_sas(os.path.join(data_dir, name + ".xpt"), format="xport")
    return df[[c for c in cols if c in df.columns]]


def drug_flags(data_dir, rx_name):
    """One row per SEQN: rx_known, per-class use, any-unknown-name flag."""
    rx = load(data_dir, rx_name, ["SEQN", "RXDUSE", "RXDDRUG"])
    if "RXDDRUG" not in rx.columns:  # 2021-23: names not collected
        return None
    rx["drug"] = rx.RXDDRUG.apply(
        lambda x: x.decode() if isinstance(x, bytes) else str(x)).str.upper()
    rows = {}
    for seqn, g in rx.groupby("SEQN"):
        use = g.RXDUSE.iloc[0]
        names = set(g.drug)
        row = {"SEQN": seqn, "rx_known": use in (1, 2),
               "rx_unknown_name": bool(names & (UNKNOWN_DRUG - {""}))}
        for cls, members in DRUGS.items():
            row["rx_" + cls] = any(
                part.strip() in members
                for nm in names for part in nm.split(";"))
        rows[seqn] = row
    return pd.DataFrame(rows.values())


def load_cycle(data_dir, label, prefix, years):
    """prefix e.g. 'G' -> DEMO_G; 'P' -> P_DEMO."""
    def nm(stem):
        return f"P_{stem}" if prefix == "P" else f"{stem}_{prefix}"
    d = load(data_dir, nm("DEMO"),
             ["SEQN", "RIAGENDR", "RIDAGEYR", "RIDRETH3", "WTMEC2YR",
              "WTMECPRP", "RIDEXPRG", "SDMVPSU", "SDMVSTRA"])
    bp_stem = "BPXO" if prefix in ("P", "L") else "BPX"
    bp_cols = (["SEQN"] + [f"BPXOSY{i}" for i in (1, 2, 3)]
               + [f"BPXODI{i}" for i in (1, 2, 3)]) if bp_stem == "BPXO" else \
              (["SEQN"] + [f"BPXSY{i}" for i in (1, 2, 3)]
               + [f"BPXDI{i}" for i in (1, 2, 3)])
    for stem, cols in [
            ("BMX", ["SEQN", "BMXBMI"]), (bp_stem, bp_cols),
            ("DIQ", ["SEQN", "DIQ010", "DIQ050", "DIQ070"]),
            ("BPQ", ["SEQN", "BPQ020", "BPQ050A"]),
            ("MCQ", ["SEQN", "MCQ160B", "MCQ160C", "MCQ160D",
                     "MCQ160E", "MCQ160F"]),
            ("ALB_CR", ["SEQN", "URXUMA", "URXUCR"]),
            ("BIOPRO", ["SEQN", "LBXSCR"]), ("GHB", ["SEQN", "LBXGH"]),
            ("KIQ_U", ["SEQN", "KIQ022", "KIQ025"])]:
        d = d.merge(load(data_dir, nm(stem), cols), on="SEQN", how="left")
    rx = drug_flags(data_dir, nm("RXQ_RX"))
    if rx is not None:
        d = d.merge(rx, on="SEQN", how="left")
    else:
        d["rx_known"] = False
        for cls in DRUGS:
            d["rx_" + cls] = np.nan
        d["rx_unknown_name"] = np.nan
    d["period"] = label
    d["years"] = years
    d["wt_cycle"] = d["WTMECPRP"] if prefix == "P" else d["WTMEC2YR"]
    # Harmonize BP column names.
    for i in (1, 2, 3):
        for kind in ("SY", "DI"):
            for src in (f"BPXO{kind}{i}", f"BPX{kind}{i}"):
                if src in d.columns:
                    d[f"bp{kind.lower()}{i}"] = d[src]
    return d


def derive(df):
    df = df[(df.RIDAGEYR >= 18) & (df.RIDEXPRG != 1)].copy()
    scr, female = df.LBXSCR, df.RIAGENDR == 2
    k = np.where(female, 0.7, 0.9)
    a = np.where(female, -0.241, -0.302)
    df["egfr"] = (142 * np.minimum(scr / k, 1) ** a
                  * np.maximum(scr / k, 1) ** -1.200
                  * 0.9938 ** df.RIDAGEYR * np.where(female, 1.012, 1.0))
    df["uacr"] = 100 * df.URXUMA / df.URXUCR
    df = df[df.egfr.notna() & df.uacr.notna() & (df.uacr >= 0)
            & df.wt_cycle.notna() & (df.wt_cycle > 0)].copy()
    df["known_kd"] = df.KIQ022 == 1
    df["diab_dx"] = df.DIQ010 == 1
    df["diabetes"] = df.diab_dx | (df.LBXGH >= 6.5) | (df.DIQ050 == 1) \
        | (df.DIQ070 == 1)
    sbp = df[["bpsy1", "bpsy2", "bpsy3"]].replace(0, np.nan).mean(axis=1)
    dbp = df[["bpdi1", "bpdi2", "bpdi3"]].replace(0, np.nan).mean(axis=1)
    df["sbp"], df["dbp"] = sbp, dbp
    bp_med = df.BPQ050A == 1 if "BPQ050A" in df else False
    df["htn_dx"] = df.BPQ020 == 1
    df["htn140"] = df.htn_dx | bp_med | (sbp >= 140) | (dbp >= 90)
    df["htn130"] = df.htn_dx | bp_med | (sbp >= 130) | (dbp >= 80)
    df["cvd"] = df[["MCQ160B", "MCQ160C", "MCQ160D",
                    "MCQ160E", "MCQ160F"]].eq(1).any(axis=1)
    df["E1"] = (df.uacr >= 30) | (df.egfr < 60)
    df["E2"] = (df.uacr >= 300) | (df.egfr < 45)
    df["E3"] = (((df.egfr >= 20) & (df.egfr < 45))
                | ((df.egfr >= 45) & (df.egfr < 90) & (df.uacr >= 200)))
    df["E1b_alb_only"] = (df.uacr >= 30) & (df.egfr >= 60)
    df["strata"] = df.period + "_" + df.SDMVSTRA.astype(str)
    df["psu"] = df.strata + "_" + df.SDMVPSU.astype(str)
    return df


# ---------- design-based ratio / total estimation (Taylor linearization) --
def _var_of_linearized(df, z):
    """Variance of sum(z) under stratified PSU design (with-replacement)."""
    tmp = pd.DataFrame({"strata": df.strata.values, "psu": df.psu.values,
                        "z": np.asarray(z, dtype=float)})
    psu_tot = tmp.groupby(["strata", "psu"]).z.sum().reset_index()
    var, n_psu, n_strata = 0.0, 0, 0
    for _, g in psu_tot.groupby("strata"):
        n = len(g)
        n_psu += n
        n_strata += 1
        if n > 1:
            var += n / (n - 1) * float(((g.z - g.z.mean()) ** 2).sum())
        # singleton strata contribute 0 (none expected in NHANES pooled)
    return var, n_psu - n_strata


def ratio_est(df, num, den, scale=100.0, kind="pct"):
    """R = sum(w*num)/sum(w*den); num/den are 0/1 (or numeric) arrays aligned
    to df. CI: logit for pct in (0,100), log for positive ratios."""
    w = df.wt.values.astype(float)
    a = np.asarray(num, dtype=float)
    b = np.asarray(den, dtype=float)
    A, B = float((w * a).sum()), float((w * b).sum())
    if B <= 0:
        return None
    r = A / B
    z = w * (a - r * b) / B
    var, dof = _var_of_linearized(df, z)
    se = float(np.sqrt(max(var, 0.0)))
    t = float(stats.t.ppf(0.975, dof)) if dof > 0 else 1.96
    est = r * scale
    if kind == "pct" and 0 < r < 1 and se > 0:
        lo = 1 / (1 + np.exp(-(np.log(r / (1 - r)) - t * se / (r * (1 - r)))))
        hi = 1 / (1 + np.exp(-(np.log(r / (1 - r)) + t * se / (r * (1 - r)))))
        ci = [round(100 * lo, 2), round(100 * hi, 2)]
    elif r > 0 and se > 0:
        ci = [round(est * float(np.exp(-t * se / r)), 2),
              round(est * float(np.exp(t * se / r)), 2)]
    else:
        ci = [round(est, 2), round(est, 2)]
    return {"est": round(est, 2), "ci95": ci, "se": round(se * scale, 3),
            "df": int(dof)}


def total_est(df, ind):
    w = df.wt.values.astype(float)
    a = np.asarray(ind, dtype=float)
    tot = float((w * a).sum())
    var, dof = _var_of_linearized(df, w * a)
    se = float(np.sqrt(max(var, 0.0)))
    t = float(stats.t.ppf(0.975, dof)) if dof > 0 else 1.96
    return {"est_millions": round(tot / 1e6, 2),
            "ci95_millions": [round((tot - t * se) / 1e6, 2),
                              round((tot + t * se) / 1e6, 2)]}


def rules_for(df):
    one = pd.Series(True, index=df.index)
    return {
        "A_diabetes_exam": df.diabetes,
        "B_diab_or_htn140_exam": df.diabetes | df.htn140,
        "B2_diab_or_htn130_exam": df.diabetes | df.htn130,
        "C_KDIGO_core_exam": df.diabetes | df.htn140 | df.cvd,
        "D_C_or_age55_exam": df.diabetes | df.htn140 | df.cvd
                             | (df.RIDAGEYR >= 55),
        "D2_C_or_age60_exam": df.diabetes | df.htn140 | df.cvd
                              | (df.RIDAGEYR >= 60),
        "A_dx_diabetes_only": df.diab_dx,
        "B_dx_diab_or_htn_dx": df.diab_dx | df.htn_dx,
        "C_dx_KDIGO_core_dx": df.diab_dx | df.htn_dx | df.cvd,
        "D_dx_Cdx_or_age55": df.diab_dx | df.htn_dx | df.cvd
                             | (df.RIDAGEYR >= 55),
        "E_universal40": df.RIDAGEYR >= 40,
        "F_universal18": one,
    }


def frontier(df):
    rules = rules_for(df)
    out = {"n": int(len(df)),
           "weighted_pop": total_est(df, np.ones(len(df))),
           "endpoints": {}, "rules": {}, "incremental": []}
    for e in ["E1", "E2", "E3", "E1b_alb_only"]:
        out["endpoints"][e] = {
            "unweighted_events": int(df[e].sum()),
            "prev_pct": ratio_est(df, df[e].astype(float), np.ones(len(df))),
            "cases": total_est(df, df[e].astype(float))}
    for name, flag in rules.items():
        r = {"flagged_pct": ratio_est(df, flag.astype(float),
                                      np.ones(len(df))),
             "unweighted_flagged": int(flag.sum())}
        for e in ["E1", "E2", "E3"]:
            sens = ratio_est(df, (flag & df[e]).astype(float),
                             df[e].astype(float))
            r[e] = {
                "sensitivity_pct": sens,
                "missed_pct": {"est": round(100 - sens["est"], 2),
                               "ci95": [round(100 - sens["ci95"][1], 2),
                                        round(100 - sens["ci95"][0], 2)]},
                "yield_among_flagged_pct": ratio_est(
                    df, (flag & df[e]).astype(float), flag.astype(float)),
                "flagged_per_case_captured": ratio_est(
                    df, flag.astype(float), (flag & df[e]).astype(float),
                    scale=1.0, kind="ratio"),
                "unweighted_cases_captured": int((flag & df[e]).sum()),
                "unweighted_cases_total": int(df[e].sum())}
        out["rules"][name] = r
    chains = [["A_diabetes_exam", "B_diab_or_htn140_exam",
               "C_KDIGO_core_exam", "D_C_or_age55_exam", "F_universal18"],
              ["A_dx_diabetes_only", "B_dx_diab_or_htn_dx",
               "C_dx_KDIGO_core_dx", "D_dx_Cdx_or_age55", "F_universal18"]]
    for chain in chains:
        for i in range(1, len(chain)):
            f0, f1 = rules[chain[i - 1]], rules[chain[i]]
            extra = f1 & ~f0
            row = {"from": chain[i - 1], "to": chain[i],
                   "extra_flagged_pct_pop": ratio_est(
                       df, extra.astype(float), np.ones(len(df))),
                   "unweighted_extra_flagged": int(extra.sum())}
            for e in ["E1", "E2", "E3"]:
                row[e] = {
                    "extra_cases_pct_of_all_cases": ratio_est(
                        df, (extra & df[e]).astype(float), df[e].astype(float)),
                    "incremental_flagged_per_extra_case": ratio_est(
                        df, extra.astype(float), (extra & df[e]).astype(float),
                        scale=1.0, kind="ratio"),
                    "unweighted_extra_cases": int((extra & df[e]).sum())}
            out["incremental"].append(row)
    return out


def missed_profile(df, flag_name):
    flag = rules_for(df)[flag_name]
    miss = df.E2 & ~flag
    sub = df[miss]
    prof = {"rule": flag_name, "unweighted_n": int(miss.sum())}
    if miss.sum() == 0:
        return prof
    for key, ind in [("pct_age_lt55", sub.RIDAGEYR < 55),
                     ("pct_female", sub.RIAGENDR == 2),
                     ("pct_uacr300_egfr_ge45",
                      (sub.uacr >= 300) & (sub.egfr >= 45)),
                     ("pct_egfr_lt45_uacr_lt300",
                      (sub.egfr < 45) & (sub.uacr < 300)),
                     ("pct_obese_bmi30", sub.BMXBMI >= 30)]:
        full = pd.Series(False, index=df.index)
        full.loc[sub.index] = ind.fillna(False).values
        prof[key] = ratio_est(df, (miss & full).astype(float),
                              miss.astype(float))
    prof["weighted_mean_age"] = ratio_est(
        df, np.where(miss, df.RIDAGEYR, 0.0), miss.astype(float),
        scale=1.0, kind="ratio")
    return prof


def treatment(df_all):
    """df_all includes known kidney disease; frontier rows exclude it.
    Only periods with medication names (rx_known defined) contribute."""
    rules = rules_for(df_all)
    base = ~df_all.known_kd
    denoms = {
        "E2_high_risk": base & df_all.E2,
        "E3_sglt2_like": base & df_all.E3,
        "E3_and_diabetes_exam": base & df_all.E3 & df_all.diabetes,
        "E3_and_diabetes_dx": base & df_all.E3 & df_all.diab_dx,
        "E2_missed_by_diabetes_exam": base & df_all.E2
                                      & ~rules["A_diabetes_exam"],
        "E2_captured_by_core_exam_missed_by_diabetes": base & df_all.E2
            & rules["C_KDIGO_core_exam"] & ~rules["A_diabetes_exam"],
        "E2_missed_by_core_exam": base & df_all.E2
                                  & ~rules["C_KDIGO_core_exam"],
        "E2_missed_by_core_dx": base & df_all.E2
                                & ~rules["C_dx_KDIGO_core_dx"],
        "uacr_ge300": base & (df_all.uacr >= 300),
        "E2_and_htn_dx_or_uacr300": base & df_all.E2
                                    & (df_all.htn_dx | (df_all.uacr >= 300)),
        "E1_age_ge50": base & df_all.E1 & (df_all.RIDAGEYR >= 50),
        "known_kidney_disease_and_E1": df_all.known_kd & df_all.E1,
    }
    out = {}
    known = df_all.rx_known.fillna(False).astype(bool)
    for name, denom in denoms.items():
        d = denom & known
        row = {"unweighted_denom_rx_known": int(d.sum()),
               "unweighted_denom_rx_unknown_or_no_names":
                   int((denom & ~known).sum()),
               "weighted_denom": total_est(df_all, d.astype(float)),
               "drugs": {}}
        for cls in ["ace_arb", "sglt2", "statin"]:
            use = d & df_all["rx_" + cls].fillna(False).astype(bool)
            row["drugs"][cls] = {
                "unweighted_users": int(use.sum()),
                "use_pct": ratio_est(df_all, use.astype(float),
                                     d.astype(float)),
                "small_numerator_lt30": bool(use.sum() < 30)}
        row["rx_unknown_drug_name_pct"] = ratio_est(
            df_all,
            (d & df_all.rx_unknown_name.fillna(False).astype(bool)
             ).astype(float), d.astype(float))
        out[name] = row
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=(
        os.environ.get("CKD_SCRATCH")
        or os.path.join(tempfile.gettempdir(),
                        "ckd-screening-frontier-scratch")))
    ap.add_argument("--out", default=os.path.join(
        HERE, "..", "results", "results_pooled.json"))
    args = ap.parse_args()

    periods = [("2011-2012", "G", 2.0), ("2013-2014", "H", 2.0),
               ("2015-2016", "I", 2.0), ("2017-Mar2020", "P", 3.2),
               ("2021-2023", "L", 2.0)]
    frames = [load_cycle(args.data_dir, lab, pfx, yrs)
              for lab, pfx, yrs in periods]
    # 2017-18 only for validation against the original package.
    j = load_cycle(args.data_dir, "2017-2018", "J", 2.0)
    pooled = derive(pd.concat(frames, ignore_index=True))
    pooled["wt"] = pooled.wt_cycle * pooled.years / 11.2
    analytic = pooled[~pooled.known_kd].copy()

    out = {
        "meta": {
            "analysis": "pooled 2011-Aug2023 frontier + diagnosed-only "
                        "co-primary + treatment layer 2011-Mar2020",
            "periods_pooled": [p[0] for p in periods],
            "weight": "MEC weight x years/11.2 (2,2,2,3.2,2); "
                      "2017-18 inside P, never double-counted; "
                      "Mar2020-Aug2021 gap; period-average estimates",
            "variance": "Taylor linearization, SDMVSTRA/SDMVPSU nested "
                        "within period; logit CIs for %, log CIs for ratios",
            "exclusions": "age<18, pregnant, missing eGFR/UACR/MEC weight, "
                          "known kidney disease KIQ022=1 (frontier only)",
            "treatment_era_limit": "prescription drug names not collected "
                                   "Aug2021-Aug2023; treatment layer is "
                                   "2011-Mar2020 (9.2y weights) + eras",
            "n_analytic_by_period": {
                k: int(v) for k, v in
                analytic.groupby("period").size().items()},
            "n_known_kd_excluded_by_period": {
                k: int(v) for k, v in
                pooled[pooled.known_kd].groupby("period").size().items()},
            "questionnaire_missing_in_analytic": {
                "DIQ010": int(analytic.DIQ010.isna().sum()),
                "BPQ020": int(analytic.BPQ020.isna().sum()),
                "MCQ160B-F_all_missing": int(analytic[
                    ["MCQ160B", "MCQ160C", "MCQ160D",
                     "MCQ160E", "MCQ160F"]].isna().all(axis=1).sum()),
                "BPQ050A_unavailable_2021-2023": True,
                "HbA1c_missing": int(analytic.LBXGH.isna().sum()),
                "BP_missing": int(analytic.sbp.isna().sum())},
        },
        "pooled_2011_2023": frontier(analytic),
        "missed_E2_profile_pooled": [
            missed_profile(analytic, "C_KDIGO_core_exam"),
            missed_profile(analytic, "C_dx_KDIGO_core_dx"),
            missed_profile(analytic, "A_diabetes_exam")],
        "by_period": {},
        "treatment": {},
    }
    # Per-period frontier (weights renormalized within period; ratios only
    # need relative weights, totals then read as that period's population).
    for lab, _, _ in periods:
        sub = analytic[analytic.period == lab].copy()
        sub["wt"] = sub.wt_cycle
        f = frontier(sub)
        out["by_period"][lab] = {
            "n": f["n"], "endpoints": f["endpoints"],
            "rules": {k: f["rules"][k] for k in
                      ["A_diabetes_exam", "C_KDIGO_core_exam",
                       "A_dx_diabetes_only", "C_dx_KDIGO_core_dx",
                       "D_C_or_age55_exam", "E_universal40"]}}
    # Treatment: pooled 2011-Mar2020 (9.2y) + eras 2011-14 / 2015-18(I+J) /
    # 2017-Mar2020(P). Era 2015-18 uses J, which is not in the pooled frame.
    tx = pooled[pooled.period != "2021-2023"].copy()
    tx["wt"] = tx.wt_cycle * tx.years / 9.2
    out["treatment"]["pooled_2011_Mar2020"] = treatment(tx)
    for era, labs in [("2011-2014", ["2011-2012", "2013-2014"]),
                      ("2017-Mar2020", ["2017-Mar2020"])]:
        sub = pooled[pooled.period.isin(labs)].copy()
        yrs = sub.groupby("period").years.first().sum()
        sub["wt"] = sub.wt_cycle * sub.years / yrs
        out["treatment"][era] = treatment(sub)
    ij = derive(pd.concat(
        [frames[2].assign(period="2015-2016"), j], ignore_index=True))
    ij["wt"] = ij.wt_cycle / 2.0
    out["treatment"]["2015-2018"] = treatment(ij)

    # Validation: I+J exam rules vs original results.json point estimates.
    ij_analytic = ij[~ij.known_kd].copy()
    f_ij = frontier(ij_analytic)
    orig_path = os.path.join(HERE, "..", "results", "results.json")
    val = {"n_IJ": f_ij["n"]}
    if os.path.exists(orig_path):
        orig = json.load(open(orig_path))
        name_map = {"A_diabetes_exam": "A_diabetes_ADA",
                    "B_diab_or_htn140_exam": "B_diab_or_htn140",
                    "C_KDIGO_core_exam": "C_KDIGO_core_diab_htn_cvd",
                    "D_C_or_age55_exam": "D_C_or_age55",
                    "E_universal40": "E_universal40"}
        diffs = []
        for new, old in name_map.items():
            diffs.append(abs(f_ij["rules"][new]["flagged_pct"]["est"]
                             - orig["rules"][old]["flagged_pct"]))
            for e in ["E1", "E2", "E3"]:
                diffs.append(abs(
                    f_ij["rules"][new][e]["sensitivity_pct"]["est"]
                    - orig["rules"][old][e]["sensitivity_pct"]))
        val["max_abs_diff_vs_original_pct_points"] = round(max(diffs), 3)
        val["original_n"] = orig["n"]
    out["validation_2015_2018_replication"] = val

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w") as fh:
        json.dump(out, fh, indent=1)
    p = out["pooled_2011_2023"]
    print(f"analytic n={p['n']} pop={p['weighted_pop']}")
    for name in ["A_diabetes_exam", "C_KDIGO_core_exam",
                 "A_dx_diabetes_only", "C_dx_KDIGO_core_dx",
                 "D_C_or_age55_exam", "E_universal40"]:
        r = p["rules"][name]
        print(name, "flagged", r["flagged_pct"]["est"], r["flagged_pct"]["ci95"],
              "E2 sens", r["E2"]["sensitivity_pct"]["est"],
              r["E2"]["sensitivity_pct"]["ci95"],
              "E3 sens", r["E3"]["sensitivity_pct"]["est"],
              r["E3"]["sensitivity_pct"]["ci95"])
    print("validation", val)
    print("wrote", args.out)


if __name__ == "__main__":
    main()
