# Data dictionary — falls_increased_risk_pool_results.csv

One row per year x section x definition x group.
- year: BRFSS year (2023 primary, 2020 replication).
- section: headline_age65_complete_case | sex_age65 | age_band.
- definition: injurious | recurrent | high_recurrent_or_injurious |
  any_fall | union_fall_or_diffwalk | single_noninjurious |
  diffwalk_only_nonfaller (headline section only for the last two).
- group: age>=65, male/female, or age band.
- n: complete-case denominator (respondents).
- weighted_denominator_m: _LLCPWT sum over denominator, millions.
- pct / se_pp / ci95_lo / ci95_hi: weighted percent, Taylor SE
  (percentage points), 95% CI.
- weighted_people_m: weighted complete-case count meeting the
  definition, millions; participating areas only, not a US total.
