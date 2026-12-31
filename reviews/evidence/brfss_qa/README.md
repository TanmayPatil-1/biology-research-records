# BRFSS national subgroup reconstruction check

**An independently coded calculation reproduced 54 of 54 displayed subgroup percentages and 108 of 108 confidence limits** in the 2024–2026 Annual files of America's Health Rankings. The pooled overall percentage matched **0 of 27** national headlines. The reports supplied no confidence limits for these headlines. These are display-level comparisons across nine selected measures, three report years and Female/Male groups.

For example, the 2024 Annual arthritis values were 29.1% Female and 21.4% Male. The pooled 2023 BRFSS overall rate rounded to 25.4%. The displayed headline was 26.3%. The choice of national benchmark matters when comparing a subgroup to the overall population.

## Scope

For this QA pass the [analysis plan](../brfss_holdout/PLAN.md) was the only study file read before coding. The replay used the same three public BRFSS annual survey files. We saved and hashed [the 81 estimates](national.csv) before opening the other implementation's predictions and the annual report tables for this check. An AI agent performed this separate calculation. It adds a software check, with no new participants or independent human review.

We used the full reporting frame including territories, grouping by `_SEX` (1 Male, 2 Female). Within each item and group, invalid and out-of-domain responses contributed zero weight. We retained all survey clusters. For proportion *p* we summed *w(y − p) / Σw* by PSU within stratum, centered cluster totals in each stratum and multiplied their sum of squared deviations by *n/(n − 1)* for *n* PSUs. Singleton strata contributed zero variance. We used symmetric limits with multiplier 1.96 and decimal half-up rounding to tenths of a percentage point.

Compared with the [other predictions](../brfss_holdout/predictions.csv), all 81 denominators agreed. Maximum absolute differences in percentage points were 4.921 × 10⁻¹⁰ for estimates, 4.920 × 10⁻¹⁰ for lower limits and 4.970 × 10⁻¹⁰ for upper limits. These differences fit the saved precision. We checked only national cells. This exercise cannot establish the publisher's method, validate a state-median rule or show that a headline is erroneous.

## Reproduce offline

Run `python verify.py` for integrity and arithmetic checks. Add `--synthetic` for a small design test. The replay and synthetic test used Python 3.12, pandas 2.2.3 and NumPy 2.3.5.

Place the archives named in [inputs.csv](inputs.csv) under `raw/` and the original Annual CSVs named in [comparators.csv](comparators.csv) under `reports/`. Use a fresh destination. No downloads are performed.

```sh
python replay.py raw rerun
python compare.py rerun/national.csv ../brfss_holdout/predictions.csv reports rerun
diff national.csv rerun/national.csv
diff comparisons.csv rerun/comparisons.csv
```

[The comparison table](comparisons.csv) pairs the other calculation's `all` fields with report cells selected directly by edition, survey year, BRFSS source, measure label and `State=ALL`. Blank limits remain missing. Floating-point last digits may vary across platforms.
