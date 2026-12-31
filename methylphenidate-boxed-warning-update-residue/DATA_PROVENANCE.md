# Data provenance

Preliminary, not peer-reviewed. Documents only — see README.md
for the claim and its limits.

## Snapshot

- Census date: 2026-12-31 (fresh pull).
- Source: openFDA drug label API, https://api.fda.gov/drug/label.json
  (meta `last_updated` 2026-12-29 at the pull). openFDA republishes
  Structured Product Labels (SPLs) from DailyMed.
- Query frame: generic name "methylphenidate hydrochloride"; keep
  PI-bearing documents (indications or warnings field present):
  74 documents. Full-text exact-phrase search for
  "abuse, misuse, and addiction" (case-insensitive): 10 miss, 64 hit.
- Strata: original-packager vs repackager (repackager marker
  `openfda.original_packager_product_ndc`); latest document per
  application number (6 of 47 applications miss); effective-date
  vintage (2 of 27 documents effective in 2026 miss; 5 of 64
  effective 2024 or later; 3 of 45 effective 2025 or later).
- DailyMed rescue: each of the 10 misses re-checked in DailyMed's
  SPL-XML copy (https://dailymed.nlm.nih.gov/); phrase occurred
  0 times in all 10 (rescue 0 of 10). Archived aggregate; repeat by
  hand from the miss list printed by `code/reproduce.py`.
- Marketing-status check: the 9 original-packager miss applications
  were listed "Prescription" in Drugs@FDA at the snapshot.
  Listed ≠ shipped; no dispensing or shipment data were used.

## Duty anchor (the 2023 wording)

- FDA, 2023-05-11, requiring Boxed Warning and other updates for all
  prescription stimulants (amphetamine and methylphenidate products),
  standardizing abuse, misuse, addiction, overdose, and never-share
  language; former box title "POTENTIAL FOR ABUSE AND DEPENDENCE" →
  "WARNING: ABUSE, MISUSE, AND ADDICTION":
  - https://www.fda.gov/safety/medical-product-safety-information/fda-updating-warnings-improve-safe-use-prescription-stimulants-used-treat-adhd-and-other-conditions
  - https://www.fda.gov/drugs/drug-alerts-and-statements/fda-requires-updates-clarify-labeling-prescription-stimulants-used-treat-adhd-and-other-conditions
  - Former-vs-new label table: https://www.fda.gov/media/168050/download
- No explicit FDA implementation deadline was retrieved in this work.
  That gap is stated in the README claim and limits; absence in a
  document is not by itself noncompliance.

## What is not in this package

No raw label text, no patient-level data, and no dispensing data are
redistributed. `code/reproduce.py` holds raw pulls in memory only and
writes aggregate counts. Application numbers, company names, and the
label phrase in the tables are FDA/openFDA/DailyMed source data under
their providers' terms (see LICENSE files).
