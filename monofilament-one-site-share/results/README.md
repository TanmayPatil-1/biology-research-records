# Results (aggregates only)

No participant-level data. Each file feeds the README claim noted.

- `prevalence.csv` — prevalence by definition (≥1/≥2/≥3 sites), exactly-1
  share of positives, and site-count distribution, pooled and by
  cycle/age/sex/diabetes group, with design-based SEs. Feeds the main
  Results table and Figure 1. `n_eligible` is MEC-examined age ≥40
  (pooled 9,145).
- `diabetes_association.csv` — crude and age/sex/race-adjusted prevalence
  ratios and odds ratios for diabetes by definition, including
  exactly-1-vs-0 and ≥2-vs-0 ORs with their subset n's.
- `flow_missingness.csv` — eligible → both-feet-valid flow and
  missing/invalid-foot counts by cycle.
- `missingness_by_subgroup.csv` — both-feet-valid rate by subgroup.
- `site_level.csv` — insensate rate at each of the 6 sites.
- `partial_definitions.json` — partial-information, any-valid-foot, and
  missing-as-negative sensitivities and extreme bounds.
- `extra.json` — unilateral/bilateral shares and exactly-1 location shares.
- `attacker_checks.csv` — sensitivity/falsification checks saved by
  `code/attacker.py`: age-standardised cycle prevalence, left–right
  asymmetry, symptom percentages (with n/SE) and adjusted symptom ORs,
  diabetes-category PRs, and exactly-1-share sensitivities (95% CI,
  cell-IPW, left-excess artifact bounds, missingness tipping point,
  first-trial-only prevalence).
- `census_coded.csv` — final manually reviewed coding of the
  stated-definition census (38 rows: 35 primary-query + 3 foundational).
  One row's published title contains the word "albumin"; that is a
  bibliographic title, not held material.
