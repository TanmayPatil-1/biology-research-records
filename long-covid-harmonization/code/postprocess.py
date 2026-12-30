#!/usr/bin/env python3
"""Decomposition arithmetic from results.json (no microdata)."""
import json, math, os
ROOT = os.path.join(os.path.dirname(__file__), "..")
R = json.load(open(os.path.join(ROOT, "results", "results.json")))
out = {}
nh, br = R["nhis2023"], R["brfss2023_48states_DC"]
def ratio(a, b): return round(a / b, 3)
out["current_ratio_valid_denom"] = ratio(br["current_pct"]["est"], nh["current_pct"]["est"])
out["current_ratio_all_denom"] = ratio(br["current_alldenom_pct"]["est"], nh["current_alldenom_pct"]["est"])
out["current_diff_pp_valid"] = round(br["current_pct"]["est"] - nh["current_pct"]["est"], 3)
# z for difference (independent surveys)
se = math.sqrt(br["current_pct"]["se"]**2 + nh["current_pct"]["se"]**2)
out["current_diff_z"] = round(out["current_diff_pp_valid"] / se, 1)
# gate x conditional decomposition (valid denom): log ratio split
lg = math.log(br["gate_pct"]["est"] / nh["gate_pct"]["est"])
lc = math.log(br["current_given_gate_pct"]["est"] / nh["current_given_gate_pct"]["est"])
out["log_ratio_gate_component"] = round(lg, 3)
out["log_ratio_conditional_component"] = round(lc, 3)
out["log_ratio_total_approx"] = round(lg + lc, 3)
# severity identity test
for k in ["act_alot_given_current_pct", "act_alittle_given_current_pct", "act_notatall_given_current_pct", "anylimit_given_current_pct"]:
    d = br[k]["est"] - nh[k]["est"]; s = math.sqrt(br[k]["se"]**2 + nh[k]["se"]**2)
    out[k] = {"brfss": br[k]["est"], "nhis": nh[k]["est"], "diff_pp": round(d, 2), "z": round(d / s, 2)}
out["alot_uncond_ratio"] = ratio(br["act_alot_uncond_pct"]["est"], nh["act_alot_uncond_pct"]["est"])
# standardization movement
std = R["standardized_current2023"]; stda = R["standardized_current2023_alldenom"]
out["std_ratio_to_nhis_pop_valid"] = ratio(std["brfss_to_nhis_pop"]["est"], std["nhis_to_nhis_pop"]["est"])
out["std_ratio_to_pooled_alldenom"] = ratio(stda["brfss_to_pooled"]["est"], stda["nhis_to_pooled"]["est"])
# placebo ratios summary
out["placebo_ratios"] = {k: v["ratio_brfss_nhis"] for k, v in R["placebo2023"].items()}
# subgroup ratios
out["subgroup_ratios"] = {}
for var in ["agegrp", "sex", "race4", "educ4", "region"]:
    out["subgroup_ratios"][var] = {}
    for lvl, e in R["subgroups_brfss2023"][var].items():
        n = R["subgroups_nhis2023"][var].get(lvl) or R["subgroups_nhis2023"][var].get(lvl.replace(".0",""))
        if n: out["subgroup_ratios"][var][lvl] = {"brfss": e["est"], "nhis": n["est"], "ratio": ratio(e["est"], n["est"])}
# 2022 ever
if "nhis2022" in R:
    out["ever2022"] = {"nhis": R["nhis2022"]["everlc_pct"]["est"],
                       "brfss_us": R["brfss2022_48plusDC_ever"]["everlc_pct"]["est"],
                       "ratio": ratio(R["brfss2022_48plusDC_ever"]["everlc_pct"]["est"], R["nhis2022"]["everlc_pct"]["est"]),
                       "nhis_current2022": R["nhis2022"]["current_pct"]["est"],
                       "nhis_gate2022_universe_pct": R["nhis2022"]["gate_pct"]["est"],
                       "brfss_gate2022": R["brfss2022_48plusDC_ever"]["gate_pct"]["est"]}
# nonresponse bound: if true prevalence = NHIS 3.60 and BRFSS respondents (RR~44.6%) show 7.12,
# required nonrespondent prevalence = (3.60 - .446*7.12)/.554
for rr, obs, true in [(0.446, br["current_pct"]["est"], nh["current_pct"]["est"]),
                      (0.47, nh["current_pct"]["est"], br["current_pct"]["est"])]:
    out[f"nonresp_required_rr{rr}"] = round((true - rr * obs) / (1 - rr), 2)
json.dump(out, open(os.path.join(ROOT, "results", "decomposition.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
