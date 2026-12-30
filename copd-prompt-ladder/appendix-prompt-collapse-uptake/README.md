# Appendix to copd-prompt-ladder: prompt-collapse splice magnitude and boundary-pooling uptake (Preliminary)

[Back to the host record, copd-prompt-ladder](../README.md) · [Back to Biology Research Records index](../../README.md)

> **Status: Preliminary appendix** to the Preliminary [`copd-prompt-ladder`](../README.md) record, 2026-12-30. **Not peer-reviewed. Not clinical guidance.** Splice magnitudes are period-confounded and are not prevalence trends. Census is purposive; unstated ≠ misuse.
>
> Sequel/update to the host record (pooled 2013–18 two prompts 6.91% → three prompts 8.34%, +1.43pp; unstated pooling 11/21 in its census). Paired same-cycle gaps here disaggregate that ladder increment and are not a new finding. This census uses naive/acknowledged/harmonised coding over both the 2013 and 2019/2021 boundaries, is not an independent replication of the host census, and 9 of its 22 papers also appear in the host census. Adversarial review scored a standalone record 17/30 for duplication; it is published as this appendix, reframed to the 2013 boundary, instead.
>
> **Preliminary vs Settled:** in this collection, *Settled* means a record has passed an independent re-run from source data, an audit of its written claims against its results files, any record-specific gates, and a logged promotion. **Settled is not peer review**, and neither label is peer review. This record is Preliminary, not Settled. Status does not transfer or inherit through citation, grouping, or linking.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. See the [AI-use disclosure](#ai-use-disclosure). This record makes no first, discovery, or priority claim.

**Contents:** [In plain language](#in-plain-language) · [Key numbers](#key-numbers) · [Figure](#figure) · [Literature census](#literature-census) · [Methods](#methods) · [Limitations](#limitations-read-before-citing) · [Glossary](#glossary) · [Reproduction](#reproduction) · [AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) · [License](#license)

## In plain language

NHANES is a large U.S. health survey. For years it asked adults two separate questions: had a doctor ever told them they had **emphysema**, and had a doctor ever told them they had **chronic bronchitis**? In 2013–14 it added a third, separate question about **COPD** (chronic obstructive pulmonary disease). Giving people three chances to say yes labels more people than giving them two. Then, in 2019–20, NHANES replaced all three questions with **one combined question** — "COPD, emphysema, or chronic bronchitis" — first seen in a full public cycle in 2021–23.

Measured "ever diagnosed COPD" is much lower under the one combined question than under the three separate questions. That drop is what you would expect when the measuring instrument changes. **It is not evidence that COPD itself fell**, and the years in between also include the COVID period and survey design changes, so the drop cannot be split into "question effect" versus "everything else that changed."

We also checked how published studies handle this. In a purposive (hand-found, not random) census of 22 papers that pool or trend these questions across a wording change, **9 of the 19 classifiable papers (47.4%) pooled naively** — they combined years using a definition whose meaning changes across the boundary, with no acknowledgement found. Three noticed the change but pooled anyway. Seven handled it cleanly (including one acknowledged-with-sensitivity). Three could not be classified from the accessible text and were **never counted as misuse**. That 47.4% is mostly about the **2013** boundary (naive 9/17 classifiable crossing it); collapse-crossing papers are few (naive 2 of 5 classifiable, both via the 2017–Mar 2020 pre-pandemic derived file, and **no naive paper pools into 2021–23**), so no collapse-specific uptake rate is claimed. Only 2 of the 9 naive papers are prevalence trends; 7 are pooled association/covariate uses.

## Key numbers

Adults age 20+, interview weights, Taylor-linearised standard errors (SEs). Full aggregates: [`results/aggregates.csv`](results/aggregates.csv); machine-readable summary: [`results/results.json`](results/results.json).

| Estimate | % (SE) | n |
|---|---|---|
| 2011–12, two prompts (emphysema / chronic bronchitis) | 6.99 (0.72) | 5,544 |
| 2013–14, two prompts | 6.71 (0.49) | 5,759 |
| 2013–14, three prompts (COPD item added) | 8.06 (0.62) | 5,759 |
| 2013–14, paired same-cycle gap from adding the COPD item | **+1.31 pp (0.21)** | 5,758 |
| 2017–18, two prompts | 7.44 (0.60) | 5,557 |
| 2017–18, three prompts | 9.30 (0.73) | 5,554 |
| 2017–18, paired same-cycle gap | **+1.80 pp (0.24)** | 5,552 |
| 2017–18, emphysema or still having bronchitis (narrower definition) | 3.83 (0.49) | 5,545 |
| 2017–Mar 2020 pre-pandemic pooled file, MCQ160P as derived by NCHS (special pre-pandemic weights; not a single-cycle estimate) | 8.64 (0.52) | 9,213 |
| 2021–23, single combined prompt | 5.62 (0.49) | 7,793 |
| **Naive splice, 2017–18 three prompts → 2021–23 combined** | **−3.68 pp (0.88)** | — |
| Naive splice, age 40+ (12.34% → 7.73%) | −4.61 pp (1.18) | — |

"pp" means percentage points. The splice rows are descriptive only: the 2019/2021 boundary is confounded with the COVID period, response-rate and design changes, so **never read the spliced series as a prevalence trend and never quote −3.68 pp as the causal effect of the question change**. The only within-person identified contrasts are the paired same-cycle gaps (+1.17 to +1.80 pp at age 20+ across 2013–14/2015–16/2017–18; +1.80 to +2.75 pp at age 40+; cf. host ladder pooled +1.43 pp), which measure the effect of *adding* a prompt, not of collapsing three into one.

Definition spread in a single cycle (2017–18) runs from 3.83% to 9.30% — a 2.4× range — depending only on which questions are counted. Descriptively across cycles (period-confounded, not an identified capture property), the 2021–23 combined-prompt estimate (5.62%) sits above the 2017–18 COPD-only estimate (4.51%, SE 0.56) and well below 2017–18 any-of-three (9.30%). Age-standardising (10-year bands) does not explain the splice: −3.83 pp (SE 0.84) at age 20+, −4.74 pp (SE 1.17) at 40+, still period-confounded.

## Figure

![Preliminary figure with two panels. Left panel, literature census of 22 codable papers: naive pooled-trend 9 papers, acknowledged-only 3, harmonised 7, unstated 3; naive is 9 of 19 classifiable papers, 47.4 percent. Right panel, adults 20+, percent labelled: 2013-14 two prompts 6.71 percent, three prompts 8.06 percent; 2017-18 two prompts 7.44 percent, three prompts 9.30 percent; 2021-23 single combined prompt 5.62 percent, with standard-error whiskers. The 2021-23 point is annotated period-confounded, not a trend.](figures/fig1_collapse_uptake.png)

Figure data are exactly the aggregates in [`results/aggregates.csv`](results/aggregates.csv) and the census counts in [`results/census.csv`](results/census.csv); regenerate with `python3 code/make_figure.py`. A text-only version of the figure is in [`figures/README.md`](figures/README.md). Self-reported diagnosis label is not spirometry-confirmed disease.

## Literature census

Purposive census, **independently second-coded by two coders on 2026-12-30: zero naive flips**; two papers (ids 13–14, composite definitions that never use the COPD prompt) were recoded acknowledged-only → harmonised, giving the counts below. Eligibility and coding rules were written before coding; see [`PRESTATE.md`](PRESTATE.md). Full table with a short evidence fragment and URL per paper: [`results/census.csv`](results/census.csv).

| Code | Papers | Meaning |
|---|---|---|
| Naive pooled-trend | 9 | Pools/trends across a wording boundary with a definition that changes meaning across it; no acknowledgement found |
| Acknowledged-only | 3 | Notes the wording/availability change but still pools/trends the non-comparable definition as headline |
| Harmonised | 7 | Restricts to items present in every pooled cycle, era-splits, or otherwise avoids the break |
| Unstated | 3 | Definition/boundary handling not determinable from accessible text — **unstated is not misuse** |
| **Total codable** | **22** | Classifiable (unstated excluded) = 19 |

Naive share: **9/19 = 47.4% of classifiable** papers (40.9% of all 22 codable), above the pre-stated one-third promotion bar; worst case with all 3 unstated resolving classifiable non-naive is 9/22 = 40.9%. Sensitivity excluding all five composite spirometry/medication definitions (ids 6, 7, 8, 13, 14): naive 6/14 = 42.9% (conservative bound 6/16 = 37.5%).

Per-boundary split: 2013 addition — naive 9/17 classifiable crossing (52.9%); 2019/2021 collapse including pre-pandemic pooling — naive 2/5 classifiable, acknowledged 2/5, harmonised/sensitivity 1/5, plus 1 unstated; pooling actual 2021–23 data — naive 0/1 classifiable. The pre-stated ≥1/3 gate applies to the combined-boundary census; the collapse-only subset is below the ≥15 floor and is reported descriptively only.

Two receipts illustrate the pattern. A 1999–2018 trend paper headlines COPD rising in current smokers (13.7% → 21.9%) using any-of emphysema/bronchitis/COPD, although the COPD item did not exist before 2013 (Li et al., Tobacco Induced Diseases 2024; https://pubmed.ncbi.nlm.nih.gov/39297054/). A triple-overlap paper trends any-of-three COPD from 9.22% (2005–08) to 10.21% (2015–Mar 2020) across both wording boundaries. Conversely, the harmonised papers restrict to the emphysema/bronchitis items present in every cycle.

### The splice inside the official file

In the 2017–Mar 2020 pre-pandemic file, NCHS itself derives the combined variable (MCQ160P): 2017–18 respondents get any-of-three separate items, 2019–20 respondents get the single combined prompt, under one variable name, described as making the data "compatible" (8.64%, SE 0.52, age 20+). Anyone pooling that variable pools two instruments. Two census papers' availability statements also misstate the item history (COPD item "2013–2016 only"; combined item "2017–March 2020"); the 2017–18 public file in fact carries the three separate items and no combined item, verified in codebook and data.

## Methods

- **Instrument history:** MCQ160G (emphysema-ever) and MCQ160K (chronic-bronchitis-ever) through 2017–18; MCQ160O (separate COPD item) added 2013–14; single combined MCQ160P ("COPD, emphysema, or chronic bronchitis") from 2019–20, first full public cycle 2021–23. A narrower definition (emphysema, or chronic bronchitis still present via MCQ170K) is also computed.
- **Estimation:** public CDC/NCHS NHANES files, adults 20+ (40+ sensitivity), interview weights (WTINT2YR; WTINTPRP for 2017–Mar 2020), Taylor-linearised SEs using SDMVSTRA/SDMVPSU. "Any-of" definitions count a respondent positive if any component is yes, negative only if all components are answered no. Aggregates only are packaged; no participant-level data are redistributed.
- **Census:** eligibility, coding categories, and kill/promote criteria were pre-stated before coding ([`PRESTATE.md`](PRESTATE.md)): census floor ≥15 codable; promotion requires naive ≥1/3 of classifiable and a recomputed splice ≥1.0 pp; unstated never counts as misuse. The census is purposive, not a random sample, so no population misuse rate is claimed.
- **Prior work:** the generic point is prior — Ward et al. (2017) showed one-vs-three prompts in NHIS (https://pmc.ncbi.nlm.nih.gov/articles/PMC5349479/), the American Lung Association (2024) attributed the 2018→2019 NHIS decline to the combined-question change (https://www.lung.org/getmedia/0557b57b-9863-4737-a400-3247a3446eb1/National-Indicator-Report-COPD.pdf), and a public NHANES 2021–23 case study already warns MCQ160P replaced three items and should not be plotted as one series (https://svylab.com/learn/case-studies/nhanes-overview/). The residue here is the NHANES splice magnitudes, the NCHS derived-variable exhibit, and the uptake census; no prior NHANES collapse splice magnitude or uptake census was found in searches on 2026-12-30. No priority claim.

CDC codebooks: https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/MCQ_J.htm · https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_MCQ.htm · https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/MCQ_L.htm

## Limitations (read before citing)

- **Period confounding is inseparable from the splice.** COVID era, response rates, and survey design changed together with the prompt. There is no causal prompt-effect estimate at the 2019/2021 boundary, and no claim that COPD prevalence rose or fell across any wording boundary.
- **Census coding residual.** Two independent second coders found zero naive flips; three papers remain abstract/snippet-only (unstated, never counted as misuse) and one acknowledged paper's span is provisional — none can move the naive share below one-third. Evidence fragments in `census.csv` are compressed, not verbatim quotes.
- **Purposive census.** Papers were hand-found, not randomly sampled; 47.4% describes this codable set, not the whole literature. The exact search-query log is not in the source package.
- Age-standardised splice (−3.83 pp, SE 0.84, age 20+) is reported above; it remains period-confounded like the crude splice.
- Self-reported "ever told" diagnosis is a survey label, not spirometry-confirmed COPD.

## Glossary

- **COPD** — chronic obstructive pulmonary disease, a long-term lung condition; here it is a survey answer, not a clinical test result.
- **Emphysema / chronic bronchitis** — two conditions NHANES asked about separately; both are related to COPD but were counted as their own questions.
- **Prompt** — one survey question. More prompts means more chances to say yes.
- **Any-of-three** — counted positive if the answer to *any* of the three separate questions is yes.
- **Combined prompt** — the single later question naming COPD, emphysema, or chronic bronchitis together.
- **Splice** — joining numbers from before and after a question change into one series, as if nothing changed.
- **Harmonised** — a study handled the question change cleanly, e.g. by using only questions asked in every year it pooled.
- **Acknowledged-only** — a study mentioned the question change but still pooled the non-comparable numbers as its headline.
- **Naive pooled-trend** — a study pooled/trended across the change with a definition whose meaning shifts, with no acknowledgement found.
- **Unstated** — the accessible text does not say how the definition was handled. Unstated is not counted as misuse.
- **Classifiable** — papers whose handling could be coded (naive + acknowledged-only + harmonised); unstated papers are excluded from that denominator.
- **Percentage point (pp)** — the arithmetic difference between two percentages (9.30% → 5.62% is −3.68 pp, not −3.68%).
- **Standard error (SE)** — a measure of sampling uncertainty around an estimate; larger SE means a less precise number.
- **Taylor linearisation** — the standard method used here to compute SEs for NHANES's clustered, weighted sample design.
- **Interview weights** — survey weights that scale respondents up to represent the U.S. population.
- **Cycle** — one NHANES survey round, usually two years (e.g. 2017–18).
- **MCQ160G / K / O / P** — NHANES variable names for the emphysema, chronic bronchitis, COPD, and combined questions.
- **Preliminary / Settled** — this collection's status labels (see banner). Neither means peer-reviewed.

## Reproduction

```bash
bash reproduce.sh
```

One command: downloads the public NHANES files to scratch space (delete the scratch afterwards; only aggregates are retained), recomputes [`results/aggregates.csv`](results/aggregates.csv), regenerates the figure, and runs headline asserts (`code/check_headlines.py`) that fail loudly if the census counts (22 codable; 9/3/7/3; naive 9/19 = 47.4%), the paired gaps (+1.31, +1.80 pp), or the splice (−3.68 pp, SE 0.88; age 40+ −4.61 pp) do not match the numbers above. Requires Python 3 with the packages in [`requirements.txt`](requirements.txt). The census itself is a packaged aggregate (`results/census.csv`), not regenerated by the script. To check the packaged numbers without downloading anything: `python3 code/check_headlines.py`.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil): candidate generation, literature census coding, analysis code, figure, and drafting were AI-assisted; responsibility for the work is Tanmay Patil's. Census coding was independently second-coded by two coders (zero naive flips). Not peer-reviewed; not clinical guidance. See also [`AI-DISCLOSURE.md`](AI-DISCLOSURE.md).

## How to cite

Patil T. Appendix to copd-prompt-ladder: prompt-collapse splice magnitude and boundary-pooling uptake. Biology Research Records, Preliminary appendix, 2026-12-30. https://github.com/TanmayPatil-1/biology-research-records — cite the version and commit you read, and carry the qualifiers above (Preliminary, not peer-reviewed, AI-assisted, splice is period-confounded and not a trend).

## License

Code: MIT ([`LICENSE-MIT`](LICENSE-MIT)). Notes, figures, and aggregate results: CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)). NHANES data are public CDC/NCHS data, downloaded at reproduction time and not redistributed here; third-party data remain under their providers' terms.
