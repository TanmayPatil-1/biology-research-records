# Data dictionary — results.csv
| Column | Definition | Unit |
|---|---|---|
| estimand | endocrine_only_discordant_share / component_share / denominator_share_of_adults / discordant_profile_* | — |
| htn_def | htn130 (≥130/80 or diagnosed/medicated), htn140 (≥140/90 or diagnosed/medicated), htndiag (diagnosed only) | — |
| variant | gate reading: base_rows, combo_classes, osa_freq (witnessed apnea 5+ nights/wk), osa_occ (≥3), osa_extreme (non-gate symptom bound), class1_only_*, stage2_or_med* | — |
| estimate / ci_lo / ci_hi | weighted estimate, design-based 95% CI (Taylor, df=25) | share (0–1), years, or mmHg per `unit` |
| weighted_total_M / total_ci_*_M | weighted population total for share estimands | millions |
| n_denominator / n_numerator | unweighted counts | people |
