#!/usr/bin/env python3
"""Aggregates only, transcribed from published abstracts/tables. No patient data."""
def pct(n,d): return round(100*n/d,1)
# Wilson 2022 J Knee Surg, 256 complete follow-up of 288
wilson={"tka_bmi_lt40":12,"tka_bmi_gt40":64,"tka_outside":7,"eligible_no_tka":37,"neither_tka_nor_eligible":136}
assert sum(wilson.values())==256, wilson
for k,v in wilson.items(): print(f"Wilson {k}: {v}/256 = {pct(v,256)}%")
print(f"Wilson reached sub-40 (12+37)/256 = {pct(49,256)}%")  # 19.1%
print(f"Wilson any TKA (12+64+7)/256 = {pct(83,256)}%")
# Springer 2019 Bone Joint J, 289 withheld TJA BMI>40
print(f"Springer any TJA 58/289 = {pct(58,289)}%; BMI<40 at surgery 23/58 = {pct(23,58)}% of operated, 23/289 = {pct(23,289)}% of cohort")
print(f"Springer lost/refused follow-up 82/289 = {pct(82,289)}%; bariatric clinic 67/289 = {pct(67,289)}%")
# Giori/Harris 2018 VA modeled trade-off (NOT observed denials)
print(f"Giori modeled ratio complication-free denied : complication avoided = 1148/83 = {1148/83:.1f}:1; PPV check 83/(1148+83)={pct(83,1231)}%")
# Gate prevalence surveys (respondents/policies, NOT lives-weighted)
print(f"AAHKS 2021 surgeon cutoff 40/45/50 = 49.9+24.5+8.3 = {49.9+24.5+8.3}% derived respondent sum — never quote as prevalence")
print(f"2024 AAHKS survey TKA cutoff <40: 222/533 = {pct(222,533)}%; no strict cutoff 130/533 = {pct(130,533)}%")
print(f"AAHKS 2024 payer-policy census: BMI exclusion in 10/13 policies = {pct(10,13)}% of policies (unweighted by enrollment/lives)")
print(f"California 2023: 75% respondents use cutoffs; mean TKA cutoff 41 (respondent-weighted only)")
