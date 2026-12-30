# Changelog

## 2026-12-30 — Preliminary record created

- Threshold-sensitivity audit of BRFSS frequent mental distress (FMD,
  >=14 mentally unhealthy days), 2011–2024, with Taylor-linearized design
  SEs: FMD composition ({15, 20, 30} = 83.10% of FMD pooled 2022–2024;
  exactly-30 = 43.26%), 14-day response valley, disparity-ratio swings
  (income 2.21x, education 1.80x, age 0.61x, sex 0.95x), age-standardised
  state-rank instability between >=14 and >=6 standards, PHYSHLTH control.
- Heaping and the >=6-day standard credited as prior art; no discovery or
  priority claim. Short-run 2022–2024 trend sign flip tested against design
  SEs, found not established, and demoted in the record.
- Packaging: pooled 2022–2024 headlines independently recomputed from CDC
  LLCP extracts and matched; 48-common-state sensitivity added.
  Aggregates only; no respondent-level data included.
- Owed before Settled: CDC-direct re-download with checksums for all
  years (2011–2020 currently rests on exact 2021–2024 mirror validation),
  common-state 2011–2024 trend, `_SEX` era start-year confirmation,
  independent re-run / blinded holdout.

## 2026-12-30 — Pre-publication gates

- Independent rerun (own Taylor-linearization code, fresh mirror download
  2011–2024, CDC 2023 zip SHA-anchored): every headline, SE, and CI
  reproduced at claimed rounding; `_SEX` start confirmed 2019; income
  valid share 80.15% unweighted. SE code bundled as
  `code/03_taylor_se_rerun.py`; `code/01_reproduce.py` docstring corrected
  (point estimates only).
- Claims/novelty audit + attacker review (21/30, fix-then-publish). Fixes:
  title softened, survey-weighted/crude qualifiers inseparable, education
  ranked above income (income nonresponse), swing algebra stated in Claim,
  14-vs-15 wording quantified (5.2% relative), state-pool coverage
  qualifier, PCD 2014 + Zand et al. 2026 credited, group n's reported.
  No headline numbers changed. CDC-direct all-years download still owed
  before Settled.
