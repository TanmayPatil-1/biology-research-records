Raw pulls are not redistributed and do NOT go in this package: they go
to scratch outside the package tree ($OPENBIOLOGY_SCRATCH or
$RECORD_SCRATCH if set, else a temp-dir folder; reproduce.sh uses a
fresh temp dir and deletes it on exit). Run code/01_pull_openfda.py to
fetch label metadata and NDC product records from the public openFDA
API into scratch (counts.json, numerator_labels.jsonl,
ndc_products.jsonl), then code/02_analyze.py and
code/03_package_results.py. Label full text is streamed and discarded
except a short snippet around the search phrase, kept in scratch for
spot-checking and not committed. This directory holds only this note
(and .gitignore); committed results/ files are aggregates only.
