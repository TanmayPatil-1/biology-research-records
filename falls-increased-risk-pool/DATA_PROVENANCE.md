# Data provenance

- CDC BRFSS 2023 public-use file:
  https://www.cdc.gov/brfss/annual_data/2023/files/LLCP2023XPT.zip
  (93,237,818 bytes; sha256
  d1ab80e4806a1d07bd3e40ec78c971ad9ff920f3ea5f6049780aeaa41ff31f43;
  433,323 respondents). Participation: 48 states + DC + Guam, Puerto
  Rico, US Virgin Islands; Kentucky and Pennsylvania absent.
- CDC BRFSS 2020 public-use file:
  https://www.cdc.gov/brfss/annual_data/2020/files/LLCP2020XPT.zip
  (sha256
  132269948a09506392c417c4042c052f088c86334ee3bc34c2776501f240b4b6;
  401,958 respondents; 50 states + DC + Guam, Puerto Rico).
- Falls items are rotating-core: absent from 2021, 2022, 2024, 2025
  public files (header-checked 2026-12-30).
- Raw participant-level data are downloaded to scratch outside this
  package by download_data.py and never redistributed; only aggregate
  results are committed. Download manifest (URLs, bytes, SHA-256) is
  folded into results/meta.json at reproduce time.
- Variables: FALL12MN, FALLINJ5 (2023) / FALLINJ4 (2020), DIFFWALK,
  _AGE80, SEXVAR, _STATE, _LLCPWT, _STSTR, _PSU.
