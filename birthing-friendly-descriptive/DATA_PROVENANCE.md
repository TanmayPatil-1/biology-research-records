# Data provenance

- CMS Provider Data "Maternal Health - Hospital" (`nrdb-3fcy`):
  https://data.cms.gov/provider-data/dataset/nrdb-3fcy — API
  `https://data.cms.gov/provider-data/api/1/datastore/query/nrdb-3fcy/0`,
  metastore modified 2026-10-29, measurement period 2025-01-01–2025-12-31,
  pulled 2026-12-30 (17,945 rows). No downloadable CSV distribution exposed
  via metastore; API is the primary route.
- CMS Provider Data "Hospital General Information" (`xubh-q36u`):
  https://data.cms.gov/provider-data/dataset/xubh-q36u — pulled 2026-12-30
  (5,435 rows), used only for the designation-flag cross-check and No-group
  composition aggregates.
- Measure definitions: https://data.cms.gov/provider-data/topics/hospitals/maternal-health
- Raw data not redistributed; `reproduce.sh` pulls fresh. Aggregates only in
  `results/`. Facility-level No list counted, never stored in this package.
- Source data remain under CMS terms; code MIT, notes/aggregates CC BY 4.0.
