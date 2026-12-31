# How much do the four missing states matter?

**31 December 2026 · Exploratory sensitivity analysis · AI-assisted · Independent human review pending**

The sign of a U.S. obesity change from 2024 to 2025 cannot be recovered by restricting a survey to the places that reported twice. This calculation asks a narrower question. Holding the July 2024 distribution of states and adult ages fixed, what change in the missing parts would exactly offset the observed contribution?

## The missing contribution

The common panel includes 46 states and Washington, DC. California, Mississippi and Nevada appear only in the 2024 file, and Tennessee only in 2025. Those four states account for **41,505,398 of 266,978,268 adults**, or **15.55%**, in the [Census reference](results/reference.csv).

Use survey-weighted obesity rates in each state and age group. Give those rates fixed weights proportional to the number of residents of the same age in that state. The main comparison uses ages 18–44, 45–64 and 65+. Each change below is in percentage points for 2025 minus 2024.

| Fixed reference | Common panel change | Common contribution to the full index | Average change needed in the four states for a flat result |
|---|---:|---:|---:|
| Three age bands per state | −0.138 | −0.117 | +0.752 |
| State only | −0.170 | −0.143 | +0.921 |
| Six age bands per state | −0.145 | −0.123 | +0.789 |

In the first row the full index changes by **−0.117 + 0.15546 × d** points, with *d* the population-weighted average change across the four states. If their average were zero, the point result would be −0.117. A one-point increase would yield +0.039. Neither scenario estimates what actually happened. The [earlier five changes](results/history.csv) in these states ranged from −1.85 to +2.75 points. They are noisy observations from different periods, including the pandemic.

**Uncertainty is larger than the common contribution.** Its nominal design-based 95% interval is −0.514 to +0.280. Propagating that uncertainty alone gives −1.80 to +3.30 points for the break-even change. The sign of the required change is itself uncertain. The index can range from −5.48 to +10.07 if only the unobserved state-year fractions are varied from zero to one, holding observed fractions fixed. These extremes are logical bounds, without probabilities or sampling uncertainty.

## What a reader can check without the microdata

The [official CDC age-by-state estimates](agency/published_age.csv) cover 282 common cells across the two years. Using those published percentages in the six-band calculation gives a common-panel change of −0.139 points and a break-even change of +0.757. Raw inputs yield −0.145 and +0.789. This cross-check uses a separate publication of the same survey.

All 588 available state-by-age valid counts matched the [aggregate replay](agency/check.csv). One-decimal rounding of the [reconstructed rates](agency/raw_rates.csv) matches all 300 published cells in 2024 and 273 of 288 in 2025. Rounding to two decimals and then one matches 287 of 300 and 288 of 288. The largest gap is under 0.055 point. This retrospective diagnostic gives a plausible rounding explanation. It cannot identify the agency’s implementation.

For an analyst, publish the coverage change and the common-panel sensitivity alongside the main series. An estimate for missing jurisdictions needs an explicit model. The reference distribution is a way to hold composition fixed. It does not turn telephone survey respondents into a sample of all residents.

[Internal plan](PLAN.md) · [Methods and reproduction](METHODS.md) · [Full results](results/summary.csv) · [Verification](checks.txt) · [Primary CDC comparison](../brfss_cdc/README.md)
