# NHANES self-reported COPD label depends on how many prompts were asked, adults 20+, 2013-18 (Preliminary)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, 2026-12-30. Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim. A definition difference is a measurement fact, not evidence of error by any respondent or analyst. Status does not transfer or inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) · [Claim](#claim) · [Headline results](#headline-results) · [Supporting checks](#supporting-checks) · [Methods](#methods) · [Limitations](#limitations) · [Prior work](#prior-work) · [Reproduction](#reproduction) · [AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) · [License](#license)

## In plain language

NHANES asked adults whether a doctor had told them they had emphysema, chronic bronchitis, and (from 2013) COPD. Counting the third prompt raises the labelled share from 6.91% to 8.34% in the same people — the extra cases are older and mostly ever-smokers, so they are not obviously noise. Studies that pool years across prompt changes without saying so are mixing two different labels. This is about the survey label, not about who truly has COPD.

![Preliminary figure. Line chart, adults 20+, NHANES 2007-08 to 2021-23, percent reporting a COPD-related diagnosis with 95% CI whiskers. Two-prompt series: 7.19, 5.61, 6.98, 6.71, 6.68, 7.39%. Three-prompt series 2013-18: 8.01, 7.84, 9.15%. Single combined prompt 2021-23: 5.62% (era contrast period-confounded, not a trend). Within 2013-18 pooled n=16,990 the third prompt adds +1.43pp (SE 0.13).](figures/fig1_prompt_ladder.png)

Self-reported diagnosis label is not spirometry-confirmed disease.

## Claim

Same people, same cycles (2013-18 pooled, n=16,990, interview weights, Taylor SEs): two prompts (emphysema MCQ160G, chronic bronchitis MCQ160K) label **6.91% (SE 0.32)**; adding the COPD prompt (MCQ160O, new 2013-14) labels **8.34% (0.38)**. The COPD-item-only increment is **+1.43pp (0.13; 95% CI 1.19-1.68)**, 17% of three-prompt positives. This within-person ladder is arithmetic and is the headline; era contrasts below are descriptive and period-confounded.

## Headline results

Full table: [`results/ladder_table.csv`](results/ladder_table.csv); census: [`results/census.csv`](results/census.csv).

| Group (2013-18 pooled) | Two prompts | Three prompts | Increment (pp) |
|---|---|---|---|
| Adults 20+ (n=16,990) | 6.91% (SE 0.32) | 8.34% (SE 0.38) | **+1.43 (SE 0.13)** |
| Age 40+ | 8.87% | 11.08% | +2.20 (SE 0.20) |
| Age 20-39 | — | — | +0.07 (SE 0.04) |
| Age 60-79 | — | — | +3.33 |
| Never-smokers | — | — | +0.35 |
| Current smokers | — | — | +3.35 |

Per-cycle increment 1.31 / 1.17 / 1.80pp. The COPD-item-only group (n=276) is older (mean 64.2y) and more often ever-smokers (86.0%) than two-prompt positives (55.9y, 70.3%), with less asthma overlap (24.2% vs 45.1%) — not a noise group, though no spirometry exists in 2013-18 to validate it directly.

## Supporting checks

- **Era contrast (descriptive only, period-confounded):** 2017-18 three-prompt 9.15% (0.69) vs 2021-23 single combined prompt (MCQ160P) 5.62% (0.49); age-standardised 9.06 vs 5.42% (approx. SEs in results.json), so age mix explains none of the gap (standardised gap 3.64pp is wider than crude 3.53pp). Prompt attribution fails: the combined prompt entered in 2019-20 (not analysed here; the 2017-Mar2020 prepandemic MCQ160P 8.64% is NCHS-derived from the three prompts for 2017-18 and asked only in 2019-20, so no clean pre-COVID combined estimate exists); the era drop halves prevalence at ages 20-39 (3.84% → 1.76%) where the ladder increment is +0.07pp; 2017-18 is the maximum cycle (pooled 2013-18 baseline gap is 2.72pp, not 3.53pp); same-window control diagnoses are mixed (asthma/cancer/heart failure up, coronary disease/angina/heart attack down). A naive era series is uninterpretable because definition and period change together — that, not a manufactured fall, is the claim.
- **Uptake census (bounded, search-selected sample):** 21 codable spanning papers from web search 2026-12-30 (queries not archived; frame biases harmonised papers down). **11/21 (52%) pool across the prompt change with item availability unstated**; 6/21 state the change but pool anyway (some following NCHS's own derived-variable harmonisation); 4/21 harmonise (1 explicitly for comparability); 1 uncodable. Single-coder, definition-text only; second coder owed. Not a field prevalence.
- **Spirometry cross-check (2007-12, pre-bronchodilator FEV1/FVC<0.70, ages 20-79):** obstruction in 30.1% of two-prompt positives (emphysema-only 53.1%, bronchitis-only 21.4%) vs 12.7% of negatives — self-report tracks obstruction imperfectly, as known. Context, not validation.
- Independent rerun from fresh CDC downloads reproduced results.json byte-identically (2026-12-30).

## Methods

Public CDC XPTs (DEMO+MCQ+SMQ 2007-08 to 2021-23; SPX 2007-12), adults 20+, WTINT2YR (pooled /3, cycle-specific strata; MEC weights for spirometry), Taylor linearisation SDMVSTRA/SDMVPSU. Valid = yes/no (67 of 17,057 adults excluded pooled 2013-18). Prompt history: two prompts through 2012; three prompts 2013-18; single combined prompt MCQ160P in 2019-20 / 2021-23 (2019-20 not analysed here). Aggregates only in `results/`.

## Limitations

- Era contrast bundles prompt change with COVID mortality selection, nonresponse, and mode changes; never quote it as a trend or prompt effect.
- Census is a bounded, search-selected, single-coded sample; the unstated-pooling share is not a field rate.
- No spirometry in 2013-18; COPD-item-only group validity is indirect (age/smoking profile).
- Age-standardisation uses 4 bands with approximate SEs; spirometry is pre-bronchodilator without quality filtering.

## Prior work

- Ward et al. 2017 (NHIS 2012-14) already showed all-3 6.1% vs emphysema/bronchitis 4.7% vs COPD-only 3.0% (https://pubmed.ncbi.nlm.nih.gov/28135423/).
- American Lung Association documented the NHIS combined-question decline in 2019 (https://www.lung.org/getmedia/0557b57b-9863-4737-a400-3247a3446eb1/National-Indicator-Report-COPD.pdf). Halldin et al. noted the NHANES item change (https://pmc.ncbi.nlm.nih.gov/articles/PMC6169793/).
- Residue claimed here, search-bounded: NHANES-specific ladder, strata, and the bounded uptake census. No priority claim.
- CDC codebooks: https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/MCQ_H.htm · https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_MCQ.htm


## Appendix: prompt-collapse splice and boundary-pooling uptake (Preliminary)

[appendix-prompt-collapse-uptake/](appendix-prompt-collapse-uptake/) — Preliminary appendix, 2026-12-30. Collapse splice magnitude −3.68pp (SE 0.88; 2017–18 three prompts 9.30% → 2021–23 one combined prompt 5.62%, age 20+; age-standardised −3.83pp), period-confounded, not a trend; NCHS derived-variable splice inside the 2017–Mar 2020 pre-pandemic file; purposive census naive boundary pooling 9/19 classifiable (47.4%), mostly across the 2013 addition (9/17), collapse-crossing n=5 with no naive pooling into 2021–23. Two independent second coders, zero naive flips; independent rerun MATCH. Adversarial review scored a standalone record 17/30 for duplication with this record, so it is published as this appendix instead. Status does not transfer between appendix and host.

## Reproduction

```bash
bash reproduce.sh
```

Downloads public CDC files to scratch (~10 min; CDC is slow), regenerates `results/results.json`, prints aggregates. Census and figure are packaged aggregates, not regenerated by the script.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil): candidate generation, prior-art search, analysis code, census coding, and drafting were AI-assisted; responsibility for the work is Tanmay Patil's. Independent rerun, claims audit, accessibility audit, and adversarial checks were recorded 2026-12-30 and their fixes applied; second census coder remains owed, so the record stays Preliminary.

## How to cite

Patil T. NHANES self-reported COPD label depends on how many prompts were asked, adults 20+, 2013-18. Biology Research Records, Preliminary record, 2026-12-30. https://github.com/TanmayPatil-1/biology-research-records — cite the version and commit you read. Not peer-reviewed; AI-assisted.

## License

Code: MIT ([`LICENSE-MIT`](LICENSE-MIT)). Notes, figures, and aggregate results: CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)). NHANES data are public CDC data, downloaded at reproduction time and not redistributed here.
