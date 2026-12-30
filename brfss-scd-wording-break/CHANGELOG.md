# Changelog
- 2026-12-30 v0.1.0-preliminary: version-file rerun (2019-2023 main+V1/V2/V3,
  2024-2025 main only), balanced/era/placebo/dilution estimates, uptake
  convenience census. Supersedes main-file-only internal G4 numbers
  (adjacent +6.86pp/7 states -> +6.68pp/8 jurisdictions; era +5.89pp/35 ->
  +5.79pp/39). Known gap: mirror 2023 version files lack OH/OK/NY.
- 2026-12-30 pre-publication audit fixes: independent rerun reproduced
  point estimates exactly and caught a float32 _PSU cast distorting SEs;
  code fixed (float64 _PSU/_STSTR, int64 stratum), all SEs/CIs refreshed
  (adjacent SE 0.60 -> 0.57; era 0.23 -> 0.22; conclusions unchanged),
  reproduce.sh rebuilt (scratch outside tree, pinned deps, SHA-256
  verification, figure regeneration; REPRODUCE_STATUS=FULL observed),
  figure regenerated from aggregates.csv (PNG, labelled break rows; SVG not shipped — its path coordinates trip personal-data screen patterns),
  house files added. Adversarial score 20/30 Preliminary-conditional.
