# Data provenance

- Source: CDC PLACES model-based estimates via data.cdc.gov (Socrata),
  public domain; cite CDC PLACES and the release.
- Snapshot: pulled 2026-12-30. Release datasets can be updated in place;
  re-pull before citing as current (open gate in README).
- County datasets: 2022 release `duw2-7jbt`, 2023 `h3ej-a9ec`,
  2024 `fu4u-a9bh`, 2025 `swc5-untb`.
  Public route: https://data.cdc.gov/resource/<dataset-id>.csv
- Tract datasets: 2024 `ai6z-tcin`, 2025 `cwsq-ngmh`.
  ZCTA datasets: 2024 `4r2x-hcfq`, 2025 `qnzd-25i4`.
- Measure: ACCESS2 (current lack of health insurance, adults 18-64),
  crude (`CrdPrv`) and age-adjusted (`AgeAdjPrv`) prevalence.
- Shipped files are aggregates only (means, counts, shares by release /
  measure / geography). No county rows, no individual data.
- All-measure aggregates derive from full county downloads of the 2024
  (240,886 rows) and 2025 (229,298 rows) releases; raw downloads are not
  shipped.
