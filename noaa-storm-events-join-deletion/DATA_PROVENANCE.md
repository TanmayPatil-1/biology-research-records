# Data provenance

- Source: NOAA/NCEI Storm Events Database, bulk CSV files
  (details / locations / fatalities per year):
  https://www.ncei.noaa.gov/access/storm-events-database/bulk-data
  File archive: https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/
  Format documentation:
  https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/Storm-Data-Bulk-csv-Format.pdf
- Snapshot analysed: 51 pinned vintage files (17 sampled years x 3
  files; exact filenames, including vintage dates, are listed in
  `code/analyze.py`), downloaded 2026-12-30. Record prepared
  2026-12-30. NCEI reissues files under new vintage dates, so counts
  may drift slightly against newer vintages.
- Access: public bulk download, no key used. Aggregates only are
  bundled in this package: no raw bulk files, no person-level
  fatality records. `reproduce.sh` downloads the raw files into a
  temporary folder, recomputes the aggregate tables, and deletes the
  raw files afterwards.
- Source data are US government (NOAA/NCEI) data, credited here and
  not relicensed; see `LICENSE-CC-BY-4.0` for the scope of this
  package's own licenses.
- Known source anomalies (recorded, not corrected): the 2006
  locations file contains far more event IDs than 2006 details, and
  the 2022 locations file contains event IDs absent from 2022
  details. See Limitations in `README.md`.
