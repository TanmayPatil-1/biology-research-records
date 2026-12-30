#!/usr/bin/env python3
"""Assert regenerated headline numbers match the committed record (±0.11 pp)."""
import json, os, sys
PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
r = json.load(open(os.path.join(PKG, "results", "results.json")))
t1 = {x["period"]: x for x in r["table1_prevalence"]}
t2 = {x["group"]: x for x in r["table2_band_discordance_pooled"]}
t3 = {x["group"]: x for x in r["table3_metabolic_pooled"]}
EXPECTED = [
    ("cohort pooled n", r["cohort_pooled"], 13672, 0),
    ("2021-23 BMI-obese %", t1["Aug2021-Aug2023"]["bmi_obese"]["est"], 40.87, 0.11),
    ("2021-23 ADA-obese %", t1["Aug2021-Aug2023"]["ada_obese"]["est"], 71.58, 0.11),
    ("pooled BMI-obese %", t1["Pooled"]["bmi_obese"]["est"], 41.90, 0.11),
    ("pooled ADA-obese %", t1["Pooled"]["ada_obese"]["est"], 72.28, 0.11),
    ("band WHtR+ %", t2["All in band"]["whtr_pos"]["est"], 94.15, 0.11),
    ("band waist+ %", t2["All in band"]["wc_pos"]["est"], 55.55, 0.11),
    ("band WHtR-only %", t2["All in band"]["whtr_only"]["est"], 38.69, 0.11),
    ("band waist-only %", t2["All in band"]["wc_only"]["est"], 0.09, 0.11),
    ("band men WHtR+ %", t2["Men"]["whtr_pos"]["est"], 92.08, 0.11),
    ("band men waist+ %", t2["Men"]["wc_pos"]["est"], 33.77, 0.11),
    ("band men WHtR-only %", t2["Men"]["whtr_only"]["est"], 58.39, 0.11),
    ("band women WHtR+ %", t2["Women"]["whtr_pos"]["est"], 96.63, 0.11),
    ("band women waist+ %", t2["Women"]["wc_pos"]["est"], 81.63, 0.11),
    ("band women WHtR-only %", t2["Women"]["whtr_only"]["est"], 15.10, 0.11),
    ("WHtR-only HTN %", t3["Band, WHtR-only"]["htn_meas_130_80"]["est"], 31.71, 0.11),
    ("both-positive HTN %", t3["Band, both positive"]["htn_meas_130_80"]["est"], 41.71, 0.11),
    ("WHtR-only A1c>=5.7 %", t3["Band, WHtR-only"]["a1c_ge_5_7"]["est"], 26.74, 0.11),
]
fails = []
for name, got, want, tol in EXPECTED:
    ok = abs(got - want) <= tol
    print(f"{'ok ' if ok else 'FAIL'} {name}: got {got} expected {want} ±{tol}")
    if not ok:
        fails.append(name)
if fails:
    print("MISMATCH:", fails); sys.exit(1)
print("All headline asserts passed.")
