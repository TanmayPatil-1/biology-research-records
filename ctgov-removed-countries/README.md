# A whole country is removed from the record in 23.35% of ever-multicountry trials (7.97% of trial-countries)

**Status: Preliminary** — AI-assisted research record, 2026-12-30. Not
peer-reviewed. Not clinical guidance. Registry-record audit only.
Record-history hand-validation is still owed (see Caveats); this record
is published as Preliminary with that limitation attached, and no
mechanism, timing, or conduct language is licensed until that gate
passes.

[← All records](../README.md)

## Plain-language summary

ClinicalTrials.gov is the U.S. registry where trials list, among other
things, the countries where they have study sites. When every site in a
country is deleted from a trial's record, the registry remembers the
country in a derived field called `removedCountries`. This record
counts how often that has happened.

- Of 187,525 interventional trials (trials that test an intervention,
  as opposed to purely observational studies) starting in 2015–2022,
  14,876 (7.93%) ever listed at least two countries — "ever" meaning
  currently listed, removed, or both.
- Of those 14,876 ever-multicountry trials, 3,474 (23.35%) had at
  least one whole country removed from the record by the 2026-12-29
  snapshot. Counting country-by-country instead of trial-by-trial,
  8,516 of 106,895 ever-listed trial-countries (7.97%) were removed.
  Quote both grains together (see Caveats).
- The trial-level share mostly tracks footprint (how many countries a
  trial ever listed): 485/4,655 (10.42%) of trials that ever listed
  exactly 2 countries had a removal, versus 1,560/3,626 (43.02%) of
  trials that ever listed 10 or more.
- Outside the denominator: 824 trials that ever listed exactly one
  country and removed it. In total 993 removed trials currently list
  no country: those 824 plus 169 ever-multicountry trials that are
  inside the denominator and numerator.
- Per country (share of ever-multicountry trials ever listing it where
  it is now removed; countries ever-present in at least 1,000 such
  trials; raw, unadjusted for footprint/status/era, descriptive only):
  highest Romania 156/1,079 (14.46%), Mexico 165/1,389 (11.88%),
  Switzerland 165/1,470 (11.22%); lowest United States 347/9,861
  (3.52%), Japan 109/2,208 (4.94%), Poland 189/3,635 (5.20%). The
  United States is removed in many trials in absolute count (347) but
  at the lowest rate of any large country, because it is listed in so
  many trials.
- Nothing here shows why a country was removed, whether it ever
  enrolled anyone, or whether participants were affected. The reasons
  are not in this field, and the timing of removals is not measured
  here.

## Caveats — read first

> **Headline and qualifiers are inseparable.** Among interventional
> trials starting 2015–2022 that ever listed at least two countries on
> ClinicalTrials.gov, **3,474 of 14,876 (23.35%, Wilson 95% CI
> 22.68–24.04 — a superpopulation interval on a census) had at least
> one whole country removed from the record** at the 2026-12-29
> registry snapshot, and **8,516 of 106,895 ever-listed
> trial-countries (7.97%) were in the removed set**. Quote both grains
> together: the trial-level 23.35% rises mechanically with how many
> countries a trial listed (10.42% for exactly 2 countries; 43.02%
> for 10 or more), and ever-country bins are partly outcome-dependent
> (a trial with 9 current + 1 removed country lands in the 10+ bin as
> a numerator case). Under a currently-multicountry denominator
> (currently listing ≥2 countries) the share is 2,742/14,144 =
> 19.39%; 732 of the 3,474 removed trials currently list fewer than
> 2 countries and enter the ever-multicountry denominator only via
> removed countries. Era sensitivity (mandatory, both grains):
> 2015–16 starts are a different regime, not a trend — per-instance
> removal 13.60% (2015) and 11.13% (2016) vs 6.25–6.81% in each of
> 2017–2022; restricting to 2017–2022 gives 22.50% trial-level and
> 6.61% per-instance, vs pooled 23.35%/7.97%. Quote the 2017–22 pair
> alongside the pooled pair; the pooled per-instance rate must not be
> read as a stable rate. Removals cluster within trials: 398 trials
> removing ≥5 countries hold 44.08% of removed instances, so country
> instances are not independent and 7.97% is a descriptive share, not
> an independent per-country probability. "Removed from the record"
> means the registry's `removedCountries` field lists the country —
> every facility in that country was removed from the study record by
> the sponsor or investigator. It does **not** mean sites closed, a
> country dropped out operationally, anyone was or was not enrolled
> there, or that anything improper happened: a removed country may
> have been planned and never opened, opened and enrolled nobody,
> enrolled and closed early, or removed as an administrative
> correction, and this snapshot cannot tell those apart. The
> denominator is ever-multicountry trials only (14,876 of 187,525
> interventional trials starting 2015–2022), never all trials.
> Removal is *net* at snapshot: a country removed and later re-added
> is invisible, so, conditional on `removedCountries` being accurate
> (history unvalidated, next sentence), 23.35% is net removal at
> snapshot and a lower bound on ever-removed. **Record-history
> hand-validation is still owed: history endpoints returned 404/403
> and were not bypassed, extraction concordance (30/30) is not
> history confirmation, and removal timing/earlier-version presence
> are unmeasured; cite only as Preliminary record-churn prevalence,
> with no mechanism, timing, or conduct language, until that gate
> (K6 in `PRESTATE.md`) passes.** This record makes no first,
> discovery, or priority claim; novelty is search-bounded and
> narrowed as described in [Prior work](#prior-work).

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's.
Status does not transfer or inherit through citation, grouping, or
linking.

## Contents

- [`README.md`](README.md) — this record.
- [`PRESTATE.md`](PRESTATE.md) — pre-stated kill criteria, verbatim,
  with outcome pointer.
- [`CHANGELOG.md`](CHANGELOG.md) — dated entries.
- [`code/01_fetch_and_analyze.py`](code/01_fetch_and_analyze.py) —
  census download and aggregation (standard library only); writes
  aggregates only.
- [`code/make_figures.py`](code/make_figures.py) — Figure 1 from
  `results/summary.json`.
- [`results/summary.json`](results/summary.json) — frozen aggregates
  (headline numbers trace here; internal verification exceptions are
  listed in Methods).
- [`results/tables.csv`](results/tables.csv) — flat aggregate tables
  by cohort and stratum.
- [`figures/fig1-removed-countries.png`](figures/fig1-removed-countries.png)
  — Figure 1.
- [`data/README.txt`](data/README.txt) — provenance; why raw data are
  not shipped.
- [`reproduce.sh`](reproduce.sh), [`requirements.txt`](requirements.txt)
  — reproduction (scratch outside the tree, MATCH/DRIFT per headline).
- [`LICENSE-MIT`](LICENSE-MIT), [`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)
  — licenses with registry carve-out.

Sections: [Claim](#claim) · [Headline results](#headline-results) ·
[What this does and does not show](#what-this-does-and-does-not-show) ·
[Methods](#methods) · [Prior work](#prior-work) ·
[Pending gates](#pending-gates) · [Glossary](#glossary) ·
[Reproduction](#reproduction) ·
[Data provenance and redistribution](#data-provenance-and-redistribution) ·
[AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) ·
[License](#license)

## Claim

Falsifiable claim: in the primary cohort defined in Methods, at least
10% of ever-multicountry interventional trials starting 2015–2022 have
a non-empty `removedCountries` field at snapshot, with the
country-instance removal rate and per-country ever-present rates as
reported. Observed: 23.35% trial-level, 7.97% country-instance-level;
2017–22 sensitivity 22.50%/6.61%; currently-multicountry sensitivity
19.39%.

Kill/downgrade criteria were pre-stated before the census pull
(`PRESTATE.md`). Scorecard:

| Criterion | Outcome |
|---|---|
| K1 headline ≥10% | Pass (23.35%) |
| K2 withdrawn+terminated ≤50% and completed ≥25% of removed trials | Pass (24.3% / 57.2%; completed 1,988/3,474, terminated 758/3,474, withdrawn 87/3,474) |
| K3 sponsor gradient | Pass as written (10.60pp raw; Phase 2 +12.63pp, Phase 3 +12.72pp crude, footprint-confounded), but standardization collapses the gap (see Headline results), so the raw gradient is not headlined as behavior |
| K4 re-add/name artifacts | Pass: removed ∩ current = 0/3,474 (definitionally disjoint); expanded rename check 3/4,298 = 0.07% of all removed trials — artifacts are ≈0, not 0 |
| K5 denominator sensitivity | **Partially triggered**: constructed sensitivity adding ever-single-country removals to both sides gives 4,298/15,700 = 27.38% (+4.0 points; not a population share — the denominator excludes ever-single non-removed trials; ever-≥1-country share is 4,298/175,249 = 2.45%); zero-current-country trials are 993 of 4,298 removed trials (23.1%, of which 701/993 = 70.6% withdrawn), so the excluded mass is disclosed wherever the headline appears |
| K6 record-history hand-validation | **Not assessable — still owed**: history endpoints returned 404/403 (not bypassed); extraction concordance was 30/30 but that is not history confirmation. Published Preliminary under explicit waiver with the limitation in Caveats and How to cite; no mechanism language until K6 passes |
| K7 novelty | Pass, narrowed: a prior public registry-wide removed-country count exists at row grain (EClinCloud 2026, see Prior work); no census of the ever-multicountry trial-level share with per-country ever-present rates and footprint conditioning was found in these searches |
| K8 per-country magnitude | Pass (Romania 14.46%; United States 3.52%) |

## Headline results

Primary cohort: interventional, StartDate 2015–2022, snapshot API v2
dataTimestamp 2026-12-29. Secondary cohorts are reported separately
and never pooled into the headline: 2010–2014 starts
2,291/8,131 = 28.18% trial-level, 12.80% per-instance; 2023–2024
starts 642/3,511 = 18.29%, 5.27% per-instance. Older cohorts have had
longer to remove a country and recent cohorts are right-censored (less
time to remove), so the era gradient mixes exposure time, registry
practice, and any real change — do not read it as a trend estimate.
By start year within the primary cohort (trial-level): 2015:
485/1,768 = 27.43%; 2016: 420/1,688 = 24.88%; 2017: 426/1,816 =
23.46%; 2018: 436/1,865 = 23.38%; 2019: 379/1,841 = 20.59%; 2020:
416/1,873 = 22.21%; 2021: 499/2,187 = 22.82%; 2022: 413/1,838 =
22.47%. Per-instance by start year is in `results/summary.json`
(`instance_by_start_year`): 13.60% (2015), 11.13% (2016), then flat
6.25–6.81% (2017–2022) — a regime break concentrated in 2015–16
(mass/zero-current removals cluster there), not a trend. Mandatory
era sensitivity: 2017–2022 = 2,569/11,420 = 22.50% trial-level and
5,429/82,098 = 6.61% per-instance.

| Stratum (primary, ever-multicountry denominator) | Removed ≥1 country | Denominator | % |
|---|---:|---:|---:|
| All ever-multicountry (trial grain) | 3,474 | 14,876 | 23.35% |
| Country instances (instance grain) | 8,516 | 106,895 | 7.97% |
| 2017–2022 only (trial grain) | 2,569 | 11,420 | 22.50% |
| 2017–2022 only (instance grain) | 5,429 | 82,098 | 6.61% |
| Currently multicountry sensitivity | 2,742 | 14,144 | 19.39% |
| Ever listed exactly 2 countries | 485 | 4,655 | 10.42% |
| Ever listed 3–4 countries | 488 | 3,093 | 15.78% |
| Ever listed 5–9 countries | 941 | 3,502 | 26.87% |
| Ever listed 10+ countries | 1,560 | 3,626 | 43.02% |
| Sponsor INDUSTRY (raw, footprint-confounded) | 2,944 | 11,432 | 25.75% |
| Sponsor OTHER (raw, footprint-confounded) | 434 | 2,864 | 15.15% |
| Status COMPLETED | 1,988 | 8,958 | 22.19% |
| Status TERMINATED | 758 | 2,461 | 30.80% |
| Status WITHDRAWN | 87 | 225 | 38.67% |
| Status RECRUITING | 114 | 705 | 16.17% |
| Excluding withdrawn+terminated | 2,629 | 12,190 | 21.57% |

Sponsor class is the lead sponsor's registry class, not the funder.
The crude INDUSTRY−OTHER gap is 10.60pp; it collapses under direct
standardization to the pooled ever-multicountry mix (exact values in
`results/summary.json`, `sponsor_standardized`): 0.35pp
(status×footprint-bin; 23.08% vs 22.73%) to 2.33pp (footprint-only, finer bins; 23.34% vs 21.01%)
depending on binning — i.e. mostly footprint composition, with a
small residual that is itself finer-footprint/era-confounded. Within
coarse ever-country-count bands, INDUSTRY vs OTHER: exactly 2
countries 273/2,739 = 9.97% vs 183/1,638 = 11.17% (reversed); 3–4:
364/2,238 = 16.26% vs 105/707 = 14.85%; 5–9: 809/2,999 = 26.98% vs
104/388 = 26.80%; 10+: 1,498/3,456 = 43.34% vs 42/131 = 32.06%
(OTHER denominator small; finer footprint within 10+ is not separated
here). Do not quote the raw gap as sponsor behavior. Small sponsor
strata (NIH 40/217 = 18.43%, NETWORK 36/223 = 16.14%, OTHER_GOV
14/115 = 12.17%) are in `results/tables.csv`; do not rank them
without their denominators.

Depth and clustering among the 3,474 removed trials: median 1 country
removed; 1,478 (42.5%) removed at least 2 and 851 (24.5%) at least 3
(maximum 42); median share of ever-listed countries removed 22.1%;
median ever-listed countries 8, versus 4 among all ever-multicountry
trials. Removals cluster: 398 trials removing ≥5 countries (11.46% of
removed trials) hold 3,754/8,516 = 44.08% of removed instances, and
trials removing ≥2 hold 76.56%; country instances are not
independent, so 7.97% is a descriptive census share. 186 distinct
countries were ever listed within the primary ever-multicountry set;
142 were removed in at least one trial. Per-country rates below are
raw and unadjusted for footprint/status/era; descriptive only.
Ever-single-country trials listing a country are excluded from every
per-country denominator.

![Two-panel bar chart: removal share rises with countries ever listed (10.42% to 43.02%); per-country rates range from Romania 14.46% to United States 3.52%. Record churn only.](figures/fig1-removed-countries.png)

*Figure 1. Removal from the record is common at trial level (23.35% of
ever-multicountry trials; 2017–22: 22.50%) but is 7.97% at
country-instance level (2017–22: 6.61%), and the trial-level share
rises with footprint (Panel A). Per-country rates use
ever-multicountry ever-present denominators, so count rankings invert
(Panel B). Primary cohort, snapshot 2026-12-29; "removed" is net at
snapshot and reasons are unobserved.*

Figure data:

| Panel | Group | Removed | Denominator | % |
|---|---|---:|---:|---:|
| A | Exactly 2 countries ever listed | 485 | 4,655 | 10.42% |
| A | 3–4 countries | 488 | 3,093 | 15.78% |
| A | 5–9 countries | 941 | 3,502 | 26.87% |
| A | 10+ countries | 1,560 | 3,626 | 43.02% |
| A | All ever-multicountry | 3,474 | 14,876 | 23.35% |
| B | Romania | 156 | 1,079 | 14.46% |
| B | Mexico | 165 | 1,389 | 11.88% |
| B | Switzerland | 165 | 1,470 | 11.22% |
| B | Portugal | 108 | 1,012 | 10.67% |
| B | Ukraine | 125 | 1,186 | 10.54% |
| B | Poland | 189 | 3,635 | 5.20% |
| B | Japan | 109 | 2,208 | 4.94% |
| B | United States | 347 | 9,861 | 3.52% |

Panel B shows the top 5 and bottom 3 among countries ever-present in
at least 1,000 primary ever-multicountry trials.

## What this does and does not show

Does show: how often a whole country disappears from a multicountry
trial's registry record (net at snapshot), at both trial and
country-instance grain; how that share depends on footprint;
per-country removal rates on ever-present denominators; and that hard
snapshot artifacts are ≈0 in this census (removed ∩ current =
0/3,474, definitionally disjoint; expanded rename check 3/4,298 =
0.07%).

Does not show: that sites closed or countries dropped out
operationally; whether a removed country was ever activated or
enrolled anyone; when removal happened relative to start or
completion; why it happened (planned-never-opened,
activated-enrolled-nobody, enrolled-then-closed, and administrative
correction are inseparable in snapshot data); participant impact;
misconduct or non-compliance; or a time trend (era mixes exposure and
censoring). Context that never-enrolling sites are plausibly common —
about 11% of activated sites enrolled nobody in 2008–2010 Phase II/III
trials in Tufts CSDD data reported by
[RAPS](https://www.raps.org/resource/study-clinical-trial-site-activation-enrollment.html),
with more recent site-performance context in
[Lamberti et al. 2024](https://link.springer.com/article/10.1007/s43441-024-00638-1)
— is site-grain, dated, and not a country-removal estimate.

## Methods

Source: ClinicalTrials.gov API v2, `GET
https://clinicaltrials.gov/api/v2/studies`, snapshot dataTimestamp
2026-12-29T10:00:05 (API version 2.0.5), census run 2026-12-30. One
query per start year 2010–2024:

```
filter.advanced=AREA[StudyType]INTERVENTIONAL AND AREA[StartDate]RANGE[YYYY-01-01,YYYY-12-31]
countTotal=true, pageSize=1000, format=json
fields=NCTId,LeadSponsorClass,Phase,OverallStatus,StartDate,
  PrimaryCompletionDate,CompletionDate,LastUpdatePostDate,
  StudyFirstPostDate,EnrollmentCount,EnrollmentType,LocationCountry,
  RemovedCountry,StudyType,InterventionType,HasResults
```

Paginated by `pageToken` with a 0.3 s page delay. Fetched count was
asserted equal to `totalCount` per year and NCT IDs asserted unique:
324,277 interventional trials starting 2010–2024 (primary 2015–2022:
187,525; secondary 2010–2014: 76,171; 2023–2024: 60,581).
Observational trials are excluded; trials with no StartDate are
outside the cohort filter entirely.

Definitions. Current countries: distinct `country` values in
`protocolSection.contactsLocationsModule.locations`. Removed
countries: `derivedSection.miscInfoModule.removedCountries`. Per the
[ClinicalTrials.gov glossary](https://clinicaltrials.gov/glossary), a
removed location country appeared under listed location countries but
was removed from the study record by the sponsor or investigator, and
is listed there when all its facilities were removed from the record.
Ever-multicountry denominator: |current ∪ removed| ≥ 2. Numerator:
`removedCountries` non-empty. Trials with no current and no removed
country (12,276 in the primary cohort) and ever-single-country trials
are outside the denominator; the removed subset of the latter (824,
all currently listing no country) is disclosed in Caveats, as are the
993 removed trials currently listing no country (824 ever-single plus
169 ever-multicountry inside the denominator and numerator).
Percentages are rounded to two decimals; Wilson 95% intervals are in
`results/summary.json` and are superpopulation intervals on a census.
Aggregates only are shipped; no per-trial rows or NCT list.

Validation performed. (1) Re-add overlap: removed ∩ current =
0/3,474 primary removed trials — the field is definitionally disjoint
at snapshot, so remove-then-re-add churn is invisible and 23.35% is
net removal. (2) Name-change artifacts: expanded rename-pair check
(including Serbia/Yugoslavia historical pairs; list in
`code/01_fetch_and_analyze.py`) finds 3/4,298 = 0.07% of all removed
trials — artifacts are ≈0, not 0. (3) Extraction concordance: a seeded
(20261230) sample of 30 primary removed trials re-fetched as single
full records matched the census rows on current-country sets 30/30
and removed sets 30/30. This validates extraction only. (4) Internal
verification not shipped as aggregates: an independent recompute with
fresh code reproduced every headline count exactly from the census
cache, a full fresh refetch of start-year 2019 matched the cache
record-for-record on current/removed country sets, a second seeded
sample of 30 single records matched 30/30, an independent fresh pull
of the primary cohort (2026-12-30, same snapshot) reproduced 62/62
checked aggregates exactly, and an independent January-start slice
replication (interventional, January starts 2015–2024, n=26,028)
found 346/1,487 = 23.3% ever-multicountry removal, consistent with
the census; slice numbers are not census estimates and are not in
`results/`. (5) Full fresh-download rerun of the shipped
`./reproduce.sh` at publication time: see CHANGELOG for MATCH/DRIFT.

History route: direct record-history endpoints were probed and are
not publicly feasible from the originating environment —
`GET /api/v2/studies/{NCT}/history` returned 404 and the internal
`/api/int/studies/{NCT}/history` route returned 403; neither was
bypassed. Removal timing, facility-status trajectories, and
version-by-version confirmation are therefore unmeasured here.

## Prior work

Search-bounded novelty only; no priority claim. Searches run
2026-12-30 covered `removedCountries` definition/census, "removed
countries" ClinicalTrials.gov census, "removed location countries"
analysis, multicountry trials dropped/never-opened, and AACT removed
countries. Found: the glossary definition (above); the field in AACT
(current schema: `countries` table with a `removed` flag); a prior
public registry-wide removed-country count at row grain —
[EClinCloud (Aug 2026)](https://www.eclincloud.com/insights/2026-08-protocol-complexity-study-build-burden)
reports 35,778 of 808,912 AACT `countries` rows flagged removed
(4.42%), all study types/eras — which does not use an
ever-multicountry denominator, trial-level share, per-country
ever-present rates, or footprint conditioning; single-trial mentions
of the field; registry-history methods
([Carlisle 2022, cthist](https://pmc.ncbi.nlm.nih.gov/articles/PMC9249399/));
current-geography and migration censuses that do not measure removal
([global migration 2006–2012](https://pubmed.ncbi.nlm.nih.gov/29489839/);
[differential globalization, industry vs non-industry](https://pmc.ncbi.nlm.nih.gov/articles/PMC4681996/);
[Drain et al. 2018](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0192413));
site-activation/zero-enrolling-site literature (Tufts CSDD via RAPS
and Lamberti et al. 2024, above); and commercial registry-change
trackers that sell this signal (e.g.
[DataLookout](https://datalookout.com/blog/2026-08-22-how-to-get-alerted-when-a-clinicaltrials-gov-record-changes),
[Avina](https://www.avina.io/signals-library/clinical-trial-registry-record-change-revealing-a-protocol-amendment-enrollment-reset-site-expansion-or-program-suspension)).
Bounded claim only: no census of the ever-multicountry trial-level
removed-country share with per-country ever-present rates and
footprint conditioning was found in these searches — never "first."
The phenomenon itself is neither new nor hidden; this record must not
be read as discovering site closures.

## Pending gates

Preliminary until the following are resolved.

1. **Record-history hand-validation (owed, hard gate for any
   mechanism language and for Settled status).** About 30 seeded
   removed trials checked against public Record History pages or
   another authorized history source: confirm earlier-version
   presence, removal timing versus start/completion, and location
   status in the version before removal. History endpoints returned
   404/403 from the originating environment and were not bypassed.
   This record is published Preliminary under explicit waiver with
   this limitation attached in Caveats and How to cite; claims stay
   at record-churn prevalence and per-country rates only.
2. Era/censoring sensitivity if era comparisons are ever headlined
   beyond the mandatory 2017–22 pair (completed-only primary removal
   is 1,988/8,958 = 22.19%; excluding withdrawn+terminated 21.57%).
3. Per-country standardization (footprint×status×era) before any
   adjusted country ranking; current ranking is raw/descriptive.

## Glossary

- **Ever-multicountry**: currently listed countries ∪ removed
  countries has size ≥2.
- **Ever-present** (per country): ever-multicountry trials that ever
  listed the country (current or removed).
- **Country-instance / trial-country**: one trial–country pair;
  instance grain counts pairs, trial grain counts trials.
- **Net at snapshot**: removal state at the 2026-12-29 snapshot;
  remove-then-re-add is invisible.
- **Footprint**: number of countries a trial ever listed.
- **Lead sponsor class**: registry class of the lead sponsor
  (INDUSTRY, OTHER, NIH, …), not the funder.
- **Right-censored**: recent cohorts have had less time for a removal
  to occur/be recorded.
- **Wilson CI**: Wilson score interval; here a superpopulation
  interval on a census, not sampling error of the census itself.
- **Record churn**: changes to the registry record; not operational
  site/country events.

## Reproduction

Run `./reproduce.sh` (fallback: `bash reproduce.sh`). It downloads
from the live ClinicalTrials.gov API v2 into scratch space **outside**
the package tree (`$OPENBIOLOGY_SCRATCH`, else `$RECORD_SCRATCH`, else
a fresh `mktemp -d` deleted on exit; scratch inside the tree is
refused; reused cache years are recorded in the output
`snapshot.cache_reused_years`), regenerates `summary.json`,
`tables.csv`, and Figure 1 there, compares headline counts against the
committed `results/summary.json`, prints MATCH/DRIFT per headline (the
registry is live, so DRIFT over time is expected and reported, not
failed), and ends with `REPRODUCE_STATUS=FULL` on completion. Network
needs: about 330 paginated list requests at 0.3 s delay plus 30
single-record hand-check requests at 0.4 s delay; a 429 rate-limit
response is a hard stop in the analysis code. Expect tens of minutes on a fresh download
(publication-time fresh run ≈27 min for the census download/analysis;
see CHANGELOG). Analysis is Python 3
standard library only; the figure needs the pinned
`matplotlib==3.6.3` in `requirements.txt`, installed into a scratch
venv (network) only if that exact version is not already importable.

## Data provenance and redistribution

Source: ClinicalTrials.gov API v2, snapshot dataTimestamp
2026-12-29T10:00:05, run 2026-12-30. Aggregates only in this package;
no participant-level or per-trial data. See `data/README.txt`.
Registry content remains under its own terms — see the License
carve-out.

## AI-use disclosure

Produced with substantial AI assistance: Muse agents directed by
Tanmay Patil performed scouting, the census and attacker analyses,
code, figure generation, and drafting of this record. Kill criteria
were pre-stated before the census pull (`PRESTATE.md`) and scored as
written, including the partially triggered K5, the narrowed K7, and
the not-assessable K6 published under explicit waiver. Verification
actually performed is listed in Methods and Pending gates; the open
history gate is disclosed rather than papered over. Responsibility
for the work is Tanmay Patil's.

## How to cite

Tanmay Patil, "A whole country is removed from the record in 23.35%
of ever-multicountry trials (7.97% of trial-countries)", Preliminary
AI-assisted research record, Biology Research Records, 2026-12-30,
https://github.com/TanmayPatil-1/biology-research-records/tree/main/ctgov-removed-countries
Cite the headline only with its qualifiers: ever-multicountry
denominator, both grains (23.35% of trials; 7.97% of ever-listed
trial-countries), 2017–22 sensitivity pair (22.50%/6.61%),
currently-multicountry sensitivity (19.39%), net-at-snapshot removal
from the record, reasons unobserved, excluded-mass disclosure, and
the owed record-history hand-validation (history endpoints 404/403,
not bypassed; extraction concordance is not history confirmation;
Preliminary record-churn prevalence only, no mechanism/timing/conduct
language).

## License

Code: MIT (`LICENSE-MIT`). Text/figures and derived aggregate
results: CC BY 4.0 (`LICENSE-CC-BY-4.0`). **Registry carve-out:**
ClinicalTrials.gov source data are not relicensed by either license;
they remain subject to the
[ClinicalTrials.gov Terms and Conditions](https://clinicaltrials.gov/about-site/terms-conditions)
and any third-party rights in sponsor-submitted content. No row-level
registry data are shipped.

[← All records](../README.md)
