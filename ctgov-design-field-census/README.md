# Three quarters of trials coded both "randomized" and "single group" list two or more arms

[Back to Biology Research Records — index of all records and their status labels](../README.md)

New here? Start with the [plain-language summary](#plain-language-summary) below, then read the warnings in this record in full before quoting any number.

**Subtitle — what is exact and what is only sampled:** the headline is an exact census of all 8,281 ClinicalTrials.gov records coded both *Randomized* and *Single Group Assignment* (75.3% list ≥2 arms). The wider "about 1 in 10 single-group records" figure is **not** a population count: it is an estimate from a **non-random sample** (the first 250 API-returned records per start-date era, n=1,000 of 126,495 single-group records), so it may not represent all single-group records. A full census of that wider group has not been done.

**Status: Settled** — research record / working analysis, December 29, 2026.
Not peer-reviewed. Not clinical guidance. A registry data-quality audit only:
it says nothing about whether any individual trial was well conducted, only
that two structured design fields in its public record disagree with the
arm list in the same record.

> **Read before citing:** the exact, census-grade result is narrow — among
> the 8,281 interventional records coded both *Randomized* (allocation) and
> *Single Group Assignment* (intervention model), 75.3% list ≥2 arms and
> 57.4% list ≥2 arms including a comparator arm. The wider
> "~1 in 10 single-group records is multi-arm (~12,855 records)" figure is
> an **estimate** from a non-random era-stratified sample (first 250
> API-returned records per era, n=1,000), era-reweighted — not a census.
> Because the sample was not drawn at random, that estimate could be
> biased in either direction and should not be quoted as the registry-wide
> rate. A full census of all 126,495 single-group records is the obvious
> next step and has not been done here.

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Claim](#claim) · [Headline results](#headline-results) ·
[What this does and does not show](#what-this-does-and-does-not-show) ·
[Recommended filter (for single-arm synthesis)](#recommended-filter-for-single-arm-synthesis) ·
[Methods](#methods) · [Limits](#limits) · [Prior work](#prior-work) ·
[Pending gates](#pending-gates) · [Reproduction](#reproduction) ·
[Data provenance and redistribution](#data-provenance-and-redistribution) ·
[AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) ·
[License](#license) · [Repository layout](#repository-layout)

## Plain-language summary

ClinicalTrials.gov records describe each trial's design in structured
fields that researchers use as search filters — for example, to collect
"single-arm" trials (everyone gets the same treatment, no comparison
group) for a meta-analysis, or "randomized" trials for a review of
randomized evidence. This audit checks those fields against the list of
treatment arms in the same record. In the clearest contradictory corner —
records coded both "randomized" (participants assigned to groups by
chance, which requires at least two groups) and "single group" (everyone
in one group) — three quarters of records (6,239 of 8,281) in fact list
two or more arms, and over half (4,753) list a comparison arm such as
placebo. So in most of these records at least one design field is wrong,
and the arm list usually shows it is the "single group" label that is
wrong: these look like ordinary multi-arm randomized trials. What about all records coded "single group" (126,495, any allocation)?
That wider group was **not counted in full**. In a non-random sample of
it — the first 250 records the API returned in each of four start-date
eras, 1,000 records in total — about 1 in 10 sampled records (101 of
1,000, 10.1%) listed ≥2 arms; reweighting those era rates to the era
sizes gives an estimate of ≈12,855 records. Because the sample was not
drawn at random, the true registry-wide share could differ, possibly
substantially, and 10.1% should be read as "what this sample showed,"
not as the rate for all 126,495 records. Even with that caveat, the
sample is a warning that building a single-arm evidence synthesis by
filtering on the intervention-model field alone can silently include
multi-arm trials; the exact share awaits a full census. The reverse error is small: in a sample of
randomized, double-masked records, only 0.7% list a single arm. A safer
single-arm filter exists and is given below.

**Words used below:** *Allocation* — how participants are assigned to
arms: Randomized, Non-randomized, or NA (not applicable, the expected
value when there is only one group to assign to). *Intervention model* —
the overall structure: Parallel Assignment (separate groups, compared),
Single Group Assignment (all participants receive the same intervention),
Crossover, Sequential, Factorial. Allocation and intervention model are
different questions — "how are people assigned?" vs "what is the group
structure?" — but they constrain each other: randomization needs ≥2
groups, and a single group cannot be randomized between groups or masked
against a comparator. *Arm / arm group* — one listed treatment group in
the record. *Comparator arm* — an arm typed Placebo Comparator, Sham
Comparator, Active Comparator, or No Intervention. *Census* — every
record matching the query was fetched and counted (exact for that
snapshot). *Era-stratified sample* — 250 records per start-date era,
first-returned by the API (not a random draw; see Limits). *Wilson 95%
CI* — an uncertainty range for a sampled percentage; it does not capture
API-ordering bias. *Single-arm synthesis* — a meta-analysis pooling
single-arm trials (e.g. response rates with no control group), the
downstream user most exposed to this error.

## Claim

> On 2026-12-29, ClinicalTrials.gov held 471,652 interventional records,
> of which 310,793 were coded allocation=Randomized and 126,495
> intervention model=Single Group Assignment. The intersection —
> **Randomized + SingleGroup, 8,281 records (2.66% of randomized
> records)** — is internally contradictory on its face, and a full census
> shows the arm list sides against the model field: **6,239/8,281
> (75.3%) list ≥2 arms; 4,753/8,281 (57.4%) list ≥2 arms including a
> placebo/sham/active/no-intervention comparator**. Only 665 (8.0%) list
> exactly one arm (where instead the Randomized allocation is the suspect
> field), and 1,377 (16.6%) list no arms at all (missingness, counted
> separately, not as falsehood). In a non-random era-stratified sample
> of all SingleGroup records (first 250 API-returned per era, n=1,000), **101 (10.1%, Wilson 95% CI 8.4–12.1)
> list ≥2 arms**, era-reweighted to ≈**12,855 of 125,965** era-dated
> records (10.2%). This is a non-random-sample estimate, not a
> population rate: it indicates contamination of a single-arm filter
> built on the intervention-model field alone, without pinning down its
> exact registry-wide size. The reverse contamination
> is small: 7/1,000 (0.7%) sampled Randomized+Double-masked records list
> exactly one arm.

## Headline results

### Census: Randomized + SingleGroup (exact, n=8,281)

| Arm list in the same record | k | % |
|---|---:|---:|
| ≥2 arms | 6,239 | 75.3 |
| ≥2 arms incl. comparator (placebo/sham/active/no-intervention) | 4,753 | 57.4 |
| Exactly 1 arm | 665 | 8.0 |
| — of which no "random" in title/summary | 528 | 6.4 |
| 0 arms listed (missingness, not falsehood) | 1,377 | 16.6 |

Masking in the same census: None 3,604; Single 1,738; Double 1,619;
Quadruple 687; Triple 600; missing 33 — i.e. 2,906 records claim
double/triple/quadruple masking *and* a single group. The
Randomized+Double+SingleGroup sub-census (n=1,619) is 64.6% multi-arm
(1,046), 52.8% multi-arm with comparator (854), 6.2% one-arm (100),
29.2% zero-arm (473). 71.0% of the census records are
completed/terminated, so the contradiction is present in
completed/terminated records at the snapshot. Whether it was present
throughout each trial or introduced/left uncorrected at an update is a
record-history question this snapshot does not measure (pending gate 4).

By start-date era — not a legacy-only artifact:

| Era | n | ≥2 arms | ≥2 arms incl. comparator |
|---|---:|---:|---:|
| ≤2012 | 4,305 | 2,527 (58.7%) | 1,978 (46.0%) |
| 2013–2017 | 1,578 | 1,505 (95.4%) | 1,181 (74.8%) |
| 2018–2021 | 907 | 877 (96.7%) | 676 (74.5%) |
| 2022–2027 | 1,388 | 1,310 (94.4%) | 903 (65.1%) |
| 2028+ | 1 | 1 (100%) | 1 (100%) |
| No start date (undated) | 102 | 19 (18.6%) | 14 (13.7%) |

The pre-2013 stratum is dragged down by zero-arm missingness; in each
dated era from 2013 on, ≥94% of Randomized+SingleGroup records list ≥2
arms (95.4%, 96.7%, and 94.4% for 2022–2027). Records with no start
date are shown as their own undated stratum (n=102, 18.6% multi-arm,
57 of them listing zero arms) rather than bucketed into a dated era,
and one record starts in 2028. By lead sponsor class, the multi-arm
share is present in every class; among classes with at least 50
records it ranges from NIH 34.8% (40/115) and Federal 47.1% (98/208)
through Industry 67.6% (1,281/1,896), Other government 73.9%
(147/199), and Other (mostly academic) 79.7% (4,609/5,786) to Network
87.9% (51/58); the remaining classes are too small to rank (Individual
64.7%, 11/17; Unknown 2/2). Why sponsor classes differ was not tested
here.

### Filter samples (first 250 API-returned per era, n=1,000 each — not random)

| Filter | ≥2 arms | Exactly 1 arm | 0 arms |
|---|---:|---:|---:|
| B: Randomized + Double-masked | 917 (91.7%) | **7 (0.7%)** [0.3–1.4] | 76 (7.6%) |
| C: SingleGroup, any allocation | **101 (10.1%)** [8.4–12.1] | 848 (84.8%) | 51 (5.1%) |
| D: Allocation = NA (control) | 6 (0.6%) | 973 (97.3%) | 21 (2.1%) |

Reading the three rows together is the point. Row C is the victim: in
this non-random sample, 10.1% of records returned by a
`interventionModel = SINGLE_GROUP` filter listed ≥2 arms
(era-reweighted estimate ≈12,855 of 125,965 era-dated single-group
records; the registry total is 126,495, the difference being 442 records
with no start date, 57 starting after 2027, and 31 starting
before 1990). That 10.1% is a sample result, not a
measured registry-wide rate — a single-arm synthesis using that filter
alone risks including multi-arm records at a rate this design cannot
pin down exactly. Row B kills the
mirror-image headline: an RCT filter on Randomized+Double is *not*
meaningfully contaminated by one-arm trials (0.7%). Row D is the
clean-field control and the fix: allocation=NA records are 97.3%
exactly-one-arm — the fields *can* agree, so the error is specific,
not generic registry noise.

Within sample C, multi-arm rate by allocation: Randomized 46/63 (73%),
Non-randomized 51/104 (49%), NA 4/833 (0.5%). The sample's allocation mix
(NA 83.3%, Non-randomized 10.4%, Randomized 6.3%) matches the population
shares implied by the counts (Randomized+SingleGroup is 6.5% of all
SingleGroup), a sanity check against gross API-ordering bias — not a
substitute for a random draw.

![Two bar charts. Left: among 8,281 Randomized plus Single Group records, the share listing two or more arms rises from 58.7 percent (2012 and earlier) to 94.4 percent (2022 to 2027). Right: contamination in three non-random filter samples. Full numbers below.](figures/fig1_design_field_census.png)

**Figure in words and numbers:** Two bar charts. Left: among 8,281 records coded both Randomized and Single Group Assignment, the share listing two or more arms by start-date era — 58.7 percent for 2012 and earlier (n=4,305), 95.4 percent for 2013 to 2017 (n=1,578), 96.7 percent for 2018 to 2021 (n=907), 94.4 percent for 2022 to 2027 (n=1,388), 100 percent for the single record starting in 2028 or later, and 18.6 percent for records with no start date (undated, n=102, shown as a separate stratum) — and the share listing two or more arms including a comparator arm — 46.0, 74.8, 74.5, 65.1, 100 and 13.7 percent respectively. Right: contamination in non-random filter samples (first 250 API-returned records per era, n=1,000 each; sample results, not registry-wide rates) — 10.1 percent of the SingleGroup sample lists two or more arms, versus 0.7 percent of the Randomized plus Double-masked sample listing one arm and 0.6 percent of the Allocation NA control sample listing two or more arms.

*Figure: left, the exact census by era (all 8,281 Randomized +
SingleGroup records, with undated records as a separate stratum); right, the three non-random filter samples
(first 250 API-returned records per era, n=1,000 each) — sample
percentages, not population rates. Generated by `code/make_figures.py`
from `results/summary.json`.*

### Worked examples (public records)

Multi-arm records coded SingleGroup with a comparator — plainly parallel
trials carrying a single-group label:

- [NCT02348879](https://clinicaltrials.gov/study/NCT02348879) —
  Randomized, quadruple-masked, 2 arms (AMG 403 vs Placebo), model =
  Single Group.
- [NCT00261196](https://clinicaltrials.gov/study/NCT00261196) —
  Randomized, triple-masked, 2 arms (Collagenase vs Placebo), model =
  Single Group.
- [NCT00343642](https://clinicaltrials.gov/study/NCT00343642) —
  Randomized, triple-masked, 3 arms (experimental / placebo / active
  comparator), model = Single Group.
- [NCT04266860](https://clinicaltrials.gov/study/NCT04266860) —
  Randomized, 2 arms (Experimental vs Control, no-intervention), model =
  Single Group.

The opposite corner also exists: one-arm records coded Randomized where
the text says the opposite, e.g.
[NCT01288092](https://clinicaltrials.gov/study/NCT01288092) ("open-label,
single arm, phase II study", 1 arm, allocation = Randomized). A
30-record hand-read of one-arm Randomized+SingleGroup records found this
pattern repeatedly; it is the smaller error (665 records) and is not the
headline.

## What this does and does not show

**Does show:** (1) the intervention-model field is false, relative to the
record's own arm list, in most Randomized+SingleGroup records (exact
census), and in 10.1% of a non-random sample of all SingleGroup records
— a sample result, not a measured registry-wide rate; (2) the error
is present in recent dated (2022–2027) records and in
completed/terminated records at the snapshot (record history — whether
it was ever corrected — was not measured); (3) in that sample, 84.8%
of SingleGroup filter returns (848/1,000) listed exactly one arm,
10.1% listed ≥2 arms, and 5.1% listed zero arms (unknown) — i.e. 89.4%
listed one arm among returns listing at least one arm (848/949),
before any other eligibility screening (the registry-wide precision
is not measured here);
(4) the reverse RCT-filter error is ~0.7%, so this is not symmetric
noise.

**Does not show:** that the trials themselves were single-arm or
multi-arm as *conducted* (the arm list is also a registry field, taken
here as the more detailed witness, not ground truth); that sponsors
acted in bad faith (a plausible mechanism is form-default or
copy-forward error in the Protocol Registration System, untested here);
anything about results reporting, outcomes, or compliance; or a
registry-wide exact count for all SingleGroup records (sampled, see
Limits).

## Recommended filter (for single-arm synthesis)

Do not filter on intervention model alone. A candidate registry-only
single-arm definition, motivated by row D above — note the combined
filter itself has **not** been measured here (row D measures
allocation = NA alone, in a non-random sample), so treat this as an
unvalidated recommendation, not a measured-precision filter:

1. allocation = NA, **and**
2. exactly 1 arm group listed, **and**
3. no comparator-typed arm (placebo/sham/active/no-intervention),

then hand-screen the survivors' summaries for dose-cohort / sequential /
expansion-cohort structures that a one-arm listing can hide. Conversely,
records coded Randomized + SingleGroup with ≥2 arms and a comparator
should be treated as candidate parallel RCTs mislabeled in the model
field, not as single-arm trials, until checked.

## Methods

Source: ClinicalTrials.gov API v2
(<https://clinicaltrials.gov/api/v2/studies>), public records, no
participant-level data, snapshot 2026-12-29. Queries use
`filter.advanced` AREA expressions, e.g.
`AREA[StudyType]INTERVENTIONAL AND AREA[DesignAllocation]RANDOMIZED AND AREA[DesignInterventionModel]SINGLE_GROUP`.
Fields fetched: NCTId, title, allocation, intervention model, masking,
arm-group label/type, brief summary, phase, lead sponsor class, start
date, overall status. "Comparator" = any arm typed PLACEBO_COMPARATOR,
SHAM_COMPARATOR, ACTIVE_COMPARATOR, or NO_INTERVENTION. Eras are by
start date (≤2012, 2013–2017, 2018–2021, 2022–2027; the 2022–2027 query
range is capped at 2027-12-31, excluding 57 records with later start
dates from the era-reweighted denominator). In the censuses, records
with no start date form a separate "undated" stratum (102 of 8,281 in
census A; 24 of 1,619 in census AD) and starts after 2027 a "2028+"
stratum (1 record in each census); neither is bucketed into a dated
era. Census A/AD paginate
the full query (pageSize 1000); samples B/C/D take the first 250
API-returned records per era. Era-reweighting for sample C multiplies
each era's multi-arm rate by that era's SingleGroup population count.
CIs are Wilson score intervals. All headline numbers were recomputed
from the derived trial-level CSVs and match the original analysis
exactly (6,239/8,281; 4,753/8,281; 101/1,000; 7/1,000; 6/1,000), and
a live re-run of the committed script on 2026-12-29 reproduced every
count, census, and sample figure exactly.

## Limits

- **Samples B/C/D are first-250-per-era in API order, not random draws.**
  Wilson CIs therefore understate total uncertainty; ordering bias cannot
  be excluded, only sanity-checked (allocation mix, above). The census
  results (A/AD) are exact for the snapshot and carry the headline; the
  ~12,855 figure is a non-random-sample estimate, not a population
  rate, and is labeled as one everywhere.
- **Arm count ≠ design truth.** Some multi-arm "single group" records
  may be dose-escalation cohorts, sequential periods, expansion cohorts,
  or substudies legitimately run under one protocol umbrella; the
  comparator-arm subset (57.4% of the census; 5.1% of sample C) is the
  unambiguous core, since a placebo/sham/no-intervention arm cannot be a
  dose cohort of a single group. Symmetrically, some one-arm "randomized"
  records may hide randomized dose/withdrawal/crossover structures the
  arm list collapses.
- **Zero-arm records (16.6% of census A, mostly pre-2013)** are
  missingness, reported separately and never counted as falsehood; they
  depress the pre-2013 multi-arm share.
- **Field semantics:** allocation and intervention model answer
  different questions, and edge designs (factorial, sequential
  assignment, randomized discontinuation) can make both fields defensible
  in ways a two-field cross-tab cannot see. Non-randomized+SingleGroup
  (14,789 records) is semantically coherent and is not counted as error.
  Allocation-NA+Parallel is tiny (274), so that corner is clean.
- **Snapshot, live registry:** records are edited; re-runs drift.
  Correction persistence (does the error get fixed after results post?)
  was not measured. No publication matching was done, so "as conducted"
  design is unverified.
- Prior-art searches were run 2026-12-29 and are a statement about those
  searches, not a priority claim.

## Prior work

Registry data-quality problems are well documented; what was not found
in the 2026-12-29 searches is a quantification of *within-record*
design-field contradiction against the record's own arm list, with
downstream filter contamination measured in both directions.

- Miron et al., *Scientific Data* 2020 (302,091 records): missing /
  underspecified fields and ontology non-adherence — missingness, not
  semantic falsehood. <https://pmc.ncbi.nlm.nih.gov/articles/PMC7749162/>
- SHACL metadata-error detection (355,862 studies, 2020): syntactic
  type/cardinality errors, ~5% of studies with ≥1 error since 2015 — not
  design-vs-arms contradiction or filter precision.
- Cross-registry reliability, *JAMA Network Open* 2021 (197
  multi-registered RCTs): sponsor/outcome/sample-size disagreement
  *across* registries, not within one record.
  <https://pubmed.ncbi.nlm.nih.gov/34724557/>
- ClinicalTrials.gov Protocol Registration System QC criteria already
  list internal inconsistency as a review category, without prevalence
  or consequence quantification:
  <https://clinicaltrials.gov/submit-studies/prs-help/protocol-registration-quality-control-review-criteria>

## Pending gates

1. Full census of all 126,495 SingleGroup records (fields-limited,
   ~127 API pages) to replace the sampled ~10.1% / ≈12,855 estimate with
   exact counts by allocation, era, and sponsor.
2. Hand-validate ~200 flagged records against linked publications:
   dose-cohort/sequential edge cases vs plainly parallel RCTs.
3. Downstream demonstration: rebuild one real single-arm meta-analysis
   topic with model-only vs recommended filter and measure how many
   included "single-arm" trials are multi-arm.
4. Correction persistence via record history: is the contradiction fixed
   between registration, completion, and results posting?

Disposition recorded at logging (see `CHANGELOG.md`): these gates
are scoped extensions; they remain open and disclosed.

## Reproduction

Preferred: `bash reproduce.sh` from this folder — it uses your
`python3` if `matplotlib` is already available, otherwise installs the
pinned requirements into a `.venv` in scratch, re-runs everything below, and
prints a MATCH/DRIFT headline check against the 2026-12-29 snapshot.
Clean install is verified on Python 3.12 in sibling records only
(see `requirements.txt`); no clean install is verified in this
record, and other Python versions are untested for this record,
though the script's fresh-install gate accepts Python 3.9–3.12,
where the pin has wheels, and refuses 3.13+ for a fresh install —
that range is wheel availability, not a verified-version claim.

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
Equivalently, by hand (installs the pinned figure dependency,
then re-runs the counts, both censuses and the three non-random samples,
then rebuilds the figure from `results/`). The analysis script itself is
standard-library only — `matplotlib` (pinned in `requirements.txt`) is
needed only to redraw the figure, so the counts can be re-run with no
install at all: `python3 code/01_fetch_and_analyze.py`.

```bash
bash reproduce.sh   # installs pinned requirements into a scratch .venv (PEP 668-safe), then runs both steps
```

On systems that refuse system-wide installs (for example Debian/Ubuntu,
"externally-managed-environment"), use a virtual environment in
scratch instead:

```bash
export OPENBIOLOGY_SCRATCH=/path/with/room
python3 -m venv "$OPENBIOLOGY_SCRATCH/.venv" && "$OPENBIOLOGY_SCRATCH/.venv/bin/pip" install -r requirements.txt && "$OPENBIOLOGY_SCRATCH/.venv/bin/python" code/01_fetch_and_analyze.py && "$OPENBIOLOGY_SCRATCH/.venv/bin/python" code/make_figures.py
```

The fetch script queries the live registry, so counts drift after
2026-12-29; committed `results/` files are the record of that snapshot.
Trial-level derived CSVs are written to scratch outside this
package and are not redistributed.

## Data provenance and redistribution

Source: ClinicalTrials.gov (U.S. National Library of Medicine), API v2 —
public registry records, no participant-level data. Only aggregate
counts/rates and the example NCTIds above are committed here.

## AI-use disclosure

This analysis — hypothesis screening, adversarial prior-art/feasibility review,
code, statistical checks, hand-checks, figure, this write-up, and packaging this
record — was produced with substantial AI assistance (Muse agents directed by
Tanmay Patil, December 29, 2026), including an adversarial check that ruled out
the mirror-image "RCT filter contamination" headline (0.7%) before the
single-arm-filter framing was kept. All numbers above are outputs of the
committed scripts on the cited public data. This record is Settled (see CHANGELOG.md) and has not been peer-reviewed; independent checking is welcomed and should precede any
citation or policy use. Responsibility for the work is Tanmay Patil's.

## How to cite

This is a Settled, non-peer-reviewed research record. If you use
these results, cite the record and its status, e.g.:

> Patil T. Three quarters of trials coded both "randomized" and "single group" list two or more arms. Settled research record (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil),
> December 29, 2026. Analysis code and aggregate results in this
> repository; source data: ClinicalTrials.gov public registry data (API v2).

Please also cite the source data above, and carry the Settled status and the limitations stated in this record with any reuse — in
particular, do not cite the sampled ~10.1% / ≈12,855 figure as a
registry-wide rate: it comes from a non-random sample (first 250
API-returned records per era, n=1,000), not a census of all 126,495
single-group records.

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

## License

Code: MIT ([LICENSE-MIT](LICENSE-MIT)). Written notes, figures, and
derived aggregate results: CC BY 4.0
([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)). ClinicalTrials.gov records
remain under their own terms and are not relicensed here.

## Repository layout

```
README.md                  this file
CHANGELOG.md               checking-evidence and correction log; status Settled (promotion logged there)
.gitignore                 defense-in-depth ignore rules (screen is authority)
reproduce.sh               one-command reproduction (venv-safe)
requirements.txt           pinned matplotlib (figure only; analysis is stdlib)
LICENSE-MIT / LICENSE-CC-BY-4.0
code/
  01_fetch_and_analyze.py  counts, censuses A/AD, samples B/C/D, tables
  make_figures.py          figure from results/ only
figures/fig1_design_field_census.png
results/summary.json, table1_census_by_era.csv, table2_filter_samples.csv
data/README.txt            provenance note only; trial-level CSVs go to scratch outside the package
```

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#plain-language-summary)
