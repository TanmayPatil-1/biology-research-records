# How often is a recorded ACTUAL interventional ClinicalTrials.gov start date on the 1st of the month?

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — not peer reviewed. Not clinical guidance; this is a
registry data-quality audit only. AI-assisted record (see
[AI-use disclosure](#ai-use-disclosure)). "Settled" in this programme would
mean an independent re-run, a claims audit, any record-specific gates, and a
logged promotion; this record is Preliminary and its numbers may change as
checking continues. Status does not transfer from other records.

> **Read before citing — caveats first.** Census of 618,020 records returned
> by ClinicalTrials.gov API v2 (snapshot 2026-12-30; partitions by
> first-posted year 1999–2026 summed to the unfiltered total, with 618,020
> unique NCT numbers). **21.14% of interventional trials whose start date is
> recorded as ACTUAL (already happened) with a specific day fall on day 1 of
> the month (55,099/260,630; Wilson 95% interval 20.98–21.30%, a
> superpopulation interval around a census proportion, not sampling error)**
> — 6.43× the month-length-adjusted uniform benchmark of 3.29%. Excess over
> a benchmark is not a placeholder count: it is 14.1pp vs the crude INDUSTRY
> rate, 17.0pp vs NIH, 17.9pp vs uniform, and 18.5pp vs the mean share of
> days 2–28, and genuine starts plausibly cluster on the 1st (terms,
> contracts, funding cycles). "Placeholder" is an inference from the
> pattern's structure, not observed intent. Barred: calling any individual
> date erroneous or falsified; knowing the true day; pooling ACTUAL with
> ESTIMATED dates or day-precision with month-only denominators; any
> first/discovery/priority claim. Heaping is a property of the recorded
> distribution.

AI disclosure (short form): this record was produced with AI assistance under
human direction; full disclosure near the end of this README.

## Contents
- [Plain-language summary](#plain-language-summary)
- [Headline results](#headline-results)
  - [System-date negative control and joint duration heap (appendix)](#system-date-negative-control-and-joint-duration-heap-appendix-full-census)
- [What this does and does not show](#what-this-does-and-does-not-show)
- [Methods](#methods)
- [Limits](#limits)
- [Prior work](#prior-work)
- [Pending gates](#pending-gates)
- [Reproduction](#reproduction)
- [Data provenance](#data-provenance)
- [AI-use disclosure](#ai-use-disclosure)
- [How to cite](#how-to-cite)
- [License](#license)
- [Layout](#layout)

## Plain-language summary

When a trial is registered on ClinicalTrials.gov, its start date can be
recorded two ways: **ESTIMATED** (the planned start) or **ACTUAL** (the trial
has started; this is when). It can also be recorded at two precisions: a
specific day ("2024-03-14") or only a month ("2024-03").

This record counts, across the whole registry, which day of the month ACTUAL
interventional start dates fall on. If start days were spread evenly across
the calendar, each day would hold about 3.3% of starts. Instead, **more than
one in five (21.14%, 55,099/260,630) fall on the 1st** — "heaping," the
pile-up of recorded values on a round number. Smaller heaps sit on days 10,
15, and 20. Denominator ladder, so the headline is never misread: day-1
ACTUAL starts are 11.68% of all interventional records, 19.90% of typed
ACTUAL interventional starts, and 21.14% of day-precision ACTUAL
interventional starts (the primary denominator).

When the 1st falls on a Saturday or Sunday, 18.74% of that month's ACTUAL
day-precision interventional starts are recorded on day 1, vs 22.08% when
the 1st is a weekday. Among starts recorded on days 2–28, only 8.10% fall on
Saturday/Sunday, so genuine scheduling strongly avoids weekends while the
day-1 share falls only modestly. January 1 is 26.19% of January starts
overall, 27.30% when Jan 1 is a weekend day and 25.79% when it is a weekday.

ESTIMATED interventional starts recorded with day precision are 47.59% on
day 1 (15,543/32,661); a further 14,708/47,369 typed ESTIMATED starts are
month-only. A day is not required for anticipated dates, so a YYYY-MM-01
estimate is a planning convention and is not evidence of error.

Month-only ACTUAL interventional starts are 16,232/276,862 typed = 5.86%
overall; by recorded start year 33.01% (2016), 2.60% (2017), and 3 records
among 209,985 typed for start years ≥2018. That collapse coincides with the
Final Rule / PRS requirement of day-month-year for actual dates (effective
Jan 18, 2017; PRS compliance Apr 18, 2017; see Prior work). Day-1 share did
not fall over the same break (~22% in 2017–2019). Whether sponsors who would
previously have entered month-only instead entered a placeholder day, a known
exact day, or carried an estimate forward cannot be determined from
current-record aggregates; a record-history check is pending (the public API
exposes no registry-wide history endpoint — see Limits).

One bounded consequence, demoted to secondary: the flip-risk zone —
recorded ACTUAL start on day 1 with first posting later in the same month —
is 5,232/260,630 = 2.01% of the primary denominator, 9.50% of day-1 starts.
This is a zone of possible retrospective/prospective ordering flips under
placeholder assumptions, **not observed misclassification**; it includes
genuine day-1 starts. Excess over a uniform-day model is 1.49pp and is
model-dependent; expected flips under a uniform true day are roughly
0.63–0.70pp. On the ICMJE first-submitted clock the zone is 4,765 (1.83%,
excess 1.34pp). Same-day start/submission order cannot be resolved from
dates alone.

A negative control and a duration check (appendix below, same census):
the registry's own posting dates do not pile up on the 1st of the month
(3.11% of first postings, 19,194/618,020, vs 3.39% on day 15 and about the
3.29% expected if days were spread evenly; posting is a business-day
process, so that uniform figure is only a rough benchmark), while
sponsor-entered ACTUAL start dates do (21.14%, 55,099/260,630). So the
pile-up is in the study dates sponsors enter, not in how the registry
posts records — and that still does not show any individual date is wrong.
Recorded trial lengths (start to primary completion) land on an exact
whole number of calendar months in 11.75% of interventional pairs
(20,075/170,826), vs about 2.5% for the neighbouring day-of-month values and 4.92% expected from the marginals alone;
because protocols genuinely plan whole-month lengths, that 11.75% is not a
count of placeholder or wrong dates, only a measure of how much day-exact
length/deadline arithmetic inherits boundary pile-up plus design
convention.

None of this shows any individual date is wrong. It shows that day-exact
uses of these dates (durations, deadline clocks, before/after-registration
calls) inherit a large, structured uncertainty (labelled inference, not a measured bound). No priority claim is made for this appendix; its delta is the system-date negative control plus the joint duration heap in the same census. Pre-stated misses are disclosed in the appendix: the independence ratio did not reach 3x and Jan-1 was 1.07%, not below 1%.

![Preliminary figure, snapshot 2026-12-30. Bar chart of recorded day of month for ACTUAL day-precision interventional starts (n=260,630): day 1 holds 21.14% (55,099 starts); smaller heaps at day 10 (3.61%), day 15 (5.45%), day 20 (3.65%) and day 25 (2.58%); days 2–28 excluding days 10, 15 and 20 range 2.14–2.92% each (median 2.46%); days 29–31 hold 2.05%, 3.11% and 1.61%, not comparable without month-length adjustment (uniform expectations 3.07%, 3.00%, 1.90%). A dashed line marks the uniform expectation of about 3.29% per day.](figures/fig1_day_of_month.png)

*Figure 1. Recorded day of month, ACTUAL day-precision interventional
starts, snapshot 2026-12-30. Day 1 (21.14%) dwarfs the ~3.29% uniform
expectation (dashed); secondary heaps at days 10, 15, 20.*

## Headline results

| Measure | n/N | % |
|---|---:|---:|
| ACTUAL interventional start on day 1 (primary, day-precision) | 55,099/260,630 | 21.14% |
| Uniform benchmark (month-length-adjusted) | — | 3.29% |
| Month-only ACTUAL interventional, share of typed | 16,232/276,862 | 5.86% |
| Day-1 by recorded start year 2023–26 | 19,471/95,072 | 20.48% |
| Day-1 by recorded start year 2023–24 | — | 22.14% |
| Flip-risk zone, first-posted clock (zone, not misclassification) | 5,232/260,630 | 2.01% |
| Flip-risk zone, ICMJE first-submitted clock | 4,765/260,630 | 1.83% |
| Observational ACTUAL start on day 1 (different start meaning — cohort/data-collection windows; not pooled) | 28,063/85,783 | 32.71% |
| ESTIMATED interventional day-precision start on day 1 (planning convention; not error evidence) | 15,543/32,661 | 47.59% |

By recorded start year, 2023–26 day-1 share is 20.48% (19,471/95,072);
2023–24 alone is 22.14%. 2025–26 may be maintenance-censored (records not
yet updated to ACTUAL or to a corrected day); that is a possible explanation
for their lower shares, not established. Era comparisons on the
day-precision denominator are also denominator-contaminated by the
disappearance of month-only entry: day-1 as a share of *typed* ACTUAL starts
was 11.44% in 2010–14 (with 34.5% month-only) vs 20.48% in 2023–26, while
(day-1 + month-only)/typed fell over the same span. The mature-era
persistence claim rests on 2023–24 (22.14%).

### Sponsor class (crude, unadjusted — no ranking claimed)

| Lead-sponsor class | n/N | Day-1 % crude | Era-standardized % |
|---|---:|---:|---:|
| FED | 707/2,064 | 34.25% | — |
| OTHER_GOV | 1,866/6,037 | 30.91% | — |
| OTHER (residual class, not a sponsor type) | 47,843/186,627 | 25.64% | 25.63% |
| NETWORK | 237/1,744 | 13.59% | — |
| INDUSTRY | 4,321/61,683 | 7.01% | 6.71% |
| NIH | 98/2,377 | 4.12% | 3.52% |

Crude lead-sponsor-class rates, unadjusted. Era standardization (direct,
pooled era weights) barely moves the OTHER–INDUSTRY–NIH contrast, so era mix
does not explain it. Sponsor classes also differ by phase mix, status,
geography, intervention type, and registration timing, all of which stratify
day-1 share strongly in these aggregates (e.g. phase not listed 26.46% vs
Phase 1 7.95%; UNKNOWN status 30.04%); phase/status/registration-timing
standardization is a pending gate. No sponsor behaviour or quality ranking
is claimed.

### Completion dates and deadline clocks

ACTUAL day-precision interventional primary completion dates heap at both
month boundaries (day-1 11.94%, last-day 16.15%, N=181,586; study completion
11.10%/16.74%, N=173,326), while ~40% of typed ACTUAL primary-completion /
completion dates remain month-only (mostly older records). Because the
standard results deadline for applicable trials is 1 year after primary
completion, day-exact deadline calculations from recorded primary completion
dates inherit up to ~a month of boundary uncertainty for heap-date records.
This record does not quantify deadline impact, and any deadline-bunching
analysis must bound heap-boundary primary completion dates as month
intervals and restrict to applicable trials.

### System-date negative control and joint duration heap (appendix, full census)

Appendix added 2026-12-30 (Preliminary update; status and pending Settled
gates unchanged — this appendix advances no Settled gate). Same full census
as above via the [ClinicalTrials.gov API v2](https://clinicaltrials.gov/data-api/api),
partitioned by first-posted year 1999–2026, fresh pull snapshot
2026-12-30T17:41Z: partition sum = unique NCT count (NCT = the registry's
trial identifier) = unfiltered total (before and after) = 618,020,
identical to the census above, with zero drift on an independently coded
re-verification the same day. Host headlines replicate exactly in this
pull (ACTUAL interventional start day-1 55,099/260,630 = 21.14%).
Aggregates only (`results/appendix_aggregates.json`);
`code/02_appendix_system_duration.py` re-fetches the census, row-level held
in memory only, never written. ACTUAL/ESTIMATED, day-/month-precision, and
interventional/observational strata are never pooled.

**Registry system dates do not heap (negative control).** Day-1 share of
day-precision dates, full census (uniform benchmark ≈3.29%, crude for
business-day posting dates; day-1 vs day-15 is the cleaner contrast):

| Date | n (day-precision) | Day-1 | Day-15 | Jan-1 share of January |
|---|---:|---:|---:|---:|
| Study first posted | 618,020 | 19,194 (3.11%) | 3.39% | 544/50,891 (1.07%) |
| Study first submitted | 618,020 | 19,536 (3.16%) | 3.25% | 454/51,168 (0.89%) |
| Results first posted | 81,671 | 2,542 (3.11%) | 3.33% | 74/6,441 (1.15%) |
| Last update posted | 618,020 | 18,977 (3.07%) | 3.31% | 312/45,023 (0.69%) |

First-posted day-1 by era of posting: 2.91% (≤2014, n=181,213), 3.25%
(2015–17, n=81,063), 3.27% (2018–22, n=175,202), 3.08% (2023–26,
n=180,542) — flat in every era, and flat by lead-sponsor class
(2.28–3.92% for classes with n≥500). Posting is a business-day process
(weekend first-postings 0.00% ≤2014 rising to 2.39% in 2023–26), so the
uniform benchmark is crude for posted dates; the point is the absence of a
day-1 pile-up, with day-1 ≈ day-15 in every era. January 1 first-postings
are depleted overall (1.07% of January postings vs 3.23% uniform;
0/14,155 in 2018–22) but not absent census-wide: pre-2018 January-1
postings exist (268/15,102 ≤2014; 138/6,021 in 2015–17), so no
"January 1 never occurs" claim is made.

Contrast in the same census, sponsor-entered start dates (this record's
own numbers above, cited not re-claimed): ACTUAL interventional day-1
21.14% (55,099/260,630 day-precision; Jan-1 26.19% of January starts),
ACTUAL observational 32.71% (28,063/85,783), ESTIMATED interventional
47.59% (15,543/32,661; planning convention, not error evidence). The heap
is specific to sponsor-entered study dates, not a registry
posting/submission artifact. (The 2023 first-posted slice replicates the
earlier cohort estimate exactly: first-posted day-1 1,401/39,701 = 3.53%,
Jan-1 0/2,914, vs ACTUAL interventional start day-1 5,702/25,141 = 22.68%
in that cohort; the Jan-1 zero is a 2023-cohort fact, not a census claim.)

**Joint start→primary-completion duration heap.** Interventional records
with ACTUAL day-precision start AND primary completion dates, primary
completion ≥ start (0 records had primary completion before start):
n=170,826 pairs (of 187,263 typed ACTUAL/ACTUAL; the rest month-only in at
least one date). Start day-1 20.92%, primary-completion day-1 11.96%,
primary-completion last-day 16.14% (pair-denominator marginals — the
separate start-only and completion-only shares within these pairs —
consistent with the completion marginals above on their own denominator,
not restated as new). Joint start-day-1 × completion-last-day
9,726/170,826 = 5.69% vs 3.38% expected under independence from the pair's
own marginals (1.69×); joint day-1 × day-1 6.30% vs 2.50% (2.52×).

Recorded duration is an exact whole number of calendar months (primary
completion on the same day-of-month as start, ≥1 calendar month later) in
20,075/170,826 = 11.75% of pairs, vs 2.52%/2.57% for the day-of-month
neighbours (primary completion day-of-month = start day-of-month −1 / +1,
≥1 calendar month later; these are day-of-month neighbours, not duration
±1 day, and the −1 neighbour is structurally impossible for day-1 starts
just as the +1 neighbour is for day-31 starts, which is why the
independence baseline below is reported alongside) (4.62× the neighbour
mean) and vs 4.92% expected if start and completion days-of-month were
independent draws from their own (already heaped) marginals (2.39×). The
independence expectation is itself inflated by the marginal heaps, so the
two baselines bound different questions: neighbours measure local excess
mass at exact anniversaries; independence measures excess beyond the
marginals alone. Both are reported; neither is hidden. Whole-month share
by primary-completion era: 13.02% (≤2014, n=6,888), 10.72% (2015–17,
n=13,575), 11.50% (2018–22, n=76,558), 12.09% (2023–26, n=73,805), each
≥3.6× its neighbour mean. Restricting to durations ≥180 days
(n=132,473): 11.57% vs 2.64%/2.64% neighbours. Exact year anniversary
1.91%; duration a multiple of 365 days 1.54% vs 0.77%/day neighbours;
median duration 460 days. Crude lead-sponsor-class whole-month shares
track the start-heap gradient above (INDUSTRY 5.20%, n=46,060; NIH 3.17%,
n=1,798; OTHER 14.27%, n=116,765; OTHER_GOV — other government sponsors —
20.45%, n=3,579; unadjusted, no ranking claimed). Observational pairs
(n=50,469, not pooled): whole-month 17.56% vs 2.09%/2.02% neighbours,
independence expectation 7.96%.

Qualifier, inseparable from these numbers: protocols genuinely specify
whole-month durations (e.g. 6/12/24-month follow-up), and whole-month mass
is not confined to day-1 starts (7.12% of pairs whose start is not day-1;
29.25% of day-1-start pairs). The whole-month share is therefore **not** a
placeholder or error count. It quantifies how recorded durations inherit
boundary heaping plus genuine design convention — which is why day-exact
duration/deadline calculations from these dates carry structured
uncertainty of up to about a month for heap-boundary records, as flagged
above. Deadline bunching for applicable trials specifically is still not
quantified (that restriction remains owed; see Limits).

Pre-stated kill criteria K1–K4 were not triggered; K5 (prior registry-wide
census) was not triggered within the bounded search described below.
Criteria were fixed before the census pull but after earlier slice estimates
were known (see `PRESTATE.md`). An independent re-run from fresh downloads
on 2026-12-30 reproduced every headline exactly (zero snapshot drift);
external replication beyond this programme is still pending.

## What this does and does not show

Shows: recorded ACTUAL interventional start days heap massively on day 1
(and modestly on days 10/15/20), the heap falls only modestly when the 1st
is a weekend, month-only ACTUAL entry has nearly vanished for start years
≥2018 coincident with the day-required rule, and a bounded zone of records
could flip retrospective/prospective classification under placeholder
assumptions.

Does not show: that any individual date is erroneous or falsified; the true
start day of any trial; intent; a sponsor quality ranking; a count of
misclassified registrations; or a quantified deadline impact. The excess
over baseline is baseline-dependent (14.1–18.5pp, baselines named above).

## Methods

ClinicalTrials.gov API v2 `studies` endpoint, page size 1000, fields listed
in `code/01_fetch_and_analyze.py`, partitioned by first-posted year
1999–2026. Fetched, partition-sum, and unique-NCT counts all equalled
618,020 at snapshot (per-partition totals asserted in code; grand equality
observed). Date precision is read from the string form (`YYYY-MM-DD` = day,
`YYYY-MM` = month-only), so this census is not subject to the
derived-database artifact in which month-only dates are stored as
YYYY-MM-01; month-only and day-1 dates coexist within the same records.
ACTUAL and ESTIMATED are never pooled. Aggregates only are shipped; no
row-level data. Wilson intervals are superpopulation uncertainty for a
census, not sampling error.

## Limits

- Recorded dates only; the registry is live and counts drift after the
  2026-12-30 snapshot. Later re-runs should judge percentages, not exact
  counts.
- Excess-mass estimates depend on the baseline chosen (14.1–18.5pp).
- 186,017 records (all study types) have a start date with no
  ACTUAL/ESTIMATED type — 177,686 month-only, 2,939 day-precision, 5,392
  with no start date — and are excluded from typed denominators, never
  pooled.
- 2025–26 start years may be maintenance-censored (possible, not
  established); the mature-era figure is 2023–24 = 22.14%.
- Sponsor contrasts are crude except for era standardization;
  phase/status/registration-timing standardization is pending.
- Record history: the public API v2 exposes no documented registry-wide
  history endpoint (probed routes returned 404, not bypassed), and the
  website Record History view is per-record only. Whether ESTIMATED
  YYYY-MM-01 dates are carried over when flipped to ACTUAL therefore cannot
  be tested registry-wide from public read-only routes; that mechanism
  remains a hypothesis, and no causal claim about the 2017–18 rule change
  is made beyond timing coincidence.
- Primary-completion heaping bears on day-exact deadline clocks; the
  appendix above quantifies duration inheritance (whole-month 11.75%,
  20,075/170,826, with both baselines), but deadline bunching restricted
  to applicable trials is still not quantified and remains owed.

## Prior work

Adjacent prior work: start dates change after registration, and record
history is retrievable with dedicated tooling
([PMC10938677](https://pmc.ncbi.nlm.nih.gov/articles/PMC10938677/);
[PMC9249399](https://pmc.ncbi.nlm.nih.gov/articles/PMC9249399/)). Derivative
databases already impute partial dates in opposite directions, a further
reason day-1 heaping in derived datasets cannot be attributed to sponsors
without checking precision fields; this record uses API string form and is
not subject to that artifact.

PRS / Final Rule timing sources: Final Rule webinar (Oct 5, 2016) — Study
Start Date is "day, month, year when actual", PRS warnings from Jan 18,
2017 and errors from the Apr 18, 2017 compliance date
(https://cdn.clinicaltrials.gov/documents/webinars/finalrule/resources/Final_Rule_Webinar_Two_Oct_5_2016.pdf);
January 2018 interventional registration template — "Day is not required
for Anticipated dates", day conditionally required for actual dates
(https://cdn.clinicaltrials.gov/documents/Interventional_Study_Protocol_Registration_Template_Jan_2018.pdf);
PRS What's New — Final Rule effective Jan 18, 2017, compliance Apr 18, 2017
(https://register.clinicaltrials.gov/prs/html/whats-new.html). These support
timing coincidence only, not causation about individual dates, and the
rule's scope (applicable trials vs all PRS records) is narrower than this
census population (all interventional records).

Bounded search (2026-12-30; web; terms: ClinicalTrials.gov start-date
heaping / day-1 / first-of-month / date precision / January 1, PRS
day-required 2017–18, AACT date precision) found no registry-wide census of
day-of-month distribution within ACTUAL day-precision dates. This is a
search-bounded statement, not a priority claim.

## Pending gates

Preliminary until: a record-history check on ESTIMATED YYYY-MM-01 →
ACTUAL carry-over (needs a history archive; public API routes do not expose
it registry-wide); phase/status/registration-timing standardization of the
sponsor contrast; and external replication. An independent fresh-download
re-run and claims/accessibility/attacker audits were completed 2026-12-30
before publication and are logged in `CHANGELOG.md`. Promotion to Settled
requires the remaining gates plus a logged promotion decision — not claimed
here. The 2026-12-30 appendix (system-date negative control + joint
duration heap) advances none of these gates.

## Reproduction

`./reproduce.sh` — one command. It re-runs the live census into scratch
space **outside** the package tree (`$OPENBIOLOGY_SCRATCH` >
`$RECORD_SCRATCH` > fresh `mktemp -d`, refused if inside the tree) and
prints a headline comparison against the frozen snapshot. Re-runs query the
live registry, so drift from the frozen 2026-12-30 snapshot is expected and
is not failure; judge percentages. Needs network access to
clinicaltrials.gov and Python 3 with the pinned dependencies in
`requirements.txt` (`requests`, `matplotlib`). It then re-runs the appendix census
(`code/02_appendix_system_duration.py`) into the same scratch space and
prints a MATCH/DRIFT comparison of its headline cells against the frozen
`results/appendix_aggregates.json` (drift on the live registry is DRIFT,
not FAIL; judge percentages). Code outputs are
`aggregates.json`, `appendix_aggregates.json`, and `day_of_month.csv`
(plus a strata CSV in scratch);
`results/summary.json` and `results/tables.csv` are curated frozen files,
and `code/make_figures.py` regenerates the figure from the committed
`results/day_of_month.csv`. Independent fresh-download re-run 2026-12-30:
all headlines exact, zero drift.

## Data provenance

ClinicalTrials.gov (U.S. National Library of Medicine) public registry data
via API v2, snapshot 2026-12-30. Aggregates only; no row-level, NCT-list, or
participant data shipped (`data/README.txt` is a provenance note only).
Registry content is not relicensed by this record; attribution to
ClinicalTrials.gov / U.S. National Library of Medicine.

## AI-use disclosure

This record was produced with AI assistance (candidate generation, novelty
search, code, analysis, figure, and drafting) under human direction, within
an AI-assisted research programme; responsibility for the work is Tanmay
Patil's. Not peer reviewed. Preliminary status and all caveats above are
part of the record and must travel with any citation.

## How to cite

Patil, T. How often is a recorded ACTUAL interventional ClinicalTrials.gov
start date on the 1st of the month? (Preliminary record, AI-assisted, not
peer reviewed), biology-research-records, snapshot 2026-12-30. Cite the
version/commit you read; no DOI assigned. Quote percentages only with their
denominators, and do not cite as evidence about any individual trial or
sponsor.

## License

Code: MIT (`LICENSE-MIT`). Notes/figures/derived aggregates: CC BY 4.0
(`LICENSE-CC-BY-4.0`). ClinicalTrials.gov registry content (U.S. National
Library of Medicine, API v2, snapshot 2026-12-30) is third-party source
data, remains under its own terms, and is explicitly **not relicensed** by
either license — see the scope preambles in both license files.

## Layout

- `README.md` — this record (caveats first)
- `CHANGELOG.md` — status/version log
- `PRESTATE.md` — definitions and kill criteria fixed before the census pull
- `code/01_fetch_and_analyze.py` — census fetch + aggregates; aggregates only
- `code/make_figures.py` — figure from `results/day_of_month.csv`
- `code/02_appendix_system_duration.py` — appendix census (system dates + joint duration); aggregates only
- `results/appendix_aggregates.json` — frozen appendix aggregate snapshot (2026-12-30)
- `results/summary.json`, `results/aggregates.json` — committed aggregate snapshot
- `results/tables.csv`, `results/day_of_month.csv` — flat strata and day distribution
- `figures/fig1_day_of_month.png` — figure; alt text in Plain-language summary
- `data/README.txt` — provenance note only, no row-level data
- `reproduce.sh`, `requirements.txt` — scratch-outside-tree reproduction
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0` — licenses with registry carve-out
