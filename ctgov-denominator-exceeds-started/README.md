# When a trial's "participants analyzed" is larger than the number who started

[← Biology Research Records index](../README.md)

**Status: Preliminary — research record / working analysis, December 30, 2026.
Not peer-reviewed. Not clinical guidance. A registry data-quality audit only.
No first/discovery/priority claim. Excess ≠ error; never non-compliance.**

## Plain-language summary

ClinicalTrials.gov results tables list, for each main ("primary") outcome,
how many were analyzed in each group, and separately how many participants
started the trial. Adding the analyzed counts across groups should give at
most the number who started. In a census of parallel-design trials with
posted results, that expectation fails in **1,015 of 38,080 eligible trials
(2.67%, about 1 in 37)** by more than 5%, and in 228 (0.60%) by more than
double. Every one of the 1,015 labels the counted unit "Participants" in the
structured data.

Reading a random sample of 80 of these trials shows the reasons, and neither
is usually a mistake in the underlying science:

1. **Overlapping groups (36% of the sample).** The outcome table includes
   pooled, combined, overall, subset, or factorial-margin groups alongside
   the original arms, so summing all group denominators counts some
   participants twice.
2. **A unit other than one-count-per-participant, labelled "Participants".**
   Eyes, lesions, sinuses, skin sites and other split-body units (20%);
   people screened or approached before enrollment in recruitment/feasibility
   outcomes (14%); repeated measurements, timepoints, readers, specimens, or
   adverse events (14%); and the same participant re-counted across dose
   regimens or crossover conditions (10–15% across two coders). Unexplained
   from title/description/group titles: 2–6% across coders.

Why it matters: software that reuses registry results automatically —
meta-analysis extraction, machine-learning training sets, denominator-based
weighting — and trusts the structured unit label plus a sum over groups will
silently double-count or misweight roughly 1 in 37 eligible trials. Even
after removing groups whose titles indicate overlap (total/overall/pooled/
combined/difference/all-participants/all-subjects), **801 trials (2.10%)**
still exceed started by >5%, so the finding is not only a summation artifact.

![Bar chart of hand-coded taxonomy among 80 sampled excess trials: overlapping groups 36.2%, anatomical/split-body 20.0%, screened/recruitment 13.8%, repeated/reader/event 13.8%, per-regimen recount 10.0%, unexplained 6.2%.](figures/taxonomy.png)

## Exact claim

In the 2026-12-30 ClinicalTrials.gov API v2 census (HasResults, PARALLEL,
results first posted 2008–2026; frame 44,929, eligible 38,080 with one
participant-flow period, started > 0, first primary outcome denominator > 0),
1,015 eligible trials (2.67%) have first-primary-outcome analyzed summed over
groups exceeding participants started by >5%; 801 (2.10%) still do after
excluding overlap-titled groups. All 1,015 excess denominators carry the
structured unit label "Participants" (38,079/38,080 eligible do; one says
"schools").

## Results table

| Measure | Value |
|---|---:|
| Frame / eligible | 44,929 / 38,080 |
| Analyzed/started > 1.0 / > 1.05 / > 1.2 / > 2.0 | 1,071 (2.81%) / **1,015 (2.67%)** / 933 (2.45%) / 228 (0.60%) |
| Median ratio among excess | 1.89 |
| Still >1.05 after excluding overlap-titled groups | **801 (2.10%)**; resolved 214; has overlap group 229 |
| Any primary outcome exceeds by >5% | 1,197 (3.14%) |
| Era (results posted) pre-2018 / 2018–2024 / 2025–26 | 2.27% / 2.81% / 3.15% (unadjusted) |
| Sponsor INDUSTRY / OTHER / NIH | 3.12% / 2.39% / 1.67% (unadjusted) |
| Taxonomy n=80 | overlapping 36%, anatomical 20%, screened 14%, repeated 14%, per-regimen 10–15%, unexplained 2–6% |
| Explicitly explained in title/description/group titles | 55/80 (69%) |

## What this does not claim

- That sponsors made errors or broke rules. Summing group denominators is
  exactly the naive reuse being audited; a careful human reader would usually
  spot overlapping groups. The claim is about structured-data reuse.
- A rate for all trials with results: crossover/multi-period designs (where
  re-counting is expected) are excluded by design; first primary outcome and
  first denominator set only (any-primary variant is higher, 3.14%).

## Qualifiers that travel with the headline

1. Parallel-design, single-flow-period trials only.
2. The 2.10% overlap-adjusted figure uses a title-pattern exclusion; the
   taxonomy's 36% overlapping share is sample-based — the two need not match.
3. Hand-coding n=80, title/description/group-title level, two AI-assisted
   coders (category agreement 92.5%, κ=0.903; same model family, so agreement
   is an upper bound versus a human second coder). Implicit split-body calls
   are inferential.
4. Era/sponsor strata are unadjusted descriptive splits.
5. Registry is live; counts will drift. Independent fresh census rerun on
   2026-12-30 reproduced every headline exactly (no drift that day) and
   corrected the overlap-adjusted count 799→801.

## Prior work

Registry-vs-publication discrepancies are well documented (Hartung et al.,
Ann Intern Med 2014, https://pubmed.ncbi.nlm.nih.gov/24687070/), as are
baseline-measure format variability (Cahan & Anand, PLoS One 2017,
https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0185886).
ClinicalTrials.gov's own results QC criteria expect the type of units
analyzed to be stated when the unit is not participants (e.g. eyes, lesions,
implants), and expect overall analyzed to be consistent with a participant-flow
milestone or explained in the analysis population description:
https://clinicaltrials.gov/submit-studies/prs-help/results-quality-control-review-criteria
QC criteria are review guidance, not proof any given record broke a rule.
No prior registry-scale quantification of within-record primary-outcome
denominator exceeding participants started, or of the units-label mismatch,
was found in this bounded search (searches dated 2026-12-30). That is not a
priority claim.

## Methods in brief

API v2 census, year-chunked with fetched = totalCount and unique NCTs
asserted; eligibility and kill criteria pre-stated in `PRESTATE.md` (none
triggered). Taxonomy: random sample of 80 excess trials (seed 20261230),
coded from outcome title + population description + group titles, then
independently second-coded blind per-trial.

## Reproduce

`bash reproduce.sh` re-runs the census from the live API (~10 min, stdlib
only) and writes aggregates. REPRODUCE_STATUS: PARTIAL — census and
overlap sensitivity are re-runnable; the hand-coded taxonomy is shipped as
aggregates in `results/` and is not regenerated by the script.

## Files

- `results/summary.json`, `results/tables.csv` — aggregates only, no per-trial rows
- `PRESTATE.md`, `DATA_PROVENANCE.md`, `figures/taxonomy.png`, `code/reproduce.py`

## Status gates

- [x] Independent fresh census rerun exact; taxonomy second-coding; claims/novelty/accessibility/attacker audits
- [ ] Larger taxonomy sample (n≥150) with independent human coder
- [ ] External review — required before Settled

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil), including AI-assisted hand-coding. Responsibility for errors rests
with the named author; status does not transfer through citation.
Corrections welcome via repository issues.

## How to cite

Patil, T. (2026). When a trial's participants analyzed is larger than the
number who started [Preliminary, not peer-reviewed; AI-assisted]
(`ctgov-denominator-exceeds-started/`). Biology Research Records,
https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read).

## Licensing

Code MIT (`LICENSE-MIT`); text/figures/data CC BY 4.0 (`LICENSE-CC-BY-4.0`).
