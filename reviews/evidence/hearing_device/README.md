# Would a common 8 kHz limit change the apparent decline?

**31 December 2026 · AI-assisted post hoc stress test · Independent review pending**

**The 2017–18 eligibility gap persists. The difference between survey years depends strongly on the upper range of recorded thresholds.** The earlier manuals describe an extended range. The later manual gives an approximate limit of 90 dB HL at 8 kHz. Earlier original readings reach 110 dB HL, later ones 95 dB HL.

**This retrospective test deliberately discards valid earlier measurements. It cannot recreate the 2017–18 device, measure its effect, or provide an adjusted prevalence.** No threshold was imputed or changed.

## What happens to the earlier years?

The [severity analysis](../hearing_severity/README.md) measured moderate or worse hearing loss as a better-ear average of at least 35 dB at 0.5, 1, 2 and 4 kHz. It compared requiring numeric values at those four frequencies versus also requiring 3, 6 and 8 kHz in both ears. Here we keep the stringent exam checks and additionally exclude seven-frequency profiles with a measured 8 kHz threshold above 90 dB HL in either ear. Everyone with the required four outcome frequencies stays in the four-frequency group.

| NHANES age 70+ | Seven, original range | Seven, ≤90 at 8 kHz | Four, unchanged | Extra profiles excluded from seven | Of these, ≥35 dB |
|---|---:|---:|---:|---:|---:|
| 2005–06 | 34.58% | 28.31% | 37.05% | 96 of 584 | 69 |
| 2009–10 | 37.83% | 29.88% | 40.41% | 146 of 759 | 105 |
| 2017–18 | 22.91% | 22.94% | 32.67% | 1 of 523 | 0 |

Percentages are weighted. Counts are unweighted. In 2017–18 the difference between four and seven remains **9.74 points**, close to the original 9.77. The same difference in 2005–06 grows from **2.47 to 8.74 points**. The retrospective rule removes disproportionately many earlier profiles with hearing loss.

## All tested limits

The first two numerical columns are the respective 2017–18 minus 2005–06 changes in percentage points. The final columns give the four-frequency change minus the seven-frequency change with nominal paired 95% intervals. Positive values mean a less negative change under the four-frequency rule. Differences use unrounded inputs.

| Extra eligibility screen in dB HL | Seven | Four | Difference | Fixed-age difference |
|---|---:|---:|---:|---:|
| None | −11.67 | −4.37 | 7.30 (3.78 to 10.82) | 6.45 (3.30 to 9.60) |
| 8 kHz ≤80 | 0.57 | −4.37 | −4.94 (−9.81 to −0.07) | −4.22 (−8.85 to 0.41) |
| 8 kHz ≤85 | −4.11 | −4.37 | −0.26 (−4.56 to 4.04) | 0.14 (−3.82 to 4.10) |
| **8 kHz ≤90** | **−5.37** | **−4.37** | **1.00 (−3.40 to 5.40)** | **0.91 (−3.20 to 5.02)** |
| **8 kHz ≤95** | **−7.14** | **−4.37** | **2.77 (−1.11 to 6.65)** | **2.24 (−1.33 to 5.81)** |
| 8 kHz ≤100 | −9.40 | −4.37 | 5.03 (1.31 to 8.75) | 4.53 (1.16 to 7.90) |
| 8 kHz ≤105 | −10.55 | −4.37 | 6.18 (2.62 to 9.73) | 5.51 (2.32 to 8.70) |
| 8 kHz ≤110 | −11.67 | −4.37 | 7.30 (3.78 to 10.82) | 6.45 (3.30 to 9.60) |
| 3, 6, 8 kHz ≤100, 100, 90 | −5.18 | −4.37 | 0.81 (−3.52 to 5.15) | 0.72 (−3.32 to 4.77) |
| All frequencies ≤100 except 8 kHz ≤90 | −5.18 | −3.15 | 2.03 (−2.31 to 6.37) | 1.81 (−2.26 to 5.87) |
| 3, 6, 8 kHz ≤105, 100, 95 | −6.65 | −4.37 | 2.28 (−1.42 to 5.99) | 1.81 (−1.54 to 5.17) |

The last row uses the smallest observed maximum across cycles at each unused frequency. These are analyst-selected cutoffs. Only the all-frequency screen changes both samples.

Compared directly with the original calculation, the 90 dB screen at 8 kHz reduces the difference between trends by **6.30 points** (95% interval 3.25 to 9.35) or **5.54** at fixed age mix (2.53 to 8.55). At the broader ≥20 dB outcome the crude difference falls from 5.05 to 2.12 points. With the reconstructed original readings and the ≥35 dB outcome it falls from 7.32 to 1.15.

## Implication

Researchers should show the distribution of recorded high-frequency thresholds and no-response codes by cycle before interpreting a severity trend that requires a full audiogram. Report an outcome-specific denominator too. The analysis cannot distinguish instrumentation from protocol, participant composition or other changes. The additional screens are exploratory, with no adjustment for the many comparisons.

[Manual evidence and reproduction](METHODS.md) · [Plan](PLAN.md) · [All changes](changes.csv) · [Within-cycle estimates](levels.csv) · [Counts](screens.csv) · [Independent implementation](jackknife.csv) · [Checks](checks.txt)
