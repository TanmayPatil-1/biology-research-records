# Data provenance — levothyroxine-biotin-lag

Snapshot: source-package census pull; openFDA `meta.last_updated`
2026-12-29. Numbers are carried into staging unchanged from the source
package (`aggregates.csv`): oral 6/17 present, 11/17 absent; Synthroid
1/1; ANDA generics 5/7; NDA authorized-generic/unbranded 0/4 (supersedes hunt-stage generic-named 5/11); other oral brands 0/5; intravenous 2/12;
all routes pooled not quoted.

## Sources

- openFDA drug/label endpoint; frame and lexicon frozen in
  `PRESTATE.md`; exact query in `code/reproduce.py` (authoritative):
  generic name "levothyroxine sodium", effective 2024-01-01 to
  2026-12-31, original packager. Numerator: "biotin" anywhere in the
  whole label text (all SPL fields).
- FDA Drug Safety-related Labeling Changes (SrLC), Synthroid
  NDA-021402, 2024-02-20 (SUPPL-38): added §7.10 biotin
  drug–laboratory test interaction, §2.2/2.4, and §17 language.
  https://www.accessdata.fda.gov/scripts/cder/safetylabelingchanges/index.cfm?event=searchdetail.page&DrugNameID=859
- FDA safety communication (2017, updated 2019-11-05): biotin may
  interfere with lab tests, including thyroid immunoassays, causing
  erroneous results; insufficient information that any specific stop
  interval prevents interference. The label's 2-day figure is not
  presented as validated.

## Definitions

Unit: label document (SPL); documents ≠ drugs ≠ patients. Headline
stratum: oral route. Intravenous documents are a secondary stratum,
never pooled into the headline; the all-routes count is for frame
completeness only. Oral split: Synthroid / generics / other brands
(Levoxyl 0/1, Thyquidity 0/2, Tirosint 0/1, Tirosint-SOL 0/1).
Absent oral documents: 11, listing 114 product NDCs in SPL metadata
(listed ≠ dispensing), effective years 2024:3 / 2025:1 / 2026:7;
11/11 carry "laboratory test", thyroxine-binding-globulin, and
TSH-monitoring language. All 29 frame documents are content-bearing.

## What is NOT redistributed

Raw SPL text, excerpts, and per-document absence lists are not in this
package. Committed data = aggregates only (`aggregates.csv`,
`results/`). Source data are FDA label documents via openFDA and are
not relicensed here.

## Open verification (see README gates)

DailyMed full-text check of the 11 absent oral documents, RLD/ANDA
mapping, deadline/sameness search, marketed-status join, dedup
sensitivity, attacker rescore, and independent rerun remain owed
before any Settled status.
