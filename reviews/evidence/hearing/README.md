# Hearing-loss estimates depend on which frequencies must be observed

**31 December 2026 · AI-assisted, exploratory public-data reanalysis · independent human review pending**

**The published 19.1% reproduces.** The most useful follow-up concerns the older adults left out when a four-frequency hearing measure requires valid readings at seven frequencies. In 2017–18, 189 additional adults aged 70+ had every reading needed for the outcome. **180 of the 189 met the study’s hearing-loss definition.** Including them raises the weighted estimate from 64.50% to 70.79%, a paired difference of **6.29 percentage points** (approximate design-based 95% interval 4.70 to 7.88).

[Mo et al., 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11000291/) describe excluding incomplete hearing tests and acknowledge changes in age coverage and equipment. Their outcome is the better ear’s mean threshold at 0.5, 1, 2 and 4 kHz, with loss defined as at least 20 dB. Requiring ordinary numeric thresholds at all seven frequencies in both ears reproduces all eight sample sizes, case counts and weighted prevalence estimates. This strongly supports the reconstruction. The authors’ exact code remains unknown.

![Paired prevalence differences after removing three eligibility frequencies](selection.svg)

## What changes for adults aged 70+?

| Cycle | Seven required | Four required | Difference, percentage points |
|---|---:|---:|---:|
| 2005–06 | 79.92% | 80.89% | +0.97 |
| 2009–10 | 79.11% | 80.29% | +1.18 |
| 2017–18 | 64.50% | 70.79% | +6.29 |

The 2005–06 to 2017–18 decrease remains, shrinking from **15.42 to 10.10 points**. The change in this comparison is 5.32 points (95% interval 3.73 to 6.90). The same calculation changes the younger adults’ first-to-last difference by 0.001 point. [Paired contrasts](results/contrasts.csv)

Among the 189 additional older adults, 183 had a [CDC no-response code](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/AUX_J.htm) at 8 kHz. Dropping just the 8 kHz requirement recovers 149 observations and gives 69.54%. Even among examinations CDC marked complete, the four-versus-seven difference is 6.04 points. A full audiogram may serve other analyses. For this prevalence measure, report both eligibility rules and how no-response codes were handled.

## What the original audit should change

- **Level.** Replace “cannot be right” in the [original note](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/nhanes-audiometry-age-band-flip). The tested sample gives 3,756 cases among 15,498 participants and a weighted 19.0705%. Adults aged 70+ receive 6.95% of pooled weight versus 12.40% in the full adult examination comparison. A national all-adult interpretation requires additional assumptions.
- **Direction.** With hearing loss coded as the event, the stated univariate model gives a positive pooled slope under three chronological codings. Each age band separately has a negative fitted slope. The younger slope is imprecise. Neither pooled direction estimates change in a stable population. Ask for the model specification and event coding.
- **One cell.** Tables 2 and 3 imply 71.57–71.75% for ages 70–79 in 2009–10 even after allowing for rounding. The reconstructed value is 71.67%. Table 3 prints 74.2%. This looks like a transcription issue.

[Methods, prior work and limits](METHODS.md) · [Replay instructions](REPRODUCE.md) · [Checks](checks.txt) · [Sources](sources.csv)
