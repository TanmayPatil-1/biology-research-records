# 9 of 16 codable papers/reports trending NHANES depression across the 2021 interview-mode change never mention the mode change (9 of 12 classifiable; the two top outlets acknowledge it only in Methods/supplement), and none adjust for it; screen-positive prevalence (PHQ-9 ≥ 10, age 18+) was 8.54% in 2017–Mar 2020 and 12.64% in Aug 2021–Aug 2023 — Preliminary

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, 2026-12-30.
Not peer-reviewed. Not clinical guidance.

> **Read this first — what this record cannot tell you.**
> In 2021 NHANES changed *how* it asks the depression questions
> (an interviewer used to ask them out loud; now people answer privately
> on a computer) at the same time as the COVID-19 pandemic period,
> a large drop in survey response rates, and a change in which languages
> were eligible. These changes all happened together, so **no analysis
> of these data can separate them**. Nothing in this record shows that
> the mode change caused the rise in reported symptoms, and nothing
> shows that the pandemic caused it either. Anyone who quotes a single
> cause for the jump is going beyond what the data can support.
> That inseparability — statisticians call it *non-identification* —
> is the point of this record, not a footnote to it.

**Settled ≠ peer review.** In this repository, "Settled" is an internal
label meaning a record passed the checks its package names (such as an
independent re-run). It is not journal peer review, and neither
Preliminary nor Settled records here are peer-reviewed.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's.
This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.

**Contents:** In plain language · Key numbers · Claim · Headline results ·
Supporting checks · Methods · Limitations · Words used · Prior work ·
Reproduction · AI-use disclosure · How to cite · License

## In plain language

NHANES is a large US health survey. Its depression screener is the
**PHQ-9**: nine questions about symptoms in the past two weeks
(sleep, appetite, mood, and so on), each scored 0–3. A total score of
10 or more is the usual "screen-positive" cutoff. A screen is not a
diagnosis.

Through the 2017–Mar 2020 cycle, a trained interviewer asked these
questions out loud (**CAPI**, computer-assisted personal interview).
In the Aug 2021–Aug 2023 cycle, people answered the same questions
privately on a computer with audio (**ACASI**, audio computer-assisted
self-interview). People may answer sensitive questions — including the
item about thoughts of self-harm — differently when no interviewer is
listening. But the mode change also coincided with the pandemic period,
much lower response rates, and a change to read-English/Spanish eligibility with no interpreter, so
the effects cannot be separated (see the box at the top).

We checked how the published literature handled this. In a census of
**16 codable papers and reports** that trend NHANES depression
prevalence across the break, **9 of 16 (56.3%) never mention the mode
change at all** in their full text, **3 mention it but make no
adjustment**, **0 adjust or harmonise for it**, and **4 could only be
checked from their abstracts**, so they are not counted either way
(unstated is not misuse). Among the 12 items whose full text could be
classified, 9 of 12 (75.0%) trend across the break without mentioning
the mode change. The two most prominent items — the national
statistics agency's data brief and a JAMA Internal Medicine paper —
acknowledge the mode change only in Methods or a supplement, then
headline the cross-break trend unadjusted: acknowledgement without
adjustment at the top, silence elsewhere. This is a targeted census
of trend-presenting items, not a field-wide rate.

We also recomputed the headline prevalence ourselves from the public
data. The screen-positive share for adults (age 18+) was **8.54%** in
2017–Mar 2020 and **12.64%** in Aug 2021–Aug 2023 — a jump of
**+4.10 percentage points** across the break, after a prior step of
+1.11 percentage points. That jump is real as a *reported* number.
What produced it — real symptom change, the private answering mode,
who chose to respond, language eligibility, or a mix — cannot be
identified from these data. Papers that present the jump as a pure
pandemic effect, or a pure real-world trend, without naming the mode
change are omitting a competing explanation that cannot be ruled out.

![Figure 1, two panels, Preliminary and not peer-reviewed. Panel A is a line chart of the weighted percentage of adults scoring 10 or more on the PHQ-9 depression screener in four NHANES cycles, with standard-error whiskers. Age 18 and over: 7.4% in 2015-16, 8.5% in 2017-18, 8.5% in 2017 to March 2020, then 12.6% in August 2021 to August 2023. Age 20 to 39: 7.8%, 9.0%, 9.1%, then 16.6%. A dashed line and shaded band between the last two cycles mark the change from interviewer-asked questions (CAPI) to private computer answering (ACASI); the jump across that line cannot be attributed to the mode change, the pandemic, response-rate change, or language eligibility separately. Panel B is a horizontal bar chart of how 16 codable papers and reports trending depression across the break handled the mode change: 9 of 16 trended across it with the mode never mentioned, 3 of 16 mentioned the mode but made no adjustment, 0 of 16 adjusted or harmonised for it, and 4 of 16 could only be checked from abstracts and are not yet classifiable.](figures/fig1_dpq-mode-break-uptake.png)

*Figure 1 (Preliminary, not peer-reviewed).* Panel A: PHQ-9 ≥ 10,
survey-weighted, Taylor-linearised standard errors (SEs). Panel B:
uptake-census coding (manual; see Methods). Every value in the figure
is also in the tables below and in `results/`; the figure is never the
only source of a number. The same alt text is in
`figures/fig1_alt-text.txt`.

## Key numbers

How the literature handled the mode change (census of 16 codable items):

| Handling of mode change | Count | Share |
| --- | ---: | ---: |
| Never mentioned (naive-unstated, full text verified) | 9 | 56.3% of 16 codable |
| Mentioned, no adjustment (acknowledged-only) | 3 | 18.8% of 16 codable |
| Adjusted / harmonised for mode | 0 | — |
| Abstract only, not yet classifiable (unstated-provisional) | 4 | not counted as misuse |
| **Naive among full-text classifiable (9 of 12)** | **9/12** | **75.0%** |

Screen-positive prevalence we recomputed (PHQ-9 ≥ 10, weighted):

| Group | 2017–Mar 2020 (CAPI) | Aug 2021–Aug 2023 (ACASI) | Change |
| --- | ---: | ---: | ---: |
| Age 18+ | 8.54% (SE 0.48, n=8,276) | 12.64% (SE 0.78, n=5,455) | +4.10 pp |
| Age 20–39 | 9.10% (SE 0.93, n=2,406) | 16.56% (SE 1.77, n=1,338) | +7.47 pp |
| Age 60+ | 7.46% (SE 0.78, n=2,860) | 8.73% (SE 0.79, n=2,394) | +1.27 pp |
| Self-harm item > 0, age 18+ | 3.30% (SE 0.20, n=8,296) | 5.29% (SE 0.52, n=5,501) | +1.99 pp |

pp = percentage points. Complete PHQ-9 response among adults in the
DPQ file fell from 92.3% to 86.1% across the break. Full table:
`results/dpq-mode-break-uptake_results.csv`. Per-item census coding:
`results/uptake_census.csv`.

## Claim

Among 16 codable papers/reports trending NHANES PHQ-9 depression
prevalence across the CAPI (through 2017–Mar 2020) to ACASI
(Aug 2021–Aug 2023) mode break, 9 are verified naive-unstated in full
text (56.3% of codable — the headline floor; 75.0% of the 12
full-text classifiable items; 2 of 4 classifiable primary items),
3 are acknowledged-only, 0 harmonise or adjust for mode, and 4 are
unstated-provisional from abstracts only and are not counted as naive.
The two acknowledged primary items bury it: Brody & Hughes 2025
(NCHS Data Brief 527) names the mode change in Methods but headlines
an 8.2% → 13.1% trend (age 12+) with no adjustment or
non-identification caveat, and its companion pressroom release drops
the mode entirely; Inoue et al. 2025 (JAMA Internal Medicine)
acknowledges the mode change only in supplement eMethods, dismisses
it via a concordance claim, and headlines an adjusted +3.5 pp
increase "during the pandemic" unadjusted for mode. Even if all
4 provisional items resolved as correct handling, naive would remain
9/16 = 56.3%, above the pre-stated one-third gate; correct handling
cannot reach 90%. Census independently second-coded 2026-12-30
(agreement 13/16 exact; P2, S2, S3 recoded — see census file). Independent recomputation matches the published headline cells:
PHQ-9 ≥ 10 at age 18+ was 8.54% (SE 0.48) in 2017–Mar 2020 and 12.64%
(SE 0.78) in Aug 2021–Aug 2023.

This is a claim about *reporting practice* plus a recomputation. It is
not a claim about why reported prevalence rose: mode, pandemic period,
response-rate collapse, and language eligibility are perfectly
confounded, so no causal mode effect and no causal pandemic effect is
identified or claimed.

## Headline results

Survey-weighted (MEC weights; WTMECPRP for 2017–Mar 2020, WTMEC2YR
otherwise), Taylor-linearised SEs over SDMVSTRA strata and SDMVPSU.
Denominator: adults with a complete PHQ-9 (all 9 items scored 0–3),
except item rows, which use adults answering that item.

| Estimand | 2015–16 | 2017–18 | 2017–Mar 2020 | 2021–23 |
| --- | ---: | ---: | ---: | ---: |
| PHQ ≥ 10, age 18+ | 7.42% (0.46) | 8.53% (0.52) | 8.54% (0.48) | 12.64% (0.78) |
| PHQ ≥ 10, age 20–39 | 7.79% (0.70) | 8.97% (0.97) | 9.10% (0.93) | 16.56% (1.77) |
| PHQ ≥ 10, age 60+ | 6.86% (0.94) | 7.86% (1.01) | 7.46% (0.78) | 8.73% (0.79) |
| DPQ090 > 0 (self-harm item), 18+ | 3.36% (0.47) | 3.41% (0.27) | 3.30% (0.20) | 5.29% (0.52) |

SEs in parentheses. Sample sizes and further items (sleep DPQ030,
fatigue DPQ040, interest DPQ010, mood DPQ020) are in
`results/dpq-mode-break-uptake_results.csv`. Note 2017–18 is contained
in the 2017–Mar 2020 prepandemic file; the two columns overlap and are
shown for continuity, not as independent steps.

## Supporting checks

- **The jump is largest where privacy plausibly matters most, and in
  the young.** Age 20–39 rose 9.10% → 16.56% across the break, vs
  7.46% → 8.73% at age 60+. The self-harm item (DPQ090 > 0) rose
  3.30% → 5.29%. Sleep (DPQ030 > 0) rose 40.45% → 48.63% and fatigue
  (DPQ040 > 0) 51.48% → 57.95%. These patterns are *consistent with*
  a mode contribution and equally consistent with real change hitting
  the young hardest; they do not identify either.
- **Completion fell across the break:** complete PHQ-9 among adults in
  the DPQ file went from 92.3% (2017–Mar 2020) to 86.1% (2021–23), so
  the denominator itself changed behaviour at the same time.
- **Census robustness:** naive is 75.0% of classifiable items,
  70% excluding the PHQ-2 item (S7) and pressroom report (R1), and
  56.3% of all codable items even in the worst case for the
  4 provisional items. Abstract-only items are never counted as
  naive: "unstated" in an abstract is not evidence of misuse.
  Pooling with a cycle covariate for association estimands is not
  coded naive; the census covers trend-presenting items only, so
  correct-by-avoidance papers are outside the frame by design.
- **Acknowledgement without adjustment at the top.** NCHS Data
  Brief 527 names the mode change in Methods, then reports the
  8.2% → 13.1% increase with trend tests across the break and no
  adjustment or non-identification caveat; the pressroom release
  ("increased 60% in the past decade") does not mention mode at all.
  Inoue et al. 2025 acknowledges mode only in supplement eMethods.
- **Recomputation match:** a fresh-download recomputation reproduced
  every headline cell above exactly at reported rounding, and an
  independent spot-check matched age 18+ exactly
  (8.5408%, SE 0.4782, n=8,276 → 12.6370%, SE 0.7831, n=5,455).

## Methods

**Prevalence recomputation.** NHANES public files `DPQ_I`/`DEMO_I`
(2015–16), `DPQ_J`/`DEMO_J` (2017–18), `P_DPQ`/`P_DEMO`
(2017–Mar 2020 prepandemic), and `DPQ_L`/`DEMO_L` (Aug 2021–Aug 2023)
from CDC (https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/), downloaded
fresh to scratch at reproduction time; no participant-level data are
redistributed or included in this package — aggregates only.
Mode per codebooks: CAPI (interviewer-administered, in the MEC
interview) through 2017–Mar 2020; ACASI (private audio computer) in
2021–23, eligible only for participants able to read English or
Spanish, with no interpreter (pre-break DPQ was already
English/Spanish and proxy-ineligible; 2021–23 adds the reading
requirement and removes interpreter use). PHQ-9 items DPQ010–DPQ090 scored
0–3 (other codes treated as missing); complete-case sum; cutoff ≥ 10.
Weights: WTMEC2YR, except WTMECPRP for the prepandemic file.
SEs: Taylor linearisation over SDMVSTRA/SDMVPSU on each domain subset.

**Uptake census (manual, not rerun by `reproduce.sh`).** Codable =
a paper/report that trends NHANES PHQ-based depression prevalence (or a
PHQ-2 variant, flagged) across the break, i.e. compares a pre-2021
cycle with Aug 2021–Aug 2023. Each item was coded from its full text
where retrievable for: *naive-unstated* (trends across the break, mode
change never mentioned), *acknowledged-only* (mode mentioned, no
adjustment/caveat in the headline claim), *harmonised* (adjusts for or
otherwise handles mode), or *unstated-provisional* (abstract only —
explicitly not counted as naive). One item (S1) describes ACASI as if
it applied uniformly across periods and is coded
naive-unstated-misdescribed. Per-item citations, DOIs/URLs, trend
claims, evidence snippets, and second-coder check notes are in
`results/uptake_census.csv`. This is a codable sample from a bounded
search, not a systematic review or a field-wide rate.

## Limitations

These limitations are inseparable from the headline; quote them with it.

- **Non-identification (the central limit).** Mode, COVID period,
  response-rate collapse, and read-English/Spanish eligibility changed
  together. The +4.10 pp jump cannot be decomposed among them with
  these data. This record identifies a reporting gap, not a cause.
- **Preliminary; 4 items still abstract-only.** The census was
  independently second-coded 2026-12-30 including supplements
  (agreement 13/16; three recodes applied). 4 of 16 items remain
  abstract-only (publisher access blocked); they are never counted
  as naive, and the codable-floor headline (9/16) already assumes
  the worst case for them. Full-text resolution is owed before
  Settled; it cannot overturn the one-third gate.
- **Census frame is bounded.** 16 codable items from a targeted,
  search-bounded frame of trend-presenting papers/reports (a
  convenience census, not a systematic review); shares describe
  this sample, not all NHANES depression literature, and papers
  that correctly avoided cross-break trends are excluded by design.
  One secondary item's subgroup percentages are as reported by its
  authors and were not independently verified.
- **Screen, not diagnosis.** PHQ-9 ≥ 10 is a screening cutoff.
  Nothing here estimates diagnosed depression prevalence, and no
  individual is classified.
- **Domain-SE approximation.** SEs are computed on domain subsets
  rather than by full-design domain estimation; singleton-PSU strata
  contribute zero. Headline jumps are large relative to their SEs, so
  inference about the *reported* change is not sensitive to this.
- **Overlapping columns.** 2017–18 is a subset of 2017–Mar 2020;
  do not treat them as independent observations or pool them.

## Words used

- **NHANES** — National Health and Nutrition Examination Survey, a
  recurring US population health survey run by NCHS/CDC.
- **PHQ-9 / DPQ** — the 9-item Patient Health Questionnaire depression
  screener; DPQ is its NHANES variable prefix. Score 0–27; ≥ 10 is
  "screen-positive", not a diagnosis.
- **CAPI** — computer-assisted personal interview: a trained
  interviewer asks the questions out loud and records answers.
- **ACASI** — audio computer-assisted self-interview: the respondent
  hears/reads questions privately on a computer and answers alone.
- **Mode break** — a change in how questions are administered between
  survey cycles, which can change answers even if nothing else changes.
- **Non-identification** — when several possible causes change at
  exactly the same time, so the data cannot separate their effects.
- **Naive-unstated / acknowledged-only / harmonised /
  unstated-provisional** — the census codes defined in Methods.
- **pp** — percentage points (the arithmetic difference of two
  percentages; 8.54% → 12.64% is +4.10 pp, not +4.10%).
- **SE** — standard error: how much an estimate would be expected to
  vary from sampling alone. Smaller is more precise.
- **Preliminary / Settled** — this repository's internal status
  labels. Settled ≠ peer review (see the top of this record).

## Prior work

- The mode change itself is documented by NCHS: the 2017–Mar 2020
  DPQ codebook states questions were asked by trained interviewers
  using CAPI; the 2021–23 DPQ codebook states ACASI with
  English/Spanish reading eligibility and no proxy/interpreter
  (https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_DPQ.htm
  and
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/DPQ_L.htm).
- Brody & Hughes 2025, NCHS Data Brief 527 (doi:10.15620/cdc/174579),
  is the acknowledged-only item: it names the mode change in Methods
  and still headlines the cross-break trend. Its pressroom companion
  (2025-04-16) omits mode entirely. Both are census rows (P1, R1),
  credited here, not claimed.
- Inoue et al. 2025 (JAMA Internal Medicine) is acknowledged-only
  (supplement eMethods; main text attributes the rise to the
  pandemic period). Harel et al. 2024's PHQ-9 mode-DIF meta-analysis
  found total scores roughly unchanged by administration mode in
  other settings — evidence against a large pure mode effect, cited
  here as attacker evidence; it does not identify the NHANES jump,
  where mode, period, response, and eligibility changed together.
  Epstein et al. 2001 document higher disclosure under ACASI for
  sensitive items. No prior uptake census quantifying naive pooling
  across this break was found in bounded search (2026-12-30).
- The remaining census items are listed with DOIs/URLs in
  `results/uptake_census.csv`. Coding them is this record's
  contribution; their findings are theirs.
- No claim is made that the mode break or its non-identification is
  newly discovered; the contribution is the uptake census plus the
  recomputation, in one reproducible package.

## Reproduction

```
bash reproduce.sh
```

Downloads the 8 public CDC files to a temporary scratch folder
(deleted on exit), regenerates
`results/dpq-mode-break-uptake_results.csv` and Figure 1, asserts the
headline values (MATCH/MISMATCH, nonzero exit on mismatch), and prints
`REPRODUCE_STATUS=FULL` only if all of that passes. Requires bash,
curl, and python3 with pandas, numpy, and matplotlib. The uptake
census is manual coding disclosed above and is not rerun by the
script; every NHANES estimate in this README is regenerated.
Aggregates only: no participant-level data are in this package.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil): candidate generation, census coding, analysis code,
figure, and drafting were AI-assisted; responsibility for the work is
Tanmay Patil's. Fresh-download recomputation and an independent
spot-check of the headline cells and independent second coding of
the census (including supplements) were recorded 2026-12-30.
Full-text checks of the remaining 4 abstract-only items are still
owed; the record remains Preliminary pending that gate. Settled, if reached, would still not be peer
review.

## How to cite

Patil T. 9 of 16 codable papers/reports trending NHANES depression
across the 2021 interview-mode change never mention the mode change
(9 of 12 classifiable), and none adjust for it; screen-positive prevalence (PHQ-9 ≥ 10,
age 18+) was 8.54% in 2017–Mar 2020 and 12.64% in Aug 2021–Aug 2023 —
Preliminary. Biology Research Records, Preliminary record, 2026-12-30.
https://github.com/TanmayPatil-1/biology-research-records — cite the
version and commit you read. Not peer-reviewed; AI-assisted.

## License

Code: MIT (`LICENSE-MIT`). Notes, figures, and aggregate results:
CC BY 4.0 (`LICENSE-CC-BY-4.0`). NHANES data are public CDC data,
downloaded at reproduction time and not redistributed here.
