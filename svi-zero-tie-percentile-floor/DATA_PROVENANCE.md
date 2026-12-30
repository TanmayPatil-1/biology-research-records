# Data provenance

- Source: CDC/ATSDR Social Vulnerability Index, U.S. Government work,
  public domain; cite CDC/ATSDR GRASP as requested on the download page.
- Snapshot: accessed/fetched 2026-12-30.
- 2022 tract data via CDC OneMap ArcGIS service
  (CDC_ATSDR_Social_Vulnerability_Index_2022_USA, layer 2); canonical CSV:
  https://svi.cdc.gov/Documents/Data/2022/csv/states/SVI_2022_US.csv
  (CSV downloads truncated repeatedly at ~18-25 MB from the analysis
  network, so ArcGIS services were used and cross-checked against the
  CSV header and partial rows; same approach for 2020/2018.)
- Documentation: SVI 2022 / 2018 / 2000 PDFs and download page linked in
  README Sources.
- Shipped files are aggregates only (counts, shares, crossing totals by
  variable/theme/cutoff/vintage, plus a downstream-use table with URLs).
  No tract rows, no tract identifiers.
