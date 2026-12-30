# Data provenance

Preliminary record, December 30, 2026. Aggregates only — **no
respondent-level (microdata) files are included in this package**, and none
should be added to it.

## Source data (public)

- CDC Behavioral Risk Factor Surveillance System (BRFSS), annual LLCP
  (Landline/Cellular) public-use files, 2011–2024.
- Annual data pages: https://www.cdc.gov/brfss/annual_data/annual_<year>.html
  (e.g. https://www.cdc.gov/brfss/annual_data/annual_2024.html)
- SAS-transport zip pattern used by `code/01_reproduce.py --download`:
  https://www.cdc.gov/brfss/annual_data/<year>/files/LLCP<year>XPT.zip
  (e.g. https://www.cdc.gov/brfss/annual_data/2024/files/LLCP2024XPT.zip)
- Variables used: `_STATE`, `MENTHLTH`, `PHYSHLTH`, `_LLCPWT`, `_STSTR`,
  `_PSU`, `_AGE_G`, `_EDUCAG`, `_INCOMG1` (2021+), `_INCOMG` (older years),
  `_SEX` / `SEXVAR`, `_MENT14D` (validation only).

## Route actually used for the analysis

- Direct CDC download returned HTTP 403 (Akamai) from the network used
  for packaging for
  every year tested (2011/2015/2019/2021/2024), so the 2011–2024 analysis
  ran on a public parquet mirror:
  https://github.com/muntasirmasum/brfssdata/releases/download/data-<year>/brfss_<year>.parquet
- **Mirror validation (exact):** against CDC LLCP zip extracts for
  2021–2024, valid n was identical each year and weighted prevalence ≥14,
  exactly-30 share of FMD, {15,20,30} share, and mean days agreed to
  <4×10^-12. See `results/mirror_validation.json`. The mirror is therefore
  trusted for 2011–2020 in this Preliminary record; a CDC-direct
  re-download with checksums for all years is owed before Settled.
- CDC LLCP zip SHA-256 on file for the validation extracts (2021–2024):
  - 2021 (81,597,005 bytes): e8a6e290cdcb6bff82d8f37dff6c3f3e435d428191eb529a716cf9f5316aa621
  - 2022 (84,614,105 bytes): b6319c949b7289f8020fc903c3c2d38fe7e0b28ad703dcd81547f5cd0c0dcfeb
  - 2023 (93,237,818 bytes): d1ab80e4806a1d07bd3e40ec78c971ad9ff920f3ea5f6049780aeaa41ff31f43
  - 2024 (83,007,956 bytes): d33de91a584e866f657d29b1d5b51b5672467286ed22d021e36ee3c7b4d712a4
- During packaging, pooled 2022–2024 headlines, disparity ratios/swings,
  age-standardised ratios, state ranks, the PHYSHLTH control, the day
  distribution, and the 48-common-state sensitivity were independently
  recomputed from the CDC LLCP extracts (2022–2024) and matched the
  analysis values. Pooled 2011–2024 and long-run disparity values are from
  the mirror-based analysis, checked for internal consistency against the
  per-year aggregate table.

## Definitions applied

50 states + DC; MENTHLTH 88 -> 0 days, 1–30 kept, 77/99/missing excluded;
`_LLCPWT > 0`; FMD = >=14 days. Taylor-linearized SEs: strata `_STSTR`
(year-nested when pooled), PSU `_PSU`, weights `_LLCPWT`, singleton strata
centred at the grand PSU mean. See README Methods.

## Prior-art / definition URLs

Listed in README "Prior art" (CDC FMD definition and MMWRs, Bossarte et
al. 2011 >=6-day validation, Biometrics 2023 heaping, NM >=6 and NJ >=14
dashboard definitions, `_INCOMG1` labels).

## What is in results/ (all aggregates)

- `summary.json` — headline estimates, SEs/CIs, swings, qualifiers.
- `per_year_headline.csv` — per-year 2011–2024 estimates with design SEs.
- `disparity_ratios.csv` — pooled 2022–2024 ratios (crude + age-std).
- `day_distribution_2022_2024.csv` — weighted % at each day count 0–30.
- `state_agestd_pooled2022_2024.csv` — age-standardised state prevalences
  (FIPS codes), pooled 2022–2024.
- `common_state_sensitivity.csv` — 48-state point estimates, 2022–2024.
- `mirror_validation.json` — mirror vs CDC aggregate agreement, 2021–2024.
