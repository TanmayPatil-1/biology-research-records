# How the quality checks were chosen

## What NHANES documents

The codebooks for [2005–06](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/AUX_D.htm), [2009–10](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/AUX_F.htm) and [2017–18](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/AUX_J.htm) describe a full age-eligible sample, MEC exam weights, a repeated 1 kHz reliability check and conditional crossover retesting. CDC recommends audiologic consultation when interpreting these data. This package has no audiologist sign-off.

Printed page references are followed by PDF page numbers in parentheses.

| Manual | Inserts and contraindications | 1 kHz check | Crossover | Validity and exam status |
|---|---|---|---|---|
| [January 2005](https://wwwn.cdc.gov/nchs/data/nhanes/public/2005/manuals/AU.pdf) | 3-20 (92) | 3-23 (95) | 3-30 (102) | 3-35 to 3-36 (107–108) |
| [January 2009](https://wwwn.cdc.gov/nchs/data/nhanes/public/2009/manuals/audiometry_09.pdf) | 3-20 (94) | 3-23 (97) | 3-30 (104) | 3-35 to 3-36 (109–110) |
| [April 2018](https://wwwn.cdc.gov/nchs/data/nhanes/public/2017/manuals/2018-Audiometry-Procedures-Manual-508.pdf) | 3-50 (167) | 3-54 (171) | 3-60 (177) | 3-64 to 3-66 (181–183) |

**Status and reliability.** AUAEXSTS=1 indicates a complete component exam. Partial status can reflect another part of the component. The manuals say recorded thresholds are assumed valid and instruct examiners to stop when responses are unreliable. A difference **greater than** 10 dB between 1 kHz readings in either ear is unacceptable. Among complete exams with numeric original PTA4 readings, none in these three cycles had missing or >10 dB repeats. Exactly 10 dB occurred in 35, 43 and 18 exams, respectively. [Choi et al.](https://doi.org/10.1136/oem.2011.064758) used >10 dB. [Benedict et al. 2025](https://doi.org/10.3390/toxics13090801) excluded ≥10 dB. [Benedict et al. 2024](https://doi.org/10.3390/toxics12030191) averaged the two readings and excluded ≥10 dB in younger participants. We tested both thresholds and the average.

**Ear-specific flags.** The repeated original AUXU1K2 reading differs from AUXR crossover retests. Standard headphones can give way to inserts for potential canal collapse or crossover. The manuals identify excessive or impacted cerumen or other otoscopic abnormalities in either ear as contraindications to inserts. Such findings alone do not invalidate all standard-headphone thresholds. Missing AUXR may reflect a contraindication, original use of inserts, the trigger rule or another cause. It cannot prove that a required retest was missed. AUAREQC and AUALEQC measure tympanogram quality. We found no basis to require them for the pure-tone outcome.

The published trigger is a poorer threshold by ≥25 dB at 0.5 or 1 kHz, or ≥40 dB at higher frequencies, under standard headphones. The stress checks reconstruct this from numeric original thresholds at the four outcome frequencies and test for a numeric AUXR on the poorer side. Original transducer history cannot be inferred for every observation. We applied any extra screens equally to both rules. Dropping ears with asymmetry can preferentially remove impaired people, so the normal-otoscopy and no-trigger subsets are sensitivity analyses only.

**No response.** CDC distinguishes 666, no response at available levels, from 888, could not obtain. Neither is a numeric dB value. Requiring seven finite measured thresholds is coherent for a fully observed seven-frequency profile. It is a consequential additional selection rule for an outcome defined entirely by four other measured frequencies. A 666 at 8 kHz supplies information about that frequency and does not establish an invalid 1 kHz response. The principal comparison requires every outcome threshold to be numeric. The separate 126 dB recoding is an illustration only.

[Later CDC notes](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_AUX.htm) document changes in instrumentation and automated threshold determination, judge the algorithm effects likely modest and advise caution. The observational comparison cannot establish the cause of any change in 666 rates.

## Prior work substantially limits novelty

[Wang, Mo and Wang, 31 July 2026](https://doi.org/10.3390/audiolres16040111) already documented high-frequency nonresponse among adults with valid PTA4. We reproduced their unweighted **315 of 9,343** additionally lacking bilateral 6/8 kHz data among 10,575 adults in NHANES G, I and P. The contributions were 12, 19 and 284. Their target included high-frequency discordance in adults with a normal PTA4, using different cutoffs. The late P release overlaps 2017–18. This is a comparison with prior work, without adding those rows to the main analysis or claiming an independent sample.

[Humes 2023, thresholds](https://doi.org/10.1177/23312165231162727) and [Humes 2023, hearing outcomes](https://doi.org/10.1177/23312165231160978) documented older-age high-frequency 666 concentrations, preferred insert thresholds when available and assigned 126 dB to no-response codes. Here the principal sensitivity allows 666 at unused frequencies without assigning a numerical threshold.

The narrow contribution here is quantifying how this known selection mechanism affects the reconstructed **Mo et al. 2024** ≥20 dB better-ear prevalence and its 2005–06 to 2017–18 comparison after quality restrictions and common-age weighting. The closest public records found do not establish priority. Reporting this as the discovery of age-related missingness or as proof of inappropriate conduct would overstate the evidence.
