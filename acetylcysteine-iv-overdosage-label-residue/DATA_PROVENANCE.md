# Data provenance — acetylcysteine IV overdosage label residue record

Status: Preliminary, 2026-12-31. Aggregates only; no raw label
files are included in this package. Slug:
`acetylcysteine-iv-overdosage-label-residue`.

## Sources (verified at publish lane, 2026-12-31)

Duty primaries:

- FDA AEMS potential-signals page (April–June 2023 quarter, updated),
  stating the Acetadote Warnings/Adverse Reactions/Overdosage
  sections were updated in November 2024 for fatal overdosage
  outcomes including hemolytic uremic syndrome, seizure/cerebral
  edema, and anaphylaxis:
  https://www.fda.gov/drugs/fda-adverse-event-monitoring-system-aems/april-june-2023-new-safety-information-or-potential-signals-serious-risks-identified-fda-adverse
- Acetadote label as approved November 2024 (NDA021539 S-019),
  section 10 wording and 11/2024 Recent Major Changes:
  https://www.accessdata.fda.gov/drugsatfda_docs/label/2024/021539s019lbl.pdf
- S-019 approval letter (signed 2024-11-26; efficacy supplement,
  two-bag regimen — not a section 505(o)(4) safety supplement):
  https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2024/021539Orig1s019ltr.pdf

Label corpus:

- openFDA drug/label API: https://api.fda.gov/drug/label.json —
  frame `generic_name:"acetylcysteine"`, route INTRAVENOUS only,
  marker "hemolytic" in full text; snapshot frozen 2026-12-31.
  Cross-check frame `substance_name` (IV set IDs identical).
- DailyMed (SPL full text rescue check of the 3 post-duty miss
  documents, 0/3 rescued): https://dailymed.nlm.nih.gov/dailymed/
  Full SPL set IDs for all 13 documents are recorded in
  `results/table_census_13.csv` from the publish-lane re-pull.
- openFDA drug/ndc directory for finished-listing / marketing-end-date
  linkage (listed is not shipped): https://api.fda.gov/drug/ndc.json

The publish lane re-pulled openFDA (drug/label, drug/ndc) and
DailyMed SPL XML fresh on 2026-12-31 and reproduced every cell
exactly; duty primaries were verified against the label PDF and
approval letter above.

## What is in this package

- `results/table_partitions.csv` — partition counts with qualifiers,
  flagged `rerun_exact_2026-12-31`.
- `results/table_census_13.csv` — the 13-document census from the
  publish-lane re-pull; every document identified by application,
  labeler, exact effective date, set ID, and version.
- `results/summary.json` — machine-readable headline cells with the
  same flags and qualifiers.
- `results/figure_alt_text.txt` — text alternative for Figure 1.
- `figures/fig1_partitions.svg` — Figure 1 (drawn from the table
  above; if any cell changes on re-pull, regenerate figure and alt
  text together).
- `code/reproduce_counts.py` + `reproduce.sh` — one-command
  arithmetic/census check; `--live` re-queries openFDA.

## What is not in this package

No raw SPL XML, no openFDA JSON dumps, no label full text, no
patient-level data (none was used). Raw pulls from any future
re-pull go to scratch outside the package (see `data/README.txt`).

## Snapshot warning

Label databases revise continuously. All counts describe the
2026-12-31 freeze and are expected to move; a re-pull on a later
date is a new snapshot and must be dated as such in the CHANGELOG.
