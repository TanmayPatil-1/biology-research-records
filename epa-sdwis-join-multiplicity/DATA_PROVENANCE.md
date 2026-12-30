# Data provenance and licenses

## Source (fresh pull, 2026-12-30)

- U.S. EPA Enforcement and Compliance History Online (ECHO), SDWA bulk
  download: https://echo.epa.gov/files/echodownloads/SDWA_latest_downloads.zip
  - Retrieved 2026-12-30 (parallel range download, reassembled).
  - Size 558,010,511 bytes; server Last-Modified Wed, 14 Oct 2026
    01:15:30 GMT; snapshot quarter 2026Q3 (SUBMISSIONYEARQUARTER).
  - SHA-256:
    `4d92d5f46b423742d5fd608257dc63ef666a832d9211199c28434cd8f41dccb0`
    — byte-identical to an earlier pull of the same vintage, so this is an
    exact-vintage replication, not a new quarter. EPA refreshes
    quarterly; the next vintage will differ.
  - Members used: `SDWA_VIOLATIONS_ENFORCEMENT.csv`
    (4,146,921,341 bytes uncompressed) and
    `SDWA_PUB_WATER_SYSTEMS.csv` (123,439,961 bytes).
- Data dictionary: https://echo.epa.gov/tools/data-downloads/sdwis-download-summary
  (accessed 2026-12-30; audit in `results/table8_documentation_audit.csv`).
- Envirofacts cross-check (2026-12-30):
  `https://data.epa.gov/efservice/SDW_VIOL_ENFORCEMENT/COUNT/JSON`
  returned 4,725,176 rows and the FL count returned 70,537 — both
  identical to that pull, confirming no vintage change between pulls.
  Envirofacts metadata:
  https://enviro.epa.gov/enviro/EF_METADATA_HTML.other_data?p_table_name=SDW_VIOL_ENFORCEMENT&p_topic=SDWIS

## License / terms

EPA data are U.S. federal government works. Per the EPA Standard Open
Data License (https://edg.epa.gov/EPA_Data_License.html): "Unless
otherwise specified, all data produced by the U.S EPA is by default in
the public domain and is not subject to domestic copyright protection
under 17 U.S.C. § 105." ECHO data are provided for informational
purposes without warranty of accuracy, completeness, or currency;
SDWIS data are refreshed quarterly and may lag events by months.
Attribution: U.S. Environmental Protection Agency, Enforcement and
Compliance History Online (ECHO), Safe Drinking Water Information
System (SDWIS).

This package redistributes only aggregate statistics derived from the
above, plus original code and text. No row-level records are included.
Code is MIT (`LICENSE-MIT`); text, figures, and derived aggregate
tables are CC BY 4.0 (`LICENSE-CC-BY-4.0`).

## Processing provenance

`code/01_analyze.py` streams the violations file with an awk extractor
(fields 1,2,3,7,10,11,12,21,35; every extracted line is checked to
split into exactly 9 fields, so embedded commas would abort the run),
externally sorts the compact extract, and aggregates unique
violations keyed by (PWSID, VIOLATION_ID) in a memory-light grouped
pass. Rows with blank VIOLATION_ID are counted separately as
enforcement-only rows and excluded from unique violations; a
blank-key-compatible count treating the blank key as one violation per
system is also reported for comparison. System size/type/activity
come from the same-vintage `SDWA_PUB_WATER_SYSTEMS.csv` (current
system attributes, applied to historical violations — see README
caveats). State is the two-character PWSID prefix (primacy agency).
