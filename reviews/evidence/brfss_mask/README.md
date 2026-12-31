# Can changing which states report reverse an obesity trend?

**31 December 2026 · Exploratory BRFSS sensitivity check · AI-assisted · Independent human review pending**

**Yes, for one of five historical comparisons.** In the 49 jurisdictions reporting in both 2022 and 2023, the survey-weighted percentage of adults with obesity fell by 0.486 percentage points. Hide Tennessee in 2022 and California, Mississippi and Nevada in 2023, then pool what remains. The estimated change becomes a rise of 0.296 points. Restricting both years to the 45 jurisdictions still visible twice gives a fall of 0.463 points. These are shifts in point estimates.

The [original analysis](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/brfss-missing-state-pooled-trend-artifact) identified this reporting pattern in 2024–25. We applied it to earlier data where we could check the answers. The **reference** is the unmasked survey change across all jurisdictions reporting both years of each pair. **Forward** hides the same states in the same order as above. **Reverse** exchanges the two omissions. **Common** drops all four states from both years. Error means estimated change minus reference. All entries below except dates and counts are percentage points. Calculations precede rounding.

## Survey-weighted pooling

| Years | Reference N¹ | Reference | Forward | Common | Forward error | Reverse error | Common error | Forward error estimated from visible data² |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2018–19 | 50 | +0.284 | +1.015 | +0.215 | +0.731 | −0.793 | −0.070 | +0.838 |
| 2019–20 | 50 | +0.689 | +1.013 | +0.271 | +0.323 | −0.736 | −0.418 | +0.792 |
| 2020–21 | 50 | +0.791 | +1.643 | +1.369 | +0.852 | −0.294 | +0.579 | +0.507 |
| 2021–22 | 50 | +0.466 | +1.204 | +0.285 | +0.738 | −0.903 | −0.181 | +0.970 |
| 2022–23 | 49 | −0.486 | +0.296 | −0.463 | +0.782 | −0.762 | +0.023 | +0.667 |

¹ Jurisdictions, including DC. The [reference](coverage.csv) already excludes New Jersey in the first two pairs, Florida in the next two, and Kentucky and Pennsylvania in the last.

² [Post hoc calculation](EXTENSION.md) holding each omitted group's prevalence and total weight at its visible year's values.

Forward masking raised every change, while reversing the omissions lowered every change and reversed three signs. The common set had a smaller median absolute error (0.181 versus 0.738 forward). **It was farther from the reference in 2019–20.** Its largest error was +0.579 in 2020–21.

## Fixed state and age weights

We repeated the comparison with the [July 2024 Census index](../brfss_fixed/README.md). Each available state and age cell receives its reference weight, rescaled to the geography included that year.

| Years | Reference | Forward | Common | Forward error | Reverse error | Common error | Forward error estimated from visible data² |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2018–19 | +0.260 | +0.959 | +0.178 | +0.699 | −0.774 | −0.083 | +0.810 |
| 2019–20 | +0.715 | +1.039 | +0.327 | +0.323 | −0.707 | −0.388 | +0.764 |
| 2020–21 | +0.865 | +1.681 | +1.410 | +0.816 | −0.290 | +0.545 | +0.507 |
| 2021–22 | +0.461 | +1.211 | +0.330 | +0.751 | −0.867 | −0.131 | +0.937 |
| 2022–23 | −0.484 | +0.309 | −0.457 | +0.793 | −0.770 | +0.027 | +0.691 |

## Why direction was easier to anticipate than size

In these pooled surveys Tennessee's weighted prevalence was 2.04–5.80 points above the remaining jurisdictions. California, Mississippi and Nevada together were 1.47–5.16 points below the rest. Dropping Tennessee lowered the starting rate. Dropping the trio raised the ending rate. The [exact offsets](mechanism.csv) use the hidden cells after revealing them.

Using only the visible year for each omitted group got the forward error's sign right in every pair. Its absolute miss had a median of 0.232 and reached 0.468 points in 2019–20. A single numerical correction would hide that variation.

**Reporting implication.** Show both annual coverage lists and a common-geography comparison, and say which population each targets. The five adjacent pairs share years, include the pandemic and reuse one selected pattern. The reference itself is a survey estimate. This exercise cannot recover missing 2024–25 outcomes, establish an unbiased national trend, or assess a published state median.

Run `python verify.py` offline. See the [plan](PLAN.md), [methods](METHODS.md), [results and paired standard errors](results.csv), [summary](summary.csv) and [verification log](checks.txt).
