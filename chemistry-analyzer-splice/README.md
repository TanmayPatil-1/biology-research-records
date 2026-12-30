# NHANES chemistry-analyzer splice: in a convenience census of 20 codable 2017-spanning papers, 15 showed no stated bridging adjustment — Preliminary

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, 2026-12-30. Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim: CDC published the analyzer change, the bridging equations, and the recommendation to use them (see Prior work). Status does not transfer or inherit through citation, grouping, or linking. Settled is not peer review, and this record is not Settled.

**Contents:** In plain language · Key numbers · Claim · Headline results · Methods · Words used · Limitations · Prior work · Reproduction · AI-use disclosure · How to cite · License

## In plain language

NHANES is a large US health survey. In 2017–18 it changed laboratory, instrument and method for its standard biochemistry profile: from Beckman UniCel DxC analyzers at Collaborative Laboratory Services (Ottumwa, IA; DxC 800 upgraded to DxC 660i during 2015–16) to the Roche Cobas 6000 at the University of Minnesota. In CDC's bridging study (248 selected late-2016 serum samples, Cobas 6000 vs DxC 660i) the mean differences were AST −18.03%, ALT −15.46%, LDH +14.86%, ALP +9.74% and GGT +7.7%; because the equations have slopes and intercepts, the percentage difference varies with concentration. CDC published forward/backward Deming equations and states: "It is recommended that these equations be used when examining trends among standard biochemistry profile data across 1999-2016 and 2017-2018 cycles, or when combining 2017-2018 data with previous cycles." NCHS repeated the general warning in its 2026 Guidelines for High Quality Analyses of NHANES Data.

We coded a convenience census of findable full texts to see how often stated adjustment appears, and quantified what unadjusted splicing does to adult threshold labels. This census is not a systematic-review denominator and does not estimate uptake in the literature as a whole. Of 20 codable papers, 1 stated a CDC bridging adjustment, 4 acknowledged the change only, and 15 showed no stated handling in the searched full text. Most census papers are pooled association analyses, not trend papers (about 3 of 20 are trend/prevalence-by-cycle), so the trend consequence below attaches to trend estimands and to the recompute, not to the 15 as a group. In adults 20+, AST above 40 U/L was 5.36% in 2013–16; 2017–18 is 4.44% unadjusted vs 6.51% backward-adjusted — the two point-estimate contrasts disagree in sign (−0.93 pp vs +1.15 pp; neither change alone is significant at 5%, z≈−1.6 and z≈+1.9, so this does not establish that AST truly rose). An unadjusted 2017-spanning trend in these analytes cannot be read as biological change without bridging or sensitivity analysis. It is not a claim that any individual paper's conclusion is wrong, and it is not a corrected prevalence estimate.

![Preliminary figure, not peer-reviewed. Panel A, uptake census of 20 codable papers spanning the 2017 NHANES chemistry-analyzer change: adjusted with CDC bridging equation 1, era-restricted or stated mitigating handling 0, acknowledged the change only 4, no stated handling found 15. Panel B, adults aged 20 and over with AST above 40 U/L: 2013–16 on Beckman DxC 5.36% (SE 0.29), 2017–18 unadjusted on Roche Cobas as published 4.44% (SE 0.48), 2017–18 backward-adjusted with CDC equation 6.51% (SE 0.54). Whiskers are standard errors. The unadjusted contrast is a fall; the adjusted contrast is a rise; neither alone establishes the true trend.](figures/fig1_chemistry-analyzer-splice.png)

*Figure 1 (Preliminary, not peer-reviewed).* All values are also in the tables below and in `results/chemistry-analyzer-splice_results.csv` and `results/uptake_census.csv`; the figure is never the only source of a number.

## Key numbers

| Quantity | Value |
|---|---|
| Codable 2017-spanning papers in census | 20 |
| Adjusted with CDC bridging equation | 1/20 = 5.0% |
| Acknowledged the analyzer change only | 4/20 |
| No stated handling found (searched full text) | 15/20 = 75% (second coder, analyte-specific rule: 17/20) |
| Stated adjustment under generous arithmetic recodings (not an uncertainty interval) | 4.2–34.8% |
| AST >40 U/L, adults 20+, 2013–16 | 5.36% (SE 0.29) |
| AST >40 U/L, 2017–18 unadjusted | 4.44% (SE 0.48) |
| AST >40 U/L, 2017–18 backward-adjusted | 6.51% (SE 0.54) |
| AST contrast, unadjusted vs adjusted | −0.93 pp (z≈−1.6) vs +1.15 pp (z≈+1.9); sign disagreement, neither significant |
| ALP >120 U/L, 2013–16 → 2017–18 unadjusted → adjusted | 1.92% → 5.04% → 2.80% |

pp = percentage points. SE = standard error (sampling uncertainty of the survey estimate; bridging-equation uncertainty is not included — see Limitations).

## Claim

Among 20 codable papers in this convenience census spanning the 2017 change (at least one pre-2017 cycle and at least one 2017–18 / 2017–Mar 2020 cycle in the same analysis; census spans end at 2020, so nothing here covers the separate 2021–23 transition) with AST, ALT, ALP, GGT, or LDH as an outcome, prevalence-defining variable, or pooled/trend quantity, stated CDC-equation adjustment = 1 of 20 codable papers (5.0%); 0 used era restriction or another stated mitigating handling; 4 acknowledged the analyzer change without mitigating it; and 15 showed no stated handling found in the searched full text. A second coder re-fetched all 20 full texts: agreement 18/20; under an analyte-specific acknowledgement rule (Roche named only for iron does not count as acknowledging the enzyme change) the split is 1 adjusted / 2 acknowledged-only / 17 no stated handling. The conservative 1/4/15 split is retained as primary. A cycle-adjustment audit of the fetched full texts found no survey-cycle fixed-effect mitigation in the no-stated-handling papers (2 texts could not be re-fetched for this audit), so both denominators are unchanged; supplements were not searched, so supplement-only handling cannot be excluded. 4.2–34.8% under arithmetic recodings that change the numerator and/or denominator (not an uncertainty interval; the 34.8% end counts acknowledged-only papers as correct, contrary to the primary definition). Separately, in adults 20+ (MEC weights), unadjusted splicing reverses the sign of the AST >40 U/L point-estimate contrast from 2013–16 to 2017–18 (−0.93 pp unadjusted vs +1.15 pp backward-adjusted; geometric means move the same way, so AST>40 is not load-bearing) and raises the ALP >120 U/L label from 1.92% to 5.04% unadjusted (2.80% backward-adjusted, still above the pre-period level).

This is a measurement/uptake claim. Most census papers are pooled association analyses, not trend papers. No individual paper's conclusion is shown wrong and per-paper effects were not re-estimated; pooled dilution is roughly 1/10–1/3 of the full endpoint shift, so the consequence claim is capped at trend/level estimands in principle. Unstated (abstract-only) ≠ misuse, acknowledged-only ≠ proven harm, and no stated handling ≠ fraud.

## Headline results

Uptake census (frame and coding rules pre-stated before coding; single initial coder plus second-coder re-fetch, supplements not searched; see Methods and `PROVENANCE.md`). Coding is "no stated handling found in the searched full text", which does not prove no mitigation was applied. Per-paper coding, URLs, and evidence notes: `results/uptake_census.csv`.

| Coding | n of 20 |
|---|---|
| Adjusted with CDC bridging equation | 1 |
| Era-restricted / stated mitigating handling | 0 |
| Acknowledged the analyzer change only | 4 |
| No stated handling found (searched full text, pooled/trend spans 2017) | 15 |

Sensitivities: counting 4 abstract-only "unstated" papers in the denominator as not-correct gives 1/24 = 4.2%; adding 2 era-restricted single-era papers as correct gives 3/22 = 13.6%; counting acknowledged-only as correct gives 5/20 = 25.0%; adding 1 covariate/exclusion-frame adjuster gives 2/21 = 9.5%; all generous recodings combined give 8/23 = 34.8%.

Consequence (adults 20+, MEC weights; 2013–16 pooled vs 2017–18; every row independently rerun from fresh CDC downloads 2026-12-30 with exact match, and falsification-checked at neighbouring thresholds; thresholds are illustrative cutoffs, not endorsed clinical cutoffs; SEs are design-based only and exclude bridging-equation uncertainty, which was not propagated; full table with n and SEs in `results/chemistry-analyzer-splice_results.csv`):

| Quantity | 2013–16 | 2017–18 unadjusted | 2017–18 backward-adjusted |
|---|---|---|---|
| AST >40 U/L | 5.36% (SE 0.29) | 4.44% (0.48) | 6.51% (0.54) |
| AST geometric mean | 23.88 U/L | 20.34 U/L | 24.66 U/L |
| ALT geometric mean | 22.36 U/L | 19.45 U/L | 22.71 U/L |
| ALT >40 U/L | 9.79% | 9.64% | 11.87% |
| ALP >120 U/L | 1.92% | 5.04% | 2.80% |
| GGT >60 U/L | 6.20% | 7.69% | 6.04% |
| LDH >250 U/L | 0.28% | 1.16% | 0.31% |

Per-cycle AST >40 U/L was 4.97% (SE 0.34) in 2013–14 and 5.75% (SE 0.47) in 2015–16, so pre-period variation exists and the adjusted rise should not be over-read as a precise corrected trend. Adjusted LDH and ALP also remain above pre-period levels, so the equations are imperfect or real change coexists. At the AST>40 crossing the bridging-equation CI band is about 39.1–40.9 U/L on the DxC scale (±0.9 U/L), too small to plausibly un-flip the sign disagreement, and equation-CI corners put adjusted AST>40 at 6.12–7.26%, always above pre-period and unadjusted values. ALP and LDH do not flip sign — unadjusted splicing exaggerates their changes. The claim that survives is narrower: an unadjusted splice cannot be read as biological change without bridging or sensitivity analysis. This is not a corrected-prevalence claim: equation uncertainty was not propagated, adjusted ALP/LDH remain above pre-period levels, and age/sex composition, sampling and nonresponse also differ — so equations are imperfect, real change coexists, or both.

## Methods

**Census.** Frame, coding categories, and verdict rule were written before any literature coding (2026-12-30; summarised in `PROVENANCE.md`). Included: peer-reviewed NHANES papers spanning 2017 (≥1 pre-2017 cycle and ≥1 post-2016 cycle in the same analysis) with AST/ALT/ALP/GGT/LDH as outcome, prevalence-defining variable, or pooled/trend quantity — not merely a covariate. Coding per paper from full text where accessible, searching for Beckman, Roche, Cobas, DxC, bridging, analyzer/analyser, assay change, calibration, equation: (1) adjusted, (2) era-restricted/stated handling, (3) acknowledged-only, (4) no stated handling found — coded only after full-text search — (5) unstated/abstract-only, excluded from the primary denominator and never coded as no-stated-handling. Verdict rule, fixed in advance: demote/kill standalone if ≥90% stated adjustment; also wounded if no-stated-handling count ≤1. Neither triggered (1/20 stated adjustment; 15 no stated handling, 17 under the second coder's analyte-specific rule). One census paper was coded from its medRxiv version, not the peer-reviewed text/supplement. Search was PubMed/web queries combining NHANES with the analyte names and trend/prevalence/pooling terms; this is a search-bounded convenience census of findable full texts, not a systematic-review denominator. The census is manual and is not rerun by `reproduce.sh`; its tallies are asserted from `results/uptake_census.csv`.

**Recompute.** Public NHANES files `DEMO`/`BIOPRO` for 2013–14 (H), 2015–16 (I), and 2017–18 (J) from CDC (https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/BIOPRO_J.htm and the corresponding 2013/2015 file pages), downloaded fresh to scratch at reproduction time; no participant-level data are redistributed. Adults aged 20+ with a non-missing analyte value; MEC weights `WTMEC2YR`, halved when pooling 2013–16; Taylor-linearised SEs over cycle-unique `SDMVSTRA` strata and `SDMVPSU`, computed on each analyte's domain subset. Analyte variables: AST `LBXSASSI`, ALT `LBXSATSI`, ALP `LBXSAPSI`, GGT `LBXSGTSI`, LDH `LBXSLDSI`. Cutoff shares count values strictly above the stated cutoff (>40, >120, >60, >250 U/L respectively), among adults with a non-missing value for that analyte. Backward adjustment converts 2017–18 Roche Cobas values to the pre-2017 Beckman DxC scale with CDC's bridging equations from the BIOPRO_J documentation: AST DxC = 1.018 × Cobas + 3.762; ALT DxC = 1.013 × Cobas + 2.688; ALP log10(DxC) = 1.001 × log10(Cobas) − 0.04294; GGT DxC = 0.8042 × Cobas + 2.363; LDH DxC = 0.8568 × Cobas + 2.062. Bridging study: n=248 late-2016 samples; percent differences AST −18.03%, ALT −15.46%, ALP +9.74%, GGT +7.7%, LDH +14.86%. Aggregates only in this package.

## Words used

- **Splice:** joining data from before and after a measurement change as if nothing changed. "No stated handling found" describes the searched full text, not a judgement on the authors; the machine-readable census code is `naive_splice`.
- **Bridging equation:** CDC's published conversion between the old and new analyzers, estimated by running the same samples on both. "Backward" converts new-machine values onto the old machine's scale.
- **Codable:** a paper whose full text could be retrieved and classified under the pre-stated rules. Abstract-only papers are "unstated", never counted as no-stated-handling.
- **MEC weights:** NHANES survey weights for the mobile examination centre sample, so estimates represent the US civilian non-institutionalised population.
- **Geometric mean:** the exponential of the average of log values; used for skewed enzyme distributions.
- **pp:** percentage points — the arithmetic difference of two percentages.
- **Preliminary / Settled:** this repository's status labels. Preliminary = not yet through all checking gates. Settled is not peer review.

## Limitations

These limitations are inseparable from the headline; quote them with it.

- **Preliminary.** Second-coder re-fetch and independent rerun are done (see Claim); supplement search and Settled gates remain owed. Numbers may change.
- **Convenience census.** Findable full texts, not a systematic-review denominator; selection could favour open-access journals. Some high-profile trend papers were abstract-only and left "unstated" — including ALT-distribution papers whose abstract step is similar in magnitude to the analyzer shift (abstract-only observation) — and must not be characterised without a full-text and supplement check.
- **Equation uncertainty not propagated.** SEs reflect survey sampling only. The bridging equations come from 248 samples; adjusted values are not corrected prevalences.
- **Per-paper harm not re-estimated.** Unadjusted splicing can matter little for some estimands (e.g. within-era contrasts, cycle-adjusted pooled associations) and a lot for pooled prevalences and endpoint trends; pooled dilution is roughly 1/10–1/3 of the full shift. No individual conclusion is shown wrong. Several census papers enter via GGT inside FLI/US-FLI or AST/ALT inside FIB-4, within the pre-stated frame but a weaker exposure than an enzyme outcome.
- **Scope.** Consequence table covers 2013–16 vs 2017–18, adults 20+, no age/sex standardisation; extension to 2017–Mar 2020 and 2021–23 is owed; 2021–23 had a further Cobas 6000→8000 break, and pre-2017 LX20→DxC transitions exist, so "the 2017 break" is one of several and no extension claim is made beyond 2017–18/2017–Mar 2020 without the second bridging. Placebo analytes are not clean (chloride, potassium, bicarbonate, phosphorus and the sodium tail also step at 2017; bilirubin's move is mostly pre-trend), so population steps alone are not identification — the n=248 split-sample bridging study is.

## Prior work

- CDC/NCHS BIOPRO_J documentation (2017–18): analyzer change, bridging study, forward/backward equations, and the exact recommendation quoted above: https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/BIOPRO_J.htm
- Prior art credited: CDC bridging equations and recommendation; NCHS 2026 quality-analysis guidelines (https://wwwn.cdc.gov/nchs/nhanes/QualityAnalysesGuidelines.aspx); Sternberg (2017) on assay-change confounding in NHANES trends; Chuang et al. (2024) on bridging-equation reliability (equation production, not uptake); Hu et al. (GGT adjustment, adolescents, https://pmc.ncbi.nlm.nih.gov/articles/PMC12840720/) and Mei et al. (backward ALT/AST equations, exclusion-variable use, https://pmc.ncbi.nlm.nih.gov/articles/PMC8948503/) as correct-use examples.
- Search-bounded residue claimed: the coded convenience census and the adult consequence quantification in one record. No claim of being first, a discovery, or priority is made.

## Reproduction

```
bash reproduce.sh
```

Downloads the 6 public CDC files to scratch outside the package, regenerates `results/chemistry-analyzer-splice_results.csv` and Figure 1, asserts the census tallies and 21 headline values (MATCH/MISMATCH, nonzero exit on mismatch), and prints `REPRODUCE_STATUS=FULL` only if all of that passes. The uptake census coding itself is manual and disclosed above; every NHANES estimate in this README is regenerated. Requires python3 with pandas, numpy, matplotlib. Aggregates only; downloaded participant-level files stay in scratch and are deleted on exit.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil): candidate generation, literature census coding, recompute code, figure, and drafting were AI-assisted; responsibility for the work is Tanmay Patil's. Independent rerun, second-coder census re-fetch, claims audit, attacker review (20/30, fix-then-publish) and falsification checks were completed 2026-12-30 and their fixes applied; supplement search remains owed, so this record stays Preliminary.

## How to cite

Patil T. NHANES chemistry-analyzer splice: in a convenience census of 20 codable 2017-spanning papers, 15 showed no stated bridging adjustment — Preliminary. Biology Research Records, Preliminary record, 2026-12-30. https://github.com/TanmayPatil-1/biology-research-records — cite the version and commit you read. Not peer-reviewed; AI-assisted.

## License

Code: MIT (`LICENSE-MIT`). Notes, figures, and aggregate results: CC BY 4.0 (`LICENSE-CC-BY-4.0`). NHANES data are public CDC data, downloaded at reproduction time and not redistributed here.
