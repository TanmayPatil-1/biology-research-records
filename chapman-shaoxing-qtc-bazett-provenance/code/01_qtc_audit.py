#!/usr/bin/env python3
"""Chapman-Shaoxing shipped-QTc formula identification + threshold audit.

Reads Diagnostics.xlsx / AttributesDictionary.xlsx / ConditionNames.xlsx
from $OPENBIOLOGY_SCRATCH (outside this package; see download_figshare.py).
Writes ONLY aggregate results (results/summary.json + table CSVs) into this
package. No row-level derived file is written anywhere.
"""
import json
import os
import pathlib
import sys

import numpy as np
import pandas as pd

PKG = pathlib.Path(__file__).resolve().parents[1]
scratch = os.environ.get("OPENBIOLOGY_SCRATCH")
if not scratch:
    sys.exit("OPENBIOLOGY_SCRATCH is not set; run via reproduce.sh.")
SRC = pathlib.Path(scratch).expanduser().resolve()
if SRC == PKG or PKG in SRC.parents:
    sys.exit(f"OPENBIOLOGY_SCRATCH must be outside this package: {SRC}")

df = pd.read_excel(SRC / "Diagnostics.xlsx")
attrs = pd.read_excel(SRC / "AttributesDictionary.xlsx", header=None)
conds = pd.read_excel(SRC / "ConditionNames.xlsx", header=None)
n = len(df)

# --- dictionary / vocabulary provenance (text search, no row data shipped) ---
attr_text = " | ".join(str(v) for v in attrs.values.ravel() if pd.notna(v))
cond_text = " | ".join(str(v) for v in conds.values.ravel() if pd.notna(v))
formula_words = ["bazett", "fridericia", "framingham", "hodges", "sqrt", "formula"]
dict_names_formula = {w: (w in attr_text.lower()) for w in formula_words}

assert set(df.Gender.unique()) <= {"MALE", "FEMALE"}, df.Gender.unique()
d = df[(df.VentricularRate > 0) & (df.QTInterval > 0) & (df.QTCorrected > 0)].copy()
rr = 60.0 / d.VentricularRate  # seconds
d["bazett"] = d.QTInterval / np.sqrt(rr)
d["fridericia"] = d.QTInterval / rr ** (1 / 3)
d["framingham"] = d.QTInterval + 154 * (1 - rr)
d["hodges"] = d.QTInterval + 1.75 * (d.VentricularRate - 60)

summary = {"n_records": int(n), "n_analysable": int(len(d)),
           "dictionary_names_formula_word": dict_names_formula,
           "qtie_in_condition_names": "QTIE" in cond_text}

# --- formula identification ---
rows = []
for f in ["bazett", "fridericia", "framingham", "hodges"]:
    r = d.QTCorrected - d[f]
    rows.append({"formula": f, "bias_ms": r.mean(), "mae_ms": r.abs().mean(),
                 "median_abs_ms": r.abs().median(),
                 "p95_abs_ms": r.abs().quantile(0.95),
                 "max_abs_ms": r.abs().max(),
                 "pct_within_2ms": 100 * (r.abs() <= 2).mean(),
                 "pct_within_5ms": 100 * (r.abs() <= 5).mean(),
                 "pct_residual_negative": 100 * (r < 0).mean()})
    summary[f] = {k: float(v) for k, v in rows[-1].items() if k != "formula"}
pd.DataFrame(rows).to_csv(PKG / "results/table1_formula_identification.csv", index=False)

implied_hr = 60.0 / (d.QTInterval / d.QTCorrected) ** 2
r = implied_hr - d.VentricularRate
summary["implied_hr_minus_shipped_rate_bpm"] = {
    "mae": float(r.abs().mean()), "median": float(r.median()),
    "p95_abs": float(r.abs().quantile(0.95)), "max_abs": float(r.abs().max()),
    "pct_within_2bpm": float(100 * (r.abs() <= 2).mean())}

# --- thresholds: prolonged >450 ms men / >470 ms women; severe >=500 ms ---
def prolonged(qtc, sex):
    return np.where(sex == "FEMALE", qtc > 470, qtc > 450)

rows = []
for name, col in [("shipped", "QTCorrected"), ("bazett_recalc", "bazett"),
                  ("fridericia", "fridericia"), ("framingham", "framingham"),
                  ("hodges", "hodges")]:
    p = prolonged(d[col], d.Gender)
    rows.append({"source": name, "prolonged_n": int(p.sum()),
                 "prolonged_pct": 100 * p.mean(),
                 "ge500_n": int((d[col] >= 500).sum()),
                 "ge500_pct": 100 * (d[col] >= 500).mean()})
    summary[name] = {k: (int(v) if k.endswith("_n") else float(v))
                     for k, v in rows[-1].items() if k != "source"}
pd.DataFrame(rows).to_csv(PKG / "results/table2_thresholds.csv", index=False)

ps, pf = prolonged(d.QTCorrected, d.Gender), prolonged(d.fridericia, d.Gender)
summary["shipped_vs_fridericia_prolonged"] = {
    "both": int((ps & pf).sum()), "shipped_only": int((ps & ~pf).sum()),
    "fridericia_only": int((~ps & pf).sum()), "neither": int((~ps & ~pf).sum())}
summary["ge500_discordance"] = {
    "shipped_only": int(((d.QTCorrected >= 500) & (d.fridericia < 500)).sum()),
    "fridericia_only": int(((d.QTCorrected < 500) & (d.fridericia >= 500)).sum())}

# --- rate strata (labels match the README wording) ---
rows = []
for label, lo, hi in [("<60", 0, 59), ("60-100", 60, 100),
                      ("101-120", 101, 120), (">120", 121, 10**9)]:
    s = d[(d.VentricularRate >= lo) & (d.VentricularRate <= hi)]
    a, b = prolonged(s.QTCorrected, s.Gender), prolonged(s.fridericia, s.Gender)
    rows.append({"ventricular_rate_bpm": label, "n": len(s),
                 "shipped_prolonged_n": int(a.sum()),
                 "shipped_prolonged_pct": 100 * a.mean(),
                 "fridericia_prolonged_n": int(b.sum()),
                 "fridericia_prolonged_pct": 100 * b.mean(),
                 "shipped_only_n": int((a & ~b).sum()),
                 "fridericia_only_n": int((~a & b).sum()),
                 "median_shipped_minus_fridericia_ms": float((s.QTCorrected - s.fridericia).median())})
pd.DataFrame(rows).to_csv(PKG / "results/table3_rate_strata.csv", index=False)
summary["rate_strata"] = [{k: (float(v) if isinstance(v, float) else v)
                           for k, v in r.items()} for r in rows]

# --- cohort composition + sensitivities ---
summary["cohort"] = {
    "pct_rate_lt60": float(100 * (df.VentricularRate < 60).mean()),
    "pct_rate_gt100": float(100 * (df.VentricularRate > 100).mean()),
    "rhythm_counts": {str(k): int(v) for k, v in df.Rhythm.value_counts().items()},
    "rhythm_pct": {str(k): float(100 * v) for k, v in df.Rhythm.value_counts(normalize=True).items()},
    "n_age_lt18": int((df.PatientAge < 18).sum()),
    "sex_counts": {str(k): int(v) for k, v in df.Gender.value_counts().items()},
}
for label, s in [("adult_ge18", d[d.PatientAge >= 18]),
                 ("sinus_SR_SB_SA_ST", d[d.Rhythm.isin(["SR", "SB", "SA", "ST"])])]:
    a, b = prolonged(s.QTCorrected, s.Gender), prolonged(s.fridericia, s.Gender)
    summary[label] = {"n": int(len(s)), "shipped_prolonged_n": int(a.sum()),
                      "shipped_prolonged_pct": float(100 * a.mean()),
                      "fridericia_prolonged_n": int(b.sum()),
                      "fridericia_prolonged_pct": float(100 * b.mean()),
                      "shipped_only_n": int((a & ~b).sum()),
                      "fridericia_only_n": int((~a & b).sum())}

# --- QTIE expert label vs threshold (Beat column holds condition codes) ---
beat = df["Beat"].fillna("").astype(str) if "Beat" in df.columns else pd.Series([""] * n)
qtie = beat.str.contains(r"\bQTIE\b", regex=True)
summary["qtie"] = {"n_records": int(qtie.sum()),
                   "of_which_shipped_prolonged": int((qtie & pd.Series(ps, index=d.index).reindex(df.index, fill_value=False)).sum()),
                   "of_which_fridericia_prolonged": int((qtie & pd.Series(pf, index=d.index).reindex(df.index, fill_value=False)).sum())}

# --- secondary provenance checks ---
summary["fiducial"] = {
    "qt_exact_x2ms_n": int((((df.TOffset - df.QOnset) * 2) == df.QTInterval).sum()),
    "qrs_exact_x2ms_n": int((((df.QOffset - df.QOnset) * 2) == df.QRSDuration).sum()),
    "n": int(n)}
summary["axes"] = {
    "raxis_min": float(df.RAxis.min()), "raxis_max": float(df.RAxis.max()),
    "raxis_gt180_n": int((df.RAxis > 180).sum()),
    "taxis_min": float(df.TAxis.min()), "taxis_max": float(df.TAxis.max()),
    "taxis_gt180_n": int((df.TAxis > 180).sum())}
summary["implausible_counts"] = {
    "ventricular_rate_gt200": int((df.VentricularRate > 200).sum()),
    "qt_gt600": int((df.QTInterval > 600).sum()),
    "qtc_gt600": int((df.QTCorrected > 600).sum()),
    "qrs_gt200": int((df.QRSDuration > 200).sum()),
    "qt_le_qrs": int((df.QTInterval <= df.QRSDuration).sum())}

(PKG / "results/summary.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps({k: summary[k] for k in
                  ["n_records", "bazett", "shipped", "fridericia",
                   "shipped_vs_fridericia_prolonged", "qtie", "fiducial", "axes"]},
                 indent=2))
