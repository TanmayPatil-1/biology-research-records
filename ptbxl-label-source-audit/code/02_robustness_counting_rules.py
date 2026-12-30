#!/usr/bin/env python3
"""Robustness: likelihood counting rules + within-site/device contrasts.

The headline superclass rule counts a code present at any recorded
likelihood (including 0). This script repeats the superclass comparison
under likelihood > 0, >= 50, and == 100, reports vocabulary size under the
any-present vs > 0 rules, and shows why stratification cannot isolate a
label-source effect: within site 0 the gaps grow (validated site-0 records
are mostly a different device/age mix), within the CS100 device they
reverse (the validated CS100 subset is small and selected).

Inputs : ptbxl_database.csv, scp_statements.csv in scratch outside
         this package (override with OPENBIOLOGY_SCRATCH / PTBXL_DATA_DIR)
Outputs: results/table6_counting_rule_sensitivity.csv
         results/table7_within_site_device.csv
"""
import ast
import os
import tempfile
from pathlib import Path

import pandas as pd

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


def main():
    df = pd.read_csv(DATA / "ptbxl_database.csv")
    scp = pd.read_csv(DATA / "scp_statements.csv", index_col=0)
    code2class = scp[scp.diagnostic == 1.0].diagnostic_class.to_dict()
    df["codes"] = df.scp_codes.apply(ast.literal_eval)
    df["device_clean"] = df.device.astype(str).apply(lambda s: " ".join(s.split()))
    v_mask = df.validated_by_human == True   # noqa: E712
    u_mask = df.validated_by_human == False  # noqa: E712

    def supers(codes, rule):
        keep = {"any_present": lambda lik: True,
                "likelihood_gt_0": lambda lik: lik > 0,
                "likelihood_ge_50": lambda lik: lik >= 50,
                "likelihood_eq_100": lambda lik: lik == 100}[rule]
        return {code2class[k] for k, lik in codes.items()
                if keep(lik) and k in code2class
                and isinstance(code2class[k], str)}

    rows = []
    for rule in ["any_present", "likelihood_gt_0",
                 "likelihood_ge_50", "likelihood_eq_100"]:
        s = df.codes.apply(lambda c: supers(c, rule))
        for cl in SUPERCLASSES:
            has = s.apply(lambda x: cl in x)
            rows.append(dict(
                counting_rule=rule, superclass=cl, unit="percent",
                validated_value=round(100 * has[v_mask].mean(), 2),
                unvalidated_value=round(100 * has[u_mask].mean(), 2),
                diff=round(100 * (has[u_mask].mean()
                                  - has[v_mask].mean()), 2)))
        # vocabulary under this rule
        vocab_v = {k for c in df.loc[v_mask, "codes"] for k, lik in c.items()
                   if rule == "any_present" or lik > 0}
        vocab_u = {k for c in df.loc[u_mask, "codes"] for k, lik in c.items()
                   if rule == "any_present" or lik > 0}
        if rule in ("any_present", "likelihood_gt_0"):
            # Vocabulary rows are code COUNTS, not percents: unit column
            # says so, and value/diff columns are unit-neutral.
            rows.append(dict(
                counting_rule=rule, superclass="VOCABULARY_CODES",
                unit="codes",
                validated_value=len(vocab_v),
                unvalidated_value=len(vocab_u),
                diff=len(vocab_u) - len(vocab_v)))
    pd.DataFrame(rows).to_csv(
        RESULTS / "table6_counting_rule_sensitivity.csv", index=False)

    # Within-stratum contrasts (headline any-present rule)
    s = df.codes.apply(lambda c: supers(c, "any_present"))
    for cl in SUPERCLASSES:
        df[cl] = s.apply(lambda x: cl in x)
    rows = []
    for name, sub in [("all_records", df),
                      ("site_0_only", df[df.site == 0]),
                      ("cs100_device_only",
                       df[df.device_clean == "CS100 3"])]:
        sv = sub[sub.validated_by_human == True]   # noqa: E712
        su = sub[sub.validated_by_human == False]  # noqa: E712
        for cl in SUPERCLASSES + ["female"]:
            if cl == "female":
                pv = 100 * (sv.sex == 1).mean()
                pu = 100 * (su.sex == 1).mean()
            else:
                pv, pu = 100 * sv[cl].mean(), 100 * su[cl].mean()
            rows.append(dict(stratum=name, measure=cl,
                             n_validated=len(sv), n_unvalidated=len(su),
                             validated_pct=round(pv, 2),
                             unvalidated_pct=round(pu, 2),
                             diff_pp=round(pu - pv, 2)))
    out = pd.DataFrame(rows)
    out.to_csv(RESULTS / "table7_within_site_device.csv", index=False)
    print(out.to_string(index=False))


if __name__ == "__main__":
    main()
