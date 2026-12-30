# Data dictionary
## results/aggregates.csv (50 rows, aggregates only)
- quantity: estimand key (see code/compute.py for exact construction).
- pct: survey-weighted percentage of the denominator; se_pp: Taylor SE
  in percentage points. 95% CI = pct +/- 1.96*se_pp.
- millions: weighted population in millions; se_m: its Taylor SE.
  Millions are complete-case-adult counts unless quantity says otherwise;
  fasting-arm millions (fast_*) are rescaled by fasting weights — quote
  percentage points only for those rows.
- denom_m: weighted denominator in millions. n_dom / n_num: unweighted
  domain / numerator counts.
- asymmetric_strict_NOT_QUOTABLE_check: labelled check row only; the
  quotable strict rung is symmetric_strict.
## results/payer_census.csv (29 rows)
- document, sector, url: payer document and source link (retrieved
  2026-12-30). gate_type: coded operational gate. diagnosis_gate:
  yes if a documented diagnosis/medical-condition code is required.
  codable: no for restatement-only documents (excluded from the 26).
  wave: census wave (F15/F16). operational_rule, procedure_codes,
  cap_or_intensity: coded rule as stated in the document.
  Census shares are shares of documents, never covered lives.
