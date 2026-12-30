# Provenance and pre-stated census rules

Status: Preliminary, not peer-reviewed. Settled is not peer review.

## Pre-statement (written 2026-12-30, before any literature coding)

Gate: census of 2017-spanning NHANES trend/pooled papers using
AST/ALT/ALP/GGT/LDH as outcome, prevalence-defining variable, or pooled/trend
quantity. **Demote/kill standalone if ≥90% adjust correctly** (CDC bridging
equations, era restriction, or stated analyzer-change handling that mitigates
the splice). Also wounded (bundle/appendix) if the naive-splice count is ≤1,
regardless of percentage.

Frame: peer-reviewed paper using NHANES data spanning the 2017 analyzer change
(at least one pre-2017 cycle and at least one post-2016 cycle in the same
analysis), presenting a pooled estimate, trend, or era/cycle comparison.
Excluded: single-era papers (counted only in a sensitivity denominator),
analyte as covariate only (sensitivity frame), baseline-table-only use,
non-NHANES, editorials/reviews without own NHANES analysis.

Coding (full text where accessible; search terms: Beckman, Roche, Cobas, DxC,
bridging, analyzer/analyser, assay change, calibration, equation):
1. adjusted — bridging equation or equivalent cross-calibration applied;
2. era-restricted / stated handling — era stratification, era-specific
   cutoffs, or era-exclusion sensitivity, with the change stated;
3. acknowledged-only — change mentioned, no mitigation;
4. naive splice — full text searched, no mention, pooled/trend spans 2017
   (abstract-only absence is never coded naive);
5. unstated/unverifiable — excluded from the primary denominator.

Primary denominator = categories 1–4. "Correct" = categories 1+2.
Sensitivities pre-stated: (a) unstated in denominator as not-correct;
(b) era-restricted single-era papers as correct; (c) acknowledged-only counted
correct; (d) covariate-only frame. Outcome: correct 1/20 = 5.0% primary,
4.2–34.8% across sensitivities; naive count 15. Gate passed.

Search plan (pre-stated): PubMed/web queries combining NHANES with
ALT/AST/alkaline phosphatase/GGT/LDH/liver enzymes/NAFLD/MASLD and
trend/prevalence/pooling terms, target ≥20 codable, every coded paper with a
real URL and evidence note (see `results/uptake_census.csv`).

## Data provenance

- CDC/NCHS public-use NHANES files DEMO/BIOPRO H (2013–14), I (2015–16),
  J (2017–18), downloaded at reproduction time from
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/ (year/DataFiles/), never
  redistributed in this package. Aggregates only.
- Bridging equations and percent differences: CDC BIOPRO_J documentation,
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/BIOPRO_J.htm
- Census evidence: publisher/PMC full texts at the URLs in
  `results/uptake_census.csv`, coded 2026-12-30.

## Checking state at packaging (2026-12-30)

- Spot-recompute of the AST headline matched a prior internal computation
  exactly (5.36% / 4.44% / 6.51%).
- Still owed before any Settled promotion: second-coder census check
  (including supplements of borderline papers), independent rerun, claims
  audit. This record is Preliminary until those gates are logged.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil); responsibility for the work is Tanmay Patil's.
