# Data provenance

Snapshot: 2026-12-29 (America/New_York), pulled same day.

## Sources
- **openFDA drug/label API** (`https://api.fda.gov/drug/label.json`) — FDA
  Structured Product Labels as distributed via DailyMed. Query: prescription
  product type, "Pregnancy Category" in `pregnancy` or
  `use_in_specific_populations`, `effective_time` 2024-01-01–2026-12-29
  (4,244 documents). Only metadata plus a short snippet around the phrase
  were retained locally; full label text was streamed and discarded and is
  not redistributed in this package.
- **openFDA drug/ndc API** (`https://api.fda.gov/drug/ndc.json`) — FDA NDC
  Directory. Query: prescription, finished, `is_original_packager=true`
  (34,659 product records), paginated by marketing-start-date partitions to
  stay under API skip limits. Product-level metadata only.
- API count queries for the screening/doc-level table are in
  `results/api_counts.json` and reproduced by `code/01_pull_openfda.py`.

## Regulatory background
- PLLR final rule effective June 30, 2015; letter-removal deadline June 29,
  2018 for pre-2001 labels; phase-in complete by June 30, 2020
  (implementation schedule summarised in Byrne et al., JAMA Network Open
  2020, https://pmc.ncbi.nlm.nih.gov/articles/PMC7489861/).
- NDC Directory contains listings that have reached marketing start and not
  marketing end; a labeler may be a manufacturer, repackager, or relabeler
  (https://www.fda.gov/drugs/drug-approvals-and-databases/national-drug-code-directory).

## Definitions and kill criteria
See `PRESTATE.md`, written before the pulls. "Marketed" = listed as marketed
in the directory on the snapshot date (start ≤ snapshot, end absent/future,
listing expiration ≥ snapshot); 930 original-packager rows were excluded
solely for missing listing-expiration, with a sensitivity analysis including
them in `results/summary.json`.

## Output paths and unarchived internal checks
- The scripts write into scratch outside this package first
  (`counts.json`, `results.json`, `generics_table.json`, plus
  uncommitted raw `*.jsonl` pulls; `$OPENBIOLOGY_SCRATCH` /
  `$RECORD_SCRATCH` / a temp-dir folder — see README Reproduce);
  `code/03_package_results.py` renames/converts them into the committed
  `results/api_counts.json`, `results/summary.json`,
  `results/table_generics.csv`, `results/table_dedupe_levels.csv`, and
  `results/table_top_generics.csv`. `code/make_figures.py` reads only
  `results/`, so run the packaging step before it after a fresh pull.
- Two numbers in the README have no committed artifact and are reported,
  not reproducible from this package: the internal 20-of-20 spot-check
  (sampled label list and sampling rule not archived) and the
  screening-stage count of 824 unique generic names before the
  marketed/original-packager dedupe. Neither affects the headline counts,
  which are outputs of the committed scripts.
- `results/table_top_generics.csv` is truncated at 25 rows inside a tie
  at 15 affected products: FELODIPINE (15) is omitted by tie order while
  CEFPROZIL (15) and PROMETHAZINE HYDROCHLORIDE (15) are listed; 26
  generics have 15 or more. See `results/table_generics.csv` for all 492.

## Redistribution note
No raw bulk label text or directory dump is included. Derived aggregate
tables (generic-level counts) are in `results/` under CC BY 4.0; source data
remain under FDA/openFDA terms.
