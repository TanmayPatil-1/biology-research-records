# PRESTATE — ACTUAL start-date day-of-month census (written before census pull)

Prior knowledge acknowledged: earlier slice estimates (2022-complement /
2024 interventional month-slices) are known; this census tests whether they
generalize registry-wide. Definitions/kill criteria below are fixed before
fetching census data.

## Population & fields
- All studies returned by ClinicalTrials.gov API v2 `/api/v2/studies` at
  snapshot, all study types. Primary stratum: INTERVENTIONAL (for
  comparability with the earlier slices); OBSERVATIONAL / EXPANDED_ACCESS reported separately.
- Fields: NCTId (dedup/integrity only, never output), StudyType,
  OverallStatus, Phase, LeadSponsorClass, Start/PrimaryCompletion/Completion
  date+type, StudyFirstPostDate, StudyFirstSubmitDate.
- Date precision from string form: day `YYYY-MM-DD`, month `YYYY-MM`,
  year `YYYY`, missing/other counted explicitly.
- Date type: ACTUAL vs ESTIMATED vs missing-type, never pooled silently.

## Estimands (each with explicit denominator)
1. Primary: share day-of-month = 1 among ACTUAL day-precision start dates
   (interventional; then all-type and observational).
2. Full day-of-month distribution 1–31 for start/PCD/completion ×
   ACTUAL/ESTIMATED; last-day-of-month share (by month length 28/29/30/31);
   day-15 share as mid-month control heap.
3. Jan-1 share among ACTUAL day-precision starts; Jan-1 vs other-month
   day-1; January share of starts.
4. Month-only (and year-only) share among (a) all dates of that field+type
   and (b) all records in stratum.
5. Excess mass: observed day-1 share minus (i) uniform-over-calendar-days
   expectation given observed year-month mix (1/days-in-month), and
   (ii) empirical mean share of days 2–28. Industry share as internal
   near-baseline, not a truth standard.
6. Weekday test: day-1 share when the 1st falls Sat/Sun vs Mon–Fri;
   weekend share among days 2–28 as genuine-scheduling baseline.
7. Strata: sponsor class; era by start year (≤2004, 2005–09, 2010–14,
   2015–19, 2020–22, 2023–26, ≥2027/future-anomaly) and by first-posted
   year (backfill sensitivity); phase (joined phases; NA = none listed);
   overall status; registration timing (first-posted before start month /
   same month / after start month; lag in days where day-precision).
8. Prospective/retrospective flip-risk: ACTUAL day-precision start with
   day=1 and first-posted date later in the same month. Recorded dates say
   start precedes posting (retrospective); if the true start day was after
   the posting day, classification flips to prospective. Report as share of
   (a) all ACTUAL day-precision starts, (b) day-1 starts; plus excess over
   uniform-day expectation, and the month-only-start analogue (posting in
   start month = intrinsically ambiguous). Converse zone (recorded
   prospective but heaped) does not exist for day-1 starts by construction;
   last-day completion heaping flip analogue reported descriptively only.

## Uncertainty / sensitivities
- Census, not sample: Wilson 95% intervals as superpopulation uncertainty;
  chi-square vs month-length-adjusted uniform expected counts.
- Sensitivities: exclude UNKNOWN status; exclude WITHDRAWN; completed-only;
  exclude start year <2000 and ACTUAL dates after snapshot; first-posted-era
  instead of start-era; submit-date instead of post-date for flip-risk.

## Kill / wound / survivor criteria (pre-stated)
- K1 (kill finding): primary day-1 share <5% or excess over uniform <2pp.
- K2 (wound): 2023+ era day-1 <5% (problem solved) or INDUSTRY–OTHER gap
  <3pp (no sponsor gradient) — drop those claims.
- K3 (drop consequence): flip-risk <0.5% of ACTUAL day-precision starts.
- K4 (reframe): month-only share ≥ day-1 share among ACTUAL starts
  (month precision dominates placeholder behaviour).
- K5 (kill novelty only): prior registry-wide census of day-of-month
  heaping within ACTUAL day-precision dates found.
- Survivor: day-1 ≥10% and ≥3× uniform, persists ≥10% in 2020+ eras,
  sponsor gap ≥5pp, flip-risk ≥1%, no K5 hit. Anything between = wounded
  with named qualifiers. Headline must carry inseparable qualifiers:
  "recorded ACTUAL dates", placeholder interpretation is inference from
  structure (weekend/sponsor/month-end), not observed intent; no claim
  about any individual trial.
