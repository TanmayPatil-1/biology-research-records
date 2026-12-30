# Data provenance

Snapshot dates for every shipped number:
- openFDA drug/label API: `last_updated` 2026-12-29, fetched 2026-12-30
  (count-query census and document-level fetch of all 747 documents;
  the two routes agree on every headline cell).
- FDA NDC Directory finished-drug text file (`ndctext.zip`:
  product.txt, package.txt): file dated 2026-12-30.
- FDA Orange Book data files: EOBZIP_2026_11 (products.txt;
  Last-Modified 2026-12-11).
- DailyMed: checks of the 4 content-empty "neither" documents and of
  Altoprev delisting (marketing end 2025-11-30); pages/API as of
  2026-12-29/30.

No raw source files and no row-level data are shipped in this record.
`reproduce.sh` re-downloads the bulk files to /tmp and re-queries
openFDA; because all sources update, later reruns drift from the
2026-12-30 snapshot (the script prints MATCH or DRIFT). Source data
remain under their own terms (FDA/openFDA, NDC Directory, Orange Book,
DailyMed) and are not relicensed here. Aggregates in `results/` are
CC BY 4.0; code is MIT (see LICENSE files).
