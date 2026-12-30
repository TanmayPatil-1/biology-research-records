No row-level data ship in this package. Aggregate results are in
../results/ (summary.json, by_sponsor_class.csv, by_era.csv), plus
the 30 public NCT identifiers of the hand-check sample
(handcheck_sample_ncts.json). Source: ClinicalTrials.gov API v2
(U.S. National Library of Medicine), snapshot 2026-12-30.
../reproduce.sh re-fetches the live public data into scratch
outside the package tree; nothing is downloaded into data/.
Registry content is not relicensed by this record; see
../LICENSE-CC-BY-4.0 and ../LICENSE-MIT.
