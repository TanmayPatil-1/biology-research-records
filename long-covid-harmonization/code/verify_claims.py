#!/usr/bin/env python3
"""Assert the headline (core) claims against results/*.json. Exit 1 on drift."""
import json, os, sys
ROOT = os.path.join(os.path.dirname(__file__), "..")
R = json.load(open(os.path.join(ROOT, "results", "results.json")))
D = json.load(open(os.path.join(ROOT, "results", "decomposition.json")))
nh, br = R["nhis2023"], R["brfss2023_48states_DC"]
checks = []
def chk(name, got, want, tol):
    ok = abs(got - want) <= tol; checks.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} {name}: got {got} want {want} +/- {tol}")
chk("BRFSS 2023 current valid %", br["current_pct"]["est"], 7.12, 0.03)
chk("BRFSS 2023 current SE", br["current_pct"]["se"], 0.10, 0.02)
chk("NHIS 2023 current valid %", nh["current_pct"]["est"], 3.60, 0.03)
chk("NHIS 2023 current SE", nh["current_pct"]["se"], 0.14, 0.02)
chk("ratio valid", D["current_ratio_valid_denom"], 1.98, 0.02)
chk("ratio all-adult", D["current_ratio_all_denom"], 1.80, 0.02)
chk("standardized ratio to NHIS pop", D["std_ratio_to_nhis_pop_valid"], 2.01, 0.02)
chk("severity a-lot BRFSS %", D["act_alot_given_current_pct"]["brfss"], 20.0, 0.3)
chk("severity a-lot NHIS %", D["act_alot_given_current_pct"]["nhis"], 20.8, 0.3)
chk("2022 ever BRFSS %", D["ever2022"]["brfss_us"], 7.24, 0.03)
chk("2022 ever NHIS %", D["ever2022"]["nhis"], 6.91, 0.03)
chk("2022 ever ratio", D["ever2022"]["ratio"], 1.05, 0.02)
chk("NHIS 2023 ever %", nh["everlc_pct"]["est"], 8.36, 0.03)
chk("NHIS current|ever %", nh["current_given_everlc_pct"]["est"], 43.2, 0.6)
pr = D["placebo_ratios"].values()
chk("placebo ratio min", min(pr), 0.97, 0.03); chk("placebo ratio max", max(pr), 1.44, 0.03)
if not all(checks): sys.exit("VERIFY FAILED")
print(f"VERIFY PASS ({len(checks)} core claims)")
