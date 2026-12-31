# Does the result depend on the age standard or variance method?

**31 December 2026 · Post hoc computational check · AI-assisted · Human review pending**

The [stringent screen](../hearing_quality/README.md) gives a smaller decline in hearing loss among adults aged 70+ when the analysis requires measurements at only the four outcome frequencies. A second implementation reproduces this conclusion using a separate XPT reader, a new selection routine and a survey jackknife. It uses the **same data and eligibility assumptions**. The earlier results were known.

## Age standardization

The table shows the 2017–18 estimate minus the 2005–06 estimate, in percentage points. Both rules use the better ear’s average threshold at 0.5, 1, 2 and 4 kHz. The seven-frequency rule also requires numeric values at 3, 6 and 8 kHz in both ears. The last column subtracts the seven-frequency change from the four-frequency change.

| Age or weighting | Seven required | Four required | Smaller decline, points (95% jackknife interval) |
|---|---:|---:|---:|
| 70–74 | −14.59 | −10.81 | 3.78 (1.00 to 6.57) |
| 75–79 | −19.09 | −14.17 | 4.92 (2.34 to 7.49) |
| 80+ | −8.62 | −5.47 | 3.15 (0.23 to 6.06) |
| Fixed U.S. 2000 age mix | −13.75 | −9.86 | **3.88 (2.14 to 5.63)** |
| Each cycle’s observed mix | −16.43 | −11.38 | 5.05 (3.12 to 6.99) |

**Any common mix of those three age bands gives a smaller estimated decline under the four-frequency rule.** The difference is a weighted average of the first three differences, so it lies between 3.15 and 4.92 points, up to rounding. This statement concerns the observed point estimates. Changing age distributions within bands can still matter. With a Bonferroni adjustment for the three age contrasts, the interval for ages 80+ includes zero (−0.47 to 6.77). We cannot claim simultaneous evidence of attenuation in every age band.

## What the replay tested

* In 2017–18, 134 additional people qualified and 129 met the hearing-loss criterion. Every additional person qualified under a separate rule allowing code 666 only at unused frequencies. The four-versus-seven difference is 5.91 points (95% jackknife interval 3.94 to 7.87).
* The fixed-age attenuation is 3.884996571 points before presentation rounding. It ranges from 3.47 to 4.26 across the 60 single-cluster deletions. That range measures sensitivity to reweighting. The jackknife interval above addresses sampling uncertainty.
* The jackknife yields a standard error of 0.854 point. A numerical derivative check gives 0.851, agreeing with the earlier Taylor calculation and its 2.15 to 5.62 interval.

These estimates are conditional on the measurement screen. [Broader denominators](../hearing_bounds/README.md) permit different conclusions. Neither computation establishes which program [Mo et al.](https://doi.org/10.1186/s12889-024-18426-9) used or resolves changes in testing and participation.

[Reproduce the check](METHODS.md) · [Sample counts](sample.csv) · [All contrasts](estimates.csv) · [Test output](checks.txt)
