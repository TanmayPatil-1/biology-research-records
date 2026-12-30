# Data provenance

- Sources: bioRxiv/medRxiv API (details/medrxiv), Crossref REST API,
  Europe PMC REST API. Pulled 2026-12-30. Access: public, no account or
  key. Source terms: each provider's API terms; not relicensed here.
- Exact endpoints: https://api.biorxiv.org/details/medrxiv/{start}/{end}/{cursor}/json
  (monthly windows, 2021-2024); https://api.crossref.org/works/{doi} and
  https://api.crossref.org/works (title search);
  https://www.ebi.ac.uk/europepmc/webservices/rest/search (title search,
  2021/2023 validation only). The medRxiv published field is mutable:
  links backfill over time, so reruns drift toward a smaller raw gap.
  Committed results are from the 2026-12-30 pull; cohort census counts
  (12,620 / 10,464 / 11,028 / 12,852) reconcile the pull.
- Universe/inclusion: preprints first posted in the cohort year (DOI date
  segment), deduplicated by DOI keeping maximum version; outcome =
  published field != NA. Validation: seeded random samples of
  API-unpublished records (n=300/200/300/200) and published-field
  controls (n=200/100/200/100) for 2021/2022/2023/2024.
- Variables/definitions: match = Crossref relation is-preprint-of, or
  title ratio >= 0.90 with preprint first-author surname among any author families / authorString substring (Crossref title
  search; Europe PMC title search for 2021/2023). Correction and
  sensitivity definitions are in README Methods and code/summarize.py.
- Redistribution boundary: aggregates only in this package; no
  per-preprint rows, titles, or author lists included; records kept in
  memory during analysis. Source content counted, not reproduced.
- Outputs: results/results.json, results/monthly-aggregates.csv,
  results/fig1-data.csv; code/analysis.py, code/validate_year.py,
  code/summarize.py, code/03_figures.py regenerate them via reproduce.sh.
