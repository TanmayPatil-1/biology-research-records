# Can the U.S. obesity headline and its subgroups be read together?

**31 December 2026 · AI-assisted secondary analysis of public aggregates · Independent human review pending**

America’s Health Rankings (AHR) reports a decline from **34.2% to 33.6%** between the 2024 and 2025 BRFSS surveys. A median over available states plus Washington, DC reproduces both values. Holding the same 47 jurisdictions fixed preserves the decline. This example gives **no support for attributing a pooled obesity trend reversal to AHR**.

## What the official files show

These are [2024](https://www.americashealthrankings.org/publications/reports/2024-annual-report), [2025](https://www.americashealthrankings.org/publications/reports/2025-annual-report) and [2026](https://www.americashealthrankings.org/publications/reports/2026-annual-report) Annual editions, each using the previous survey year for obesity. We use `Value` for `State=ALL` in the report CSVs. [Obesity](https://www.americashealthrankings.org/explore/measures/Obesity) refers to adults with BMI ≥30 based on reported height and weight.

| Survey year | Missing states | National headline | Female | Male | Middle available state/DC values |
|---|---|---:|---:|---:|---|
| 2023 | KY, PA | 34.3% | 33.5% | 32.1% | VA 34.3% |
| 2024 | TN | 34.2% | 34.0% | 32.3% | IL and NV 34.2% |
| 2025 | CA, MS, NV | 33.6% | 34.3% | 32.7% | PA 33.5%, IL 33.7% |

Between the last two surveys both national subgroup point estimates rose as the headline fell. More decisively, the 2024 headline exceeds both subgroups by at least 0.2 percentage point. Ordinary one-decimal rounding cannot reconcile those three estimates as one weighted average of two exhaustive groups with common rules. Different targets, weights, exclusions or procedures can explain the pattern. No significant trend, reporting error or formal aggregation rule is established.

The 2024–25 changes were **−0.6 points** for the published values and **−0.7** for medians of the same jurisdictions (34.2% to 33.5%). The [repository’s separate respondent-weighted calculations](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/brfss-missing-state-pooled-trend-artifact) give **+0.38** for available jurisdictions and **−0.18** for common ones. We rechecked those differences from the saved aggregates. Matching every denominator to AHR would require its analytic rules. [Arithmetic](obesity.csv)

## Does this extend beyond obesity?

| Annual edition | Headline median matches, including DC | States alone | Mean with DC | Female and Male median matches, including DC | National triples outside subgroup range by >0.1 point |
|---|---:|---:|---:|---:|---:|
| 2024 | 25/25 | 9/25 | 4/25 | 2/46 | 1/23 |
| 2025 | 27/27 | 15/27 | 5/27 | 4/48 | 2/24 |
| 2026 | 25/26 | 10/26 | 2/26 | 4/48 | 3/24 |

The available-jurisdiction median matches **77/78** headline values, versus **10/142** subgroup values. The exception is Binge Drinking in the 2026 edition, with 13.9% reported and middle values of 14.0% and 14.1%. Even rounding uncertainty in both middle values cannot account for this gap. Among 71 complete national triples, six were outside the subgroup range by more than 0.1 point. Among 3,478 complete state/DC triples, none were outside. These repeated measures are descriptive comparisons.

**Practical implication.** Before using an AHR headline as a subgroup benchmark, verify that both are intended to estimate the same population using compatible aggregation. If the objective is a national disparity, calculate both estimates with one documented survey design, geographic frame and denominator policy.

AHR [warns about missing states](https://www.americashealthrankings.org/about/methodology/measures-selection-and-changes). Its [methodology](https://www.americashealthrankings.org/publications/reports/2026-annual-report/appendix-methodology) describes a mean fallback for scoring when a U.S. value is unavailable. Neither this fallback nor numerical agreement establishes how each published BRFSS value was built. The exact formula remains open.

[Methods and replay](METHODS.md) · [All measure comparisons](screen.csv) · [Earlier-edition plan](PLAN.md) · [Sources](sources.csv) · [Checks](checked.txt)
