# How often are ClinicalTrials.gov results first posted with major QC comments?

**Status: Preliminary.** This record is AI-assisted and has not been peer
reviewed. It is not clinical guidance. A Preliminary status here says nothing
about any other record, and no status in this repository is a substitute for
peer review.

## Plain-language summary

When trial results are submitted to ClinicalTrials.gov, staff at the U.S.
National Library of Medicine (NLM) review the submitted record for
completeness and internal consistency. This is called **QC** (quality
control) review. If reviewers find major issues in the record, the results
can be posted publicly with those comments attached before the review is
finished. That event is called a **major comment posting**, shortened here
to **MCP**. A record posted this way is later replaced by the version that
concludes QC review.

This record asks how often that happens for submissions that look like
**applicable clinical trials** — the trials U.S. law requires to report
results. The registry does not publish NLM's own legal determination for
each trial, so this record reconstructs an **ACT-like** cohort from public
fields (see Methods). "ACT-like" always means that reconstruction, never an
NLM determination.

The major-comment posting procedure itself is gated: NLM applies it to
applicable clinical trials that started on or after 18 January 2017 and
whose results were first submitted from January 2020. The headline cohort
here is therefore **MCP-procedure-eligible ACT-like submissions**
(ACT-like reconstruction, study start on or after 2017-01-18, first
results submitted 2020–2023). Among those whose QC review had concluded
by the snapshot date, **5,820 of 7,881 (73.85%) were first posted publicly
with major QC comments** before QC concluded. In other words, posting
with major comments attached is the usual path, not the exception.
Including submissions still pending at the snapshot, the share is 74.87%
(proxy-based; a lower bound on the eventual share if the pending
denominator is complete — see Methods).

The share rose by submission year, from 65.85% (2020) to 78.26% (2023);
2020 was the procedure's first year (first quarter 58.30%, April–December
67.79%). That rise is descriptive only: this record does not identify
its cause, and it should not be read as evidence about any change in
sponsor behaviour, reviewer behaviour, or trial conduct.

Among QC-concluded records posted with major comments, the
public-with-comments state lasted a median of 49 days, measured until
the QC-concluded posting replaced them; including still-pending
major-comment records (371, right-censored at the snapshot), the cohort
median exceeds 49 days. That interval spans both sponsor correction time and NLM
review time, so it is not a measure of how long sponsors took to respond.

Major QC comments concern the submitted results record — for example,
unclear outcome measures or inconsistent units. They are not a verdict on
the quality or validity of the underlying trial, and this record makes no
claim about legal compliance by any sponsor.

## Key numbers

Cohort: MCP-procedure-eligible ACT-like submissions — interventional
trials, ACT-like reconstruction, study start on or after 2017-01-18,
first results submitted 2020–2023, QC review concluded by the snapshot
(registry snapshot 2026-12-29; fetched 2026-12-30).
Intervals are 95% Wilson score intervals.

| Measure | Count | Share |
|---|---:|---:|
| First posted with major QC comments (MCP-procedure-eligible ACT-like, QC concluded) | 5,820 / 7,881 | 73.85% (72.87–74.81) |
| Same, including still-pending (proxy, lower bound — see Methods) | 6,191 / 8,269 | 74.87% |
| Submitted 2020 | 833 / 1,265 | 65.85% |
| Submitted 2021 | 1,302 / 1,868 | 69.70% |
| Submitted 2022 | 1,608 / 2,094 | 76.79% |
| Submitted 2023 | 2,077 / 2,654 | 78.26% |
| Industry lead sponsor (descriptive; see note below) | 2,795 / 4,070 | 68.67% |
| "Other" lead sponsor class (descriptive; see note below) | 2,833 / 3,547 | 79.87% |
| Broad proxy cohort, for traceability (see Methods) | 7,373 / 15,527 | 47.49% |

Timing, for ACT-like submissions first posted with major comments
(medians, in days):

| Interval | Median |
|---|---:|
| First submission → first posting with major comments | 26 |
| First posting with major comments → QC-concluded posting | 49 (75th percentile 105; 90th percentile 258) |
| First submission → QC-concluded posting, with major comments | 76 |
| First submission → QC-concluded posting, without major comments | 25 |

Checks that the major-comment field behaves as expected: in the mature
2020–2023 frame, only 1.21% (47/3,875) of submissions that were not
FDA-regulated were first posted with major comments; in the full frame,
only 0.58% (7/1,210) of submissions whose highest phase was Phase 1
were; and 0 of 1,390 trials starting on or after 2017-01-18 and first
submitted in 2017–2019 were, consistent with major-comment posting
beginning in 2020. A hand-check of 40 sampled records (20 with and 20
without major-comment posting) against individual registry records was
concordant for all 40. An independent rerun from fresh registry queries,
using separately written code, matched all 1,472 compared scalar result
cells exactly, as did the shipped reproduction script.

The industry and "other" sponsor-class shares above are descriptive,
composition-unadjusted registry classes, not a ranking of sponsors:
"other" is a heterogeneous residual class, the classes differ in trial
mix, and major comments concern the submitted record, not the trial.
The gap is concentrated in drug trials (industry 66.14% vs "other"
79.89%) and is small in device trials (78.65% vs 80.41%).

![Bar chart of the share of ACT-like results submissions first posted with major QC comments, by first submission year: 65.85% in 2020, 69.70% in 2021, 76.79% in 2022, and 78.26% in 2023. The overall share for 2020–2023 is 73.85% (5,820 of 7,881).](figures/fig1_era.png)

*Figure 1. Share of MCP-procedure-eligible ACT-like results submissions
first posted publicly
with major QC comments before QC review concluded, by year of first
results submission (QC-concluded submissions only; snapshot 2026-12-29).
The year-to-year rise is descriptive; its cause is not identified here.*

## Contents

- [What this does and does not show](#what-this-does-and-does-not-show)
- [Methods](#methods)
- [Limits](#limits)
- [Prior work](#prior-work)
- [Reproduction](#reproduction)
- [AI disclosure](#ai-disclosure)
- [How to cite](#how-to-cite)
- [Licenses](#licenses)
- [Files in this record](#files-in-this-record)

## What this does and does not show

This record does show:

- How often MCP-procedure-eligible ACT-like results submissions
  (2020–2023) were first posted publicly with major QC comments before
  QC review concluded: 73.85% of QC-concluded submissions, 74.87%
  including those still pending (proxy-based lower bound).
- How that share varied by submission year (65.85% in 2020 to 78.26% in
  2023); the 2020→2023 endpoint rise holds in every large stratum
  examined, though not monotonically year-to-year in each (for example,
  Phase 3 moved 70.98% in 2022 to 70.31% in 2023, and small
  sponsor-class cells such as NIH, 23–63 submissions per year, are
  non-monotone).
- How long QC-concluded records remained public with major comments
  before the QC-concluded posting: a median of 49 days (the full cohort
  median, including still-pending records, exceeds 49 days).

This record does not show:

- Anything about the quality, validity, or results of the underlying
  trials. Major comments are about the submitted record.
- Whether any sponsor complied or failed to comply with any legal or
  policy requirement. No compliance determination is made or implied.
- Why the share rose by submission year. Composition standardisation in
  audit checks did not explain the rise (changing trial mix alone
  accounts for about −0.13 to −0.24 percentage points of the
  +12.41-point rise), but the cause is unidentified.
- What the major comments said. Major-comment text was not fetched or
  analysed here, so no breakdown by comment type is claimed. (NLM posts
  only brief standard major comments publicly.)
- NLM's own applicable-clinical-trial determination for any trial. The
  ACT-like cohort is a reconstruction from public fields.

## Methods

Data come from the public ClinicalTrials.gov API v2 (snapshot
2026-12-29, fetched 2026-12-30). Only aggregate results are shipped; no
participant-level data are included.

**Major-comment posting.** A submission counts as first posted with major
QC comments when the registry field for the first major-comment posting
date (`firstMcpInfo.postDateStruct.date`, exposed as `FirstMCPPostDate`)
is present. The public-with-comments duration is that date to the
QC-concluded first posting date.

**ACT-like cohort.** Applicable clinical trials are defined in regulation
(42 CFR 11.22(b)), but two inputs to that definition — whether a trial
proceeds under an IND or IDE application — are not public registry
fields. The ACT-like reconstruction therefore requires, from public
fields, following 42 CFR 11.22(b): an interventional trial that is
either an FDA-regulated drug trial whose phase is not exclusively early
Phase 1 / Phase 1 (multi-phase trials count once, by highest phase;
missing phase passes), an FDA-regulated device trial whose primary
purpose is not device feasibility, or a pediatric postmarket
surveillance study; and that has a site in the U.S. or its territories
or a U.S.-export flag. A stricter variant that also restricts
intervention type gives identical counts (5,820 / 7,881). The
implemented reconstruction adds the export/territory, device-feasibility
and pediatric-surveillance branches to the tier described in
`PRESTATE.md`; the prestate-literal tier gives 74.51% instead of
73.85%.

**Headline cohort.** MCP-procedure-eligible ACT-like submissions:
interventional trials starting on or after 2017-01-18 whose first
results were submitted in 2020–2023, so that nearly all have had time
to conclude QC review. The headline share uses QC-concluded
submissions. Still-pending ACT-like submissions in this cohort (n=388)
have no public first-major-comment date; the 74.87% figure counts
371/388 whose record shows at least one major-comment release
(`mcpReleaseN > 0`) as first posted with comments — a proxy assumption,
not an observed date, and a lower bound on the eventual share if the
pending denominator is complete (withdrawn or unreleased submissions
are unobservable in public fields). In the all-years pending stock
(estimated first submission from 2020), that marker is present for
86.89% (1,651/1,900) of ACT-like submissions versus 1.29% (59/4,573)
of others, which supports the proxy reading.

**Procedure-eligibility sensitivity.** Trials that started before
2017-01-18 but reached primary completion on or after that date are
outside the major-comment posting procedure as NLM states it; in that
stratum only 2/1,671 (0.12%) show major-comment posting. Pooling that
procedure-ineligible stratum into the denominator would give
5,822/9,552 = 60.95% — a different, statutory-style estimand, not the
headline here. Quote 73.85% only with the MCP-procedure-eligible
cohort attached.

**Broad proxy cohort.** For traceability against an earlier, simpler
measurement, the table also reports a broad proxy: interventional
trials with results, first posted 2018–2024, first submitted 2020–2024,
starting on or after 2017-01-18 — 7,373 / 15,527 = 47.49%. This proxy
includes many trials outside the ACT-like reconstruction, which is why
its share is lower.

**Robustness.** All five alternative procedure-eligible denominator
variants computed in audit checks give 73.3–74.6%. A sensitivity for
the unobservable IND/IDE input along the no-U.S.-link route brackets
73.74–74.35%, containing the 73.85% headline; that bracket covers only
that route, not every reconstruction error. The analysis plan and its
stop criteria were written before the census ran (see `PRESTATE.md`);
the pre-stated kill/wound criteria were not triggered, the hand-check
was 40/40 concordant, and an independent rerun with separately written
code matched all 1,472 compared scalar cells exactly.

## Limits

- **ACT-like is not ACT.** IND/IDE status is unobservable, and the
  reconstruction reads current-record flags, so misclassification can
  run in either direction; its signed size is unknown. The
  73.74–74.35% sensitivity above covers only the no-U.S.-link route.
  Cite the cohort as MCP-procedure-eligible ACT-like, not as applicable
  clinical trials.
- **Current-record fields.** FDA-regulation flags, site countries, and
  phase are read from the record as it stood at the snapshot, not as
  they stood at submission.
- **Repeat cycles are not counted.** The registry field records the
  first major-comment posting; later comment cycles on the same
  submission cannot be counted from public fields.
- **The year rise is unexplained.** It is reported as a description,
  not attributed to sponsors, reviewers, policy, or trial mix.
- **Snapshot dependence.** Counts reflect the registry on 2026-12-29.
  Later corrections to records will move individual cells; a rerun
  against the live registry should be compared with that in mind.

## Prior work

Search-bounded (web search, 2026-12-30), no priority claim. No prior
census of this estimand — the MCP-procedure-eligible ACT-like
first-posted-with-major-comments share and its public-with-comments
duration — was found in those searches; that is a statement about the
searches, not proof of absence.

- Dobbins and colleagues (NLM, presented 2017) found major issues in
  67% (240/358) of initial results submissions from July–August 2015,
  before the January 2020 major-comment posting procedure existed.
  <https://cdn.clinicaltrials.gov/documents/publications/Characterizing_Major_Issues-508-compliant.pdf>
- Zarin and colleagues (NEJM, 2019) reported first-cycle QC success
  below 25% overall for May 2017–September 2018 (industry 31%,
  non-industry 17%). Tetteh and colleagues (Johns Hopkins, 2020) cite
  that figure in the context of a pre-submission checklist.
  <https://pmc.ncbi.nlm.nih.gov/articles/PMC8591666/>
  <https://pmc.ncbi.nlm.nih.gov/articles/PMC7655525/>
- Watanabe (Zenodo, November 2026, not peer reviewed) measured
  registry-wide time to QC-concluded posting and first-public-availability
  timing using the same first-posted-with-comments date field, but did
  not report this cohort's first-posted-with-major-comments share or
  its public-with-comments duration.
  <https://zenodo.org/records/24406040/preview/data_note.md?include_deleted=0>
- NLM's January 2020 procedure description states the eligibility gate
  used here (applicable clinical trial, start on or after 2017-01-18,
  first submission from 2020) and that only brief standard major
  comments are posted publicly.
  <https://cdn.clinicaltrials.gov/documents/webinars/Top_questions_updated_quality_control_508.pdf>

The 73.85% headline is consistent in magnitude with those earlier
signals, but measures a different event: the share of
MCP-procedure-eligible ACT-like submissions whose first public posting
carried major QC comments, in a defined cohort, from a dated snapshot.

## Reproduction

One command, from this directory:

```bash
./reproduce.sh
```

This fetches current data from the public ClinicalTrials.gov API v2 into
a scratch directory outside the record, runs the analysis and follow-up
scripts there, and prints where the fresh aggregates landed
(`aggregates.json`, `aggregates_followup.json`, and `strata.csv`, the
fresh counterpart of the frozen `results/tables.csv`; the hand-check
sample is also regenerated in scratch and is not shipped, to keep this
record aggregates-only). Compare them with the frozen results in
`results/summary.json` and `results/aggregates*.json` (the summary and
figure are frozen, not regenerated). Because the fetch is live and
registry records are edited over time, differences from the frozen
snapshot are expected drift, not failure. At the frozen snapshot, an
independent rerun and the shipped script both matched all 1,472
compared scalar cells exactly. The analysis
scripts use only the Python standard library; `requirements.txt` lists
matplotlib, needed only to regenerate the figure
(`code/make_figures.py`).

## AI disclosure

This record was produced with AI assistance, including the analysis code
and this text. It has not been peer reviewed, and its Preliminary status
is not a substitute for peer review. It is a descriptive measurement of
registry process data, not clinical guidance, and it should not be used
to judge any trial, sponsor, or treatment.

## How to cite

> Patil, T. (2026). *How often are ClinicalTrials.gov results first
> posted with major QC comments?* Preliminary record,
> `ctgov-major-qc-first-posting`, biology-research-records
> (github.com/TanmayPatil-1/biology-research-records). Registry snapshot
> 2026-12-29. AI-assisted; not peer reviewed.

When citing the headline, cite the cohort with it:
MCP-procedure-eligible ACT-like submissions (ACT-like reconstructed
from public fields, not an NLM determination; study start on or after
2017-01-18; first results submitted 2020–2023; QC-concluded) —
5,820 / 7,881 = 73.85%.

## Licenses

Code in this record is licensed under the MIT License
(`LICENSE-MIT`). Written notes, figures, and the derived aggregate
results authored for this record are licensed under CC BY 4.0
(`LICENSE-CC-BY-4.0`). ClinicalTrials.gov registry content is third-party
source data from the U.S. National Library of Medicine: it is not
covered by either license, remains under the ClinicalTrials.gov terms
and any third-party rights in sponsor-submitted content, and is not
relicensed here. No row-level or participant-level source data are
included.

## Files in this record

- `README.md` — this record.
- `CHANGELOG.md` — dated changes.
- `PRESTATE.md` — analysis plan and stop criteria, written before the
  census ran.
- `code/01_fetch_and_analyze.py` — fetch and headline analysis.
- `code/02_followup.py` — submission-year decomposition, pending
  submissions, hand-check sample.
- `code/make_figures.py` — regenerates Figure 1.
- `results/summary.json` — frozen headline numbers.
- `results/aggregates.json`, `results/aggregates_followup.json`,
  `results/tables.csv` — full aggregate tables.
- `figures/fig1_era.png` — Figure 1.
- `data/README.txt` — data provenance note.
- `reproduce.sh`, `requirements.txt` — one-command reproduction.
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0` — licenses, with the registry
  carve-out described above.
