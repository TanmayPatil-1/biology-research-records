# Data provenance

Snapshot 2026-12-30; openFDA drug/label API `meta.last_updated` 2026-12-29.
Ingredient enumeration: NLM RxClass DailyMed Established Pharmacologic Class
"Cephalosporin Antibacterial" (classId N0000175488), 22 ingredients.
Exact queries are in `results/summary.json` and `code/census.py`:
human prescription SPLs, effective_time 2024-01-01 to 2026-12-30,
(substance_name CEF*/CEPH*) UNION (generic_name CEF*/CEPH*), deduplicated
by document id; 390 fetched, 2 stubs excluded, 388 primary.
Shipped files are aggregates only (`results/*.csv`, `results/summary.json`)
plus the figure. No raw label bulk and no participant data are redistributed;
raw documents are re-fetched by `reproduce.sh` into scratch outside the
package. Source data remain under FDA/openFDA terms and are not relicensed
here; attribute openFDA/FDA as source.
