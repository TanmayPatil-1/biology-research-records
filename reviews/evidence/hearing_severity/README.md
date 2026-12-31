# The eligibility rule matters most for moderate or worse hearing loss

**31 December 2026 · Exploratory NHANES reanalysis · AI-assisted · Independent human review pending**

Among adults aged 70+ in 2017–18, **101 of 134 additional qualifying participants** had a better-ear average of at least 35 dB. Requiring numeric readings only at the four frequencies used in the outcome raised the weighted estimate of moderate or worse hearing loss from **22.91% to 32.67%** under stringent examination checks. The paired difference was **+9.77 percentage points** (95% interval 6.28 to 13.25).

[Mo et al. (2024)](https://doi.org/10.1186/s12889-024-18426-9) used a better-ear average at 0.5, 1, 2 and 4 kHz. The seven-frequency rule also requires numeric thresholds at 3, 6 and 8 kHz in both ears. It reproduces the published sample sizes when applied to the original readings. The authors’ exact implementation remains unknown. The stringent screen adds completion, reliability and retest checks to both eligibility rules.

## The 2017–18 change in composition

| Better-ear average | Seven required, n = 523 | Four required, n = 657 | Extra people | Difference in points (95% interval) |
|---|---:|---:|---:|---:|
| 20 to <35 dB | 40.75% | 36.89% | 28 | −3.86 (−6.10 to −1.62) |
| 35 to <50 dB | 18.10% | 24.12% | 65 | +6.02 (2.82 to 9.23) |
| ≥50 dB | 4.81% | 8.55% | 36 | +3.75 (1.74 to 5.75) |
| **≥35 dB** | **22.91%** | **32.67%** | **101** | **+9.77 (6.28 to 13.25)** |
| ≥20 dB | 63.66% | 69.57% | 129 | +5.91 (3.94 to 7.87) |

The last two rows combine earlier rows. Percentages use everyone eligible under each rule, including those below 20 dB. Counts are unweighted. The share with mild loss fell even as the number with mild loss rose. The denominator grew disproportionately in the higher grades. No participant’s hearing changed in this calculation. Differences use unrounded estimates.

## The apparent decline at ≥35 dB shrinks

| Comparison | Seven required | Four required | Smaller decline in points (95% interval) |
|---|---:|---:|---:|
| Original reconstruction | −11.10 | −3.78 | +7.32 (4.31 to 10.33) |
| Stringent checks | −11.67 | −4.37 | +7.30 (3.78 to 10.82) |
| Stringent, fixed age mix | −8.88 | −2.43 | +6.45 (3.30 to 9.60) |

Changes are 2017–18 minus 2005–06 in percentage points. Under stringent checks the 95% interval for the seven-frequency change was −19.16 to −4.18. For the four-frequency change it was −11.58 to +2.84. The point estimate still fell. Whether an interval contains zero cannot establish that the underlying decline disappeared. The paired difference directly measures sensitivity to the rule.

The ≥50 dB trend changed by +1.87 points (−0.28 to 4.02). Evidence at this higher threshold is less clear. Allowing “no response” only outside the outcome makes the stringent cohorts identical. No value was imputed at the outcome frequencies.

## Limits that affect interpretation

The table intervals are nominal. A [64-comparison check](METHODS.md) still gives positive intervals for the ≥35 dB attenuation under stringent checks, both crude (0.87 to 13.73) and fixed-age (0.68 to 12.22). This post hoc exercise cannot establish a population trajectory.

Even among component-complete participants, assigning every unresolved outcome at ≥35 dB either way permits a change from **−9.38 to +0.85 points**, or **−7.77 to +2.78** at fixed age mix. These are [weighted point bounds](complete.csv) with sampling variation omitted. The narrower conclusion for [≥20 dB](../hearing_bounds/README.md) does not extend to higher thresholds.

For a severity analysis, show the outcome-specific denominator and grade distribution alongside any complete-audiogram analysis. Distinguish no response at unused frequencies from unresolved outcome measurements.

[Methods and replay](METHODS.md) · [Grades](grades.csv) · [Changes](changes.csv) · [Paper comparison](paper.csv) · [Second implementation](jackknife_check.csv) · [Verification](checks.txt)
