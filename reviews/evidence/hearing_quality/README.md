# Which missing hearing thresholds matter for the published decline?

**31 December 2026 · Post hoc sensitivity analysis · AI-assisted, awaiting independent human review**

**Under stringent quality checks, requiring seven numeric frequencies still changes who counts. Accepting “no response” at unused frequencies makes the eligible groups identical. The estimated decline over time remains.** This narrows the interpretation of the [first reconstruction](../hearing/README.md) of [Mo et al. 2024](https://doi.org/10.1186/s12889-024-18426-9).

The hearing-loss outcome uses the better ear’s average at 0.5, 1, 2 and 4 kHz, with loss at ≥20 dB. The published sample counts and estimates match requiring numeric thresholds at seven frequencies in both ears. The authors’ exact implementation is unavailable. This extension asks whether the four-frequency comparison merely brings back unreliable examinations.

## Main quality check among adults aged 70+

We required a recorded complete exam and bilateral 1 kHz repeats less than 10 dB apart. A reported crossover retest took priority, including any no-response or unobtainable code, and paired numeric retests also had to agree within the same tolerance. This combines a stringent published reliability screen with an analyst-chosen retest rule. See [protocol distinctions](PROTOCOLS.md).

| NHANES | Seven numeric frequencies | Four numeric frequencies | Extra people | With hearing loss | With code 666 at 8 kHz |
|---|---:|---:|---:|---:|---:|
| 2005–06 | 80.09% (584) | 80.95% (619) | 35 | 34 | 32 |
| 2009–10 | 78.98% (759) | 80.17% (804) | 45 | 45 | 42 |
| 2017–18 | 63.66% (523) | 69.57% (657) | 134 | 129 | 133 |

Percentages are survey-weighted, counts unweighted. In each cycle **every extra person** had code 666 at one or more of 3, 6 or 8 kHz. The 2017–18 contrast is **+5.91 percentage points** (paired 95% interval 3.94 to 7.87). Restricting further to normal otoscopy in both ears and no reconstructed crossover trigger at an outcome frequency still yields +5.16 points (3.34 to 6.98). That restriction selects a different population.

| 2005–06 to 2017–18 change | Seven required | Four required | Attenuation, points (95% interval) |
|---|---:|---:|---:|
| Original reconstruction | −15.42 | −10.10 | 5.32 (3.73 to 6.90) |
| Stringent check | −16.43 | −11.38 | 5.05 (3.12 to 6.98) |
| Stringent check, fixed age mix | −13.75 | −9.86 | 3.88 (2.15 to 5.62) |
| Normal otoscopy and no trigger, fixed age mix | −13.06 | −9.03 | 4.03 (2.38 to 5.68) |

The decline remains. Age standardization uses the [2000 U.S. population](https://seer.cancer.gov/stdpopulations/stdpop.19ages.html) at 70–74, 75–79 and 80+. Composition within those groups can still change. The stringent male-minus-female gap shift attenuates from 4.80 points to 2.42 (−0.45 to 5.29) after standardization. Treat the sex result as exploratory.

## A check that changes the interpretation

Allow 666 only outside the outcome, leaving 888 and blank fields excluded. In the original reconstruction this reduces the 2017–18 contrast from 6.29 to 0.18 points and the attenuation of the decline from 5.32 to 0.015 points. In the stringent analysis the two eligible sets then coincide exactly. No decibel value needs to be assigned to 666.

For researchers, the practical step is to report a separate denominator for the four-frequency outcome and distinguish high-frequency no-response codes from measurements that could not be obtained. These results cannot isolate device effects, establish which participants the authors intended to study, or recover a national prevalence among everyone with missing outcome thresholds.

[Closest prior analysis and official sources](PROTOCOLS.md) · [Reproduction](REPRODUCE.md) · [Full estimates](results/rules.csv) · [Changes](results/contrasts.csv) · [Sex contrasts](results/sex.csv)
