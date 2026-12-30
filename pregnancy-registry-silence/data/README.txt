Trial-level files produced by the fetch/audit scripts do NOT go
here: they go to scratch outside this package tree
($OPENBIOLOGY_SCRATCH or $RECORD_SCRATCH if set, else a temp-dir
folder; reproduce.sh uses a fresh temp dir and deletes it on exit).
The files are:
event_trials.csv and excluded_sample.json
(code/01_fetch_and_primary.py), event_trials_classified.csv
(code/02_robustness.py), contamination_audit_trial_level.csv
(code/03_contamination_and_adverse_scan.py), flow_details.json.gz +
audited_rate_scenarios.csv + audited_rate_trial_level.csv
(code/07_audited_rate.py, the sequential-period/true-reason audited rate),
and duplicate_metadata.json.gz + duplicate_candidate_pairs.csv +
duplicate_nct_cross_references.csv (code/08_duplicate_search.py, the
systematic duplicate-registration search; its shipped output is the
aggregate results/table17_duplicate_search.csv, which contains no
NCT identifiers).
They are derived from public ClinicalTrials.gov records and are not
redistributed in this package; this directory holds only this note.
Committed results/ files are aggregates, plus the derived n=30 hand-coded
validation sheet (results/hand_validation_n30_codes.csv: coder judgements
+ public NCT/PMID identifiers only; see ../HAND_VALIDATION_CODEBOOK.md).
