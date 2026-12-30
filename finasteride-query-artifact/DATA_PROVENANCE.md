# Data provenance

- Source: openFDA `drug/event.json` (FAERS), https://api.fda.gov/drug/event.json
  — public API, no key, no login. Field reference:
  https://open.fda.gov/fields/drugevent_reference.pdf
- Frozen snapshot: `meta.last_updated` 2026-10-28. Initial audit and
  independent re-run both queried 2026-12-30 against this snapshot and
  agreed exactly on every headline number.
- Mention-level count queries (exact strings, with result totals) are
  frozen in `results/results.json` under `mention_level_count_queries`,
  including the API URL for each.
- Retrieval superset query (record pull):
  `patient.drug.medicinalproduct:FINASTERIDE AND (patient.drug.drugadministrationroute:"061" OR patient.drug.drugadministrationroute:"003" OR patient.drug.drugadministrationroute:"062") AND receivedate:[20190101 TO 20261231]`
  → 1,671 reports, paginated `limit=100`/`skip`, gzip. Raw records are
  cached only in scratch during reproduction and are **not** redistributed
  in this package (aggregates only).
- Date basis: `receivedate`. Route codes: 061 topical, 003 cutaneous,
  062 transdermal, 048 oral. Suspect: `drugcharacterization="1"`.
  Finasteride entry: substring `FINASTERIDE` in upper-cased
  `medicinalproduct`. Full definitions: METHODS.md.
- External anchors (cited, not re-derived): FDA alert 2025-04-22
  (32 cases, 2019–2024); Gupta et al., Int J Dermatol 2026;65:108–118
  (topical finasteride N=35 subset). URLs in METHODS.md.
- Snapshot drift: openFDA updates continuously. `bash reproduce.sh`
  re-queries live data, writes fresh aggregates to scratch, and warns on
  drift vs the frozen `results/` instead of overwriting them. 2026 totals
  will grow as later quarters land; that is expected, not an error.
