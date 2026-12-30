# Code

- `../download_data.py` — fresh CDC download of BRFSS 2023 + 2020 to
  scratch outside the package; writes download manifest.
- `analysis.py` — common complete-case pools, paired ratio CIs,
  sex (crude + age-standardised) and age-band panels, both years;
  writes aggregate results only.
- `make_figure.py` — Figure 1 from results/summary.json.
- `self_check.py` — headline values vs committed values, MATCH/MISMATCH.
