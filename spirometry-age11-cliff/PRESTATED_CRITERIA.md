# Pre-stated kill criteria

**Status: Preliminary** — see [README.md](README.md). Criteria were fixed
before the corresponding analysis pass was run (December 29, 2026), in two
rounds. None was triggered; the caveats that remain are disclosed in the
README rather than resolved by moving the criteria. (Wording
normalized for publication, 2026-12-29; criteria and bounds unchanged.)

## Round 1 — initial test (before first RD estimates)

Hypothesis: the NHANES spirometry exhalation floor (minimum 3 s at ages
6–10, minimum 6 s at ages 11–79) creates a regression discontinuity at
132 exam-age months in FEV1/FVC.

Kill if any of:

1. |FEV1/FVC jump| < 0.005 at the primary bandwidth (±36 months,
   n = 2,015 with ratio; ±24 months gives n = 1,395, below the
   pre-stated n ≥ 1,500 window floor).
2. FEV1 jumps too (placebo-outcome failure; implemented as
   height/sex/race/cycle-adjusted log FEV1, later also GLI FEV1 z-score).
3. Quality-grade mix jumps at the cutoff in a way that explains the
   ratio jump.
4. Window n < 1,500.

Design choices made after inspecting data availability only (not
effects): spirometry exists 2007–2012, but public age-in-months at exam
(RIDAGEEX) exists only for 2007–2010, so the RD uses 2007–2010 only.
Primary specification: survey-weighted local-linear RD, separate slopes,
uniform kernel, ±36 months; ±12/18/24 months, triangular kernel,
quadratic, donut, placebo cutoffs/outcomes as sensitivity.

## Round 2 — caveat investigation + robustness (before that pass)

- **K1 (quality caveat is decisive):** kill if the quality-A/B ratio jump at
  ±36 months is a precise null (95% CI excludes −0.010) **and** the
  quality×cutoff interaction is significant at ±36 months — i.e. the
  effect lives only in bad tests.
- **K2 (GLI):** kill if the GLI-Global ratio z jump at ±36 months is
  > −0.05 (trivial) or the below-LLN (z < −1.645) classification jump is
  < 1 percentage point.
- **K3 (asthma):** kill the clinical claim if the current-asthma
  subgroup jump is wrong-signed **and** its CI excludes −0.011.
- **K4 (placebos):** kill if placebo cutoffs produce FET/ratio jumps
  comparable to 132 months, or FEV1 (placebo outcome) jumps like FVC.
- **K5 (novelty):** kill if a prior paper already exploits the NHANES
  age-11 spirometry protocol discontinuity.

Outcome: K1–K5 not triggered. K3's clinical claim is nevertheless **not
made**: the asthma subgroup (n = 221 at ±36 months) is inconclusive, so
no asthma-control reclassification claim appears in this package.
