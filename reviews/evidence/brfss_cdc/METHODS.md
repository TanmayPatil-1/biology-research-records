# Inputs, arithmetic and replay

This is a targeted post hoc check. The obesity results and state rotation were known before retrieval. The additional controls use all five years available in the [age-standardization exercise](../brfss/age.py). They use the same survey as the source tables. Agreement here is computational corroboration, without external validation.

## Source rows

[collect.py](collect.py) replays the three aggregate queries at the top of [sources.csv](sources.csv). The remaining receipts document sources consulted for context. The queries cover survey years 2018, 2019, 2020, 2024 and 2025. The data were retrieved 31 December 2026 UTC.

* [DNPAO](https://data.cdc.gov/d/hn4x-zwk7), indicator Q036. Use OVERALL for the totals and the six national age groups for a separate check. A suppressed or unavailable jurisdiction has no reported value. Keep it outside the observed panel. [CDC](https://www.cdc.gov/dnpao-data-trends-maps/database/definitions.html) describes exclusions relating to pregnancy and implausible height, weight or body mass index. These tables cannot establish how each exclusion was coded.
* [BRFSS prevalence](https://data.cdc.gov/d/dttw-5yxu), overall breakout BO1, crude prevalence, question _BMI5CAT. Use RESP039 for obesity. The sample-size field for a jurisdiction’s obesity response alone counts just one category. Add counts from RESP039 through RESP042 for the valid-response total. Across all 261 reporting jurisdiction-years including territories, this equals the DNPAO sample size exactly. We used published counts even when a non-obesity percentage was suppressed.
* For the two BRFSS median rows, the sample-size fields match counts of jurisdictions. For each survey year, take the median of individual BRFSS jurisdiction estimates once with territories and once without. All ten match the corresponding aggregate entries to one decimal. The states-and-DC panel takes the intersection of available codes before computing the alternative medians. [Panel calculations](panel.csv)

## Survey and rounding comparisons

Use [annual.csv](../brfss/age_results/annual.csv) and [cells.csv](../brfss/age_results/cells.csv) from the separate BRFSS replay. The cells summarize valid records, weighted positive counts and weighted valid counts for the state-and-DC frame by survey year, comparison pair, age group and panel membership. To avoid counting 2019 twice, use its 2018–19 comparison. Pool counts within each year before calculating percentages. The fixed alternatives use three or six age bands with the 2024 reference distribution of the 2024–25 common panel. These are analyst choices. They differ from the earlier record’s approximate age adjustment.

* [Overall](comparison.csv) and [age-specific](age_comparison.csv) percentages use decimal rounding to nearest, ties upward. The 2019 total was 31.347279% versus 31.4% published. The 2025 value for ages 45–54 was 40.549603% versus 40.6%. Rounding twice, first to two decimals and then one, matches those two rows but misses ages 55–64 in 2024 (37.945567% versus 37.9%). The two direct misses lie within 0.003 percentage point of rounding boundaries. No claim about CDC’s exact procedure follows.
* [Interval checks](intervals.csv) use the aggregate variance for each available-state estimate. Compare the printed bounds to both the estimate ±1.96 standard errors and the corresponding logit-scale interval. For a proportion p, the logit standard error is its standard error divided by p(1−p). Transform each endpoint back to a percentage. Both procedures agree on the endpoint match counts. This post hoc test cannot distinguish between the procedures. The interval check uses the same observations as the point comparison.

## Reproduce

Run from this directory with Python 3.12 and the sibling brfss directory present. The first three commands work offline. The negative controls alter temporary copies to detect swapped geography codes, a national estimate replaced by a median, a denominator replaced by a case count and an inconsistent age total.

~~~sh
sha256sum -c SHA256SUMS
python -B verify.py
python -B test_controls.py -q
~~~

For a fresh public-data replay, run the following. The collector checks exact response digests and stops on drift.

~~~sh
S=$(mktemp -d)
python -B collect.py --refresh --inputs "$S/raw" --out "$S/derived"
diff -rq frozen "$S/derived"
python -B verify.py --inputs "$S/derived"
~~~

To use saved API responses, omit the refresh switch and supply their folder to the inputs option. All exported data are public aggregates. The CDC data remain subject to their original terms.
