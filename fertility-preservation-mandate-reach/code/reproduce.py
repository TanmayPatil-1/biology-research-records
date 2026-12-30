#!/usr/bin/env python3
"""Recompute headline numbers. Aggregates only; no microdata.
Sources: JCO 2026 Chacon et al DOI 10.1200/JCO-26-01296 (abstract + ASCO Post
denominators); Fert Steril 2023 DMHC IMR abstract; KFF State Health Facts 2024
(ACS, ages 0-64); KFF Employer Health Benefits Survey 2025; NCI AYA 2025.
"""
import csv, pathlib
here = pathlib.Path(__file__).parent
rows = list(csv.DictReader(open(here.parent / "results" / "census.csv")))
assert len(rows) >= 15, len(rows)
print(f"census docs: {len(rows)} ({sum(r['doc_type'].startswith('statute') for r in rows)} statute/regulator, "
      f"{sum(r['doc_type']=='payer_policy' for r in rows)} payer)")

# JCO receipt (primary abstract; exact counts via ASCO Post summary of same paper)
n, elig = 903, 165
print(f"JCO mandate-eligible: {elig}/{n} = {elig/n:.1%}")
inelig = n - elig
for label, share in [("Medicaid", .495), ("ineligible commercial", .369)]:
    print(f"  ineligible {label}: {share:.1%} of {inelig} ~= {round(share*inelig)} = {share*inelig/n:.1%} of cohort")
assessable, wrong = 149, 42
print(f"JCO insurer inaccurately reported no FP coverage: {wrong}/{assessable} = {wrong/assessable:.1%} "
      f"(NOT wrongful denials; denominator = eligible with benefit info, of {elig} eligible)")
print(f"  persisted after supervisor escalation: 30.2% of {wrong} ~= {round(.302*wrong)}")
print("  gonadotropin coverage confirmed: 0/37 assessable eligible females (ASCO Post)")

# CA DMHC IMR 2001-2023 (Fert Steril abstract): counts inferred from rounded %
fert = 133
cancer_fp = round(.17 * fert)
print(f"IMR fertility cases {fert}; cancer-FP ~17% ~= {cancer_fp} cases; 91% overturned ~= {round(.91*cancer_fp)}/{cancer_fp} "
      f"(INFERRED from rounded %; mostly pre-2020-mandate era; appeal-selected)")

# Lives model, mandate-state nonelderly (KFF 2024 ages 0-64, US): employer .578, nongroup .079, Medicaid .217
# Fully-insured share of covered workers = 1 - .67 self-funded (KFF EHBS 2025; workers, not lives - caveat)
model = .578 * .33 + .079
print(f"modeled mandate-eligible share, mandate state (indiv+group, no Medicaid): {model:.1%}")
print(f"  group-only variant (no nongroup): {.578*.33:.1%}; +Medicaid-inclusive state: {model+.217:.1%}")
ca_model = .548 * .33 + .076  # KFF CA 0-64 employer .548 nongroup .076 Medicaid .290
print(f"  CA population model {ca_model:.1%} vs observed cancer cohort {elig/n:.1%} "
      f"(cohort Medicaid ~40% of total vs 29% CA 0-64; military/federal ~11% of ineligible)")

# National reach: mandate jurisdictions (excl FL state-employee-only, NV future, HI 2027) ~173.6M/340M
share = 173.6 / 340
print(f"mandate-jurisdiction population share ~{share:.0%}; national mandate-eligible ~{share*model:.0%} "
      f"of young cancer patients (model, before voluntary self-insured coverage)")
print(f"AYA denominator: 85,480 diagnoses ages15-39 (NCI 2025); modeled mandate-eligible/yr ~{85480*share*model:,.0f}")
print("kill test >=80% eligible: NOT fired on any denominator (18% observed CA; ~27% modeled mandate-state; ~14% national)")
