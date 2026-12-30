# Data provenance

All source files are public downloads, fetched by
scripts/download_data.py into scratch outside this package.
No raw downloads or patient-level data are redistributed here;
results/ contains derived county- and organization-level
aggregates only.

| File | Source | Snapshot |
|---|---|---|
| fqhc_sites_fresh.csv | HRSA service-delivery + look-alike sites register | warehouse 2026-12-29, downloaded 2026-12-30 |
| H80-2024.xlsx | HRSA UDS 2024, awardees | 2024 reporting year |
| LAL-2024.xlsx | HRSA UDS 2024, look-alikes | 2024 reporting year |
| chr2025.csv | County Health Rankings 2025 analytic file | 2025 release |

Direct URLs are in scripts/download_data.py; landing pages in
README Sources. The register is a live file — later warehouse
dates will not reproduce the committed tables exactly, and
01_verify_sites.py prints the warehouse date so drift is
visible. The CHR file as received contained 36 duplicated
counties; scripts/01_verify_sites.py deduplicates before
counting (thin-presence counties 114 after dedupe).
UDS Table 5 suppresses organization identifiers for about 47%
of organizations in the public file; organization gradients
use the 775-organization identifiable subset.
