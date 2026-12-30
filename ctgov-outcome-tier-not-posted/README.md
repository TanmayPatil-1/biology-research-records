# Empty outcome shells inside posted ClinicalTrials.gov results, by outcome tier — Preliminary

[Back to Biology Research Records — index of all records and their status labels](../README.md)

> **Preliminary** — research record / working analysis,
> December 30, 2026. Not peer-reviewed. Not clinical guidance.
> Status does not transfer from other records.
> Snapshot 2026-12-30; source ClinicalTrials.gov API v2.

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is
Tanmay Patil's. No first, discovery, or priority claim.

## Plain-language summary

When a trial posts results on ClinicalTrials.gov, its planned
outcome measures are copied into the results section. Some of
those entries are empty shells: the outcome is listed, but no
data were posted for it (`reportingStatus = NOT_POSTED`).

This record counts those shells by outcome tier, in all
76,903 interventional trials with posted results.

- Primary outcomes almost always have data:
  341 of 174,881 (0.20%) are shells.
- Secondary outcomes sometimes do not:
  11,541 of 441,049 (2.62%) are shells.
- "Other pre-specified" outcomes often do not:
  7,763 of 28,954 (26.81%) are shells — but reporting those
  is optional, so they are context only, never the headline.

The headline is the stale secondary shells: 3,984 outcomes
in finished trials whose results were first posted before
2024, still empty years later, with no promised posting
date. That is 34.5% of secondary shells and 0.90% of all
secondary outcomes, in 1,078 trials (1.40% of trials).

An empty shell does **not** prove the data were suppressed,
never collected, or that any rule was broken. The data may
be in a journal article, may never have been collected, or
may still be coming. It only shows the registry record
itself is incomplete in a way a reader counting outcomes
would not see.

> **Read before citing:** cite the stale, no-anticipated-date leg
> (3,984; 0.90% of secondary outcomes; 1,078 trials) with
> its qualifiers, not the raw 2.62% shell rate alone.
> Barred readings: suppression, non-compliance, outcome
> switching, and "never collected" — none is shown here.
> Novelty is search-bounded (see Prior work); no priority
> claim. Delta vs the closest own record,
> `ctgov-posted-but-uninterpretable`: that record measures
> analysis attachment on posted outcomes; this one measures
> posting status itself. Do not sum the two.

**Words used below:**

- *Outcome tier* — primary (main result), secondary,
  other pre-specified, or post-hoc, as labelled in the
  registry results module.
- *Shell* — an outcome entry with
  `reportingStatus = NOT_POSTED`: listed, no data posted.
- *Anticipated posting date* — an optional promised date
  for posting the missing data.
- *Stale, no anticipated date (leg E)* — no anticipated date,
  trial completed, results first posted before 2024.
- *Wilson interval* — an uncertainty range for a percentage.

## Key numbers

Universe for every row unless stated: 76,903 interventional
trials with posted results, snapshot 2026-12-30.
Outcome-level and trial-level rates are never mixed.

| Quantity | n/N | % |
|---|---|---|
| Trials with any shell | 4,106/76,903 | 5.34% |
| Primary shells | 341/174,881 | 0.20% |
| Secondary shells | 11,541/441,049 | 2.62% |
| Other pre-specified shells* | 7,763/28,954 | 26.81% |
| Post-hoc shells | 39/2,200 | 1.77% |
| Stale secondary, no anticipated date (leg E) | 3,984/441,049 | 0.90% |
| Trials with a leg-E shell | 1,078/76,903 | 1.40% |
| Hand-coded stale-pool shells unexplained* | 146/160 | 91.3% |
| Second-coder replication, unexplained* | 110/120 | 91.7% |

\* Optional reporting (42 CFR 11.48(a)(3)); context only.
Hand-coding rows: pool is the 4,405 completed,
results-pre-2024 stale shells including dated shells,
not leg E alone; do not multiply 91.3% by 3,984.

Trial-level shell rates, by tier:

| Tier | Trials with ≥1 shell | % of trials |
|---|---|---|
| Primary | 185/76,903 | 0.24% |
| Secondary | 2,471/76,903 | 3.21% |
| Other pre-specified | 1,788/76,903 | 2.33% |
| Post-hoc | 25/76,903 | 0.03% |

## Figure 1

![Horizontal bar chart of NOT_POSTED shells as a percentage
of outcomes in each tier, in 76,903 interventional trials
with posted results on 2026-12-30. Primary: 0.20%
(341/174,881). Post-hoc: 1.77% (39/2,200). Secondary:
2.62% (11,541/441,049). Other pre-specified, where
reporting is optional: 26.81% (7,763/28,954).](figures/figure1.png)

Caption: shell rate by outcome tier. The other
pre-specified bar is not comparable as a completeness
failure, because reporting that tier is optional.
Full alt text: `figures/figure1_alt.txt`.

## Due-date decomposition

Secondary shells (n = 11,541), split by whether the data
could plausibly still be coming. Legs A+C+D+D2 (52.4%)
are prestated-rule exclusions, not adjudicated
not-yet-due, and are **not** counted as stale.

| Leg | Meaning | n | % of shells |
|---|---|---|---|
| A | Future anticipated date | 2,516 | 21.8% |
| B | Anticipated date already past | 820 | 7.1% |
| C | No date, trial not completed | 1,468 | 12.7% |
| D | No date, completed, results 2024+ | 1,720 | 14.9% |
| D2 | No date, terminated, results 2024+ | 340 | 2.9% |
| E | No date, completed, results pre-2024 | 3,984 | 34.5% |
| F | No date, terminated, results pre-2024 | 693 | 6.0% |

Leg B includes 280 shells in completed trials with results
first posted pre-2024. Leg F is reported apart: in
terminated trials, "never collected" is plausible.
Of leg E outcomes, 95.9% (3,821/3,984) also completed
before 2024 and 79.1% (3,152/3,984) by 2019, with 54
missing completion dates, so leg E is not mainly an
interim-posting artifact. Anticipated dates, when
present, include far-future years (to 2055/2099/3333);
leg A therefore contains some implausible dates and is
an exclusion rule, not proof data are coming.

The same legs for every tier are in `results/tables.csv`
(73 aggregate rows; canonical values there and in
`results/summary.json`).

## Hand-coding

Hash sample of 160 stale secondary shells (139 trials),
drawn from the completed + results-pre-2024 pool of
4,405, which includes dated shells (13/160 sampled).
This pool is not leg E (3,984, no date by definition);
the unexplained rate below is pool-scoped and must not
be quoted as leg-E-specific or multiplied by 3,984.

- Unexplained: 146/160 = 91.3% (Wilson 85.8–94.7).
- Documented explanation, pass 1: 14/160 (8.8%).
- Documented not-yet-due / not-collected: only 3/160
  (1.9%) — 2 future anticipated dates and
  1 "not evaluated due to funding".
- Anticipated date present: 13/160 (2 future, 11 past).
- Description missing: 51/160.
- Semantic classes: efficacy/other 118, quality-of-life /
  patient-reported 16, safety 14, long-term/survival 10,
  pharmacokinetic/pharmacodynamic 2. No dominant
  legitimate class.

Pass 1 was a manual semantic read. Pass 2 was an
independent prestated lexical rule coder (dictionary fixed
before comparison): documented 15/160; agreement
157/160 = 98.1%, Cohen's kappa 0.886.
Disclosure: pass 2 is a rule coder, not a second human.
Independent second-coder replication (fresh sample
n=120 from the same 4,405 pool, pool size re-matched
exactly): unexplained 110/120 = 91.7%, documented
legitimate reason 4/120 = 3.3%, manual-vs-rule
agreement 98.3%, kappa 0.891. Per-item agreement with
the first coder is impossible (identifiers deleted,
samples overlap 7/120), so replication is at rate
level. "Unexplained" means no explanation in the coded
registry fields only, in a place no note is required.

## Breakdowns (descriptive only)

Secondary shell rate by results-first-post era,
descriptive only. No era-by-leg table is shipped, so
how much of the recent rise is not-yet-due composition
is not quantified here. No causal era claim is made,
and era is not a diligence or trend ranking.

| Era | Shells / outcomes | % |
|---|---|---|
| ≤2018 | 3,222/170,376 | 1.89% |
| 2019–21 | 1,425/103,119 | 1.38% |
| 2022–23 | 1,232/55,076 | 2.24% |
| 2024–25 | 3,486/78,210 | 4.46% |
| 2026 | 2,176/34,268 | 6.35% |

By lead sponsor class (secondary outcomes):

| Sponsor | Shells / outcomes | % |
|---|---|---|
| Industry | 4,462/278,970 | 1.60% |
| Other | 6,146/136,664 | 4.50% |
| NIH | 359/14,021 | 2.56% |
| Federal | 201/5,580 | 3.60% |
| Network | 264/4,519 | 5.84% |

Leg E by sponsor: Other 2,449; Industry 1,198;
Federal 125; Network 109; NIH 21; these sum to 3,902,
with 82 leg-E shells in sponsor classes not itemised
in the shipped tables. Sponsor gradients may reflect
applicability and composition, not diligence.

By phase (secondary outcomes): Phase 1 1.84%
(700/38,039), Phase 2 2.20% (3,160/143,315),
Phase 3 2.21% (2,817/127,363), Phase 4 1.97%
(823/41,677), other/no phase 4.46% (4,033/90,386).

By trial status (secondary outcomes): completed 1.91%
(7,039/368,121), terminated 1.90% (1,174/61,889),
active-not-recruiting 29.38% (3,035/10,331) — the last is
interim posting, not staleness. Sponsor, phase, and status
gradients are descriptive; composition is not adjusted,
and a gradient is not a quality ranking.

Primary shells are rare but per-outcome most consequential:
leg E 195 and leg F 76 of 341. Other pre-specified leg E
is 3,116, but that tier is optional reporting — context
only, never headline.

## What this does and does not show

Does show: empty outcome entries exist inside posted
results, concentrated by tier; a stale secondary leg with no anticipated date of 3,984 shells in 1,078 trials persists
years after completion, usually with no documented
explanation in the record.

Does not show: suppression, non-compliance, outcome
switching, that data were never collected, or that data
are absent from publications. Applicability under
FDAAA/42 CFR 11.48 was not determined for any trial
here, so no compliance rate follows from these counts;
the analytic "stale" rule (results pre-2024) is not the
legal reporting clock. 42 CFR 11.48 requires primary
and secondary outcome tables for applicable trials only
for data collected, and the anticipated posting date
is optional.

## Methods

Universe: interventional trials with posted results
(`AREA[HasResults]true AND AREA[StudyType]INTERVENTIONAL`),
ClinicalTrials.gov API v2, snapshot 2026-12-30.
Full census, not a sample, for all counts above.
Fields fetched are listed in `data/README.txt`.
Outcome-level denominator: all outcome measures in the
results module, by type × reporting status. Missing
reportingStatus: 808 secondary and 361 primary
outcomes are in denominators but not shell numerators;
if all 808 were shells the secondary rate would be
2.80% instead of 2.62%.
Trial-level rate: trials with ≥1 shell of the tier,
over all trials in the stratum. Legs A–F are defined in
`PRESTATE.md`, written before the census, with kill
criteria scored there; none fired. Aggregates only:
no row-level data, trial identifiers, or free text are
shipped; raw and hand-coding dumps were deleted after
coding. Records are as currently posted at snapshot;
later registry updates are not reflected.

## Prior work

No prior public reporting-status-by-tier census and no
external analyst receipt using NOT_POSTED shells was
found (searched 2026-12-30: reportingStatus /
NOT_POSTED / anticipated-posting queries, AACT,
GitHub). Registry-operational use does exist:
ClinicalTrials.gov PRS added "Unreported Primary and
Secondary Outcome count" columns in September 2017 and
an "Incomplete Results - per FDAAA" problem type in
March 2018 (register.clinicaltrials.gov/prs/html/
whats-new.html). The field is also carried in schemas
(AACT outcome tables; ClinicalTrialsHub). Absence of a
documented external downstream user is a stated limit
of this record, not a novelty proof; shells carry no
measurement rows, so most analysis pipelines exclude
them automatically.

Sources:
- https://www.law.cornell.edu/cfr/text/42/11.48
- https://clinicaltrialdisclosureservices.com/guides/outcome-measures
- https://arxiv.org/pdf/2512.08193
- https://hiv-vax.forestry.md/hiv-vax/sources/nct04915768-hvtn300-registry-results/

## Pending gates

Done pre-publication: independent fresh-download rerun
MATCH exact on every headline cell (two supporting
completion-year cells corrected: 95.9% pre-2024,
79.1% by 2019, 54 missing dates disclosed);
second-coder rate replication n=120 (above); claims,
accessibility, screen, and attacker audits (attacker
20/30, headline-conditional on the stale leg leading).
Still owed before any status change: freeze-window
refresh, per-item second coding, leg-E-only hand
redraw, applicable-trial (ACT) filtered leg E.
- Kill triggers that would retire the headline: a prior
  tier census surfaces, or human recoding finds ≥60% of
  stale shells documented not-yet-due / not-collected
  (observed 1.9%).

## Reproduction

One command, from this folder:

    bash reproduce.sh

It fetches the live ClinicalTrials.gov API v2 census into
scratch outside this package, prints MATCH or DRIFT for
the headline counts against the frozen 2026-12-30 snapshot
in `results/summary.json`, and rebuilds
`figures/figure1.png` from the frozen `results/tables.csv`.
The registry is live, so a later rerun is expected to
drift; drift does not overwrite the frozen results.
The hand-coding leg cannot be regenerated by code (manual
pass; identifiers deleted) — reproduction status is
therefore aggregates-only for the census, not full.

## Data provenance and redistribution

Source: ClinicalTrials.gov (U.S. National Library of
Medicine), API v2, snapshot 2026-12-30. This package ships
derived aggregates only; no row-level registry data are
redistributed. Registry data remain under the
ClinicalTrials.gov Terms and Conditions and are not
relicensed here. See `data/README.txt`.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil): census code, hand-coding pass 1
and the prestated rule coder, figure, and drafting were
AI-executed under human direction and prestated kill
criteria. Responsibility for the work is Tanmay Patil's.
Not peer-reviewed.

## How to cite

Patil, T. (2026). *Empty outcome shells inside posted
ClinicalTrials.gov results, by outcome tier.*
Biology Research Records. Preliminary record,
snapshot 2026-12-30. Cite the commit you read, with the
Preliminary status and qualifiers attached.
See `CITATION.cff`.

## License

Code: MIT (`LICENSE-MIT`). Written notes, figure, and
derived aggregates: CC BY 4.0 (`LICENSE-CC-BY-4.0`).
ClinicalTrials.gov registry data are not relicensed.

## Repository layout

- `README.md` — this record
- `PRESTATE.md` — prestated estimands and kill criteria
- `CHANGELOG.md` — dated status and correction log
- `CITATION.cff` — citation metadata
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0`
- `reproduce.sh`, `requirements.txt`
- `code/01_fetch_and_analyze.py` — census fetch + aggregates
- `code/make_figures.py` — figure from frozen tables
- `data/README.txt` — provenance; no row-level data
- `results/summary.json` — frozen headline values
- `results/tables.csv` — 73 aggregate rows
- `results/aggregates.json` — same aggregates, structured
- `figures/figure1.png`, `figures/figure1_alt.txt`
- `GATE-EVIDENCE.md` — gate and staging evidence
