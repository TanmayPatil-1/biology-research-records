# Data provenance — topiramate hypersensitivity label record

Status: Preliminary draft, 2026-12-31. Aggregates only; no raw label
files are included in this package.

## Sources (as transcribed from the Team A36 worker-3 hunt report)

Duty primaries — FDA approval letters citing the 2025-10-24 section
505(o)(4) notification, supplements approved 2026-03-06. These links
must be re-opened and checked by the verification lane; this draft lane
did not fetch them.

- Topamax NDA020505/S-068 + NDA020844/S-059:
  https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/020505Orig1s068,020844Orig1059ltr.pdf
- Trokendi XR NDA201635/S-039:
  https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/201635Orig1s039ltr.pdf
- Qsymia NDA022580/S-031:
  https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/022580Orig1s031ltr.pdf
- FDA Safety Labeling Changes entry (DrugNameID 1065):
  https://www.accessdata.fda.gov/scripts/cder/safetylabelingchanges/index.cfm?event=searchdetail.page&DrugNameID=1065

Label corpus:

- openFDA drug/label API (https://api.fda.gov/drug/label.json), hunt
  vintage 2026-12-31, Rx frame, effective date ≥2025-10-24. Exact hunt
  query strings were not archived with the hunt report; the
  verification lane must reconstruct and archive them (candidate queries
  are printed by `code/reproduce_counts.py`).
- DailyMed SPL full text for the 5 miss documents (rescue check,
  reported 0/5). SPL set IDs were not archived in the hunt report;
  the verification lane must record them.

## What is in this package

- `results/table_partitions.csv` — partition counts, each row flagged
  `verified_rerun_2026-12-31`.
- `results/table_miss_applications.csv` — the 4 miss applications /
  5 documents as named in the hunt report, independently re-pulled 2026-12-31.
- `results/summary.json` — machine-readable headline cells with the
  same flags and the documents-only / not-noncompliance qualifiers.
- `results/figure_alt_text.txt` — text alternative for Figure 1.
- `figures/fig1_partitions.svg` — Figure 1 (drawn from the table
  above; if any cell changes on re-pull, regenerate the figure and
  alt text together).

## What is not in this package

No raw SPL XML, no openFDA JSON dumps, no label full text, no
patient-level data (none was used). Raw pulls from any future re-pull
go to scratch outside the package (see `data/README.txt`).

## Snapshot warning

Label databases revise continuously. All counts describe the
2026-12-31 snapshot and are expected to move; a re-pull on a later
date is a new snapshot and must be dated as such in the CHANGELOG.
