# How often does a ClinicalTrials.gov analysis row report a p-value with no effect estimate and no confidence interval — a permitted reporting route?

**Status: Preliminary.** AI-assisted research record, 2026-12-30.
Not peer reviewed. Not clinical guidance.
Settled ≠ peer review, and this record is Preliminary, not Settled.
No status in this repository is a substitute for peer review.

> **Headline, with its qualifier attached:** in interventional trials
> whose results were first posted on ClinicalTrials.gov in 2018–2025,
> **50,001 of 145,564 analysis rows that report a p-value (34.35%)
> report neither an effect estimate nor a confidence interval in that
> row**. This "p-only" route is **permitted** by the reporting rule
> (42 CFR 11.48 allows a p-value plus procedure, or an estimation
> parameter plus value plus confidence interval if calculated).
> > For applicable clinical trials' primary/secondary required
> analyses that route is expressly permitted by
> 42 CFR 11.48(a)(3)(v)(B)(2); this census universe is broader
> than that rule's scope, so the claim is narrower: p-only by
> itself is not evidence of non-compliance. It is a
> magnitude-reporting completeness/reader-burden gap only.
> Trial-level co-headline: 6,023 of 43,605 trials (13.81%)
> have at least one p-only row; rows are clustered within
> trials. Quote the number only with the permitted-route
> qualifier.

## Plain-language summary

When a trial posts results on ClinicalTrials.gov, each statistical
analysis row can carry a p-value and/or an estimation parameter
with estimated value and confidence interval:

- a **p-value** — a number used to judge whether a result is
  compatible with "no difference";
- an **effect estimate** — how big the difference was
  (for example, a risk ratio or a mean difference);
- a **confidence interval (CI)** — a range showing how precise
  that estimate is.

A p-value alone in the row gives no magnitude or precision for
the analysed effect in that row (arm-level data elsewhere in the
record often allow an approximate reconstruction — see
derivability below).

This record counted every analysis row in interventional trials
whose results were first posted in 2018–2025 (43,605 trials;
snapshot 2026-12-30). About **one in three** rows that report a
p-value report neither an effect estimate nor a CI in that row.
For applicable clinical trials' primary/secondary required
analyses that route is expressly permitted by
42 CFR 11.48(a)(3)(v)(B)(2); this census universe is broader
than that rule's scope, so p-only by itself is not evidence of
non-compliance. This is about completeness/reader burden.
At trial level, 13.81% of trials have at least one p-only row,
and p-only rows cluster (about 8.3 rows per affected trial).

The gap is not only in unusual corners of the registry. In a
"clean" subset where an estimate is clearly applicable —
primary or secondary outcomes, at least two groups compared,
not a non-inferiority or equivalence analysis, not purely
descriptive — the share is still **28.25%**. On primary outcomes
it is **42.17%**.

In the clean p-only sample, most rows could be rebuilt at
least approximately from arm-level data posted elsewhere in
the record (~84% hand-adjusted exact+approximate; 90.1%
classifier), so this is a burden/estimand-fidelity gap, not
inaccessibility. But the majority (~73% hand-adjusted) cannot
be recovered exactly (adjusted/model-based, omnibus,
nonparametric and other cases); an unadjusted rebuild answers
a slightly different question. Derivability (clean p-only
sample): classifier exact 37.3% / approximate 52.8% / not
9.9%; hand n=60 exact ~27% (approx ~57%, not ~16%), and a
fresh strict hand sample gave exact 15% — exact rebuilds are
pinned only to roughly 15–27%. Never quote classifier-exact
alone.

## Key numbers

Universe: interventional trials, results first posted
2018-01-01 to 2025-12-31, records as currently posted
(later updates included). Snapshot 2026-12-30,
ClinicalTrials.gov API v2. Intervals are descriptive
Wilson 95% intervals; analysis rows within a trial are
clustered, so intervals are not cluster-adjusted.
Caption (inseparable): p-only is a permitted reporting route
for applicable clinical trials' primary/secondary required
analyses (42 CFR 11.48(a)(3)(v)(B)(2)); the census universe is
broader, and rates below are completeness/burden descriptives,
never quality rankings and not evidence of non-compliance.
Wilson intervals are descriptive only and not cluster-adjusted:
rows cluster within trials (50,001 p-only rows in 6,023
trials), so treat interval width as a floor, not precision.

| Measure | Count | Share |
| --- | --- | --- |
| P-only, all p-bearing rows | 50,001 / 145,564 | 34.35% (34.11–34.59) |
| No CI, all p-bearing rows | 59,312 / 145,564 | 40.75% (40.49–41.00) |
| CI but no estimate | 0 observed / 145,564 | 0% in this census |
| P-only, clean-broad subset | 28,480 / 100,805 | 28.25% (27.98–28.53) |
| P-only, clean-strict subset | 7,070 / 18,834 | 37.54% (36.85–38.23) |
| P-only, primary outcomes | 14,210 / 33,695 | 42.17% (41.65–42.70) |
| Trials with ≥1 p-only row (all universe trials) | 6,023 / 43,605 | 13.81% |
| Trials with ≥1 clean p-only row, of trials with any clean p-bearing row | 3,647 / 8,292 | 43.98% |

Clean-broad = primary/secondary outcome, ≥2 groups,
non-inferiority type not NON_INFERIORITY / EQUIVALENCE / OTHER
(SUPERIORITY_OR_OTHER(_LEGACY) included; sensitivity below),
method not purely descriptive. Primary-outcome row above is
all primary p-bearing rows, not clean-restricted (clean
primary 37.38% as reported; clean-strict 37.54% must not
headline above clean-broad). P-only is also 27.8% of all
179,855 analyses and 12.9% of 388,924 outcome measures.

In this snapshot a CI is never observed without an estimate,
so "no estimate" and "p-only" are the same set of rows here.
Estimate present means both parameter type and value are
non-blank; CI present means both limits are non-blank (22
edge rows turn on this exact definition; the either-present
variant gives 49,979/145,564 = 34.33%).

Sponsor class (clean-broad, descriptive only — **not a quality
ranking**; classes differ in trial mix):

| Lead sponsor class | Count | Share |
| --- | --- | --- |
| OTHER | 13,785 / 25,293 | 54.50% |
| NIH | 1,036 / 2,069 | 50.07% |
| INDUSTRY | 12,463 / 70,653 | 17.64% |

After standardizing OTHER and INDUSTRY to the same
phase × status × size mix, the shares are 49.21% vs 23.52%
(difference 25.70 percentage points; direct standardization
to the all-sponsor clean-broad phase × status × size
 distribution — the convention the shipped code computes;
an earlier 49.36/23.33/26.03 transcription did not reproduce
under any of ~500 variants and is corrected here). One important exception:
in NA-phase (not-applicable phase) analyses the two classes are
nearly equal — 52.6% OTHER vs 50.3% INDUSTRY — so industry
rows are p-only about half the time there. That exception
blocks any simple sponsor-quality story. Per-trial gradient
corroborates the row-weighted one: among trials with at
least one clean p-bearing row, at least one clean p-only row
occurs in 2,025/3,306 OTHER trials (61.25%) vs
1,313/4,421 INDUSTRY trials (29.70%). OTHER is a
heterogeneous residual class; NIH (50.07%) sits near OTHER.
The OTHER−INDUSTRY difference narrows by era
(+42.7pp in 2018–19 to +23.4pp in 2024–25) and is not
uniform: hard-clean sensitivities show reversal cells
(NA phase −1.4pp; PHASE1 2022–23 −16.1pp; NA 2018–19
−7.2pp), disclosed in Sensitivities below. Phase is
first-listed and size is registry enrollment (proxies).

Can the missing estimate be rebuilt from posted arm-level data?
Sampled audit of clean-broad p-only rows (n=3,171):

| Rebuild class | Classifier | Hand-adjusted |
| --- | --- | --- |
| Exact | 37.3% | ~27% |
| Approximate | 52.8% | ~57% |
| Not derivable | 9.9% | ~16% |

Report both columns; never quote the classifier-exact share
alone. Hand figures are a rough extrapolation from n=60,
reported without a CI; a fresh strict hand sample (n=60)
gave exact 15% / approximate 70% / not 15%, so exact is
pinned only to roughly 15–27% and not-derivable is robust
at ~15–16%. Free-text check: 0/60 hand-checked rows carried
estimate/CI values in the checked text fields; a census
regex screen bounds numeric-pattern free text at
21/28,468 = 0.07% of clean p-only rows (mentions only
3.90%). Sample checks, not census-wide proof.

![Two bar charts. Left: share of p-value-bearing analysis rows that report neither an effect estimate nor a confidence interval, a permitted reporting route: 34.35 percent of all such rows, 28.25 percent in the clean-broad subset, 37.54 percent in the clean-strict subset, and 42.17 percent on primary outcomes. Right: the same share in the clean-broad subset by lead sponsor class, descriptive only and not a quality ranking: OTHER sponsor 54.50 percent raw and 49.21 percent standardized, INDUSTRY sponsor 17.64 percent raw and 23.52 percent standardized; in NA-phase analyses the classes are nearly equal, about 50 percent each.](figures/fig1-p-only-rates.png)

*Figure 1. P-only shares (permitted reporting route; see
qualifier above). Left: all p-bearing rows and clean subsets,
with Wilson 95% intervals. Right: clean-broad share by lead
sponsor class, raw and standardized to a common
phase × status × size mix — descriptive only, not a quality
ranking; the NA-phase exception (≈50% in both classes) is in
the text and tables. Snapshot 2026-12-30.*

## Contents

- What this does and does not show
- Methods
- Limits
- Prior work
- Pending gates
- Glossary
- Reproduction
- AI disclosure
- How to cite
- Licenses
- Files in this record

## What this does and does not show

This record does show:

- How often a p-bearing analysis row carries no magnitude
  (no estimate, no CI) in the row itself: 34.35% overall,
  28.25% in the clean-broad subset, 42.17% on primary
  outcomes — under a permitted reporting route.
- That the lead-sponsor-class gradient survives
  standardization (25.70 points) and most stratification,
  with NA-phase parity and named reversal cells.
  Descriptive only, never a quality ranking.
- That most missing estimates are at least approximately
  reconstructible from arm-level data, but only a minority
  exactly — a reader-burden gap, not inaccessibility.

This record does not show:

- Non-compliance by anyone. For applicable clinical
  trials' primary/secondary required analyses the p-only
  route is expressly permitted by 42 CFR 11.48; the census
  universe is broader, so p-only by itself is not evidence
  of non-compliance.
- Anything about intent or selection. Nothing here compares
  posted rows with a protocol or publication.
- A quality ranking of sponsors, trials, or treatments.
- Why the era pattern moved. Era is demoted to a
  composition table (Sensitivities): clean-broad 31.11%
  (2018–19), 21.82% (2020–21), 28.04% (2022–23), 34.29%
  (2024–25) by results-first-posted year, records as
  currently posted. It coincides with composition change
  (industry clean volume 25,082 in 2020–21 to 10,793 in
  2024–25; OTHER 4,600 to 9,004) plus within-industry rise
  (13.37% to 23.54%), partly offset by within-OTHER decline
  (63.67% to 46.92%); no formal decomposition, no causal
  era claim, and recent-era denominators may reflect
  posting-lag selection.
- Anything about whether the underlying treatments work.

## Methods

Data: public ClinicalTrials.gov API v2, snapshot 2026-12-30.
Universe and estimands were fixed before querying in a
pre-stated analysis plan (not shipped; kill criteria and
internal scoring are not part of this record):
interventional studies, HasResults = true, results first
posted 2018-01-01 to 2025-12-31. Census, not a sample, for
headline rates: 43,605 trials, 388,924 outcome measures,
179,855 statistical analyses, 145,564 p-bearing analyses.
Records are as currently posted, so later updates to a record
are included.

Definitions, per analysis row
(`outcomeMeasures[].analyses[]`):

- **P-bearing:** `pValue` present and non-blank.
- **Estimate present:** estimation parameter type and value
  present and non-blank.
- **CI present:** both CI limits present and non-blank.
- **P-only:** p-bearing, with neither estimate nor CI.

Clean subsets are defined in Key numbers above. Excluded
from clean-broad, each counted: non-inferiority/equivalence/
other NI types, single-group analyses, other-posted outcomes,
descriptive methods. Excluded-from-clean rows are p-only
48.08% of the time (21,521/44,759).

Derivability audit: systematic sample of clean-broad p-only
rows (every 9th per chunk, n=3,171), classified by
pre-stated rules as exact / approximate / not derivable from
posted arm-level summaries, with hand validation of n=60
(applicability, free-text check, classifier agreement).
Hand checking downgraded exact rebuilds (for example paired
tests whose paired spread is not posted, least-squares-mean
outcomes under ANOVA, percentage-only counts); both the
classifier and hand-adjusted shares are reported. The
original n=60 hand trace is not reproducible from the
packaged materials (no code/list/seed shipped); a fresh
hash-sampled n=60 strict hand check is reported in
Sensitivities and aggregate form in
`results/hand_check_aggregates.csv`. No trial-level rows
are shipped.

Stratification: sponsor class, phase (first-listed), status,
posting era, outcome type, enrollment size, method.
Standardization: direct, to the all-sponsor clean-broad
phase × status × size distribution (the convention the
shipped code computes: 49.21% vs 23.52%, difference
25.70pp; pair-pooled weights give 25.85pp).

Full aggregate tables: `results/tables.csv`.
Frozen headline numbers: `results/summary.json`.
Aggregates only are shipped; no trial-level or
participant-level rows are included.

## Limits

- **Permitted route, scoped.** For applicable clinical
  trials' primary/secondary required analyses the rule
  expressly allows p-value + procedure instead of estimation
  (42 CFR 11.48(a)(3)(v)(B)(2)); the census universe is
  broader than that scope and procedure presence was not
  verified row by row. Do not cite this record as evidence
  of non-compliance.
- **Snapshot of current records.** Fields are read as
  currently posted, not as first posted; corrections and
  updates after first posting are included.
- **Clustering.** Rows within a trial are not independent;
  Wilson intervals are descriptive, not cluster-adjusted.
- **Legacy NI types.** SUPERIORITY_OR_OTHER(_LEGACY) rows
  sit inside clean-broad (6.8% of the clean p-only
  numerator); excluding them raises the clean rate
  (Sensitivities), so they do not manufacture the headline.
- **Omnibus rows.** About 9/60 hand-checked rows were
  >2-group omnibus or interaction tests, where a single
  estimate is ill-defined even though pairwise effects
  exist; the exactly-2-groups sensitivity is in
  Sensitivities. Free-text check 0/60, census regex bound
  0.07% (above).
- **Derivability is rule-based**, corrected by hand on
  n=60; treat exact/approximate/not as a range, not a point.
- **Phase** is first-listed; **size** is the registry
  enrollment count. Both are proxies.
- **Novelty search** was web search only, not a systematic
  review (see Prior work).

## Sensitivities (shipped, not sample-estimated)

Independent fresh-API reruns with separately written code
reproduced every headline cell exactly (43,605 trials;
50,001/145,564; clean-broad 28,480/100,805; sponsor cells;
era cells), except the standardized cells corrected above.
Crossed-definition sensitivities (either-present estimate
definition where noted; full aggregates in
`results/sensitivities.csv`):

| Variant | P-only share |
| --- | --- |
| Clean-broad (headline definition) | 28.25% |
| Clean minus SUPERIORITY_OR_OTHER(_LEGACY) | 29.04% |
| Superiority-or-absent NI type only | 29.06% |
| Exactly 2 groups | 26.59% |
| Hard-clean (superiority-or-absent, exactly 2) | 27.41% |
| Primary clean (superiority-or-absent) | 37.50% |
| Secondary clean (superiority-or-absent) | 26.86% |
| Clean, p<0.05 determinable | 21.81% |
| Clean, non-significant | 32.32% |

Legacy rows are 88.8% INDUSTRY and fall from 22.0% of the
2018–19 clean denominator to 0.3% in 2024–25; excluding
them raises, not lowers, the clean rate, and the era pattern
is not a legacy artifact. Standardized OTHER−INDUSTRY
differences: 25.70pp headline convention, 24.17pp
superiority-or-absent, 23.26pp hard-clean — with reversal
cells (NA hard-clean −1.4pp; PHASE1 2022–23 −16.1pp;
NA 2018–19 −7.2pp; Phase-1 hard-clean gradient +6.2pp)
that block any uniform-gradient or quality reading.
Pooled clean rows are about 79% secondary outcomes, so the
primary/secondary split above is mandatory context.

## Prior work

Search-bounded, no priority or "first" claim. Cite these first:

- Dechartres et al., *BMC Medicine* 2016: an estimate and/or
  p-value in 50% (1,400/2,823) of completed phase 3/4
  superiority trials (first primary outcome, June 2015
  snapshot); among trials with neither, effect/p was
  calculable from arm data in 65% (929/1,423).
  https://pmc.ncbi.nlm.nih.gov/articles/PMC5129217/
  Difference here: this record conditions on a p-value being
  present with estimate **and** CI both absent, at
  analysis-row level, across phases/sponsor classes in the
  2018–25 first-posted interventional census, with clean
  subset, standardized sponsor gradient, and derivability.
- Wutio, 2026-12-28, "P Values in a Trial Record Are Typed
  Text": p-value field formatting and the
  p-value/estimation/other required-route structure, with
  worked rows; no p-only rate.
  http://wutio.com/journal/p-value-field-typed-text
- This repository's `ctgov-posted-but-uninterpretable`
  record (zero inferential analysis on the primary outcome,
  99/349 in a phase 2/3 large-RCT sample) is the partition
  complement: no inferential analysis for the primary
  outcome (that record) vs a p-bearing analysis row with no
  magnitude in the row (this record). The slug is cited for
  partition only; its framing is not reused here, and the
  two must not be merged.
- Reporting rule: 42 CFR 11.48(a)(3)(v)(B)(2) — for
  applicable clinical trials (§11.42) and required
  primary/secondary analyses (§11.48(a)(3)(v)(A)):
  p-value + procedure OR estimation parameter + estimated
  value + CI (if calculated). Census universe is broader.

Novelty is search-bounded: web search only (2026-12-30),
not a systematic review; no prior census of this exact
estimand was found. Adjacency above is cited first, not
duplication.
  https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol1/xhtml/CFR-2025-title42-vol1-sec11-48.html
- Public data source: ClinicalTrials.gov API v2,
  https://clinicaltrials.gov/data-api/api

## Pending gates

This record is Preliminary. Before any Settled promotion:

Done at publish: independent reruns matched headline cells
(standardized cells corrected); NI-legacy and crossed
sensitivities shipped; claims/novelty audit applied;
fresh n=60 hand-check aggregates shipped. Still owed
before Settled:

1. Cluster-adjusted uncertainty (trial-level bootstrap or
   equivalent); Wilson intervals here are descriptive only.
2. Mean per-trial clean p-only share by sponsor (the
   any-trial gradient, 61.25% vs 29.70%, is reported).
3. Reproducible derivability classifier + hand trace with
   seed/list (original n=60 trace is not reproducible from
   packaged materials).
4. Fresh-environment rerun of the shipped reproduce code
   end-to-end against a new snapshot.

Passing checks alone does not make a record Settled;
Settled ≠ peer review in any case.

## Glossary

- **Analysis row:** one statistical analysis attached to an
  outcome measure in a posted results record.
- **P-bearing:** the row reports a p-value.
- **P-only:** p-bearing, with no effect estimate and no CI
  in the row. A permitted reporting route.
- **Effect estimate:** the size of a difference
  (risk ratio, mean difference, etc.).
- **CI (confidence interval):** a range around the estimate
  showing its precision.
- **Clean-broad / clean-strict:** subsets where an estimate
  is clearly applicable; defined in Key numbers.
- **NI:** non-inferiority (testing that a treatment is not
  worse than a comparator by more than a margin).
- **Sponsor class:** the lead sponsor's registry class
  (INDUSTRY, OTHER, NIH, …), not the funder. OTHER is a
  heterogeneous residual class.
- **Standardized:** reweighted so two groups are compared
  at the same mix of phase, status, and size.
- **Percentage points (pp):** the arithmetic difference
  between two percentages.
- **Derivable:** rebuildable from arm-level summaries posted
  elsewhere in the record; exact, approximate, or not.
- **Wilson interval:** a standard interval for a proportion,
  shown here descriptively on census counts.

## Reproduction

One command, from this directory:

```
./reproduce.sh
```

This fetches current data from the public
ClinicalTrials.gov API v2 into a scratch directory outside
this record, aggregates headline and strata cells there
(aggregates only; no trial-level rows are written to this
record), and prints a MATCH/DRIFT comparison against the
frozen `results/summary.json`. Because the fetch is live
and registry records are edited, differences from the frozen
2026-12-30 snapshot are expected drift, not failure.
The derivability audit and hand validation are frozen
aggregates (`results/tables.csv`,
`results/hand_check_aggregates.csv`,
`results/sensitivities.csv`); they are not regenerated by
`reproduce.sh` (see Pending gates).
Analysis code uses only the Python standard library;
`requirements.txt` lists matplotlib, needed only to
regenerate the figure (`code/make_figures.py`).

## AI disclosure

This record was produced with substantial AI assistance
(Muse agents directed by Tanmay Patil), including the
analysis code and this text. Responsibility for the work
is Tanmay Patil's. It has not been peer reviewed, and its
Preliminary status is not a substitute for peer review.
Settled ≠ peer review. It is a descriptive measurement of
registry reporting, not clinical guidance, and should not
be used to judge any trial, sponsor, or treatment.
Status does not transfer or inherit through citation,
grouping, or linking.

## How to cite

> Patil, T. (2026). *How often does a ClinicalTrials.gov
> analysis row report a p-value with no effect estimate and
> no confidence interval — a permitted reporting route?*
> Preliminary record, `ctgov-p-only-analyses`,
> biology-research-records
> (github.com/TanmayPatil-1/biology-research-records).
> Registry snapshot 2026-12-30. AI-assisted; not peer reviewed.

When citing the headline, cite the qualifier with it:
50,001/145,564 = 34.35% of p-bearing analysis rows
(interventional, results first posted 2018–2025; 13.81% of
trials have at least one such row) report neither estimate
nor CI in the row — a route expressly permitted for
applicable clinical trials' primary/secondary required
analyses by 42 CFR 11.48, in a broader census universe;
a completeness/reader-burden gap, not evidence of
non-compliance.

## Licenses

Code in this record is licensed under the MIT License
(`LICENSE-MIT`). Written notes, figures, and derived
aggregate results authored for this record are licensed
under CC BY 4.0 (`LICENSE-CC-BY-4.0`).
ClinicalTrials.gov registry content is third-party source
data from the U.S. National Library of Medicine: it is not
covered by either license, remains under the
ClinicalTrials.gov terms and any third-party rights in
sponsor-submitted content, and is not relicensed here.
No row-level or participant-level source data are included.

## Files in this record

- `README.md` — this record.
- `CHANGELOG.md` — dated changes.
- `code/01_fetch_and_analyze.py` — census fetch and
  aggregation (standard library only); aggregates only.
- `code/make_figures.py` — regenerates Figure 1 from
  `results/summary.json`.
- `results/summary.json` — frozen headline numbers.
- `results/tables.csv` — flat aggregate tables.
- `results/sensitivities.csv` — crossed-definition and
  NI-legacy sensitivity aggregates.
- `results/hand_check_aggregates.csv` — fresh n=60
  hand-check aggregates (no trial-level rows).
- `figures/fig1-p-only-rates.png` — Figure 1.
- `data/README.txt` — data provenance note.
- `reproduce.sh`, `requirements.txt` — one-command
  reproduction.
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0` — licenses, with the
  registry carve-out described above.
