Derived aggregates only. Nothing finer is bundled: no waveforms (.dat was
never downloaded), no per-patient rows, no beat-level rows, no record
identifiers. concentration_ranked.csv is two ranked share vectors
(by beats, by duration) with the age group at each rank; label_by_group.csv
is label x age-group counts; group_diagnosis.csv is group x diagnosis
totals; duration_reconciliation.json holds duration/channel/age-range
summaries; uptake_census.csv is hand-coded from public URLs.
Regenerate from source with: python3 ../code/00_fetch_parse.py
Source: PhysioNet leipzig-heart-center-ecg v1.0.0, ODC-By v1.0,
DOI 10.13026/7a4j-vn37. Aggregates here are CC BY 4.0; source data are
credited, not relicensed.

License note: CC BY 4.0 covers this record's original analysis and
aggregate tables as expression; the underlying Leipzig data remain
ODC-By v1.0 (Klehs et al. 2025, RRID:SCR_007345,
https://doi.org/10.13026/7a4j-vn37), attributed, not relicensed.
