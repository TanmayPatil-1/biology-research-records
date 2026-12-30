# Data provenance — heart-stroke-atlas-county-rate-availability

- Sources: CDC Heart Disease and Stroke Atlas datasets on data.cdc.gov
  (Socrata aggregate queries; heart 2022–24 mri7-5jtw, stroke 2022–24
  y5ii-knwc, plus 14 earlier windows — every dataset ID is in
  results/availability_by_window.csv); County Health Rankings 2025
  analytic CSV (ACS group numerators) for population weighting, parsed in
  memory, aggregates out only.
- Pull date: 2026-12-30 (independent re-run matched 2021–23 heart counts
  exactly).
- Access terms: public APIs/files, no account needed. Source data remain
  under providers' terms, are not relicensed, and are not redistributed.
- What ships: aggregate counts/shares only (280 + 28 + 32 rows plus figure
  data). No county-level rows ship.
