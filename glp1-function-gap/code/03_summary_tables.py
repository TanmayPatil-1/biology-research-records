#!/usr/bin/env python3
"""Summary tables: all-56 list, era trend, representation ratio."""
import os, math
import pandas as pd, numpy as np
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RES = os.path.join(BASE, "results")
T = pd.read_csv(os.path.join(RES, "trials_adjudicated.csv"))
oc = pd.read_csv(os.path.join(RES, "outcomes_dual_extract.csv"))

cols = ["nct", "acronym", "title", "start_year", "phases", "enrollment", "molecule",
        "sponsor_name", "status", "dur_weeks", "has_results", "hf_flag", "ckd_flag",
        "grip", "chair", "sppb_named", "gait", "tug", "stair", "strength",
        "lep_cs", "sixmwd", "vo2", "objective_any", "lean", "bc_any", "pro_pf",
        "activity", "n_outcomes", "adult_src", "obes_src"]
lst = T.sort_values(["start_year", "nct"])[cols]
lst.to_csv(os.path.join(RES, "included56_list.csv"), index=False)
lst[lst.nct != "NCT07743983"].to_csv(os.path.join(RES, "included55_list.csv"), index=False)
print(lst[["nct", "acronym", "start_year", "enrollment", "objective_any",
           "lean", "pro_pf"]].to_string(index=False))

# era trend
T["era"] = pd.cut(T.start_year, [2018, 2021, 2023, 2026],
                  labels=["2019-21", "2022-23", "2024-26"])
era = T.groupby("era", observed=True).agg(
    n=("nct", "count"), objective=("objective_any", "sum"),
    battery=("battery_any", "sum"), lean=("lean", "sum"),
    pro=("pro_pf", "sum"), bc=("bc_any", "sum"),
    results=("has_results", "sum"))
era.to_csv(os.path.join(RES, "era_trend.csv"))
print("\nERA\n", era.to_string())

# primary-outcome level
prim = oc[oc.kind == "primary"]
print("\nPRIMARY-outcome trials (of 56):")
for c in ["grip", "strength", "lep_cs", "sixmwd", "vo2", "lean", "bc_any",
          "pro_pf", "activity"]:
    print(c, int(prim[prim[f"A_{c}"] | prim[f"B_{c}"]].nct.nunique()))

# representation ratio (outside-registry pooled/label vs population benchmark)
# Benchmark ~22% of US adults with obesity are >=65, derived in
# TRACEABILITY.md from Census Vintage 2024 age counts (61.2M aged >=65 of
# ~267M adults) and NHANES Aug 2021-Aug 2023 obesity prevalence (38.9% at
# ages >=60 vs 40.3% overall; NCHS Data Brief 508) — age-band mismatch,
# so approximate. Pooled shares: STEP 358/4523 (Busetto et al., ECO 2026,
# via secondary reports); SURMOUNT+SUMMIT 926/6410 (Alfaris et al.,
# Diabetes Obes Metab 2026); label shares are treated-patient
# denominators (Wegovy/Zepbound USPI section 8.5). See README References.
for label, share in [("STEP pooled 358/4523", 358/4523),
                     ("SURMOUNT/SUMMIT pooled 926/6410", 926/6410),
                     ("Wegovy label ~10% >=65", 0.10),
                     ("Zepbound label 9% >=65", 0.09)]:
    print(f"{label}: {100*share:.1f}% vs ~22% benchmark -> ratio {share/0.22:.2f}")

def wilson(k, n):
    p = k/n; z = 1.96; d = 1+z*z/n; c = (p+z*z/(2*n))/d
    h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/d
    return 100*max(0, c-h), 100*min(1, c+h)
print("\nHEADLINE Wilson 95% (n=56):")
for m in ["grip", "strength", "named_battery", "battery_any", "sixmwd", "vo2",
          "objective_any", "lean", "bc_any", "pro_pf", "pro_pf_excl_kccq",
          "activity"]:
    k = int(T[m].sum()); lo, hi = wilson(k, len(T))
    print(f"{m}: {k}/56 = {100*k/56:.1f}% [{lo:.1f}, {hi:.1f}]")
print("results posted", int(T.has_results.sum()), "/56; %>=65 extractable 0/20",
      "Wilson hi", round(wilson(0, 20)[1], 1))
print("median enrollment", T.enrollment.median(), "sum", int(T.enrollment.sum()),
      "phases", T.phases.value_counts().to_dict(),
      "industry", int((T.sponsor_class == "INDUSTRY").sum()))
