Raw pulls are not redistributed and do NOT go in this package: they go
to scratch outside the package tree ($OPENBIOLOGY_SCRATCH or
$RECORD_SCRATCH if set, else a temp-dir folder; reproduce.sh uses a
fresh temp dir and deletes it on exit, so set OPENBIOLOGY_SCRATCH
yourself to keep them). Run code/01_fetch_cohort.py to fetch the
deduped NME cohort and current label sections from the public openFDA
API into <scratch>/nme_cohort_labels.json (~17 MB, includes full
geriatric/indication section text), then code/02_analyze.py and
code/03_relevance.py. code/06_at_approval_fetch.py downloads initial
label PDFs from Drugs@FDA into <scratch>/pdfs/ (~144 MB for the sampled
139); code/07_at_approval_rescore.py extracts geriatric sections with
pdftotext. This directory holds only this note; committed results/
files are aggregates/derived flags only.
