# Changelog — long COVID harmonization package

**Status: Preliminary, exploratory research record** — not peer
reviewed, not clinical guidance. Entries record packaging, reproduction,
and claims-audit evidence only; no entry changes the status label, and
no promotion is logged. The subgroup/placebo/missingness/nonresponse
material and the Household Pulse / MEPS published comparators remain
exploratory appendix. Dates are 2026-12-30 unless stated.

## 2026-12-30 — Independent fresh-download rerun: PASS, byte-identical results

- A separate packaging worker re-ran the record end-to-end from a clean
  scratch directory outside the package: `bash reproduce.sh` with
  `OPENBIOLOGY_SCRATCH` set outside the tree, pinned dependencies
  installed into a scratch `.venv` (Python 3.12.3; numpy 1.26.4,
  pandas 2.1.4, matplotlib 3.8.4). Exit 0, `REPRODUCE_STATUS=FULL`.
- All four source files were re-downloaded from the public CDC/NCHS
  URLs in `DATA_PROVENANCE.md` (parallel HTTP range chunks; no account).
  Fresh-download SHA-256 hashes match the original audit's downloads
  exactly:
  - `adult23csv.zip` 4,780,657 bytes,
    `e6f0918e683e1d756e4298470737b4c99777e8a90ea9ee7488544b917f058585`
  - `adult22csv.zip` 3,654,579 bytes,
    `25083298173acfff35c6635be0fbcaa3ff26b985e0a48fc5e7d9788761864dba`
  - `LLCP2023XPT.zip` 93,237,818 bytes,
    `d1ab80e4806a1d07bd3e40ec78c971ad9ff920f3ea5f6049780aeaa41ff31f43`
  - `LLCP2022XPT.zip` 84,614,105 bytes,
    `b6319c949b7289f8020fc903c3c2d38fe7e0b28ad703dcd81547f5cd0c0dcfeb`
- Regenerated `results/results.json`, `results/decomposition.json`,
  `results/missingness.json`, and `results/tables.csv` are
  **byte-identical** to the original audit's aggregate files (SHA-256
  verified). Figure 1 and `results/figure_data.csv` are new in this
  package (generated from the regenerated results); figure PDFs embed
  a creation date and are not byte-identical between runs.
- Core-claim asserts (`code/verify_claims.py`): **16/16 PASS** —
  BRFSS 2023 current 7.117% (SE 0.095) vs NHIS 3.596% (0.144), ratio
  1.979; all-adult ratio 1.803; standardized-to-NHIS-population ratio
  2.005; severity "a lot" conditional 19.988% vs 20.759%; 2022 ever
  7.236% vs 6.914%, ratio 1.047; NHIS ever 8.359%, current|ever 43.23%;
  placebo ratios 0.968–1.438.
- This is internal checking within the same AI-assisted programme, not
  external peer review. Status remains **Preliminary**; no promotion
  is logged.

## 2026-12-30 — House package drafted from Team HUNT-G2 worker-4 audit (no status change)

- Carved the long-COVID harmonization record out of the worker-4 audit
  folder into house form: plain-language-first `README.md` with
  Preliminary status, core/exploratory-appendix partition, exact claim,
  key-numbers table, Figure 1 with descriptive alt text,
  `DATA_PROVENANCE.md`, `LICENSE-MIT` + `LICENSE-CC-BY-4.0`,
  `.gitignore` raw-format block, pinned `requirements.txt`, and
  `reproduce.sh` with scratch-outside-tree downloads and an
  exit-0-only-for-FULL contract.
- **Raw-data exclusion (critical):** the audit folder's `data/` held
  ~205 MB of raw public microdata (4 source zips + 2 participant-level
  BRFSS column extracts). None of it is in this package; `data/` holds
  only `.gitkeep` + a note. `reproduce.sh` re-downloads from public
  CDC/NCHS URLs to scratch outside the tree and writes only aggregates
  + the figure in-tree. The BRFSS extract step no longer extracts the
  respondent ID column (`SEQNO`, unused). Exclusion screen run at
  packaging: no archives/compressed/participant-level files, no ID
  columns, largest file is the figure PNG; package total ~304 KB,
  aggregates/scripts only.
- Code changes vs the audit scripts are path-only (scratch location),
  plus new `code/download_data.py`, `code/figures.py`, and
  `code/verify_claims.py`; no estimate, denominator, or design choice
  was changed (byte-identical results above confirm this).
- Not published. Publication, if any, requires the standing publish
  gates (allowlist staging + exclusion screen + root manifest/index);
  this draft makes no first/discovery/priority claim.
