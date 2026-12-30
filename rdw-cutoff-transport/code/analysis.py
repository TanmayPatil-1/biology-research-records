#!/usr/bin/env python3
"""RDW >12.7% early-kidney-injury cutoff: origin-cycle replication and
modern transport check, plus NLR/UHR null bundle. NHANES public data.

PRELIMINARY record - see ../README.md. Reads XPT files from scratch
($OPENBIOLOGY_SCRATCH / $RECORD_SCRATCH / $NHANES_DATA_DIR / temp dir),
writes ONLY aggregate tables to ../results/. No participant-level output.

Definitions
-----------
Early kidney injury (Chu et al. 2025, after KDIGO 2024):
  case    = (eGFR >= 60 and 30 <= UACR <= 300)
            or (45 <= eGFR < 60 and UACR < 30)
  control = eGFR >= 60 and UACR < 30          (paper's control group)
  Everyone else (eGFR < 45; 45<=eGFR<60 with UACR>=30; eGFR>=60 with
  UACR>300) is NEITHER case nor control.
Two analyses are reported side by side:
  A "paper case-vs-control": cases vs controls only (others excluded).
  B "screening / all-adults": cases vs everyone else with data
     (the denominator a screening cutoff would actually face).
eGFR: CKD-EPI 2021 (race-free) primary; CKD-EPI 2009 sensitivity for
the 2003-04 origin cycle (the equation family the paper cites).
UACR (mg/g) = 100 * URXUMA (ug/mL) / URXUCR (mg/dL).
Adults >= 20, non-pregnant where pregnancy status is recorded.
Weights: WTMEC2YR. Weighted proportions get Taylor-linearized
(strata/PSU) SEs; AUC CIs are PSU-cluster bootstrap within strata
(cycle-specific strata when pooled). Unweighted sens/spec get Wilson CIs.
"""
import math
import os
import tempfile

import numpy as np
import pandas as pd
from scipy.stats import rankdata

RNG = np.random.default_rng(20261230)
PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRATCH = (os.environ.get("OPENBIOLOGY_SCRATCH")
           or os.environ.get("RECORD_SCRATCH")
           or os.environ.get("NHANES_DATA_DIR")
           or os.path.join(tempfile.gettempdir(),
                           "rdw-cutoff-transport-scratch"))
RESULTS = os.path.join(PKG, "results")
os.makedirs(RESULTS, exist_ok=True)

CYCLES = {  # label -> (suffix, component files)
    "2003-04": ("C", ["DEMO", "L25", "L40", "L16", "BMX", "DIQ", "BPQ",
                      "BPX"]),
    "2015-16": ("I", ["DEMO", "CBC", "BIOPRO", "ALB_CR", "BMX", "DIQ",
                      "GHB", "HDL", "BPQ"]),
    "2017-18": ("J", ["DEMO", "CBC", "BIOPRO", "ALB_CR", "BMX", "DIQ",
                      "GHB", "HDL", "BPQ"]),
    "2021-23": ("L", ["DEMO", "CBC", "BIOPRO", "ALB_CR", "BMX", "DIQ",
                      "GHB", "HDL", "BPQ"]),
}
KEEP = ["SEQN", "RIDAGEYR", "RIAGENDR", "RIDRETH1", "RIDRETH3",
        "DMDEDUC2", "INDFMPIR", "WTMEC2YR", "SDMVSTRA", "SDMVPSU",
        "RIDEXPRG", "BMXBMI", "LBXRDW", "LBXHGB", "LBXWBCSI", "LBDNENO",
        "LBDLYMNO", "LBXSCR", "LBXSUA", "URXUMA", "URXUCR", "LBXGH",
        "LBDHDD", "DIQ010", "DIQ050", "DIQ070", "BPQ020", "BPQ050A",
        "BPXSY1", "BPXSY2", "BPXSY3", "BPXDI1", "BPXDI2", "BPXDI3"]


def load_cycle(label):
    suffix, comps = CYCLES[label]
    df = None
    for comp in comps:
        path = os.path.join(SCRATCH, f"{comp}_{suffix}.xpt")
        d = pd.read_sas(path)
        d = d.loc[:, ~d.columns.duplicated()]
        d = d[[c for c in d.columns if c in KEEP]]
        if df is None:
            df = d
        else:
            overlap = [c for c in d.columns
                       if c in df.columns and c != "SEQN"]
            df = df.merge(d.drop(columns=overlap), on="SEQN", how="left")
    df["cycle"] = label
    return df


def egfr_2021(scr, age, female):
    k = np.where(female == 1, 0.7, 0.9)
    a = np.where(female == 1, -0.241, -0.302)
    return (142 * np.minimum(scr / k, 1) ** a
            * np.maximum(scr / k, 1) ** -1.200
            * 0.9938 ** age * np.where(female == 1, 1.012, 1.0))


def egfr_2009(scr, age, female, black):
    k = np.where(female == 1, 0.7, 0.9)
    a = np.where(female == 1, -0.329, -0.411)
    return (141 * np.minimum(scr / k, 1) ** a
            * np.maximum(scr / k, 1) ** -1.209
            * 0.993 ** age * np.where(female == 1, 1.018, 1.0)
            * np.where(black == 1, 1.159, 1.0))


def derive(df):
    df = df[df.RIDAGEYR >= 20].copy()
    if "RIDEXPRG" in df:
        df = df[df.RIDEXPRG != 1].copy()
    df["female"] = (df.RIAGENDR == 2).astype(float)
    # race harmonization: RIDRETH1 (2003-04) / RIDRETH3 (modern)
    # black: RIDRETH1==4 ; RIDRETH3==4. mexican: ==1 both.
    reth = df["RIDRETH3"] if "RIDRETH3" in df and df["RIDRETH3"].notna().any() \
        else df["RIDRETH1"]
    df["black"] = (reth == 4).astype(float)
    df["race"] = reth
    df["eGFR"] = egfr_2021(df.LBXSCR, df.RIDAGEYR, df.female)
    df["eGFR09"] = egfr_2009(df.LBXSCR, df.RIDAGEYR, df.female, df.black)
    df["UACR"] = 100 * df.URXUMA / df.URXUCR
    for tag, g in [("", "eGFR"), ("09", "eGFR09")]:
        case = (((df[g] >= 60) & (df.UACR >= 30) & (df.UACR <= 300))
                | ((df[g] >= 45) & (df[g] < 60) & (df.UACR < 30)))
        ctrl = (df[g] >= 60) & (df.UACR < 30)
        ok = df[g].notna() & df.UACR.notna()
        df[f"case{tag}"] = np.where(ok, case.astype(float), np.nan)
        df[f"paper_y{tag}"] = np.where(ok & (case | ctrl),
                                       case.astype(float), np.nan)
    df["CKD"] = np.where(df.eGFR.notna() & df.UACR.notna(),
                         ((df.eGFR < 60) | (df.UACR >= 30)).astype(float),
                         np.nan)
    df["advCKD"] = np.where(df.eGFR.notna(),
                            (df.eGFR < 60).astype(float), np.nan)
    # diabetes: HbA1c>=6.5 or self-report/meds (modern); self-report 2003-04
    diab = (df.DIQ010 == 1)
    if "LBXGH" in df:
        diab = diab | (df.LBXGH >= 6.5)
    for c in ["DIQ050", "DIQ070"]:
        if c in df:
            diab = diab | (df[c] == 1)
    df["diabetes"] = diab.astype(float)
    df.loc[df.DIQ010.isna() & (df.get("LBXGH", pd.Series(np.nan, index=df.index)).isna()),
           "diabetes"] = np.nan
    df["DKD"] = np.where(df.diabetes == 1, df.CKD, np.nan)
    # hypertension: self-report or BP meds or measured >=140/90 (2003-04
    # has measured BP in BPX_C; modern cycles here use report/meds only)
    htn = (df.get("BPQ020", pd.Series(np.nan, index=df.index)) == 1)
    if "BPQ050A" in df:
        htn = htn | (df.BPQ050A == 1)
    if "BPXSY2" in df:
        sbp = df[["BPXSY2", "BPXSY3"]].mean(axis=1)
        dbp = df[["BPXDI2", "BPXDI3"]].mean(axis=1)
        htn = htn | (sbp >= 140) | (dbp >= 90)
    df["htn"] = htn.astype(float)
    df["RDW"] = df.LBXRDW
    df["NLR"] = df.LBDNENO / df.LBDLYMNO
    if "LBDHDD" in df:
        df["UHR"] = df.LBXSUA / df.LBDHDD * 100
    df["strata_id"] = df.cycle + "_" + df.SDMVSTRA.astype(str)
    df["psu_id"] = df.strata_id + "_" + df.SDMVPSU.astype(str)
    return df


# ---------- statistics helpers ----------
def auc(y, s):
    y = np.asarray(y, float); s = np.asarray(s, float)
    m = ~np.isnan(y) & ~np.isnan(s); y, s = y[m], s[m]
    n1 = y.sum(); n0 = len(y) - n1
    if n1 == 0 or n0 == 0:
        return np.nan
    r = rankdata(s)
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


def wauc(y, s, w):
    m = ~np.isnan(y) & ~np.isnan(s) & ~np.isnan(w)
    y, s, w = np.asarray(y)[m], np.asarray(s)[m], np.asarray(w)[m]
    o = np.argsort(s); y, s, w = y[o], s[o], w[o]
    total = 0.0; neg_below = 0.0; i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and s[j + 1] == s[i]:
            j += 1
        pos_w = w[i:j + 1][y[i:j + 1] == 1].sum()
        neg_w = w[i:j + 1][y[i:j + 1] == 0].sum()
        total += pos_w * (neg_below + 0.5 * neg_w)
        neg_below += neg_w; i = j + 1
    return total / (w[y == 1].sum() * w[y == 0].sum())


def wilson(k, n):
    if n == 0:
        return (np.nan, np.nan)
    p = k / n; z = 1.96; den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0, c - h), min(1, c + h))


def design_prop(d, num_mask):
    """Weighted proportion of num_mask within d, Taylor SE (strata/PSU)."""
    d = d[d.WTMEC2YR.notna()].copy()
    if len(d) == 0:
        return np.nan, np.nan
    d["_num"] = num_mask.loc[d.index].astype(float)
    W = d.WTMEC2YR.sum()
    p = (d.WTMEC2YR * d._num).sum() / W
    d["_lin"] = d.WTMEC2YR * (d._num - p) / W
    psu = d.groupby(["strata_id", "psu_id"])["_lin"].sum().reset_index()
    var = 0.0
    for _, g in psu.groupby("strata_id"):
        vals = g["_lin"].values
        if len(vals) > 1:
            var += len(vals) / (len(vals) - 1) * ((vals - vals.mean()) ** 2).sum()
    return p, math.sqrt(var)


def psu_boot_auc(d, score, outcome, B=500):
    """Cluster bootstrap: resample PSUs within strata (with replacement)."""
    sub = d[[score, outcome, "strata_id", "psu_id"]].dropna(
        subset=[score, outcome]).reset_index(drop=True)
    y_all = sub[outcome].values; s_all = sub[score].values
    strata = {}
    for (st, psu), idx in sub.groupby(["strata_id", "psu_id"]).groups.items():
        strata.setdefault(st, []).append(np.asarray(idx))
    vals = []
    for _ in range(B):
        parts = []
        for psus in strata.values():
            pick = RNG.integers(0, len(psus), len(psus))
            parts.extend(psus[i] for i in pick)
        ii = np.concatenate(parts)
        vals.append(auc(y_all[ii], s_all[ii]))
    return np.nanpercentile(vals, [2.5, 97.5])


def metrics(d, score, outcome, cut, label, B=500, ge=False):
    sub = d[d[score].notna() & d[outcome].notna()].copy()
    y = sub[outcome].values; s = sub[score].values
    pred = s >= cut if ge else (s > cut if score == "RDW" else s >= cut)
    tp = int((pred & (y == 1)).sum()); fp = int((pred & (y == 0)).sum())
    fn = int((~pred & (y == 1)).sum()); tn = int((~pred & (y == 0)).sum())
    sens = tp / (tp + fn); spec = tn / (tn + fp)
    lo, hi = psu_boot_auc(sub, score, outcome, B) if B else (np.nan, np.nan)
    sub["_pred"] = pred
    wpos, wpos_se = design_prop(sub, sub["_pred"])
    cases = sub[sub[outcome] == 1]; non = sub[sub[outcome] == 0]
    wsens, wsens_se = design_prop(cases, cases["_pred"])
    wspec, wspec_se = design_prop(non, ~non["_pred"])
    qs = np.unique(np.quantile(s, np.linspace(0.01, 0.99, 199)))
    youden = max(qs, key=lambda c: ((s >= c) & (y == 1)).mean() / max((y == 1).mean(), 1e-9)
                 + ((s < c) & (y == 0)).sum() / max((y == 0).sum(), 1))
    row = dict(label=label, score=score, outcome=outcome, cut=cut,
               n=len(sub), cases=int(y.sum()), prev=round(y.mean(), 4),
               AUC=round(auc(y, s), 4), AUC_lo=round(float(lo), 4),
               AUC_hi=round(float(hi), 4),
               wAUC=round(wauc(y, s, sub.WTMEC2YR.values), 4),
               sens=round(sens, 4), sens_lo=round(wilson(tp, tp + fn)[0], 4),
               sens_hi=round(wilson(tp, tp + fn)[1], 4),
               spec=round(spec, 4), spec_lo=round(wilson(tn, tn + fp)[0], 4),
               spec_hi=round(wilson(tn, tn + fp)[1], 4),
               PPV=round(tp / (tp + fp), 4) if tp + fp else np.nan,
               NPV=round(tn / (tn + fn), 4) if tn + fn else np.nan,
               pos_rate=round(pred.mean(), 4),
               w_pos_rate=round(wpos, 4), w_pos_se=round(wpos_se, 4),
               w_sens=round(wsens, 4), w_sens_se=round(wsens_se, 4),
               w_spec=round(wspec, 4), w_spec_se=round(wspec_se, 4),
               youden_cut=round(float(youden), 4),
               score_median=round(float(np.median(s)), 3))
    print(row)
    return row


def logit_fit(X, y, ridge=1e-6):
    X = np.asarray(X, float); y = np.asarray(y, float)
    mu, sd = X.mean(0), X.std(0); sd[sd == 0] = 1
    Z = np.column_stack([np.ones(len(y)), (X - mu) / sd])
    b = np.zeros(Z.shape[1])
    for _ in range(100):
        p = 1 / (1 + np.exp(-Z @ b)); W = p * (1 - p) + 1e-9
        g = Z.T @ (y - p) - ridge * b
        H = Z.T @ (Z * W[:, None]) + ridge * np.eye(len(b))
        step = np.linalg.solve(H, g); b += step
        if np.max(np.abs(step)) < 1e-8:
            break
    return b, mu, sd


def logit_pred(model, X):
    b, mu, sd = model
    Z = np.column_stack([np.ones(len(X)), (np.asarray(X, float) - mu) / sd])
    return 1 / (1 + np.exp(-Z @ b))


def model_rows(d, base, score, outcome, label):
    sub = d[base + [score, outcome]].dropna()
    y = sub[outcome].values
    a_solo = auc(y, sub[score].values)
    a_base = auc(y, logit_pred(logit_fit(sub[base].values, y),
                               sub[base].values))
    a_plus = auc(y, logit_pred(logit_fit(sub[base + [score]].values, y),
                               sub[base + [score]].values))
    # adjusted OR per 1-unit score (unweighted, model-based SE)
    X = np.column_stack([np.ones(len(y)), sub[base + [score]].values])
    b = np.zeros(X.shape[1])
    for _ in range(100):
        p = 1 / (1 + np.exp(-X @ b)); W = p * (1 - p) + 1e-9
        step = np.linalg.solve(X.T @ (X * W[:, None]) + 1e-6 * np.eye(len(b)),
                               X.T @ (y - p))
        b += step
        if np.max(np.abs(step)) < 1e-9:
            break
    cov = np.linalg.inv(X.T @ (X * (p * (1 - p))[:, None]))
    se = math.sqrt(cov[-1, -1])
    row = dict(label=label, n=len(sub), cases=int(y.sum()),
               auc_score_only=round(a_solo, 4),
               auc_covariates_only=round(a_base, 4),
               auc_covariates_plus_score=round(a_plus, 4),
               delta_auc=round(a_plus - a_base, 4),
               adj_OR_per_unit=round(math.exp(b[-1]), 3),
               adj_OR_lo=round(math.exp(b[-1] - 1.96 * se), 3),
               adj_OR_hi=round(math.exp(b[-1] + 1.96 * se), 3))
    print(row)
    return row


def main():
    frames = {label: derive(load_cycle(label)) for label in CYCLES}
    origin = frames["2003-04"]
    modern = pd.concat([frames[c] for c in ["2015-16", "2017-18", "2021-23"]],
                       ignore_index=True)
    for label, d in list(frames.items()) + [("modern pooled", modern)]:
        print(label, "adults>=20 nonpregnant:", len(d),
              "RDW nonmissing:", int(d.RDW.notna().sum()),
              "RDW median:", round(float(d.RDW.median()), 2))

    # ---- Table 1: RDW cutoff, paper case-vs-control (A) and screening (B)
    rows = []
    rows.append(metrics(origin, "RDW", "paper_y", 12.7,
                        "A paper case-vs-control, origin 2003-04"))
    rows.append(metrics(origin, "RDW", "case", 12.7,
                        "B screening (case vs all others), origin 2003-04"))
    rows.append(metrics(origin, "RDW", "paper_y09", 12.7,
                        "A paper case-vs-control, origin, eGFR-2009"))
    for cyc in ["2015-16", "2017-18", "2021-23"]:
        rows.append(metrics(frames[cyc], "RDW", "paper_y", 12.7,
                            f"A paper case-vs-control, {cyc}", B=300))
        rows.append(metrics(frames[cyc], "RDW", "case", 12.7,
                            f"B screening, {cyc}", B=300))
    rows.append(metrics(modern, "RDW", "paper_y", 12.7,
                        "A paper case-vs-control, modern pooled 2015-23"))
    rows.append(metrics(modern, "RDW", "case", 12.7,
                        "B screening, modern pooled 2015-23"))
    # age comparator + CKD-any sensitivity (screening denominator)
    rows.append(metrics(modern, "RIDAGEYR", "case", 60,
                        "B screening, age>=60 comparator, modern pooled",
                        B=300))
    rows.append(metrics(modern, "RDW", "CKD", 12.7,
                        "B screening, any CKD outcome, modern pooled", B=300))
    rows.append(metrics(modern, "RDW", "case", 12.7,
                        "B screening, modern pooled, RDW>=12.7 variant (reconciliation)",
                        B=300, ge=True))
    rows.append(metrics(origin, "RDW", "paper_y", 12.7,
                        "A paper case-vs-control, origin, RDW>=12.7 variant",
                        B=300, ge=True))
    pd.DataFrame(rows).to_csv(os.path.join(RESULTS, "table1_rdw_cutoff.csv"),
                              index=False)

    # ---- Table 2: adjusted-model attribution (is 0.86 the model, not RDW?)
    # paper covariates: age, sex, race, education, PIR, hypertension, diabetes
    origin = origin.copy()
    for code in [1, 2, 4, 5]:
        origin[f"race{code}"] = (origin.race == code).astype(float)
    for code in [1, 2, 3, 4]:
        origin[f"edu{code}"] = (origin.DMDEDUC2 == code).astype(float)
    origin.loc[origin.DMDEDUC2.isin([7, 9]), [f"edu{c}" for c in [1, 2, 3, 4]]] = np.nan
    paper_base = ["RIDAGEYR", "female", "race1", "race2", "race4", "race5",
                  "edu1", "edu2", "edu3", "edu4", "INDFMPIR", "htn",
                  "diabetes"]
    adj = [model_rows(origin, paper_base, "RDW", "paper_y",
                      "origin 2003-04, paper covariates, case-vs-control"),
           model_rows(origin, ["RIDAGEYR", "female", "BMXBMI"], "RDW",
                      "paper_y", "origin 2003-04, age/sex/BMI, case-vs-control"),
           model_rows(modern, ["RIDAGEYR", "female", "BMXBMI", "diabetes"],
                      "RDW", "case",
                      "modern pooled, age/sex/BMI/diabetes, screening")]
    pd.DataFrame(adj).to_csv(os.path.join(RESULTS, "table2_adjusted_models.csv"),
                             index=False)

    # origin sample-size reconciliation vs paper n=3,633 / 490 cases
    rec = []
    steps = [
        ("adults>=20", origin),
        ("+ RDW, creatinine, UACR present",
         origin.dropna(subset=["RDW", "LBXSCR", "UACR"])),
        ("+ case-or-control only (paper definition)",
         origin.dropna(subset=["RDW", "paper_y"])),
        ("+ complete paper covariates",
         origin.dropna(subset=["RDW", "paper_y"] + paper_base)),
    ]
    for label, d in steps:
        rec.append(dict(step=label, n=len(d),
                        cases=int(d["paper_y"].sum()) if d["paper_y"].notna().any() else np.nan))
    print(rec)
    pd.DataFrame(rec).to_csv(os.path.join(RESULTS, "table3_origin_reconciliation.csv"),
                             index=False)
    # RDW distribution by group, origin (paper Table 1: control 12.58+-0.92,
    # case 13.06+-1.34)
    g = origin.dropna(subset=["RDW", "paper_y"]).groupby("paper_y")["RDW"]
    dist = g.agg(["count", "mean", "std", "median"]).round(3)
    print(dist)
    dist.to_csv(os.path.join(RESULTS, "table4_origin_rdw_distribution.csv"))

    # ---- Table 5: RDW distribution / flag rate by cycle (all adults w/ RDW)
    cyc_rows = []
    for label, d in list(frames.items()) + [("modern pooled", modern)]:
        sub = d[d.RDW.notna()].copy()
        sub["_flag"] = sub.RDW > 12.7
        wp, wse = design_prop(sub, sub["_flag"])
        cyc_rows.append(dict(
            cycle=label, n_rdw=len(sub),
            rdw_q25=round(float(sub.RDW.quantile(.25)), 2),
            rdw_median=round(float(sub.RDW.median()), 2),
            rdw_q75=round(float(sub.RDW.quantile(.75)), 2),
            frac_gt_12p7=round(float(sub["_flag"].mean()), 4),
            w_frac_gt_12p7=round(wp, 4), w_frac_se=round(wse, 4)))
    print(cyc_rows)
    pd.DataFrame(cyc_rows).to_csv(
        os.path.join(RESULTS, "table5_rdw_distribution_by_cycle.csv"),
        index=False)

    # ---- Table 6: subgroups, modern pooled screening denominator
    sub_rows = []
    noan = modern[((modern.female == 1) & (modern.LBXHGB >= 12))
                  | ((modern.female == 0) & (modern.LBXHGB >= 13))]
    for label, d in [("non-anemic", noan),
                     ("WBC<=11", modern[modern.LBXWBCSI <= 11]),
                     ("age<50", modern[modern.RIDAGEYR < 50]),
                     ("age>=50", modern[modern.RIDAGEYR >= 50]),
                     ("women", modern[modern.female == 1]),
                     ("men", modern[modern.female == 0]),
                     ("NH White", modern[modern.race == 3]),
                     ("NH Black", modern[modern.race == 4]),
                     ("Mexican American", modern[modern.race == 1]),
                     ("other Hispanic", modern[modern.race == 2])]:
        sub_rows.append(metrics(d, "RDW", "case", 12.7,
                                f"B screening subgroup: {label}", B=300))
    pd.DataFrame(sub_rows).to_csv(os.path.join(RESULTS, "table6_subgroups.csv"),
                                  index=False)

    # ---- Table 7: NLR / UHR null bundle (modern pooled)
    bundle = [
        metrics(modern, "NLR", "advCKD", 2.8,
                "NLR>=2.8, eGFR<60, all adults", B=300),
        metrics(modern[modern.diabetes == 1], "NLR", "advCKD", 2.8,
                "NLR>=2.8, eGFR<60, diabetics", B=300),
        metrics(modern, "NLR", "DKD", 2.239,
                "NLR>=2.239, DKD among diabetics", B=300),
        metrics(modern, "UHR", "DKD", 38.3,
                "UHR>=38.3 (=0.383 as ratio), DKD among diabetics", B=300),
        metrics(modern, "UHR", "DKD", 0.383,
                "UHR>=0.383 literal on percent scale, DKD", B=300),
        metrics(modern, "UHR", "DKD", 16.11,
                "UHR>=16.11 (paper Q4), DKD among diabetics", B=300),
        metrics(modern, "LBXSUA", "DKD", 7.0,
                "uric acid alone >=7, DKD among diabetics", B=300),
    ]
    pd.DataFrame(bundle).to_csv(os.path.join(RESULTS, "table7_nlr_uhr_bundle.csv"),
                                index=False)
    diab = modern[(modern.diabetes == 1) & modern.UHR.notna()]
    uhr_q = diab.UHR.quantile([.25, .5, .75, .9, .99]).round(2)
    print("UHR diabetics quantiles:", uhr_q.to_dict(), "n=", len(diab))
    uhr_q.rename("UHR").to_csv(os.path.join(RESULTS, "table8_uhr_quantiles.csv"))

    # net benefit of RDW flag, modern screening denominator
    sub = modern.dropna(subset=["RDW", "case"])
    y = sub["case"].values; pred = (sub.RDW.values > 12.7)
    nb = []
    for pt in [0.05, 0.10, 0.20]:
        w = pt / (1 - pt)
        nb.append(dict(threshold_prob=pt,
                       NB_rdw_flag=round(float((pred & (y == 1)).mean()
                                               - (pred & (y == 0)).mean() * w), 4),
                       NB_flag_all=round(float(y.mean() - (1 - y.mean()) * w), 4),
                       NB_flag_none=0.0))
    print(nb)
    pd.DataFrame(nb).to_csv(os.path.join(RESULTS, "table9_net_benefit.csv"),
                            index=False)
    print("DONE")


if __name__ == "__main__":
    main()
