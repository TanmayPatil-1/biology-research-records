# Data provenance

- Source: openFDA drug/label endpoint (api.fda.gov), FDA Structured
  Product Labels. Snapshot meta.last_updated 2026-12-29; queried
  2026-12-30. No API key. Raw label text not redistributed.
- Universe: openfda.product_type "HUMAN PRESCRIPTION DRUG" AND
  (warnings_and_cautions OR warnings) contains "torsade" or "torsades"
  (2,474 SPL documents).
- Sections searched: warnings_and_cautions, dosage_and_administration,
  warnings, precautions, boxed_warning, clinical_pharmacology.
  ECG strings: ECG, ECGs, EKG, electrocardiogram, electrocardiograms,
  electrocardiographic. Electrolyte strings: electrolyte, electrolytes.
  Secondary: hypokalemia, hypomagnesemia.
- Exact queries in code/01_query_openfda.py; outputs results/summary.json
  and results/tables.csv; figure code/02_make_figure.py.
- Holdout: stratified n=60, seed 20261230, development exemplars excluded;
  found plural-spelling error, corrected before publication.
