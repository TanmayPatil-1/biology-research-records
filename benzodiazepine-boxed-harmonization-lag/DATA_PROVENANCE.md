# Data provenance — benzodiazepine-boxed-harmonization-lag

Snapshot: hunt census frozen 2026-12-30. Numbers are carried into staging
unchanged from the source package: harmonized-2020 boxed 414/496, residue
82/496 (41 no boxed + 41 boxed without dependence language); original
packagers 121/126 harmonized (residue 5/126); repackager residue 77/370;
top-4 repackager labelers 62/82 of residue. Repackager harmonized 293/370
is derived arithmetic (370 − 77), labeled as such wherever used.

## Sources

- openFDA drug/label endpoint; frame: 11 core oral/systemic generics
  (alprazolam, chlordiazepoxide, clonazepam, clorazepate, diazepam,
  estazolam, flurazepam, lorazepam, oxazepam, temazepam, triazolam), all
  packagers, prescription SPL documents. Tier lexicon: "physical
  dependence" or "abuse, misuse" in `boxed_warning` = harmonized-2020.
  Midazolam (2/46) and remimazolam (0/1) censused separately, excluded
  from the headline, never pooled.
- FDA Drug Safety Communication, 2020-09-23: Boxed Warning required to be
  updated for all benzodiazepine medicines (abuse, misuse, addiction,
  physical dependence, withdrawal, consistently across the class).
  https://www.fda.gov/safety/medical-product-safety-information/benzodiazepine-drug-class-drug-safety-communication-boxed-warning-updated-improve-safe-use

## Definitions

Unit: label document (SPL); documents ≠ drugs ≠ patients. Residue =
not harmonized-2020 (no boxed warning, or boxed without dependence
language — the older opioid co-use tier). Packager split by
`is_original_packager`. Residue checks: content-bearing 81/82;
dependence language elsewhere 81/82; product+package NDC listed 82/82
(listed ≠ dispensing); effective 2022–2026 for 63/82. Hand sample of 30
residue documents validated tiers.

## What is NOT redistributed

Raw SPL text, excerpts, and per-document absence lists are not in this
package. Committed data = aggregates only (`aggregates.csv`, `results/`).
Source data are FDA label documents via openFDA and are not relicensed here.

## Open verification (see README gates)

Document-level marketed join, DailyMed full-text validation (≥30 residue
including all 5 original-packager), per-holder obligation framing,
independent rerun, and claims audit remain owed before any Settled status.
