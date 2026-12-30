# code/

Numbered pipeline, run by `bash reproduce.sh` from the package root:

- `01_download_check.py` — verifies the 8 public CDC XPT files that
  `reproduce.sh` fresh-downloaded to scratch outside the package are
  present and readable SAS XPORT files. Prints sizes only.
- `02_analysis.py` — reads DEMO/SXQ XPTs from scratch, writes aggregate
  estimates only to `results/sexual-identity-spanish-break_results.csv`.
  No participant rows or identifiers are written.
- `03_figure.py` — renders `figures/fig1_sexual-identity-spanish-break.png`
  from the results CSV.

The literature uptake census (`results/uptake_census.csv`) was a live-API
search plus manual full-text coding; it is disclosed in the README and is
not rerun by `reproduce.sh`.
