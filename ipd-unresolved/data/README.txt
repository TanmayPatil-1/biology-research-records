No row-level data shipped. Aggregates only, in ../results/ (summary.json,
tables.csv) plus the public NCT IDs of the seeded hand-check sample
(handcheck_sample_ncts.json). Source: ClinicalTrials.gov (U.S. National
Library of Medicine) public registry data via API v2, snapshot 2026-12-30.
Registry content is not relicensed by this package (see ../LICENSE-MIT and
../LICENSE-CC-BY-4.0). ./reproduce.sh fetches live public data into scratch
outside the package tree; free-text descriptions are coded in memory during
the run and never written out.
