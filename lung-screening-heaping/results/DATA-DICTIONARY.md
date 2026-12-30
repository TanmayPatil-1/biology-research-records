# Data dictionary — results/

`lung_heaping_results.csv` — one row per aggregate estimand. No
participant-level data.

| Column | Meaning |
|---|---|
| block | Population/era block. `*_MODERN` = headline (NHANES 2013–18, BRFSS 2022); `nhanes_pooled_1999_2018_APPENDIX` = stability appendix; other blocks are era/subgroup/quit-heap/ACS-leg legs named in README. |
| estimand | Quantity. `fragile_15_25py` = share at 15–25 pack-years; `flip_*cig` = share crossing 20 pack-years under that cigarettes/day perturbation (illustrative sensitivity, not misclassification); `intensity_eqV` = share reporting exactly V cigarettes/day; `quit_eqYy` = share reporting exactly Y years since quitting; `exact15_share_of_eligible` = former smokers reporting quit exactly 15y as share of eligible; `excess15_*_UPPERBOUND` = heap excess at 15y vs mean(14,16) as % of denominator (upper bound, not false-in count); `*_control` = same excess at no-cliff years 10/20. |
| pct | Survey-weighted percent. |
| ci_lo / ci_hi | Design-based Taylor-linearized 95% CI (percent). |
| n_den / n_num | Unweighted denominator / numerator counts (`n_pool` rows: n_den = pool size). |

`meta.json` — source-file row counts, construction/missingness audit
per cycle, software versions.
