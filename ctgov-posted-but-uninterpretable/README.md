# ClinicalTrials.gov results are posted, but often not interpretable from the registry alone

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 29, 2026.
Not peer-reviewed. Not clinical guidance. Registry-visibility audit only.

> **Read before citing:** an empty field here is not necessarily
> rule-breaking. Entering a statistical analysis (a test or estimate
> comparing groups) is only required in some cases, and the
> Limitations & Caveats box is optional — so every number below is about
> **visibility in the public record, never noncompliance**.
> This is also not a discovery: that many registry main results lack
> statistical analyses was shown a decade ago (~50% in 2016, see
> [Prior work](#prior-work)). This record re-checks that pattern after
> the Final Rule (the US results-reporting rule), in a second
> independent sample, alongside the
> companion measures in the plain-language summary below.

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Claim](#claim) ·
[Headline results (original vs independent validation)](#headline-results-original-vs-independent-validation) ·
[Hand-check (validation subsample, trace shipped)](#hand-check-validation-subsample-trace-shipped) ·
[Attrition taxonomy and harmonization validation](#attrition-taxonomy-and-harmonization-validation) ·
[Methods](#methods) · [Prior work](#prior-work) ·
[Pending gates](#pending-gates) · [Reproduction](#reproduction) ·
[Data provenance and redistribution](#data-provenance-and-redistribution) ·
[AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) ·
[License](#license) · [Repository layout](#repository-layout)

## Plain-language summary

ClinicalTrials.gov is the public registry where trial results are posted.
Posting results is not the same as a reader being able to interpret them.
This record checked two independent random samples of 600 completed
Phase 2/3 (mid/late-stage) trials with posted results (1,200 trials
in total):

- **Main result with no comparison:** 99 of 349 large randomized trials
  (99/349 = 28.37%, rounded to 28.4% below) posted their main
  ("primary") result with no statistical analysis attached in the
  registry — numbers for each group, but no test or estimate comparing
  them.
- **Weaknesses box left empty:** in 1,075 of 1,200 records
  (1,075/1,200 = 89.58%, rounded to 89.6% below), the
  "Limitations & Caveats" box, where sponsors can explain weaknesses,
  was left empty.
- **Results rarely broken down by participant group:** every record
  — 100% (1,200/1,200 for each) — reported participants' sex and
  race/ethnicity at entry ("baseline"), but almost none broke the
  results down by those groups
  — subgroup results. A search of group titles used as a stand-in
  measure (a *proxy*: an indirect search, not a direct count) found
  8/1,200 = 0.7%. Hand-checking those 8 proxy hits found true
  demographic breakouts in 4 of them, i.e. 4/1,200 = 0.3% of sampled
  trials. In the validation sample (the second, independent sample),
  2 of its 5 proxy hits were true breakouts, which is 2/600 = 0.3% of
  that sample. The proxy can also miss breakouts carried in outcome
  titles, so 0.3% is not a complete count (see Hand-check).

Percentages in this record are rounded to one decimal unless shown otherwise; canonical values are in `results/summary.json` (pooled 99/349 = 28.37%, 1,075/1,200 = 89.58%, 8/1,200 = 0.67%).

None of this is necessarily rule-breaking — some of these fields are
optional or only required in some cases ("conditionally required").
It is a measure of how much a reader can actually learn from the
public record alone.

**Words used below:**

- *Primary outcome* — the main result a trial was designed to measure.
- *Statistical analysis* / *inferential* — a test or estimate comparing
  groups (for example a p-value — a measure of how surprising the
difference would be if there were really no difference — or a
confidence interval, an uncertainty range), as opposed to
  raw numbers per group. "Inferential content" means that comparison
  is present.
- *Subgroup* — a subset of participants, such as by sex, race/ethnicity,
  or age; subgroup results report outcomes separately for that subset.
- *Proxy* — an indirect stand-in measure (here, searching group titles
  for subgroup wording), not a direct count of the thing itself.
- *Phase 2/3* — mid/late-stage trials testing whether a treatment works.
- *Randomized* / *RCT* — participants assigned to groups by chance;
  RCT = randomized controlled trial.
- *Baseline* — participants' characteristics at entry.
- *Attrition* — participants leaving before the end, and the recorded
  reasons for leaving.
- *Sponsor* — the organization running/funding the trial.
- *Conditionally required* — required only in some cases (for
  statistical analyses: prespecified, performed, public, or
  FDA-requested). *Visibility, not noncompliance* — these fields are
  optional or only conditionally required, so an empty field is not by
  itself rule-breaking.
- *Wilson 95% CI* — an uncertainty range for a percentage.
  *pp* — percentage points.
- *AE* — adverse event (a harmful or unwanted medical occurrence).
- *CSR* — clinical study report, the sponsor's full report, which is
  not the public registry record.
- *Composite "legs"* — the separate parts of the combined measure below
  (no-analysis, empty limitations, subgroup absence, attrition
  wording); each leg has its own denominator (the total it is a share
  of), shown with every percentage. Percentages quoted from prior work
  keep the denominators of those studies.

## Claim

> Among Phase 2/3 interventional trials completed 2018–2023 with results
> posted on ClinicalTrials.gov (9,734 eligible; two disjoint random samples
> of 600, pooled n=1,200; percentages rounded to one decimal, canonical pooled values 99/349 = 28.37%, 1,075/1,200 = 89.58% and 8/1,200 = 0.67% in `results/summary.json`):
>
> - **28.4% of Phase 3 randomized trials with a multi-group primary
>   outcome post that primary result with zero statistical analyses in
>   the registry** (99/349, Wilson 95% CI 23.9–33.3).
> - The **Limitations & Caveats field is empty in 89.6%** of records
>   (1,075/1,200, 87.7–91.2).
> - Baseline sex and race/ethnicity are present in **100%** of records
>   (1,200/1,200 for each), but an outcome/adverse-event group title
>   indicating a sex/race/age subgroup appears in **0.7%** (8/1,200,
>   0.3–1.3). This is a title-search *proxy* (stand-in search, not a
>   direct count): hand-checking the 8 proxy hits found true
>   demographic breakouts in 4 of them, i.e. 4/1,200 = 0.3% of sampled
>   trials (validation: 2 of 5 hits, 2/600 = 0.3% of that sample),
>   while breakouts carried in outcome-measure titles can be missed by
>   the proxy, so 0.3% is not a census true rate; see Hand-check.
> - Attrition reasons (why participants left) use hundreds of free-text
>   dialects: 426–463 distinct reason strings per 600-trial sample,
>   with ~37–41% of reason-coded non-completers in nonstandard strings
>   in each sample (original 10,514/25,807 = 40.7%; validation
>   22,216/60,149 = 36.9%; pooled 32,730/85,956 = 38.1%).

## Headline results (original vs independent validation)

Validation design: same eligibility query, original 600 NCTIds excluded,
fresh random sample n=600 (seed 20261229) from the remaining 9,134.
Confirm/downgrade/kill criteria were pre-stated before the validation pull
(primary leg: within ±10 pp of 24.9%, Wilson lower bound >10%, CIs overlap;
limitations: ≥70% and within ±10 pp; subgroup ≤2% with upper bound <5%;
attrition share ≥20% and within ±15 pp). **All four legs confirmed.**

| Leg | Original (seed 42) | Validation (disjoint) | Pooled |
|---|---|---|---|
| Phase 3 RCT primary, zero analyses | 42/169 = 24.9% [18.9–31.9] | 57/180 = 31.7% [25.3–38.8] | **99/349 = 28.4% [23.9–33.3]** |
| Limitations & Caveats empty | 539/600 = 89.8% | 536/600 = 89.3% [86.6–91.6] | **1,075/1,200 = 89.6% [87.7–91.2]** |
| Baseline sex / race present | 600/600 / 600/600 (100% each) | 600/600 / 600/600 (100% each) | 1,200/1,200 / 1,200/1,200 (100% each) |
| Subgroup group-title proxy | 3/600 = 0.5% [0.2–1.5] | 5/600 = 0.8% [0.4–1.9] | **8/1,200 = 0.7% [0.3–1.3]** |
| Overall multi-group primary, zero analyses | 232/465 = 49.9% | 246/466 = 52.8% | 478/931 = 51.3% [48.1–54.5] |
| Attrition: distinct reason strings | 463 (454 nonstandard) | 426 (417 nonstandard) | — |
| Attrition: nonstandard share of reason-coded | 10,514/25,807 = 40.7% | 22,216/60,149 = 36.9% (cluster-bootstrap 95% CI 23.1–43.5) | 32,730/85,956 = 38.1% |

![Dot plot with Wilson 95 percent confidence intervals for three measures in the original, validation, and pooled samples: primary result with zero statistical analyses (pooled 99 of 349, 28.4 percent), empty Limitations and Caveats field (pooled 1,075 of 1,200, 89.6 percent), and subgroup group-title proxy (pooled 8 of 1,200, 0.7 percent). Full values are in the table above.](figures/fig1_composite_legs.png)

*Figure 1: dot plot (Wilson 95% CIs) of three legs of the composite in the
original (n=600), independent validation (n=600), and pooled samples;
denominators differ by leg and are given in the table above. Baseline
sex/race presence is table-only, not plotted. Generated by
`code/make_figures.py`.*

Supporting detail (validation sample):

- Joint leg: 56/180 Phase 3 RCTs (31.1%) have **both** zero primary analyses
  **and** an empty limitations field — nearly all of the no-analysis set.
- Per-measure rate is worse than per-trial: 151/344 multi-group primary
  outcome measures (43.9%) have no analysis; a trial counts as "with
  analysis" if any one primary has one.
- No Phase 3 RCT had an analysis entry lacking both a p-value and an effect
  estimate (0/180) — when analyses are posted, they carry inferential content.
- Sponsor split (validation): industry 36/133 = 27.1% no-analysis vs
  OTHER sponsors 19/37 = 51.4% (the remaining 10/180 Phase 3 RCTs have
  other lead-sponsor classes — e.g. FED/NETWORK/NIH — and are in
  neither denominator; 2/10 of them are no-analysis, by subtraction
  from 57/180). Pure Phase 3 (excluding Phase 2/3) is
  unchanged: 51/161 = 31.7%.
- Non-empty limitations text is substantive when present (median 249
  characters; only 2/64 under 50 characters) — the field is used well or
  not at all.

## Hand-check (validation subsample, trace shipped)

15 Phase-3-RCT trials classified no-analysis + 15 classified with-analysis
were inspected field-by-field in the raw registry JSON:
**30/30 classifications correct**. The draw is fully specified and
reproducible (`code/02_handcheck_trace.py`): validation-sample Phase 3
(incl. Phase 2/3) randomized trials with a multi-group primary, NCTIds
sorted within each stratum, `random.Random(99).sample` drawing 15 from the
no-analysis stratum first, then 15 from the with-analysis stratum. Every
drawn NCTId, its primary titles/groups, machine vs adjudicated
classification, and an adjudication note are in
`results/handcheck_trace.csv`. (This traceable draw supersedes an earlier
hand-check description whose NCTIds were not shipped.) Caveats found by
eye: one no-analysis trial's groups were injection sites (abdomen vs upper
thigh) in an extension study; one was a bioequivalence study; safety
primaries account for several no-analysis records (e.g. 12 safety primaries
in one vaccine trial); two with-analysis trials analysed only their
efficacy/immunogenicity primaries, leaving safety primaries unanalysed
(one had analyses on only 1 of 4 primaries).

All 8 subgroup-proxy positives across both samples were inspected
(`results/subgroup_proxy_adjudication.csv`): in the validation sample only
**2 of the 5 proxy hits** are true demographic breakouts — that is
**2/600 = 0.3% of the validation sample** (age <65 AE groups,
NCT04373460; female/male + age + renal + weight groups, NCT03891524); the
other 3 validation positives are population labels ("Men With Gleason
Score 7…", "Women Age 39–49…", pregnant-women/HIV strata). In the original
sample, 2 of 3 positives are true breakouts (women/men × arm; age cohorts)
and 1 is cohort descriptors.

The validation proxy (5/600 = 0.8%) therefore
*overstates* subgroup visibility among its positives, and the pooled proxy
is 8/1,200 = 0.7%. The proxy can also *miss* breakouts carried in
outcome-measure titles rather than group titles: one hand-checked
validation trial (NCT04492475) breaks its primary out by race, ethnicity,
and sex in outcome titles with arm-only group titles, so the
hand-checked true count is 2 of 5 validation proxy positives
(2/600 = 0.3% of the validation sample; pooled across both samples,
4 of 8 proxy positives, 4/1,200 = 0.3% of sampled trials), not a
census of every
demographic breakout in the sample; the full true rate is somewhat higher
and unmeasured. Correction (2026-12-29 audit): the original regex's
trailing `\b` missed spaced age thresholds such as "Age < 2 Years" /
"Age >= 2 Years", hiding one true age-cohort breakout in the original
sample (NCT01945593); the corrected original-sample proxy is
**3/600 = 0.5%** (not 2/600 — that figure is the validation
hand-checked true count as a share of its 600 sampled trials, above) and the corrected pooled proxy is **8/1,200 = 0.67%** (rounded to 0.7% above; was
7/1,200 = 0.58%). Headline legs are unchanged.

## Attrition taxonomy and harmonization validation

In plain terms: *taxonomy* here means how the reasons participants
left are categorised, and *harmonization* means mapping the many
different wordings onto shared categories so trials can be compared.

First participant-flow period only; "nonstandard" = not one of the 9 standard
reason categories (Adverse Event, Death, Lack of Efficacy, Lost to
Follow-up, Physician Decision, Pregnancy, Protocol Violation, Withdrawal by
Subject, Other). Validation: 492/600 trials had non-completers; 426 distinct
reason strings (390 after case/punctuation normalization — fragmentation is
semantic, not just typographic); 64.3% of trials with reason-coded
non-completers in the validation sample used ≥1 nonstandard string;
median per-trial nonstandard share 15.0% in the same sample.

The top 50 nonstandard strings were manually mapped to canonical categories
(`results/harmonization_top50.csv`). Pre-stated survival tests all passed:
(a) top-50 mapping covers **92.3%** of the 22,216 nonstandard-string
participants in the validation sample —
harmonization is feasible at the head; (b) **6 distinct strings** in the
top 50 alone denote disease progression ("Progressive Disease",
"Disease progression", "Disease Relapse", "Disease progression/relapse",
"Progressive disease", "Disease Progression"; 1,625 participants), and
sponsor-termination and consent-withdrawal each have 9 dialects in the
top 50; (c) after excluding administrative period-transition/ongoing rows
that are not true attrition ("Ongoing in Study", "Alive and on study",
"Entered Expanded Access Program…", completed-but-excluded-from-analysis
rows; 1,690 participants), the nonstandard share of reason-coded
participants in the validation sample is still **35.1%**
(24.9% of the same base if the single largest string, "Subject Received
Alternative Authorised Vaccine", 7,959 participants in one trial, is
also excluded).

Honest fragility: the participant-weighted share is mega-trial-driven —
the top 3 strings are 61.6% of the validation sample's 22,216
nonstandard participants, and excluding them the share of reason-coded
participants falls to 18.4%. Quote the pooled 38.1% (32,730/85,956)
only alongside the trial-level metrics (64.3% of validation trials with
reason-coded non-completers; median per-trial share 15.0%) and the
cluster-bootstrap CI.
Free-text reasons are often *more* informative than the standard categories;
the silence is aggregability — cross-trial attrition-cause synthesis is
impossible without harmonization.

## Methods

- Source: ClinicalTrials.gov API v2. Query: interventional, COMPLETED,
  hasResults=true, Phase 2 or 3, primary completion 2018-01-01..2023-12-31.
  Eligible 9,734 on 2026-12-29 (both pulls same day; identical eligible count).
- Original sample: random 600 of sorted eligible IDs, seed 42. Validation:
  random 600, seed 20261229, original 600 excluded (disjoint). Sample NCTIds
  are in `results/summary.json`.
- Primary leg: Phase 3 (incl. Phase 2/3) + allocation RANDOMIZED + ≥1
  PRIMARY outcome measure with ≥2 groups; "zero analyses" = no `analyses`
  entries across those multi-group primaries.
- Limitations leg: `moreInfoModule.limitationsAndCaveats.description`
  absent/empty/whitespace.
- Subgroup proxy: regex over outcome-measure and AE event-group titles
  (female/male/women/men/black/white/hispanic/asian/elderly/age thresholds,
  including spaced thresholds such as "Age < 2 Years" — no trailing `\b`
  on the age alternative; see correction in Hand-check). Crude by design;
  hand-check above bounds its error in both directions (population labels
  inflate it; outcome-title breakouts escape it). Proxy ≠ true rate:
  pooled proxy 8/1,200 = 0.7%; hand-checked true breakouts among validation
  proxy hits: 2 of 5 validation hits (2/600 = 0.3% of that sample;
  pooled 4 of 8 hits, 4/1,200 = 0.3% of sampled trials; not a census;
  see Hand-check).
- Attrition: first participant-flow period only (avoids double-counting
  across periods); denominator is reason-coded participants, not all
  non-completers (some trials record non-completion with no reasons).
- CIs: Wilson for trial-level proportions; trial-cluster bootstrap
  (10,000 resamples) for the participant-weighted attrition share.
- Selection: only trials that posted results. Nothing here speaks to trials
  that never posted, to analyses in publications/CSRs, or to compliance.

## Prior work

- 2016 analysis of Phase 3/4 superiority RCTs: only ~50% reported an effect
  estimate/p-value in the registry (PMC5129217) — the primary leg is a
  post-Final-Rule persistence update of this, not a new phenomenon.
- Death reporting in registry records was haphazard before the Final Rule
  (Earley et al., BMJ Open 2013, PMC3549200). A screening check of
  all-cause-mortality reporting in the original sample did not support an
  error claim here, so it is not part of this record's claim; the screening
  figures are not shipped with this record and should not be cited from it.
- Publication-level subgroup reporting gaps are well documented (e.g.
  Xie et al., JAMA Ophthalmology 2024, PMC12285576: sex- or gender-based
  adverse-event analysis in 9.4% of 85 ophthalmology trials associated with
  FDA approvals, 1995–2022 — the paper's body text breaks this into 5.9%
  disaggregating adverse events by sex or gender and 3.5% performing
  sex- or gender-specific adverse-event analyses; an accompanying editorial,
  PMC10984142, quoted only the 3.5% component, which an earlier version of
  this record repeated); the registry-schema angle here is that subgroup
  results have no structured home in the record at all.
- Attrition-reason literature reports "other/unspecified" shares; registry
  taxonomy fragmentation at this scale, with harmonization validation, was
  not found in searches dated 2026-12-29. That is a statement about those
  searches, not a priority claim.

## Pending gates

1. Full-cohort census (all 9,734) — scripted and feasible; would replace
   sampling CIs with exact counts and enable era/sponsor/condition strata.
2. Publication matching for a subsample of no-analysis Phase 3 RCTs: how
   often does the inferential result exist in print but not the registry?
3. Subgroup leg beyond group titles: structured check of whether any
   results module field can carry subgroup outcomes/AEs (schema audit).
4. Attrition harmonization beyond top 50, with a second independent mapper
   and inter-rater agreement; trial-level (unweighted) taxonomy metrics as
   headline alongside participant-weighted ones.

## Reproduction

One command chain, from this folder:

Raw downloads and trial/participant-level intermediates go to a scratch
directory **outside this package** — by default a fresh temporary
directory that `reproduce.sh` deletes when it finishes. Nothing raw is
written into the package folder; only aggregate `results/` and
`figures/` are written here. If your temp directory is small or full,
choose the scratch location yourself (a directory you set is kept after
the run, so downloads can be reused):

```bash
OPENBIOLOGY_SCRATCH=/path/with/room bash reproduce.sh
```

(`bash reproduce.sh` runs the same chain with the scratch handling
above; the manual chain below writes trial-level CSVs to the same
scratch location.)

```bash
bash reproduce.sh   # installs pinned requirements into a scratch .venv (PEP 668-safe), then runs both steps
```

(`01_fetch_and_analyze.py` builds both samples and writes
`results/summary.json` + tables; `make_figures.py` builds the figure
from `results/` only. `python3 code/02_handcheck_trace.py` re-derives the
hand-check draw and subgroup-proxy positives from the committed sample
NCTId lists and rewrites `results/handcheck_trace.csv` +
`results/subgroup_proxy_adjudication.csv`; it fails loudly if registry
drift changes the drawn 30 or the proxy positives, so adjudications are
re-inspected rather than silently carried over.)

The fetch script re-derives both samples from the live registry (seeds
fixed) and reproduced every headline number exactly on 2026-12-29. Because
the registry is live, later re-runs will drift; committed `results/` files
are the record of the 2026-12-29 snapshot. Trial-level derived CSVs are
written to scratch outside this package and are not redistributed.

## Data provenance and redistribution

Source: ClinicalTrials.gov (U.S. National Library of Medicine), API v2,
https://clinicaltrials.gov/api/v2/studies — public registry records, no
participant-level data. Only aggregate counts/rates, reason-string tallies,
sample NCTId lists, and the hand-check/subgroup adjudication traces
(NCTIds, brief titles, group titles, verdicts) are committed here.

## AI-use disclosure

This analysis — hypothesis screening, adversarial prior-art/feasibility review,
code, statistical checks, hand-check adjudication, harmonization mapping,
figure, this write-up, and packaging this record — was produced with substantial
AI assistance (Muse agents directed by Tanmay Patil, December 29, 2026),
including review passes and a pre-stated-criteria validation sample designed to
kill the finding before it was kept. All numbers above are outputs of the
committed scripts on the cited public data. This record is Preliminary and has
not been peer-reviewed; independent checking is welcomed and should precede any
citation or policy use. Responsibility for the work is Tanmay Patil's.

Version history and verification logging are recorded in [`CHANGELOG.md`](CHANGELOG.md); the label remains Preliminary.

## How to cite

This is a preliminary, non-peer-reviewed research record. If you use
these results, cite the record and its status, e.g.:

> Patil T. ClinicalTrials.gov results are posted, but often not interpretable from the registry alone. Preliminary research record (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil),
> December 29, 2026. Analysis code and aggregate results in this
> repository; source data: ClinicalTrials.gov public registry data (API v2).

Please also cite the source data above, and carry the preliminary
status and the limitations stated in this record with any reuse.

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

<a id="licence"></a>

## License

Code: MIT ([LICENSE-MIT](LICENSE-MIT)). Written notes, figures, and the
derived classifications, adjudications, and aggregate results authored
for this package: CC BY 4.0 ([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)).
Registry content reproduced in the row-level tables (NCT identifiers,
brief titles, primary-outcome and outcome-group titles,
participant-flow reason strings) is ClinicalTrials.gov source data,
remains under the ClinicalTrials.gov Terms and Conditions
(https://clinicaltrials.gov/about-site/terms-conditions), and is not
relicensed here.

## Repository layout

```
README.md                  this file
requirements.txt
LICENSE-MIT / LICENSE-CC-BY-4.0
code/
  01_fetch_and_analyze.py  both samples, all legs, harmonization
  02_handcheck_trace.py    hand-check draw + subgroup adjudication trace
  make_figures.py          figure from results/ tables only
figures/                   fig1 (generated by make_figures.py)
results/                   summary.json, table1, harmonization + reason
                           strings, handcheck_trace.csv,
                           subgroup_proxy_adjudication.csv
data/README.txt            provenance note only; trial-level CSVs go to scratch outside the package
```

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#plain-language-summary)
