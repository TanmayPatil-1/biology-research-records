# Does age adjustment remove the effect of missing states?

**31 December 2026 · Exploratory BRFSS review · AI-assisted · Independent human review pending**

**For obesity, the effect persists.** From 2024 to 2025 the six-band age-standardized change was **+0.422 percentage point** when pooling all available jurisdictions in each year and **−0.163** when pooling the same jurisdictions twice. The paired difference was **+0.585** (95% interval +0.402 to +0.768). Each trend on its own has an interval spanning zero. The estimates share respondents, so their difference is more precise.

The [original analysis](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/brfss-missing-state-pooled-trend-artifact) asked how changing the set of reporting states affects a pooled survey comparison. Here we replay the original 25-indicator calculation and add age adjustment for the three clinical measures that originally changed sign by more than 0.05 points on each side. The selection was made after seeing the crude results. All figures below use population-weighted respondent pooling within the specified frame. The term “available” includes whichever states and DC have data for the survey year.

## What changes after fixing the age mix?

| 2024 to 2025 | Crude, available / common | Six bands, available / common | Six-band difference (95% interval) |
|---|---:|---:|---:|
| Obesity | +0.378 / −0.181 | +0.422 / −0.163 | +0.585 (+0.402 to +0.768) |
| Fair or poor health | −0.132 / +0.118 | −0.188 / +0.094 | −0.282 (−0.435 to −0.128) |
| Chronic obstructive pulmonary disease | +0.058 / −0.309 | −0.002 / −0.338 | +0.335 (+0.267 to +0.403) |

Changes are in percentage points. A three-band check gives the same sign pattern. COPD illustrates why the paired difference is more informative than counting reversals. Its small positive change vanishes under age adjustment while the geographic difference persists. Both obesity and fair-or-poor-health trend intervals cross zero individually. No direction is established for a complete national population. See [all estimates and intervals](age_results/comparisons.csv).

The 2024 file includes California, Mississippi and Nevada but excludes Tennessee. In 2025 Tennessee returned. The [CDC comparability report, page 2](https://www.cdc.gov/brfss/annual_data/2025/pdf/Compare_2025-508.pdf) distinguishes no collection in California and the U.S. Virgin Islands from insufficient collection in Mississippi and Nevada. Our 50-state and DC analysis excludes territories throughout. The common panel covers 46 states and DC.

## New Jersey is a smaller example

In 2019 New Jersey alone was absent from the 50-state and DC frame. For obesity, the available-minus-common age-standardized trend difference was +0.146 point as New Jersey left and −0.112 as it returned. The corresponding diabetes differences under the original coding were +0.017 and −0.044 points. Changing the diabetes denominator to include pregnancy-only and prediabetes responses as noncases gave +0.020 and −0.039. None of these two earlier comparisons crossed the original reversal threshold for any of the five definitions. Adjacent changes reuse 2019 data. Conditions in 2020 also differed substantially.

## What the data files revealed

* **Launcher.** The five official 2021–2025 ZIP members all end in a space after the XPT extension. An extractor may preserve that character. Even after removing it, the old shell check required uppercase and lowercase matches at once on a case-sensitive filesystem. It also ignored the alternate data directory. The [wrapper](replay.py) verifies both the archive and extracted data digests and writes canonical names. A [separate patch](preflight.patch) checks each year's file in the requested directory.
* **Four flags.** When a trend was missing, comparing its numerical sign against another missing sign could count it as a reversal. The distributed summary had corrected these totals, but the generation code and [four rows](flag_changes.csv) still disagreed. The [finite-value check](valid_signs.patch) restores the published metadata. The four 2024–25 reversals and the prespecified 0.05 rule are unchanged. Missing rows remain missing for the numeric trends.
* **Rerun.** The [original calculation](original_receipt.csv) passed the headline assertions but differed from its saved metadata. The [patched replay](receipt.csv) agreed on every metadata value and numeric table to the documented tolerance. The regenerated figure differed at pixel level. The source of this visual difference is unresolved.

The practical check is to publish the exact geographic frame, the summary statistic and the common-panel comparison. For a [fixed full reference](../brfss_fixed/README.md), make assumptions about missing states visible. A [CDC national row](../brfss_cdc/README.md) and an [America’s Health Rankings headline](../brfss_ahr/README.md) can refer to different statistics.

[Plan](PLAN.md) · [Methods and commands](METHODS.md) · [Raw-file receipts](sources.csv) · [Codebook links](codebooks.csv) · [Offline checks](checks.txt)
