# Data provenance

- EPA AirData pre-generated daily summary files (parameters 88101, 88502,
  44201, 81102, 42602; years 2019 and 2023), file vintage 2026-06-25,
  fetched 2026-12-30: https://aqs.epa.gov/aqsweb/airdata/download_files.html
- EPA FAQ stating current breakpoints apply regardless of year:
  https://www.epa.gov/outdoor-air-quality-data/do-all-aqi-plots-use-most-current-aqi-breakpoints-regardless-which-year
- EPA PM NAAQS AQI fact sheet (breakpoints effective 2024-05-06).
- US Census Bureau county population estimates (POPESTIMATE2019,
  POPESTIMATE2023) via the co-est2019 / co-est2023 all-data CSVs.
- Terms: EPA and Census data are US federal government works, public
  domain. Raw downloads are not redistributed in this package; only
  aggregates are shipped. Re-pull on the publication date: AirData files
  are re-issued in place, so the vintage can drift.
