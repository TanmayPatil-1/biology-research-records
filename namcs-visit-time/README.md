# NAMCS 2019 visit time mixes two measurement regimes: heaped reports and smoothed imputations

[Back to Biology Research Records — index of all records and their status labels](../README.md)

New here? Start with the [plain-language summary](#plain-language-summary), then read the
caveats in full before quoting any number.

**Status: Preliminary** — research record / working analysis, December 30, 2026. Not
peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.

<a id="contents"></a>

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Key numbers](#key-numbers) · [Claim](#claim) ·
[Why it matters](#why-it-matters) · [Methods](#methods) ·
[Caveats](#caveats--read-first) · [Prior work](#prior-work) ·
[Pending gates](#pending-gates) · [Reproduce](#reproduce) ·
[How to cite](#how-to-cite) ·
[Data provenance](#data-provenance-and-redistribution) ·
[AI-use disclosure](#ai-use-disclosure) · [License](#license) ·
[Repository layout](#repository-layout)

## Plain-language summary

NAMCS is the National Ambulatory Medical Care Survey, a U.S. survey of
office-based physician visits. For each sampled visit it records time
spent with the physician (`TIMEMD`, in minutes). For about a third of
visits that time was not reported and was filled in by a statistical
model (imputed); a flag (`TIMEMDFL`) says which values are imputed.

Reported times heap on round numbers: almost all are multiples of
5 minutes, and over a third are exactly 15. Imputed times are smooth:
only about a fifth are multiples of 5. Any pooled "visit length"
distribution from this file therefore mixes two measurement regimes —
heaped human report and smoothed model output — in proportions set by
the imputation rate. This is a measurement audit, not an estimate of
true visit length.

**Words used below:** *heaping* = values piling up on round numbers;
*imputed* = filled in by a model when not reported; *PATWT-weighted* =
weighted by the survey weight so the sample represents U.S. visits;
*pp* = percentage points.

## Key numbers

NAMCS 2019, PATWT-weighted, visits with valid `TIMEMD` 1–240 minutes.
Sampled visits n=8,250; reported valid n=5,487; imputed n=2,646;
117 sampled visits (all reported, `TIMEMD`=0, no physician seen) are
excluded from the valid-time shares. Imputed share is 31.61% weighted
of visits with a reported/imputed flag (31.97% of valid-time visits;
2,646/8,250 = 32.07% unweighted). Machine-readable:
[`results/namcs_visit_time.csv`](results/namcs_visit_time.csv).

| Value source | n (valid) | Multiples of 5 | Exactly 15 min |
|---|---:|---:|---:|
| Reported | 5,487 | 97.48% | 35.06% |
| Model-imputed | 2,646 | 22.01% | 4.59% |

- ≤15 min: 43.52% reported vs 30.11% imputed (difference 13.41 pp).
- ≥30 min: 31.09% reported vs 23.12% imputed (difference 7.97 pp).
- PATWT-weighted mean: 23.63 min reported vs 22.96 min imputed;
  median 20 min in both regimes. Means are top-coded means
  (`TIMEMD` is top-coded at 90, "90 minutes or more").
- Pooled valid visits (n=8,133): exactly 15 min 25.32%, 20 min
  12.89%, 30 min 13.05%, multiples of 5 73.35%, weighted mean
  23.42 min; neighbours of 15 are 14 min 1.52% and 16 min 1.44%.
- Secondary: race imputed 27.1% weighted, ethnicity imputed 22.05%
  weighted (same file, same flag logic).

> **Do not quote this record as** an estimate of true visit length, a
> trend over time, or evidence about care quality. It is about how
> the published variable mixes report and imputation in 2019.

## Claim

> In NAMCS 2019 (PATWT-weighted; valid `TIMEMD` 1–240 min; reported
> n=5,487, imputed n=2,646, 117 zero-time visits excluded), reported
> time-with-physician heaps (97.48% multiples of 5 minutes, 35.06%
> exactly 15) while model-imputed time is smoothed (22.01% multiples
> of 5, 4.59% exactly 15). Threshold shares differ by regime:
> ≤15 min 43.52% vs 30.11% (13.41 pp) and ≥30 min 31.09% vs 23.12%
> (7.97 pp), while weighted means (23.63 vs 22.96 min) and medians
> (20 vs 20) are close. The pooled distribution mixes the two regimes;
> this is a measurement audit, not true visit length.

## Why it matters

Analyses that pool reported and imputed visit times — for example
shares of "short" or "long" visits — inherit a distribution whose
shape depends on the imputation rate, not only on care. Splitting by
`TIMEMDFL`, or reporting both regimes, is a one-line safeguard.

## Methods

Public-use NAMCS 2019 Stata file downloaded from CDC/NCHS
(`NAMCS2019-stata.zip`, SHA-256 verified at reproduction). Valid time
is `TIMEMD` 1–240; regime is `TIMEMDFL` (0 reported, 1 imputed).
Shares and means are PATWT-weighted; medians reported weighted and
unweighted (both 20). No design-based confidence intervals are
computed in this record. `code/reproduce.py` recomputes every number
above and checks 25/25 headline values.

## Caveats — read first

- Single year (2019); no multi-year replication yet.
- No design-based CIs; differences are descriptive.
- `TIMEMD` top-coded at 90 minutes; means are top-coded means.
- 117 zero-time/no-physician visits excluded from valid-time shares;
  imputed-share denominator stated wherever quoted.
- Imputation itself is documented and may be well calibrated for
  means; the finding is distributional shape, not that imputation is
  "wrong".

## Prior work

NAMCS documentation already reports model-based imputation of
time-with-physician (2018 documentation: model-based single sequential
regression, 31.2% imputed in 2018:
https://ftp.cdc.gov/pub/Health_Statistics/nchs/Dataset_Documentation/NAMCS/2018/doc2018-508.pdf;
2019 documentation landing page:
https://www.cdc.gov/nchs/namcs/documentation/about-the-data-2019.html).
Prior work notes self-reported visit length in face-time trends
(https://pmc.ncbi.nlm.nih.gov/articles/PMC9905461/) and over-reporting
vs direct observation (https://pubmed.ncbi.nlm.nih.gov/15076827/).
Novelty (search-bounded, 2026-12-30): searches for NAMCS TIMEMD
imputed heaping reported-vs-imputed distribution found the sources
above and did not find a prior quantification of the
reported-vs-imputed heaping contrast or its threshold-share effect.
That is a statement about those searches, not a priority claim.

## Pending gates

Multi-year replication, design-based CIs, and promotion decision.
Record remains Preliminary.

## Reproduce

`bash reproduce.sh` downloads the NAMCS 2019 public-use zip from
CDC/NCHS into scratch, recomputes all numbers, prints MATCH and
`REPRODUCE_STATUS=FULL`. Fixed 2019 file: exact match expected.

## How to cite

Patil, T. (2026). NAMCS 2019 visit time mixes two measurement
regimes: heaped reports and smoothed imputations. Biology Research
Records. Preliminary, not peer reviewed. AI-assisted.
https://github.com/TanmayPatil-1/biology-research-records/tree/main/namcs-visit-time

## Data provenance and redistribution

Source: CDC/NCHS NAMCS 2019 public-use file,
https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NAMCS/2019/NAMCS2019-stata.zip
No visit-level data are redistributed; aggregates only.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. Independent
re-run, claims/novelty audit, accessibility pass, and adversarial
quote-mine were completed before publication (2026-12-30) and fixes
applied. Not peer reviewed.

## License

Code: MIT (`LICENSE-MIT`). Notes and aggregates: CC BY 4.0
(`LICENSE-CC-BY-4.0`). Source data remain under their providers' terms
and are not relicensed here; no participant-level source data are
redistributed in this record.

## Repository layout

- `README.md` — this record.
- `code/reproduce.py` — downloads public source data to scratch and
  recomputes every headline number.
- `reproduce.sh` — one-command reproduction.
- `requirements.txt` — pinned dependencies (or standard-library note).
- `results/` — aggregate summary tables shipped with the record.
- `data/README.txt` — source-data pointer; no raw data shipped.
- `CHANGELOG.md` — checks logged at publication.
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0`, `.gitignore`.
