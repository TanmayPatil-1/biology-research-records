# The missing middle, with a cancellation caveat: NHANES tinnitus (AUQ191) age-band flip — Preliminary

[Back to Biology Research Records — index of all records and their status labels](../README.md)

> **Status: Preliminary.** Research record / working analysis,
> 2026-12-30. **Not peer-reviewed. Not clinical guidance.**
> Census (expanded, second-coded): **naive handling in 17 of 18
> retrieved classifiable papers (94.4%)**, 2 unclassifiable excluded
> (unstated is not misuse); on a broader detailed-hearing
> denominator, **17 of 23 (73.9%)**. Retrieved-set share, not a
> whole-literature prevalence. Do not quote the
> census share, the +7.11-point "trend", or any pooled prevalence
> without the cancellation caveat below — it is inseparable from the
> numbers.
>
> **Preliminary vs Settled:** in this collection, *Settled* means a
> record has passed an independent re-run from source data, an audit
> of its written claims against its results files, any record-specific
> gates, and a logged promotion. **Settled is not peer review**, and
> neither label is peer review. This record is Preliminary, not
> Settled. Status does not transfer through citation or linking.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's.
See the [AI-use disclosure](#ai-use-disclosure).
This record makes no first, discovery, or priority claim: the
age-target fact is in the NCHS codebooks and prior hearing literature;
what is added here is the uptake census and the
cancellation-corrected magnitude.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) · [Claim](#claim) ·
[Literature census](#literature-census) · [Methods](#methods) ·
[Limitations](#limitations-read-before-citing) · [Glossary](#glossary) ·
[Reproduction](#reproduction) · [AI-use disclosure](#ai-use-disclosure) ·
[How to cite](#how-to-cite) · [License](#license)

## In plain language

NHANES is a large U.S. health survey. It asked detailed hearing
questions, including tinnitus (variable **AUQ191**: ringing, roaring,
or buzzing in the ears for at least 5 minutes in the past 12 months),
to people aged **20–69** in 2011–12 and 2015–16 — then, in 2017–18,
only to people aged **16–19 and 70 or older**. Nobody aged 20–69 was
asked in 2017–18. (Earlier cycles flipped too: 2005–06 and 2009–10
asked ages 12–19 and 70+.)

So a paper that pools cycles across that flip and calls the result
"adults aged 20+" is splicing together two different age bands: the
20–69 part comes only from the earlier cycles and the 70+ part only
from 2017–18. Comparing cycles directly is worse: tinnitus reads
15.95% in 2015–16 (actually ages 20–69) and 23.06% in 2017–18
(actually ages 70+) — an apparent **+7.11 percentage-point rise that
is purely who was asked**, not a trend. There is no common adult age
band across the flip.

One important caveat, found by attacking our own claim: the pooled
2015–18 "20+" prevalence level (16.93%) is **barely biased, by
cancellation** — missing the high-prevalence 70+ group in 2015–16
understates it, missing 20–69 in 2017–18 overstates it, and the two
roughly cancel (pooled weighted 70+ share 13.8% vs a population
13.0–13.7%; pooled mean age 48.2 vs a population 47.9–48.3). So
"the pooled 17% adult prevalence is an artifact" would overclaim.
What is genuinely broken: cycle-to-cycle trends, age-subgroup
estimates from pooled data (pooled ages 20–59 are 2015–16 only; 70+
is 2017–18 only; "60+" mixes 60–69 from one cycle with 70+ from
another), unbalanced multi-cycle pools (e.g. 2005–2018, where
old-only cycles accumulate), and associations confounded by
age/cycle. Adjusting for age can reduce association bias; it does
not repair a prevalence or trend denominator.

We checked how published papers handled this (census below): every
classifiable paper that analysed tinnitus across the flip pooled
naively — including pooled prevalence claims of 17.3% and 17.2%
(2015–2018, "≥20"), 17.69% (2005–2018, "≥20", with the age targets
stated in-paper and then pooled anyway), and 16.5% (2005–2020, "≥16").

Usable approaches: report band-specific estimates by cycle (20–69
pre-2017; 70+ in 2017–18 / 2017–March 2020; 16–19 separately);
restrict pooled analyses to a common band (70+ across 2005–06 /
2009–10 / 2017–18, or 20–69 across 2011–12 / 2015–16); or use AUQ054
general hearing (age 1+, stable routing) for all-age self-report.
Never present a cross-flip pool as a general adult prevalence or a
period trend without stating the band composition.

## Key numbers

Design-based standard errors (SEs), Taylor linearisation
(strata SDMVSTRA, PSU SDMVPSU, interview weight WTINT2YR; pooled
weights halved, strata made cycle-unique). Aggregates only; full
table in [`results/aggregates.csv`](results/aggregates.csv),
machine-readable summary in [`results/results.json`](results/results.json).

| Cycle | Who was asked / spliced | Respondents (AUQ191 yes/no) | Mean age (SE) | Tinnitus % (SE, points) |
|---|---|---:|---:|---:|
| 2011–12 | Age 20–69 (100%) | 4,673 | 43.4 (0.67) | 16.55 (0.96) |
| 2015–16 | Age 20–69 (100%) | 4,766 | 43.7 (0.43) | 15.95 (0.98) |
| 2017–18 | Age 16–19 + 70+; 0.0% age 20–69 | 1,634 | 55.8 (1.26) | 17.97 (1.24) |
| 2017–18 | Age 16–19 only | 590 | — | 8.26 (1.35) |
| 2017–18 | Age 70+ only | 1,044 | — | 23.06 (1.68) |
| 2015–18 pooled (naive) | "≥20" splice: 20–69 from 2015–16 + 70+ from 2017–18 | 5,810 | 48.2 (0.44) | 16.93 (0.85; 95% CI 15.26–18.61) |

- **Fake trend:** 15.95% (2015–16, actually 20–69) → 23.06%
  (2017–18, actually 70+) = **+7.11 points**, pure splice.
- **Cancellation caveat:** pooled weighted 70+ share 13.8% vs
  population 13.0–13.7%; pooled mean age 48.2 vs population ≥20 mean
  47.9–48.3. The equal two-cycle pooled *level* is barely biased;
  trends, subgroups, unbalanced pools, and confounded associations
  are the broken quantities.
- 2015–16 n=4,766 / 15.95% corrects an earlier internal count
  (n=4,628 / 16.2%) on fresh download.
- **Census:** primary classifiable n=18, naive 17/18 (94.4% of
  retrieved classifiable), harmonised 1, unclassifiable 2;
  broad denominator 17/23 (73.9%).

## Figure

![Preliminary bar chart, not peer-reviewed. Tinnitus (AUQ191) percent among respondents, by NHANES cycle and age band actually asked: 16.55 percent in 2011-12 age 20-69, 15.95 percent in 2015-16 age 20-69, 8.26 percent in 2017-18 age 16-19, 23.06 percent in 2017-18 age 70 and older, and 16.93 percent for the naive pooled 2015-18 age 20-and-older splice (20-69 from 2015-16 plus 70+ from 2017-18). Nobody age 20-69 was asked in 2017-18, so comparing 15.95 to 23.06 percent (+7.11 percentage points) is a splice artifact, not a trend. The pooled level is barely biased by cancellation; trends and age subgroups are the broken quantities.](figures/fig1_auq191-tinnitus-age-band-flip.svg)

Figure 1. Tinnitus % by who was asked. The same alt text is in
[`figures/fig1_alt-text.txt`](figures/fig1_alt-text.txt) and embedded
in the SVG for screen readers. This chart is not a trend.

## Claim

Cross-flip pooling of AUQ191 as a general adult ("≥20" / "≥16" /
"≥18") quantity splices disjoint age bands. It manufactures cycle
trends (+7.11 points), makes pooled age subgroups single-cycle
quantities in disguise, and confounds age with cycle in
associations; the equal two-cycle pooled prevalence level happens
to be barely biased by cancellation, which does not rescue the
other quantities. In a purposive census, naive handling was
17/18 retrieved classifiable papers (17/23 on a broad denominator).

## Literature census

EuropePMC full-text phrase queries (NHANES + tinnitus with spanning
ranges such as "2015-2018", "2005-2018", "2005-2020", plus
harmonised-seeking queries such as "70 years and older", "20-69")
with abstract coding, 2026-12-30. Per-paper codes, PMIDs/PMCIDs:
[`results/census.csv`](results/census.csv).

Primary set = tinnitus analysed (outcome/exposure/mediator), cycles
spanning both age-target regimes, age claim broader than the common
band. An expanded second-coded census (EuropePMC TITLE_ABS
tinnitus AND NHANES, 102 unique screened) added 2 naive, 1
harmonised (Chamoun et al., restricted >69,
https://pubmed.ncbi.nlm.nih.gov/41159727/), and 1 unclassifiable
paper. **Classifiable n=18, naive 17/18 (94.4% of retrieved
classifiable), harmonised 1, unclassifiable 2** (unstated ≠ misuse,
excluded from the share). Broad denominator, adding 5 harmonised
detailed-hearing exemplars: **naive 17/23 (73.9%)**. Sensitivities:
excluding 2 vague/unstated-age naive papers → 15/16 (93.8%).
Search-phrase bias is real — harmonised papers that never state a
spanning range can be missed — hence the broad denominator. This
census describes this retrieved sample, not the whole literature.
The +7.11-point trend is a hypothetical splice, not an observed
trend claim in the census.

## Methods

Recompute: AUQ191 ∈ {yes, no} respondents in 2011–12, 2015–16,
2017–18 public files; Taylor-linearised SEs as above; naive pooled
2015–18 ≥20 with weights halved. Sources in
[`DATA_PROVENANCE.md`](DATA_PROVENANCE.md).

## Limitations (read before citing)

- Preliminary, not peer-reviewed, not clinical guidance.
- The pooled prevalence *level* is barely biased by cancellation;
  do not cite this record as showing pooled ~17% prevalence is
  wrong. Trends/subgroups/unbalanced pools/associations are the
  claim.
- Census is purposive and search-bounded; phrase search can miss
  harmonised papers. Unstated ≠ misuse.
- Aggregates only; no participant-level data retained or shared.
- Adjacent record `audiometry-retest-capture` covers exam/retest
  capture; this record is the AUQ191 questionnaire denominator —
  distinct estimands.
- The age-target change itself is CDC-documented: the AUQ_J
  codebook warns the age range changed for 2017-2018
  (https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/AUQ_J.htm);
  novelty here is the uptake census + cancellation quantification.
- Mean ages use RIDAGEYR topcoded at 80.

## Glossary

- **AUQ191** — NHANES tinnitus item (ringing/roaring/buzzing ≥5 min,
  past 12 months). **AUQ054** — general hearing self-report, age 1+.
- **Naive (census code)** — pooled/trended across the age-band flip
  with an age claim broader than the common band, no band
  restriction/stratification. **Harmonised** — common-band
  restriction or explicit band split. **Unclassifiable** — cycles or
  age claim unstated.
- **Splice** — combining disjoint age bands from different cycles
  as if one population. **Cancellation** — offsetting biases making
  a pooled level near-right for the wrong reason.

## Reproduction

One command, from this directory:

```bash
bash reproduce.sh
```

Downloads the public CDC NHANES files to a temporary folder
(deleted on exit), prints the design-based aggregates, regenerates
Figure 1, and asserts the headline values. Requires Python 3 with
pandas and numpy ([`requirements.txt`](requirements.txt)); figure
and headline checks use only the standard library. The literature
census is manual coding and is not rerun by the script.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil), 2026-12-30: candidate generation, census coding,
analysis code, figure, and drafting were AI-assisted; responsibility
is Tanmay Patil's. See [`AI-DISCLOSURE.md`](AI-DISCLOSURE.md).

## How to cite

Patil, T. (2026). *The missing middle, with a cancellation caveat:
NHANES tinnitus (AUQ191) age-band flip* (Preliminary research
record, 2026-12-30). Biology Research Records. Cite NHANES/NCHS
for the underlying data. Status at citation time should be stated;
Preliminary is not peer review.

## License

Text, figure, and census/aggregate tables: CC BY 4.0
([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)). Code: MIT
([`LICENSE-MIT`](LICENSE-MIT)). NHANES public-use data are
CDC/NCHS public domain; cite NCHS.
