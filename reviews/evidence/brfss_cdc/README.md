# Three U.S. obesity estimates in two CDC tables

**31 December 2026 · AI-assisted post hoc verification · Independent human review pending**

The [original review](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/brfss-missing-state-pooled-trend-artifact) relied on mirrors for a CDC obesity series. The primary CDC table confirms **33.1% in 2024 and 33.5% in 2025**. A separate CDC product uses the same location code for a different statistic.

## Match the product before comparing years

| Product and location code | Meaning on the official row | 2024 | 2025 |
|---|---|---:|---:|
| [DNPAO, Q036](https://data.cdc.gov/d/hn4x-zwk7) · US | National | 33.1% | 33.5% |
| [BRFSS prevalence, _BMI5CAT](https://data.cdc.gov/d/dttw-5yxu) · UW | Median of reporting states and DC | 34.2% | 33.6% |
| Same BRFSS product · US | Median including reporting territories | 34.3% | 33.9% |

Years refer to the Behavioral Risk Factor Surveillance System survey. The [CDC definition](https://www.cdc.gov/dnpao-data-trends-maps/database/definitions.html) covers adults aged 18+ with body mass index ≥30 from self-reported height and weight. The Division of Nutrition, Physical Activity, and Obesity (DNPAO) labels its national data type simply “Value.” Both BRFSS rows explicitly identify medians. Retain the dataset ID, year, question, response, location label and statistic when joining tables.

**The original median sensitivity uses the UW geography.** In the [published state estimates](frozen/areas.csv), the states-and-DC median fell 0.59 percentage points using all available states and 0.65 using the same 46 states plus DC in each year. The 0.06-point difference agrees at two decimals with the original obesity calculation. This is a check of one indicator. Rounding the medians before differencing can change the answer.

## What the primary evidence establishes

In [DNPAO’s national rows](frozen/national.csv), the sample was 407,742 in 2024 and 318,092 in 2025. Both counts equal the sum for reporting states and DC, excluding territories. Relative to the common panel, California, Mississippi and Nevada contribute 12,747 extra valid responses in 2024. Tennessee contributes 5,276 in 2025. Those differences match the separate [survey replay](../brfss/age_results/cells.csv) exactly.

The available-state, survey-weighted crude estimates were **33.0747% and 33.4527%**. The change is +0.38 points versus −0.18 in the common panel. Both [trend intervals](../brfss/age_results/comparisons.csv) include zero. The difference between those trends is +0.56 points (95% interval +0.37 to +0.74). This comparison concerns changes in the geographic frame. Neither trend measures what happened in missing states.

## What remains uncertain

We also checked the three years surrounding New Jersey’s 2019 absence. Across all five years, **all 35 national and age-band sample sizes** matched. Direct rounding reproduced 33 of 35 percentages. The crude estimates reproduced every one of the ten published national confidence endpoints at display precision. Two fixed-age alternatives also matched both 2024–25 national percentages, but each matched only three of the ten endpoints across all five years.

These checks strongly support pooling the available survey-weighted observations. The exact weighting, processing and rounding rules remain unverified. The [official documentation](https://www.cdc.gov/dnpao-data-trends-maps/database/limitations-risks.html) cautions about differences across products. Count the primary-table lookup as complete and keep the method-confirmation question open.

[Methods and commands](METHODS.md) · [Checks](checks.txt) · [Queries and source hashes](sources.csv)
