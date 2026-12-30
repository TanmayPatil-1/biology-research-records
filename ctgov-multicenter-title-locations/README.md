# "Multicenter" in the official title, ≤1 listed location: 1,289/4,511 (28.57%) of completed interventional trials starting 2020–2025 (ClinicalTrials.gov snapshot 2026-12-30)

Multicenter-titled trials are 4,511/74,568 (6.05%) of completed interventional trials starting 2020–2025; the flagged 1,289 are 1.73% of that completed population. Discordance between two record fields only — this does not show which field is wrong.

**Status: Preliminary** — AI-assisted research record, 2026-12-30.
Not peer-reviewed. Not clinical guidance. A registry-record audit only:
it compares two fields in the same public record and says nothing about
whether any individual trial was well conducted. Pending gates are listed
under [Pending gates](#pending-gates); Preliminary is not Settled, and
neither status is peer review.

[← All records](../README.md)

New here? Start with the [plain-language summary](#plain-language-summary),
then read [Caveats — read first](#caveats--read-first) in full before
quoting any number.

## Plain-language summary

ClinicalTrials.gov is the U.S. registry where trials list, among other
things, an official title and the locations (study sites) where the trial
ran.

- Many trial records call themselves "multicenter" — or "multicentre",
  "multi-center", or "multi-centre" — in their official title (only
  those four forms were captured; other wordings such as "multi-site"
  or "multiple centers" were not). That word claims the study design
  involves more than one site; a title is a design claim, not proof of
  how the study was run.
- But the same record's structured location list often lists only one
  location. That location list is the field other researchers use to
  classify trials as single-center or multicenter (for example, the
  `has_single_facility` and `number_of_facilities` fields in AACT, a
  public database built from ClinicalTrials.gov).
- Among completed interventional trials (trials that test an
  intervention, as opposed to purely observational studies) that started
  in 2020–2025 and have a multicenter title in one of the four
  captured spellings,
  **1,289 of 4,511 (28.57%) list one or zero locations**: 1,287 list
  exactly one, and 2 list zero. With the plain spelling alone
  ("multicenter" / "multicentre"), it is 925 of 3,309 (27.95%).
- For comparison, completed trials whose official title contains
  "single-center" or "single-centre" (hyphenated forms only; plain and
  "single-site" wordings not captured, so this is not like-for-like
  with the multicenter capture) list two or more locations in
  29 of 1,152 cases (2.52%). Two records carry both title types and
  sit in both denominators.
- The discordance is concentrated in records **without posted results**
  at snapshot (1,199/3,215 = 37.29% list ≤1 location) versus with
  posted results (90/1,296 = 6.94%). The same direction holds in every
  sponsor class and phase stratum with adequate numbers in both
  results groups (INDUSTRY 31.85% vs 6.11%; OTHER 48.00% vs 20.22%;
  phase NA, 1, 1+2, 2, 2+3, 3, 4 alike); small cells (NIH, FED,
  NETWORK, OTHER_GOV, EARLY_PHASE1, missing phase) are uninformative.
  This is an association at snapshot, confounded by sponsor, phase,
  and completion recency/results-posting lag; it does not show that
  posting results causes location lists to be completed.
- Two independent hand codings of 150 flagged records each (see
  [Hand validation](#hand-validation)) found titles plainly describing
  the study itself as multicenter in 148/150 and 150/150 sampled
  records. In 15.07% (weighted) and 16.00% of sampled flagged records
  respectively, the record's own text explicitly states multiple sites
  or hospitals, consistent with location-list under-listing in at
  least those sampled records. These are sample estimates from record
  text only; they do not bound the population under-listing share.

## Caveats — read first

> **Headline and qualifiers are inseparable.** This is a *discordance*
> (a disagreement) between two fields in the same record at snapshot
> time (2026-12-30). It does not show which field is wrong: the title
> may overclaim, the location list may under-list (sites never entered,
> only the coordinating site listed, or sites removed after completion),
> or both. Never report this as "false multicenter claims,"
> non-compliance, or sponsor misconduct.
>
> The conditional denominator must always travel with the headline.
> Multicenter-titled trials are 4,511 of 74,568 (6.05%) of completed
> interventional trials starting 2020–2025, and the flagged 1,289 are
> 1.73% of that completed population. The 28.57% figure is a share of
> multicenter-titled trials only, never of all trials.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's.
Status does not transfer or inherit through citation, grouping, or
linking.

## Contents

- [`README.md`](README.md) — this record.
- [`CHANGELOG.md`](CHANGELOG.md) — dated entries.
- [`code/01_fetch_and_analyze.py`](code/01_fetch_and_analyze.py) —
  census download and aggregation from the ClinicalTrials.gov API
  (Python 3 standard library only); writes aggregates only.
- [`code/make_figures.py`](code/make_figures.py) — Figure 1 from
  `results/summary.json`.
- [`results/summary.json`](results/summary.json) — frozen aggregates
  (headline numbers trace here).
- [`results/tables.csv`](results/tables.csv) — 149 flat aggregate rows
  (era, status, sponsor, phase, enrollment, and posted-results splits;
  location-count distribution; population cross-tabs; hand validation).
- [`figures/fig1-multicenter-title-locations.png`](figures/fig1-multicenter-title-locations.png)
  — Figure 1 (alt text and data table below).
- [`data/README.txt`](data/README.txt) — provenance; why raw data are
  not shipped.
- [`reproduce.sh`](reproduce.sh), [`requirements.txt`](requirements.txt)
  — one-command reproduction (see [Reproduction](#reproduction)).
- [`LICENSE-MIT`](LICENSE-MIT), [`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)
  — licenses, with a registry-data carve-out (see [License](#license)).

Sections: [Headline results](#headline-results) ·
[Hand validation](#hand-validation) ·
[Why it matters](#why-it-matters) ·
[What this does and does not show](#what-this-does-and-does-not-show) ·
[Methods](#methods) · [Prior work](#prior-work) ·
[Pending gates](#pending-gates) · [Glossary](#glossary) ·
[Reproduction](#reproduction) ·
[Data provenance and redistribution](#data-provenance-and-redistribution) ·
[AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) ·
[License](#license)

## Headline results

Snapshot 2026-12-30, ClinicalTrials.gov API v2 (the registry's public
programming interface, version 2). Two full census runs (a census counts
every matching record, rather than sampling) gave identical results —
zero drift between runs. See [Methods](#methods) for exact definitions.

The table below shows, for each group, how many trials list one or zero
locations (written "≤1 location"), out of the group total, and that
share as a percent. The one exception is the "Reverse check" row, which
counts trials listing two or more locations ("≥2 locations").

| Group | Trials flagged / group total | Percent |
|---|---:|---:|
| Completed, started 2020–2025, four captured multicenter spellings — ≤1 location | 1,289 / 4,511 | 28.57% |
| — plain spelling only (multicenter / multicentre) | 925 / 3,309 | 27.95% |
| — hyphen spelling only (multi-center / multi-centre) | 364 / 1,202 | 30.28% |
| Completed, started 2015–2019, four captured spellings | 1,202 / 5,487 | 21.91% |
| Completed 2020–2025, with posted results | 90 / 1,296 | 6.94% |
| Completed 2020–2025, without posted results | 1,199 / 3,215 | 37.29% |
| — lead sponsor class INDUSTRY (selected sponsor classes; INDUSTRY+OTHER = 4,397 of 4,511) | 751 / 3,310 | 22.69% |
| — lead sponsor class OTHER | 497 / 1,087 | 45.72% |
| — actual enrollment 100 or more | 891 / 2,765 | 32.22% |
| — actual enrollment under 100 | 398 / 1,746 | 22.79% |
| Reverse check (not like-for-like; hyphenated forms only): "single-center/centre" title, ≥2 locations | 29 / 1,152 | 2.52% |
| Observational (not interventional; different location-reporting norms, no conditional population share computed), completed 2020–2025, four captured spellings | 512 / 1,066 | 48.03% |
| Brief-summary-only multicenter/multicentre (plain spelling, not in official title) | 321 / 968 | 33.16% |

Lead sponsor class is the registry's category for the lead sponsor
(for example INDUSTRY for a company sponsor, OTHER for most academic
and hospital sponsors); see the [Glossary](#glossary).

![Horizontal bar chart titled "Multicenter in the title, one or fewer locations listed; completed interventional trials, 2020–2025 starts (snapshot 2026-12-30)". Six bars, each labelled with its count, group total, and percent. All multicenter spellings: 1,289 of 4,511, 28.57 percent. Plain spelling only (multicenter or multicentre): 925 of 3,309, 27.95 percent. Hyphen spelling only (multi-center or multi-centre): 364 of 1,202, 30.28 percent. No posted results: 1,199 of 3,215, 37.29 percent. Posted results: 90 of 1,296, 6.94 percent. Reverse check, single-center title with two or more locations: 29 of 1,152, 2.52 percent. The first five bars are the share listing one or zero locations; the last bar is the reverse check. A note under the chart reads: discordance between two record fields; it does not show which field is wrong. The same numbers are in the table above.](figures/fig1-multicenter-title-locations.png)

*Figure 1. Share of completed interventional trials starting 2020–2025
with a multicenter title that list one or zero locations, overall, by
spelling, and by whether results are posted; plus the reverse check for
"single-center" titles. Snapshot 2026-12-30. Data: the table above and
`results/summary.json`.*

## Hand validation

Two independent codings, each n = 150 flagged records:

1. **First coding:** stratified random sample (75 plain-spelling,
   75 hyphen-spelling; seed 20261230; single coder, dual pass).
   In 20/150 the record's brief/detailed text explicitly states
   multiple sites/hospitals (design-weighted 15.07% of flagged
   records), consistent with location-list under-listing in at least
   those sampled records; 128/150 (weighted 84.17%, 95% CI 78.0–90.4)
   had no internal explanation in the searched text; 2/150 were
   generic/historical uses. Title self-reference was 148/150 in the
   sample (design-weighted ≈99.2%). Rule-vs-hand agreement for that
   coding was 89.33%, κ = 0.53, with the rule not fully specified in
   the shipped package — treat that statistic as descriptive only.
2. **Independent second coding (2026-12-30, pre-stated scheme):**
   fresh simple-random n = 150 from the flagged pool (pool replicated
   exactly: 1,289/4,511). Title self-reference 150/150 = 100%
   (Wilson 97.5–100); explicit under-listing evidence 24/150 =
   16.00% (11.0–22.7; strict sensitivity 13.33%); no internal
   explanation 126/150 = 84.00% (77.3–89.0); generic/historical 0.
   A pre-stated keyword rule agreed with this hand coding in 96.00%
   of records, κ = 0.83. Record-level inter-coder κ against the first
   coding is not estimable (fresh draw); this is distributional
   replication, and the two codings agree within sampling noise
   (pooled ≈84.1% no internal explanation, ≈15.5% explicit
   under-listing evidence, 298/300 title self-reference).

"Explicit evidence" is a floor, not a bound: it requires the record
text to state multiple sites, which sponsor classes do unevenly
(second coding: OTHER 27.1% vs INDUSTRY 4.7% explicit-evidence
share), and explicit text may describe planned sites. The
no-internal-explanation category is a residual coder judgement, not
proof of title overclaim. Protocol/results/publication text was not
searched.

## Why it matters

Facility-count single/multicenter classification is used in multiple
registry landscape analyses, with differing denominators and
zero/missing-facility handling:

- Califf et al., JAMA 2012: single-center 66% (24,788/37,520, among
  trials with funding/site data, 2007–2010 registrations)
  ([PubMed record](https://pubmed.ncbi.nlm.nih.gov/22550198/)).
- Gresham et al., JAMA Network Open 2020: AACT "facilities (single
  center or multicenter)"; single center 61.3% of completed trials
  with facility data started 2000–2019
  ([full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC7450351/)).
- Gresham et al., Trials 2022: single site 60% of 274,043
  interventional trials started 2000–2020
  ([full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC9540299/)).
- Meinert's tabulations (2021, not peer-reviewed) from AACT
  `has_single_facility`, a coding that sweeps zero/missing facilities
  into "multicenter" — unlike this record's exactly-one consequence
  denominator ([tabulation PDF](https://m.jhuccs1.us/clm/PDFs/StandardTrial.pdf)).
- Recent uptake: a neurology/psychiatry drug-trial landscape
  (Trials 2026; AACT accessed 2024-03-07) defines number of study
  sites as "the number of listed study facilities" and reports most
  trials single-center
  ([article](https://link.springer.com/article/10.1186/s13063-026-09909-8)).

Site-list incompleteness itself is prior art, conceded: Stergiopoulos
et al. (2019), in 4 indications, found "Clinical trial site
information was identical in 48% of clinical trials" between
ClinicalTrials.gov and the commercial Trialtrove database (which
itself ingests ClinicalTrials.gov among its sources; which database
is more accurate was undetermined)
([PubMed record](https://pubmed.ncbi.nlm.nih.gov/30048602/)).
Kirkwood et al. (2025) name a mechanism: sponsors may group sites at
the highest organisational level rather than provide granular site
information, and note little research exists on completeness of
individual sites reported to ClinicalTrials.gov
([full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11925346/)).
Cross-registry inconsistency of key characteristics is likewise
documented (Speich et al., JAMA Network Open 2021; site count not
assessed) ([PubMed record](https://pubmed.ncbi.nlm.nih.gov/34724557/)).
"Center" is also not the same as a location entry in either
direction: one center can span several location entries, and one
entry can be an umbrella system or coordinating site.

**Title-true scenario (not a bound and not measured distortion):**
flagged trials listing exactly one location are 1,287 of 60,069
(2.14%) of all facility-single completed trials starting 2020–2025.
If every multicenter title were correct and every non-titled
record's location count were correct, reclassifying the 1,287
exactly-one-location flagged trials out of facility-single and the
27 single-center-titled ≥2-location trials into it would move the
facility-single share of completed 2020–2025 trials from 80.56% to
78.87% (net −1.69 pp; gross multicenter leg −1.73 pp). If instead
the titles overclaim, the facility-single share is undistorted by
these records. The hand-coded explicit-under-listing floor
(≈15.5% of flagged) corresponds to only ≈0.27 pp of that scenario
shift — the rest is unresolved overclaim-vs-under-listing mix. The
scenario shift is larger for INDUSTRY (net −4.31 pp) than OTHER
(net −0.88 pp), driven mainly by title propensity (multicenter
titles are far commoner among INDUSTRY completed trials) even though
INDUSTRY's discordance rate is lower; whether sponsor comparisons
are biased, and in which direction, depends on the unresolved mix.
Sponsor shares sometimes quoted from this record (flagged as a share
of facility-single trials: INDUSTRY 8.06%, OTHER 1.03%) use
≤1-location numerators over exactly-one-location denominators, a
mismatch of at most 2 records.

## What this does and does not show

This record shows a disagreement between a title and a location list in
the same registry record, at one snapshot. It does not show which field
is wrong, why, or whether any site ever enrolled anyone.

Barred headlines — do not use these framings:

- "False multicenter claims" or "trials lie about being multicenter".
- Non-compliance or sponsor-quality rankings.
- Causal claims about change over time, and causal
  "location-list maintenance" phrasing. (The 2015–19 → 2020–25 rise,
  21.91% → 28.57%, is mostly posted-results composition —
  standardising 2015–19 stratum rates to the 2020–25 results mix
  gives 27.51% — with within-stratum moves of +2.6 pp without
  results and −2.6 pp with results, and unequal follow-up to
  snapshot; standardising 2020–25 to the 2015–19 results mix gives
  21.82% vs 21.91%.)

## Methods

- **Source:** ClinicalTrials.gov API v2, snapshot 2026-12-30. The
  shipped code (`code/01_fetch_and_analyze.py`) is the authoritative
  record of the queries.
- **Universe (headline):** interventional trials, overall status
  COMPLETED, start date in the stated era, official title containing a
  multicenter spelling. Titles were found with an Essie AREA search
  (Essie is the registry's search syntax; `AREA[OfficialTitle]` restricts
  the search to the official-title field), then confirmed by pattern
  matching on the fetched title.
- **Spellings:** "broad" = the four captured forms multicenter,
  multicentre, multi-center, multi-centre. "Plain" = multicenter /
  multicentre only. "Hyphen" = multi-center / multi-centre only.
  Other wordings ("multi center", "multi-site/multisite", "multiple
  centers/sites", "multicentred") were not captured; a space-form
  probe found 26 such records already included and 0 missed, and
  expanded-spelling sensitivity lands at 28.55% pooled. The reverse
  check uses hyphenated single-center / single-centre only and is
  not like-for-like (see summary). Essie recall beyond the fetched
  titles and NCT-level deduplication across subqueries are stated
  limitations; subqueries are treated as disjoint by spelling form.
- **Location count:** the length of the record's structured location
  list (`contactsLocationsModule.locations`) as posted at snapshot.
  "Flagged" means a multicenter title with a location count of one or
  zero; the reverse check flags a single-center title with a location
  count of two or more.
- **Census, not sample:** every matching record was fetched and
  counted. The census was independently rerun from the shipped code
  on 2026-12-30 (fresh API download) and reproduced every headline
  cell exactly (zero drift, same-day check); two further independent
  live replications also matched 1,289/4,511 exactly. The sampled
  parts are the two hand codings (n = 150 each, above), which the
  shipped code does not reproduce.
- **Denominator honesty:** universe is as recorded at snapshot —
  overall status COMPLETED and start date in era at query time;
  records update and start dates can be revised, and later-starting
  eras are selected on completion by 2026-12-30. A "location" is one
  posted locations-list entry, not a verified distinct centre
  (duplicates, departments, umbrella systems, and
  coordinating-site-only listings are possible; location-level
  status is ignored; distinct-facility deduplication sensitivity:
  28.69%). Lead-sponsor class is not funder, and OTHER is
  heterogeneous (universities/hospitals/individuals/etc.), so sponsor
  splits are descriptive, not quality rankings. Enrollment is actual
  enrollment as recorded. "No posted results" includes not-yet-due
  and not-required records.
- **Aggregates only:** records are parsed in memory and only counts are
  written. No per-trial rows, titles, or registry identifiers are
  shipped in this package.

## Prior work

No prior audit of this exact title-vs-location-list estimand was
found in web searches on 2026-12-30 (queries included:
multicenter-title single-facility discordance audit; "multicenter"
title "single" facility registry accuracy; AACT has_single_facility /
number_of_facilities definition and analyses; facility-count
single/multicenter classification landscape 2023–2025; accuracy/
completeness of ClinicalTrials.gov locations; misclassification
single/multicenter registry; multicentre title one-site discordance;
"official title" multicenter facilities; "multicenter"
"has_single_facility"; locations removed after completion;
Stergiopoulos completeness; Gresham facilities definition — web
search only, not a systematic bibliographic search). Adjacent prior
work on site-list completeness, site grouping, cross-registry
inconsistency, and facility-count classification is cited above and
is not duplicated here. This record makes no first, discovery, or
priority claim.

The nearest adjacent record in this collection is
[the removed-countries record](../ctgov-removed-countries/README.md),
which measures location-module churn (whole countries removed from a
record). That record and this one measure different things — removal
history versus title/location disagreement at snapshot — and should be
cited separately, not merged.

## Pending gates

Preliminary until the following are resolved. Already done in-lane:
independent rerun from shipped code (exact match, 2026-12-30),
independent second hand coding (n = 150, distributional replication
above), claims/novelty and accessibility audit with fixes applied,
and an attacker review scoring 20.5/30 against a ≥20 publish gate
for Preliminary.

1. Location-removal sensitivity: bound how much of the discordance
   is sites never listed versus sites removed after completion.
   Record-history data were inaccessible at audit (internal endpoint
   403, API v2 history 404; not bypassed), so never-listed vs
   removed remains unbounded.
2. Symmetric reverse capture (plain "single center/centre",
   "single-site", "monocenter/monocentre") to make the reverse
   comparison like-for-like, plus Essie-recall validation and
   NCT-level deduplication in the shipped code.
3. Snapshot stamping in shipped outputs (run timestamp, query
   strings, count validation) so future drift is checkable from the
   package alone; hand-validation labels are not shipped.
4. A later-vintage rerun: the registry is live, and same-day zero
   drift does not establish stability across vintages.

## Glossary

- **Discordance:** a disagreement between two fields in the same
  record. It does not say which field is wrong.
- **Flagged:** a multicenter-titled trial listing one or zero
  locations (or, in the reverse check, a single-center-titled trial
  listing two or more).
- **Interventional / observational:** interventional trials test an
  intervention; observational studies only observe. The headline covers
  interventional trials; the observational row is secondary.
- **Posted results:** summary results posted to the registry record
  (the record's `hasResults` flag).
- **Lead sponsor class:** the registry's category for the lead sponsor
  (INDUSTRY, OTHER, NIH, and so on), not the funder. OTHER covers most
  academic, hospital, and individual sponsors.
- **AACT:** a public database built from ClinicalTrials.gov, widely
  used for landscape studies; its `has_single_facility` field is
  derived from the location list counted here.
- **Census:** every record matching the query was fetched and counted;
  exact for that snapshot, as opposed to a sample.
- **Snapshot:** the registry as it stood on 2026-12-30. Records change
  over time, so a later rerun will drift.
- **Percentage points (pp):** the arithmetic difference between two
  percents (for example, 80.56% to 78.87% is −1.69 pp).
- **Wilson interval / confidence interval (CI):** an uncertainty range
  for a percent estimated from a sample.
- **Cohen's κ (kappa):** a chance-corrected agreement score between
  two coders or a rule and a coder; 1 is perfect agreement, 0 is
  chance-level.

## Reproduction

One command, from this directory:

```sh
./reproduce.sh
```

(Fallback if the file is not executable: `bash reproduce.sh`.)

What it does:

- Downloads from the live ClinicalTrials.gov API v2 into scratch space
  **outside** the package tree (`$OPENBIOLOGY_SCRATCH`, else
  `$RECORD_SCRATCH`, else a fresh temporary directory that is deleted
  on exit; scratch inside the tree is refused).
- Regenerates the aggregates and Figure 1 in scratch space. It never
  overwrites the committed `results/` or `figures/` files.
- Compares headline counts against the committed
  `results/summary.json` and prints MATCH or DRIFT per headline. The
  registry is live and changes daily, so DRIFT over time is expected
  and reported, not treated as failure.
- Ends with a reproduce status line when the rerun completes. Scope:
  census aggregates and figure are reproduced from live download;
  the hand codings and consequence-scenario arithmetic are not
  regenerated by the script (PARTIAL for the full package, FULL for
  the census).

Requirements: Python 3 and network access. The census code uses only
the Python standard library. The figure needs the pinned
`matplotlib==3.6.3` in `requirements.txt`; `reproduce.sh` installs it
into a scratch virtual environment only if that exact version is not
already importable. Expect minutes, not seconds: the census fetches
tens of thousands of records in paginated requests. The end-to-end
runtime of this packaged script was not timed during staging.

Note: the census code's optional `--hand-sample PATH` flag additionally
writes the stratified hand-validation sample (titles and summaries) to
the given path for manual coding. That file contains registry text:
keep it outside the package tree and delete it after coding. It is not
part of this package, and `reproduce.sh` does not use it.

## Data provenance and redistribution

Source: ClinicalTrials.gov API v2, snapshot 2026-12-30. Aggregates only
in this package; no participant-level or per-trial data, and no
registry identifiers. See `data/README.txt`.

Registry content remains under its own terms — see the License
carve-out below.

## AI-use disclosure

Generated with substantial AI assistance (Muse agents directed by
Tanmay Patil) under Tanmay Patil's OpenBiology programme, 2026-12-30. All numbers
come from the public ClinicalTrials.gov API v2 as queried by the shipped
code; aggregates only, no individual-level data in this package.
Not peer-reviewed. Responsibility for the work is Tanmay Patil's.

## How to cite

Tanmay Patil, ""Multicenter" in the official title, ≤1 listed
location (ClinicalTrials.gov)", Preliminary AI-assisted research
record,
Biology Research Records, 2026-12-30,
https://github.com/TanmayPatil-1/biology-research-records/tree/main/ctgov-multicenter-title-locations

Cite the headline only with its qualifiers: completed interventional
trials starting 2020–2025 with a multicenter title (four captured
spellings),
1,289 of 4,511 (28.57%) listing one or zero locations at the
2026-12-30 snapshot; multicenter-titled trials are 6.05% of the
completed population and the flagged trials are 1.73% of it; this is
discordance between two record fields and does not show which field is
wrong; never "false multicenter claims," non-compliance, or sponsor
misconduct. Preliminary status and the pending gates travel with any
citation.

## License

Code: MIT (`LICENSE-MIT`). Text, figures, and derived aggregate
results: CC BY 4.0 (`LICENSE-CC-BY-4.0`). **Registry carve-out:**
ClinicalTrials.gov source data are not relicensed by either license;
they remain subject to the
[ClinicalTrials.gov Terms and Conditions](https://clinicaltrials.gov/about-site/terms-conditions)
and any third-party rights in sponsor-submitted content. No row-level
registry data are shipped.

[← All records](../README.md)
