#!/usr/bin/env python3
"""Flatten results/results_pooled.json into results/tables_pooled.csv."""
import csv
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "results", "results_pooled.json")
DST = os.path.join(HERE, "..", "results", "tables_pooled.csv")


def fmt(x):
    if isinstance(x, dict) and "est" in x:
        return f"{x['est']} [{x['ci95'][0]}, {x['ci95'][1]}]"
    return x


def main():
    d = json.load(open(SRC))
    rows = []
    pool = d["pooled_2011_2023"]
    for e, v in pool["endpoints"].items():
        rows.append(["pooled_2011_2023", "endpoint", e, "prevalence_pct",
                     fmt(v["prev_pct"]), v["unweighted_events"], ""])
        rows.append(["pooled_2011_2023", "endpoint", e, "cases_millions",
                     f"{v['cases']['est_millions']} "
                     f"{v['cases']['ci95_millions']}",
                     v["unweighted_events"], ""])
    for name, r in pool["rules"].items():
        rows.append(["pooled_2011_2023", "rule", name, "flagged_pct",
                     fmt(r["flagged_pct"]), r["unweighted_flagged"], pool["n"]])
        for e in ["E1", "E2", "E3"]:
            for metric in ["sensitivity_pct", "missed_pct",
                           "yield_among_flagged_pct",
                           "flagged_per_case_captured"]:
                rows.append(["pooled_2011_2023", "rule", name,
                             f"{e}_{metric}", fmt(r[e][metric]),
                             r[e]["unweighted_cases_captured"],
                             r[e]["unweighted_cases_total"]])
    for r in pool["incremental"]:
        label = f"{r['from']}->{r['to']}"
        rows.append(["pooled_2011_2023", "incremental", label,
                     "extra_flagged_pct_pop", fmt(r["extra_flagged_pct_pop"]),
                     r["unweighted_extra_flagged"], pool["n"]])
        for e in ["E1", "E2", "E3"]:
            for metric in ["extra_cases_pct_of_all_cases",
                           "incremental_flagged_per_extra_case"]:
                rows.append(["pooled_2011_2023", "incremental", label,
                             f"{e}_{metric}", fmt(r[e][metric]),
                             r[e]["unweighted_extra_cases"], ""])
    for lab, v in d["by_period"].items():
        for name, r in v["rules"].items():
            rows.append([lab, "rule", name, "flagged_pct",
                         fmt(r["flagged_pct"]), r["unweighted_flagged"],
                         v["n"]])
            for e in ["E2", "E3"]:
                rows.append([lab, "rule", name, f"{e}_sensitivity_pct",
                             fmt(r[e]["sensitivity_pct"]),
                             r[e]["unweighted_cases_captured"],
                             r[e]["unweighted_cases_total"]])
    for era, tab in d["treatment"].items():
        for denom, r in tab.items():
            for cls, v in r["drugs"].items():
                rows.append([era, "treatment_use_pct", denom, cls,
                             fmt(v["use_pct"]), v["unweighted_users"],
                             r["unweighted_denom_rx_known"]])
    with open(DST, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["period", "table", "row", "metric",
                    "estimate_[95CI]", "numerator_n", "denominator_n"])
        w.writerows(rows)
    print(f"wrote {DST} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
