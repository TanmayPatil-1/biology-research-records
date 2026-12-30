# A quarter of typed ClinicalTrials.gov interventional trials with results posted 2018–2024 label every typed AE row non-systematic

**Status: Preliminary** · Not peer reviewed · AI-assisted analysis · Tanmay Patil, 2026-12-30

[← All records](../README.md)

## Plain-language summary

When a trial reports harms, the registry asks how adverse events (AEs) were assessed. In the ClinicalTrials.gov definition, *systematic* assessment means regular assessment, including investigator assessment and laboratory tests; *non-systematic* means occasional assessment or testing. The field is sponsor-reported (self-declared), and the boundary is fuzzy.

Among interventional trials with results first posted 2018–2024 that have at least one AE row with a typed assessment ("typed" trials), **24.3% (6,533/26,897 typed) label every typed AE row non-systematic**. That is 17.7% of all 36,847 primary trials; excluded from the typed denominator are 9,554 trials with no AE rows (25.9%) and 396 trials whose AE rows all lack a type (1.1%). The all-non-systematic share of typed trials varied 23.2–26.5% across results-posted eras. Trials labelled all-non-systematic report lower affected proportions descriptively — but mean trial-level all-cause mortality is also lower, consistent with differing case-mix/follow-up, so **no undercount magnitude is identified here**. This is a prevalence and reporting-structure record, not proof that harms were missed in any specific trial.

## Caveats — read first

- **Self-declared field.** `assessmentType` is sponsor-reported, with a fuzzy systematic/non-systematic boundary. Among the 16,867 primary trials where both the serious and other AE tables are pure (single class), the two tables agree in 98.62% (233 discordant), consistent with a table-level default. "Every typed row" is about typed rows only: 22 all-non-systematic and 63 all-systematic primary trials also have missing-type rows.
- **Protocol hand-validation (n=100).** A stratified sample (40 all-non-systematic / 40 all-systematic / 20 mixed) was re-fetched and hand-adjudicated against AE descriptions and posted protocols (77/100 available). Pipeline error was 0/100 — the headline faithfully transcribes the structured field. But clear labelling discordance was 4/40 all-non-systematic (10.0%, Wilson 4.0–23.1%; protocols showed solicited or structured collection), 0/40 all-systematic, 0/20 mixed, plus borderline cases both ways. Reweighted, clear discordance alone implies a corrected share near 21.9% rather than 24.3%. "About a quarter" is robust; the exact figure is a reported-label share, not verified ascertainment. Most protocols never state the elicitation method (strictly determinate evidence in only 13/100), so validation bounds error rather than certifying trials.
- **Contrast is descriptive only.** Mean trial-level all-cause mortality proportion is also lower in all-non-systematic trials (7.85% vs 11.12%; medians both 0%; n=5,972 vs 17,817 trials with a computable proportion). This negative-control-style check is consistent with differing case-mix/follow-up confounding any undercount claim; mortality reporting itself can also vary, so it is not a clean negative control.
- **No-row trials are separate.** 9,554/36,847 primary trials (25.9%) have no AE rows; 8,671/9,554 (90.8%) have both serious and other affected counts equal to 0, the remainder have missing denominators, and none has affected > 0; median enrollment is 43. Their assessment approach is unobservable; they are excluded from the typed denominator and never counted as systematic. Bounds: the all-non-systematic share of *all* primary trials lies between 17.7% (no excluded trial all-non) and 44.7% (all excluded trials all-non); the typed share conditions on having typed rows, and row count matters (36.1% all-non among 1–5-row typed trials vs 17.5% among 51+-row typed trials).
- **Results-posted survivorship.** Only trials that posted results are visible; era is results-posted date, not conduct date, and 2025 is outside the primary denominator and composition-censored.
- AE description text was present in 43.0% of all-non-systematic and 55.4% of all-systematic primary trials (36.1% no-row, 20.5% type-missing); method-lexicon hits were 0.75–3.5% in the pure classes.

## Contents

- `README.md` — this record.
- `CHANGELOG.md` — dated changes and checking status.
- `code/01_census_ae.py` — census download and primary aggregates.
- `code/02_extra_and_figure.py` — extra aggregates and era figure from the trial-level scratch file produced by code/01.
- `figures/fig1_era.svg` — era figure (data table below).
- `results/aggregates.json` — primary aggregate results.
- `results/aggregates_extra.json` — concordance, no-row anatomy, row-count and enrollment cuts.
- `reproduce.sh` — one-command re-download and comparison.
- `requirements.txt` — Python standard library only.
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0` — licenses (see Data and licenses).

## Results (primary denominator: results first posted 2018–2024)

Census snapshot 2026-12-30, [ClinicalTrials.gov](https://clinicaltrials.gov/) API v2: interventional, has-results, results first posted 2010–2025. The snapshot was fetched in year chunks and merged (70,222 records, unique NCTs asserted in the merged set); an independent fresh re-download on 2026-12-30 fetched 70,222/70,222 over 71 pages and reproduced every headline exactly (44/44, full aggregates deep-diff zero). Primary n = 36,847; typed (≥1 typed AE row) 26,897 (73.0%).

| Class | n | % of typed |
|---|---:|---:|
| All non-systematic | 6,533 | 24.3% |
| All systematic | 19,227 | 71.5% |
| Mixed | 1,137 | 4.2% |
| Any non-systematic | 7,670 | 28.5% |

- **Era (results-posted date):** all-non-systematic % of typed was 24.5% (2010–12, typed n=4,610), 26.5% (2013–17, n=14,154), 23.2% (2018–20, n=11,803), 25.2% (2021–24, n=15,094), 24.9% (2025, n=4,645) — no trend test. Row-level `assessmentType` missingness among AE rows in trials that have rows was 5.78% (2010–12), peaked at 8.09% (2013–17), and fell to 0.02% (2025) after the field became required for applicable trials with primary completion on/after 2017-01-18 (FDAAA Final Rule, [42 CFR Part 11](https://www.ecfr.gov/current/title-42/chapter-I/subchapter-A/part-11)). The typed fraction falls across eras as the no-row share rises (16.5% → 31.2%), any-non-systematic fell 34.1% → 29.5%, and mixed fell 9.6% → 4.5%; only the all-non-systematic share is roughly flat. No causal claim about the Final Rule is made.
- **Lead-sponsor class** (not funder; classes with ≥250 typed trials, % of typed all-non-systematic): FED (federal) 39.6% (typed n=419), OTHER (academic/other) 29.6% (n=10,523), NETWORK 24.2% (n=281), INDUSTRY 20.4% (n=14,665), NIH 16.8% (n=915). Smaller classes: INDIV 60.7% (n=28), OTHER_GOV 31.0% (n=58), UNKNOWN 12.5% (n=8). Typed shares condition on having typed rows; no-row rates differ sharply by sponsor (about 42% FED/OTHER vs 7.2% INDUSTRY), so rankings on an all-trials denominator differ.
- **Phase:** phase-key folds Phase 1+2 into Phase 2 and Phase 2+3 into Phase 3. All-non-systematic % of typed: not-applicable phase 34.2%, Phase 4 29.8%, Early Phase 1 34.9% (typed n=169), missing phase 40.0% (n=45), Phases 1/2/3 about 20.6–20.8%. Phase 2/3 FDA-regulated-drug cell: 19.6% (1,745/8,903 typed).
- **Reported proportions (descriptive, unadjusted):** trial-level affected/at-risk proportions summed over event groups (obvious pooled-total groups excluded by title in 635 primary trials). Medians, all-non-systematic vs all-systematic: serious 2.32% vs 5.89% (computable n=6,528 vs 19,218); other 35.5% vs 58.6% (n=6,499 vs 19,143). The gap persists descriptively within frequency-threshold strata, but deaths means are also lower within each stratum, so within-stratum case-mix confounding remains — this is not adjustment.
- Row-level `assessmentType` missing: 0.92% of 1,626,092 primary rows.

![Bar chart: all-non-systematic adverse-event assessment as percent of typed ClinicalTrials.gov interventional trials with results, by results-posted era, roughly flat near 23–27 percent, Preliminary](figures/fig1_era.svg)

Figure data (all-non-systematic % of typed, typed n): 2010–12 24.5% (4,610); 2013–17 26.5% (14,154); 2018–20 23.2% (11,803); 2021–24 25.2% (15,094); 2025 24.9% (4,645). Source: ClinicalTrials.gov API v2 snapshot 2026-12-30, sponsor-reported labels, Preliminary.

## Prior work and novelty scope

The systematic/non-systematic distinction and reporting mandate are not new: the FDAAA Final Rule (2017) requires the field for applicable trials, and the CONSORT Harms extension recommends stating ascertainment ([Junqueira et al., BMJ 2023;381:e073725](https://doi.org/10.1136/bmj-2022-073725)). Spontaneous collection being common is known: 62% (114/184) of high-impact-journal drug RCT reports from 2015–16 reported *some* spontaneous AE collection — not only-spontaneous ([Phillips et al., BMJ Open 2019;9:e024537](https://doi.org/10.1136/bmjopen-2018-024537)). Solicited assessment yielding higher reported rates is also prior-known (Wernicke et al. 2005; Rief et al. 2009), as is nonsystematic reporting in specific drug areas (Mayo-Wilson MUDS, 2019). Registry-versus-publication AE completeness/concordance has been audited repeatedly. The structured field has been used analytically in disease slices (e.g. a GLP-1 ocular AE abstract, JCTS 2026: 51 systematic / 10 non-systematic / 3 unclassified of 64). The closest registry-field explainer is a December 2026 piece with a 40-record slice, explicitly not a census ([Wutio, 2026-12-27](https://wutio.com/journal/adverse-event-collection-systematic-or-not)). No registry-wide census of the structured `assessmentType` field — prevalence with a typed denominator and no-row separation, era pattern, sponsor/phase stratification — was found in search-bounded checking on 2026-12-30 (English-language web search; not a systematic database search). No priority or first claim is made.

## AI use

This record was produced with AI assistance: AI systems wrote and ran the census code, drafted the text, and performed the independent re-run, protocol hand-validation, claims audit, novelty search, and adversarial review recorded in `CHANGELOG.md`. Numbers are verified by the shipped reproduce script against the public registry, not by AI assertion. Status is Preliminary and not peer reviewed.

## Reproduce

`./reproduce.sh` (or `bash reproduce.sh`) re-downloads from the ClinicalTrials.gov API v2 into scratch outside the package tree (the scratch path is printed), regenerates both aggregate files and the figure there, and compares the headline values with the snapshot, printing MATCH or DRIFT per value (the registry grows daily, so DRIFT over time is expected and is not an error). `REPRODUCE_STATUS=FULL` means the full re-download and comparison completed; it does not mean values matched. Expect roughly 15–25 minutes and a few hundred MB of scratch. Python 3.9+ standard library only; no third-party packages (`requirements.txt`).

## Data and licenses

Aggregates only; no participant-level data. A small number of public NCT identifiers appear in `results/aggregates.json` as hand-check examples; these are public registry identifiers, not participant data. Source: ClinicalTrials.gov (registry content remains under its [terms](https://clinicaltrials.gov/about-site/terms-conditions); attribution required, not relicensed here). Code MIT (`LICENSE-MIT`); authored text, figures, and aggregate results CC BY 4.0 (`LICENSE-CC-BY-4.0`).

## How to cite

Patil T. A quarter of typed ClinicalTrials.gov interventional trials with results posted 2018–2024 label every typed AE row non-systematic (Preliminary record, AI-assisted, not peer reviewed). Biology Research Records, 2026-12-30. https://github.com/TanmayPatil-1/biology-research-records — cite the version/commit you read; no DOI assigned.

## Pending gates

Condition/oncology sensitivity and a larger protocol hand-validation remain open. Independent re-run, n=100 protocol hand-validation, claims audit, and adversarial review are recorded in `CHANGELOG.md`. Status stays Preliminary until the remaining gates close.

[← All records](../README.md)
