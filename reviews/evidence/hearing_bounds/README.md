# Can unresolved hearing outcomes erase the decline at age 70 and older?

**31 December 2026 · Post hoc, AI-assisted sensitivity analysis · Awaiting independent review**

Among NHANES participants with a recorded **complete audiometry component**, the 2017–18 weighted proportion with hearing loss remains below 2005–06 under every assignment of the unresolved binary outcomes. **Across everyone aged 70+ examined at a mobile examination center (MEC), the bounds admit either direction.** The distinction matters because completed audiometry fell from 82.0% to 77.0% of examined weight.

This extends the four-frequency analysis of the [Mo et al. comparison](https://doi.org/10.1186/s12889-024-18426-9). The event is a better-ear average of at least 20 dB at 0.5, 1, 2 and 4 kHz. The strict check requires numeric outcomes and closely agreeing 1 kHz repeats. The denominator is set **before** testing for numeric thresholds or repeat agreement. The full MEC target uses only demographics and examination status. The smaller targets also use administrative component status, which can itself reflect testing difficulty.

## How much remains unresolved?

Counts are unweighted. Percentages in the last column use two-year MEC weights within the completed component. Each outcome below receives the same quality checks.

| NHANES | All MEC | Complete / partial / not done | Complete with seven numeric frequencies | Complete with four | Unresolved among complete | Unresolved weight |
|---|---:|---:|---:|---:|---:|---:|
| 2005–06 | 827 | 661 / 87 / 79 | 584 | 619 | 42 | 5.50% |
| 2009–10 | 1,058 | 852 / 127 / 79 | 759 | 804 | 48 | 5.50% |
| 2017–18 | 961 | 707 / 184 / 70 | 523 | 657 | 50 | 4.73% |

In 2017–18, dropping the requirement for numeric readings at three unused frequencies recovered **134** outcomes classifiable under this screen among completed exams. Of the 50 still unresolved, 32 lacked a numeric outcome reading and 18 had numeric readings but failed the repeat screen. In 2005–06 the corresponding split was 7 and 35. [Partial exams](completion.csv) supplied another 48, 70 and 125 classified outcomes respectively, so excluding all partial exams discards substantial information.

## What can the unresolved outcomes change?

[Prevalence endpoints](bounds.csv) are percentages. [Change endpoints](changes.csv) are percentage points for 2017–18 minus 2005–06. These are **worst-case weighted point bounds, not confidence intervals**. They hold the observed sample, measurement rules and weights fixed.

| Target | 2005–06 | 2009–10 | 2017–18 | Change | Change at fixed age mix |
|---|---:|---:|---:|---:|---:|
| Complete | 76.50–82.00 | 75.77–81.26 | 66.28–71.01 | −15.72 to −5.49 | −14.55 to −4.01 |
| Complete or partial | 73.65–82.98 | 72.64–81.93 | 64.27–73.34 | −18.70 to −0.32 | −18.15 to +0.72 |
| All MEC | 67.59–84.38 | 67.70–83.16 | 60.91–74.74 | −23.47 to +7.14 | −22.98 to +7.99 |

**How extreme would a reversal have to be?** Among all MEC participants, the weighted share unresolved fell from 16.78% to 13.83%. To erase the crude decline, the fraction with hearing loss within the unresolved weight would have to rise by **at least 48.35 percentage points**. The corresponding necessary increase at fixed age mix is **43.75 points**. These are algebraic requirements, without assumptions about plausibility or the actual unobserved outcomes.

Treat the sign for complete-or-partial exams cautiously. It changes with age standardization and the reliability rule. Allowing a repeat difference of exactly 10 dB brings the upper endpoint at fixed age mix to −2.95 points in that group. The same change leaves the complete and all-MEC conclusions intact.

Report each denominator and distinguish unmeasured outcomes from failures of a specific quality rule. These calculations do not account for sampling variation, changes in testing, who came for examination or residual composition within broad age bands. They cannot establish a national trajectory, a causal explanation or an error by the authors.

[Methods, prior work and replay](METHODS.md) · [Reversal calculation](tipping.csv) · [Public source manifest](sources.csv) · [Verification output](checks.txt)
