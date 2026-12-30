#!/usr/bin/env python3
"""PTB-XL label-source audit: headline tables (metadata only, no waveforms).

Exposure: validated_by_human True (certainly human-validated) vs False
("potentially only automatically annotated" in Wagner et al. 2020's
conservative definition -- never read False as certainly machine-only).

Superclass rule (headline): a record counts toward a diagnostic superclass
(NORM/MI/STTC/CD/HYP) if any SCP code mapping to it (scp_statements.csv,
diagnostic == 1, diagnostic_class) appears in scp_codes, at any recorded
likelihood including 0. Records can count in several superclasses.
02_robustness_counting_rules.py repeats this under likelihood thresholds.

Inputs : ptbxl_database.csv, scp_statements.csv in scratch outside
         this package (override with OPENBIOLOGY_SCRATCH / PTBXL_DATA_DIR)
Outputs: results/table1_stratum_profile.csv
         results/table2_superclass_by_label_source.csv
         results/table3_site_device_confounding.csv
         results/table4_fold_composition.csv
         results/table5_label_structure_and_quality.csv
         results/summary.json
"""
import ast
import json
import math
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
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH") or os.environ.get("PTBXL_DATA_DIR")
            or Path(tempfile.gettempdir()) / "ptbxl-label-source-audit-scratch")
RESULTS = Path(os.environ.get("RESULTS_DIR", BASE / "results"))
RESULTS.mkdir(parents=True, exist_ok=True)

SUPERCLASSES = ["NORM", "MI", "STTC", "CD", "HYP"]
QUALITY = ["baseline_drift", "static_noise", "burst_noise",
           "electrodes_problems", "extra_beats", "pacemaker"]
# any_signal_flag (tables 1/4/5) = any of the FIRST FOUR flags above
# (baseline_drift, static_noise, burst_noise, electrodes_problems).
# It excludes extra_beats and pacemaker, reported separately; it is
# NOT "any of the six" (all six would be 41.5% vs 26.3%, +15.1 pp).


def load():
    df = pd.read_csv(DATA / "ptbxl_database.csv")
    scp = pd.read_csv(DATA / "scp_statements.csv", index_col=0)
    code2class = scp[scp.diagnostic == 1.0].diagnostic_class.to_dict()
    df["codes"] = df.scp_codes.apply(ast.literal_eval)
    df["supers"] = df.codes.apply(
        lambda c: {code2class[k] for k in c
                   if k in code2class and isinstance(code2class[k], str)})
    for cl in SUPERCLASSES:
        df[cl] = df.supers.apply(lambda s: cl in s)
    df["n_labels"] = df.codes.apply(len)
    df["any_uncertain"] = df.codes.apply(
        lambda c: any(0 < v < 100 for v in c.values()))
    df["mean_lik_pos"] = df.codes.apply(
        lambda c: np.mean([v for v in c.values() if v > 0])
        if any(v > 0 for v in c.values()) else np.nan)
    df["year"] = pd.to_datetime(df.recording_date, errors="coerce").dt.year
    df["age_clean"] = df.age.where(df.age < 300)  # 300 codes age >=90; treated as missing
    df["female"] = df.sex == 1  # inferred; see README limitations
    for c in QUALITY:
        df[c + "_flag"] = (df[c].notna()
                           & (df[c].astype(str).str.strip() != "")
                           & (df[c].astype(str) != "nan"))
    df["any_signal_flag"] = df[[c + "_flag" for c in QUALITY[:4]]].any(axis=1)
    df["contradiction"] = df.NORM & (df.MI | df.STTC | df.HYP)
    df["device_clean"] = df.device.astype(str).apply(lambda s: " ".join(s.split()))
    return df


def diff_prop(v, u, col):
    """Unvalidated-minus-validated pp difference, 95% CI, odds ratio."""
    p1, p0 = v[col].mean(), u[col].mean()
    d = p0 - p1
    se = math.sqrt(p1 * (1 - p1) / len(v) + p0 * (1 - p0) / len(u))
    a, b = int(u[col].sum()), len(u) - int(u[col].sum())
    c, dd = int(v[col].sum()), len(v) - int(v[col].sum())
    if min(a, b, c, dd) > 0:
        odds = (a / b) / (c / dd)
        se_log = math.sqrt(1 / a + 1 / b + 1 / c + 1 / dd)
        or_ci = [round(math.exp(math.log(odds) - 1.96 * se_log), 3),
                 round(math.exp(math.log(odds) + 1.96 * se_log), 3)]
    else:
        odds, or_ci = float("nan"), [float("nan")] * 2
    return dict(measure=col, n_validated=len(v), n_unvalidated=len(u),
                events_validated=c, events_unvalidated=a,
                validated_pct=round(100 * p1, 2),
                unvalidated_pct=round(100 * p0, 2),
                diff_pp=round(100 * d, 2),
                ci95_lo_pp=round(100 * (d - 1.96 * se), 2),
                ci95_hi_pp=round(100 * (d + 1.96 * se), 2),
                odds_ratio=round(odds, 3) if odds == odds else None,
                or_ci95_lo=or_ci[0], or_ci95_hi=or_ci[1])


def profile(g, label):
    # Percents at 4 dp so figure labels round once from (near-)exact
    # values: at 2 dp, folds 1-8 CS100 34.5505% -> 34.55 -> fig "34.5",
    # double-rounding away from the correct 1-dp 34.6 in the README.
    return dict(
        group=label, n=len(g),
        pct_not_certainly_validated=round(100 * (~g.validated_by_human).mean(), 4),
        female_pct=round(100 * g.female.mean(), 4),
        age_mean=round(float(g.age_clean.mean()), 2),
        year_mean=round(float(g.year.mean()), 2),
        site0_pct=round(100 * (g.site == 0).mean(), 4),
        cs100_pct=round(100 * (g.device_clean == "CS100 3").mean(), 4),
        **{cl + "_pct": round(100 * g[cl].mean(), 4) for cl in SUPERCLASSES},
        labels_per_record=round(float(g.n_labels.mean()), 3),
        any_uncertain_pct=round(100 * g.any_uncertain.mean(), 4),
        any_signal_flag_pct=round(100 * g.any_signal_flag.mean(), 4),
        height_missing_pct=round(100 * g.height.isna().mean(), 4),
        weight_missing_pct=round(100 * g.weight.isna().mean(), 4))


def cramers_v(df, col):
    table = pd.crosstab(df[col], df.validated_by_human)
    chi2 = stats.chi2_contingency(table)[0]
    return round(math.sqrt(chi2 / (len(df) * min(table.shape[0] - 1, 1))), 3)


def main():
    df = load()
    v = df[df.validated_by_human == True]   # noqa: E712
    u = df[df.validated_by_human == False]  # noqa: E712

    # Table 1: stratum profile
    pd.DataFrame([profile(df, "all"), profile(v, "validated"),
                  profile(u, "not_certainly_validated")]
                 ).to_csv(RESULTS / "table1_stratum_profile.csv", index=False)

    # Table 2: superclass + female prevalence by label source
    pd.DataFrame([diff_prop(v, u, c) for c in SUPERCLASSES + ["female"]]
                 ).to_csv(RESULTS / "table2_superclass_by_label_source.csv",
                          index=False)

    # Table 3: site / device confounding (every level, aggregate only)
    rows = []
    for col in ["site", "device_clean"]:
        for level, g in df.groupby(col, dropna=False):
            n_val = int(g.validated_by_human.sum())
            n_unval = int((~g.validated_by_human).sum())
            rows.append(dict(
                variable=col,
                # NaN level (missing site) must not render as "nan";
                # shares come from group counts, not df[col] == level
                # (NaN equality is always False and zeroed the shares).
                level="missing" if pd.isna(level) else str(level),
                n=len(g), n_validated=n_val,
                n_not_certainly_validated=n_unval,
                pct_not_certainly_validated=round(
                    100 * (~g.validated_by_human).mean(), 2),
                share_of_not_certainly_validated_pct=round(
                    100 * n_unval / len(u), 2),
                share_of_validated_pct=round(100 * n_val / len(v), 2)))
    pd.DataFrame(rows).sort_values(
        ["variable", "n"], ascending=[True, False]
    ).to_csv(RESULTS / "table3_site_device_confounding.csv", index=False)

    # Table 4: official fold composition (per fold + pooled train/val/test)
    fold_rows = [profile(g, f"fold_{int(k)}")
                 for k, g in df.groupby("strat_fold")]
    fold_rows += [profile(df[df.strat_fold <= 8], "folds_1_8_train"),
                  profile(df[df.strat_fold == 9], "fold_9_validation"),
                  profile(df[df.strat_fold == 10], "fold_10_test")]
    pd.DataFrame(fold_rows).to_csv(
        RESULTS / "table4_fold_composition.csv", index=False)

    # Table 5: label structure, vocabulary, signal-quality flags
    struct = [diff_prop(v, u, c) for c in
              ["any_uncertain", "any_signal_flag", "contradiction"]
              + [c + "_flag" for c in QUALITY]]
    notes = {
        "any_signal_flag": ("any of 4 flags: baseline_drift, static_noise, "
                            "burst_noise, electrodes_problems; excludes "
                            "extra_beats and pacemaker"),
        "contradiction": ("odds ratio undefined (0 events in "
                          "not-certainly-validated stratum), hence blank; "
                          "pp-difference CI is a Wald interval"),
    }
    for row in struct:
        row["note"] = notes.get(row["measure"], "")
    pd.DataFrame(struct).to_csv(
        RESULTS / "table5_label_structure_and_quality.csv", index=False)

    from collections import Counter
    vc = Counter(k for c in v.codes for k in c)
    uc = Counter(k for c in u.codes for k in c)
    pp = df.groupby("patient_id").validated_by_human.agg(["all", "any"])
    summary = dict(
        n_total=len(df), n_validated=len(v), n_not_certainly_validated=len(u),
        pct_not_certainly_validated=round(100 * len(u) / len(df), 2),
        patients=int(df.patient_id.nunique()),
        patients_any_not_certainly_validated=int((~pp["all"]).sum()),
        patients_mixed=int(((pp["any"]) & (~pp["all"])).sum()),
        site_cramers_V=cramers_v(df, "site"),
        device_cramers_V=cramers_v(df, "device_clean"),
        unvalidated_by_device={str(k): int(n) for k, n in
                               u.device_clean.value_counts().items()},
        unvalidated_by_site_top={str(k): int(n) for k, n in
                                 u.site.value_counts().head(5).items()},
        age_mean_validated=round(float(v.age_clean.mean()), 2),
        age_mean_unvalidated=round(float(u.age_clean.mean()), 2),
        year_mean_validated=round(float(v.year.mean()), 2),
        year_mean_unvalidated=round(float(u.year.mean()), 2),
        labels_per_record_validated=round(float(v.n_labels.mean()), 3),
        labels_per_record_unvalidated=round(float(u.n_labels.mean()), 3),
        mean_positive_likelihood_validated=round(float(v.mean_lik_pos.mean()), 2),
        mean_positive_likelihood_unvalidated=round(float(u.mean_lik_pos.mean()), 2),
        vocabulary_codes_validated=len(vc),
        vocabulary_codes_unvalidated=len(uc),
        codes_never_in_unvalidated={k: int(vc[k]) for k in vc if uc[k] == 0},
        pct_unvalidated_by_year={
            str(int(y)): dict(n=len(g), pct=round(
                100 * (~g.validated_by_human).mean(), 1))
            for y, g in df.groupby("year") if len(g) >= 50},
    )
    with open(RESULTS / "summary.json", "w") as fh:
        json.dump(summary, fh, indent=1)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
