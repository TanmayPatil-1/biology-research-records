# Code

- `00_download.py` — parallel range-chunk download of the 22 source
  files into `$BRFSS_SCRATCH`, SHA-256 verified against provenance.
- `analysis.py` — design-based (Taylor) estimation; writes aggregates
  to `results/`. `_PSU`/`_STSTR` are kept at float64 (float32 merges
  distinct PSUs and distorts SEs).
- `02_figure.py` — regenerates figure + `results/fig1-data.csv` from
  `results/aggregates.csv`.
