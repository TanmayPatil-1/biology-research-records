# Do the subgroup and overall estimates follow the same rule?

**31 December 2026 · Nine BRFSS measures · AI-assisted exploratory reconstruction**

[America’s Health Rankings](https://www.americashealthrankings.org/publications/reports/2026-annual-report) (AHR) provides national estimates for many outcomes, with separate Female and Male rows. In the 2024, 2025 and 2026 Annual report files, the median of the displayed state and DC values reproduced **27 of 27 overall percentages** across the selected measures and **2 of 54 subgroup percentages**. Pooling the public survey observations across all reporting jurisdictions gave **0 of 27 overall** and **54 of 54 subgroup** percentages. The same reconstruction matched all 108 reported subgroup confidence limits at one decimal.

The target matters to a reader. In the 2026 Annual file, the Male estimate for self-reported chronic kidney disease was 4.0%. It is above the national headline of 3.8% and below the pooled overall estimate of 4.2%. Of 54 strictly-above comparisons, **four switched**. None of the four involved a tie. Three had gaps above 0.1 percentage point from both thresholds. These are descriptive illustrations. A comparison between the two published subgroups does not depend on which overall benchmark is displayed.

## What distinguishes the explanations?

| Calculation for national rows | Overall match / 27 | Subgroup match / 54 | Lower and upper limits / 108 |
|---|---:|---:|---:|
| Median of published states and DC | 27 | 2 | — |
| Pool all reporting jurisdictions | 0 | 54 | 108 |
| Pool states and DC | 2 | 35 | 63 |
| Pool all except Puerto Rico | 6 | 34 | 64 |
| Pool all except Guam | 0 | 54 | 107 |
| Pool all except the U.S. Virgin Islands | 0 | 54 | 108 |
| Pool all with SEXVAR | 0 | 54 | 105 |

The calculated sex field matched 2,645/2,645 published local subgroup point values. SEXVAR matched 2,501. In survey year 2025 the Male COPD point in DC was absent. No value was substituted. The median in this table uses available published values, which have already been rounded. Territory coverage varies by year. Leaving out the U.S. Virgin Islands is indistinguishable under the reported precision. Exact inclusion, software and variance method remain unconfirmed.

## Scope and replay

The [internal plan](PLAN.md) came after looking at the printed reports and a [separate obesity reconstruction](../brfss_sex/README.md). Matching at the local level was a prerequisite for interpretation. The three prechosen fit thresholds passed. This is an internal extension on related data with many repeated questions. A [separate calculation](../brfss_qa/README.md) reproduced the unrounded national estimates within 0.000000001 point. [Earlier editions](../brfss_earlier/README.md) show why the result should not be generalized to every year.

[Methods](METHODS.md) · [Measures and predictions](predictions.csv) · [Control scores](scores.csv) · [Local misses](discrepancies.csv) · [Benchmark changes](benchmarks.csv) · [Checks](checks.txt) · [Reproduce all](../brfss_benchmarks/README.md)
