# Data provenance

- Source: National Health Interview Survey (NHIS) Sample Adult public-use
  files, CDC/NCHS, years 2021-2025. Pulled 2026-12-30. Access: public,
  no account. NHIS 2025 released 2026-09-30
  (https://www.cdc.gov/nchs/blog/bulletin/new-2025-national-health-interview-survey-public-use-files.html).
  Source terms: CDC/NCHS public-use data terms; not relicensed here.
- Exact URLs (one per year, pattern):
  https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/{year}/adult{yy}csv.zip
  for year in 2021..2025 (yy = 21..25). Files are year-versioned; if CDC
  re-releases a year, rerun numbers may shift slightly. Committed
  aggregates are from the 2026-12-30 pull.
- Universe/inclusion: Sample Adults who took prescription medicine in the
  past 12 months (RX12M=1), outcome nonmissing, income ratio POVRATTC
  > 1.35, MEDICAID != 1, DIBINS != 1; age bands and insurance definitions
  per reconstruction in README Methods. Denominators per cell are in
  results/aggregates.csv.
- Variables/definitions: outcome = any of RXDG12M/RXDL12M/RXLS12M/
  RXSK12M = 1; Part D = MEDICARE=1 and MCPARTD=1; private = PRIVATE=1,
  MEDICARE != 1, MEDICAID != 1; weights WTFA_A; design PSTRAT/PPSU with
  year-specific strata. Codebook: NHIS Sample Adult documentation per year.
- Redistribution boundary: aggregates only in this package; no
  participant-level source data included; raw zips read in memory or from
  scratch outside the tree and not shipped. Copyrighted source content
  counted, not reproduced.
- Outputs: results/aggregates.csv (37 DiD rows), results/fig1-data.csv;
  code/02_analysis.py and code/03_figures.py regenerate them via
  reproduce.sh.
