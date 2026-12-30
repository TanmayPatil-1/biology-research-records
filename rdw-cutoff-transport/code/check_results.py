#!/usr/bin/env python3
"""Assert headline numbers in results/ are in their expected ranges.
Run by reproduce.sh after analysis.py. PRELIMINARY - see README."""
import os
import sys

import pandas as pd

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
t1 = pd.read_csv(os.path.join(PKG, "results", "table1_rdw_cutoff.csv"))
t2 = pd.read_csv(os.path.join(PKG, "results", "table2_adjusted_models.csv"))
t7 = pd.read_csv(os.path.join(PKG, "results", "table7_nlr_uhr_bundle.csv"))


def row(df, prefix):
    r = df[df.label.str.startswith(prefix)]
    assert len(r) == 1, (prefix, len(r))
    return r.iloc[0]


def check(name, val, lo, hi):
    ok = lo <= val <= hi
    print(f"{'PASS' if ok else 'FAIL'} {name} = {val} (expected {lo}..{hi})")
    return ok


ok = True
origin = row(t1, "A paper case-vs-control, origin 2003-04")
ok &= check("origin AUC", origin.AUC, 0.60, 0.66)
ok &= check("origin sens (>12.7)", origin.sens, 0.50, 0.63)
ok &= check("origin spec (>12.7)", origin.spec, 0.58, 0.71)
modern = row(t1, "B screening, modern pooled 2015-23")
ok &= check("modern AUC", modern.AUC, 0.58, 0.62)
ok &= check("modern sens (>12.7)", modern.sens, 0.89, 0.94)
ok &= check("modern spec (>12.7)", modern.spec, 0.10, 0.16)
ok &= check("modern weighted flag rate", modern.w_pos_rate, 0.82, 0.89)
adj = row(t2, "origin 2003-04, paper covariates")
ok &= check("origin adjusted-model AUC", adj.auc_covariates_plus_score,
            0.74, 0.82)
ok &= check("origin delta AUC from RDW", adj.delta_auc, 0.0, 0.02)
uhr = row(t7, "UHR>=38.3")
ok &= check("UHR DKD AUC", uhr.AUC, 0.56, 0.62)
ok &= check("UHR>=38.3 sens", uhr.sens, 0.0, 0.01)
nlr = row(t7, "NLR>=2.239")
ok &= check("NLR DKD AUC", nlr.AUC, 0.57, 0.63)
print("ALL CHECKS PASS" if ok else "CHECKS FAILED")
sys.exit(0 if ok else 1)
