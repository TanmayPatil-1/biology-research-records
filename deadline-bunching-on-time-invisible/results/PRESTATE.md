> **DO NOT QUOTE THE SUPERSEDED PASSAGES IN THIS FILE — warning added
> 2026-12-29.** This is the historical pre-statement, preserved for
> provenance. Two parts of the original text below are superseded and are
> struck through in place; do not quote them as results of this record:
> (1) the discovery-cohort diabetes/incretin slice figures (submit-<=365
> gaps and posted-<=365 percentages), which are not reproduced by the
> shipped code or `results/summary.json` — the shipped diabetes/incretin
> results are the pooled 2024+2025H1 descriptive slices in
> `results/summary.json` and the package README — and the discovery
> bunching gap as originally rounded, superseded by the reproduced
> +11.84 pp (+11.8 pp); and (2) the original claim that every 2024 trial
> was at least two years past primary completion at the 2026-12-29 pull,
> which is wrong by two days: every 2024 trial was at least 728 days
> past PCD (the latest possible PCD, 2024-12-31, is just under two years
> before the pull), so day-365 outcomes are still fully determined.
> The comparator throughout is INDUSTRY versus `leadSponsor.class` =
> OTHER only; all other sponsor classes (NIH, federal, network,
> individual, other-government, unknown) are excluded — the original
> heading's broader wording is struck through below. Final eligible
> numbers (package README / `results/summary.json`, status Preliminary):
> held-out 2024 H1 bunching +11.42 pp, H2 posted-by-365 -14.88 pp, and
> descriptive 2025H1 bunching +1.23 pp. Strikethrough below marks text
> superseded on 2026-12-29 for the reasons above; see also the Erratum
> at the end of this file.

# PRE-STATEMENT — Deadline bunching confirmatory held-out test
Written 2026-12-29 BEFORE any held-out data pull. Discovery sample:
PCD 2018-01-01..2023-12-31, N=13,287 HLACT-like. Post-hoc lead only; this file
fixes hypothesis, held-out set, endpoints, thresholds before testing.

## Discovery numbers being confirmed (PCD 2018-2023, ~~registry-wide~~ INDUSTRY vs `leadSponsor.class`=OTHER only) [heading wording superseded 2026-12-29: comparator is OTHER only, see warning at top]
- Submit lag 331-365 d: 33.4% of industry trials vs 21.5% other ~~(+11.9 pp)~~ [superseded 2026-12-29: reproduced gap is +11.84 pp, i.e. +11.8 pp; do not quote the struck figure]
- Submit <=365 d: 44.6% vs 42.5% (+2.1 pp); ~~diabetes +13.0 pp, incretin +24.7 pp~~ [superseded 2026-12-29: discovery diabetes/incretin slices not reproduced by shipped code/`summary.json`; do not quote — see warning at top]
- Among on-time submitters, posted <=365 d: 22.4% industry vs 38.8% other (-16.4 pp);
  ~~diabetes 13.4% vs 40.6%; incretin 9.3% vs 40.0%~~ [superseded 2026-12-29:
  discovery diabetes/incretin slices not reproduced by shipped
  code/`summary.json`; do not quote — see warning at top]
- Day-364/365 spike industry (417+314) vs day 366 (66)

## Held-out set (disjoint from discovery by PCD year; same FDAAA Final Rule regime)
PRIMARY: PCD 2024-01-01..2024-12-31, identical universe filters as discovery:
INTERVENTIONAL, COMPLETED/TERMINATED, >=1 US site, DRUG/BIOLOGICAL, Phase 2/3/4.
At pull (2026-12-29) every 2024 trial is ~~>=2 y past PCD~~ at least 728 days past PCD [superseded 2026-12-29: just under two years for the latest PCD; do not quote the struck wording], so submit<=365 and
posted<=365 are fully determined. No NCT overlap with discovery by construction
(PCD year disjoint); overlap will be verified against discovery trials.csv anyway.
SECONDARY (descriptive only, cannot rescue a primary fail): PCD 2025-01-01..2025-06-30
same filters; diabetes and incretin slices within primary+secondary pooled.

## Hypotheses / pass thresholds (primary, INDUSTRY vs `leadSponsor.class`=OTHER only) [comparator clarified 2026-12-29; thresholds unchanged]
H1 BUNCHING: share of ALL trials with first-submit lag 331-365 d is higher for
   INDUSTRY by >= +5.0 pp, 95% CI (Newcombe/Wald two-proportion) excluding 0.
H2 INVISIBILITY: among on-time submitters (submit lag <=365 d), share publicly
   posted <=365 d is lower for INDUSTRY by >= 8.0 pp (diff <= -8.0 pp), 95% CI excl. 0.
H3 ON-TIME NOT WORSE: submit<=365 share INDUSTRY minus OTHER >= -3.0 pp
   (the "on-time but invisible" framing requires industry not materially later).
PASS = H1 AND H2 AND H3. KILL = any fails. No re-slicing, re-windowing, or
threshold-moving after seeing held-out numbers; secondary slices are reported
with CIs regardless of outcome and labelled descriptive.

## Pre-specified sensitivities (reported, not pass/fail)
S1 Phase 3/4 stratum H1/H2 direction. S2 Excluding month/year-precision PCD.
S3 Day-count spike: submissions on days 364-365 vs 366-367 by sponsor class.
S4 QC gap (posted minus submitted) median by class, to check inversion is timing
   not slower QC. S5 Diabetes/incretin slices (pooled 2024+2025H1) descriptive.

## Known limitations carried in (not fixable here)
Certifications of delay unobserved; resultsFirstPostDate may postdate
posted-with-QC-comments availability (since 2020); OTHER is a mixed
academic/hospital/nonprofit class; month-precision PCD set to mid-month
(same as discovery); status=COMPLETED/TERMINATED as of pull date.
Novelty vs DeVito/TrialsTracker histograms remains to be checked in parallel;
a pass here confirms the pattern, not priority.

## Erratum (added 2026-12-29, after the held-out pull; ~~original text above unchanged~~ warning at top and in-place strikethrough added 2026-12-29, original wording preserved struck through for provenance)
- The line "every 2024 trial is >=2 y past PCD" at the 2026-12-29 pull is
  off by two days: the latest possible PCD (2024-12-31) is 728 days
  before the pull, just under two years. Day-365 outcomes are still
  fully determined, so no endpoint, threshold, or verdict is affected.
- The discovery diabetes/incretin slice figures quoted above (submit
  <=365 gaps and posted-<=365 percentages) are not reproduced by the
  shipped code or `results/summary.json` and have been removed from the
  README; they are retained here only as part of the original
  pre-statement, struck through in place under the warning at the top
  of this file, and should not be quoted as results of this record.
  The shipped diabetes/incretin results are the pooled 2024+2025H1
  descriptive slices in `results/summary.json`.
