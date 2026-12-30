# Data provenance

All source data are public-use NHANES files from CDC/NCHS,
downloaded by scripts/download_data.py into scratch outside this
package. No participant-level data are redistributed here;
results/results.json contains aggregates only.

| File | Cycle | Role |
|---|---|---|
| DSQIDS_G.xpt | 2011–12 | 30-day supplement reports, match codes |
| DEMO_G.xpt | 2011–12 | age, sex, design variables, weights |
| DSQIDS_J.xpt | 2017–18 | supplement reports, match codes |
| DEMO_J.xpt | 2017–18 | demographics, design, weights |
| DSQIDS_L.xpt | Aug 2021–Aug 2023 | supplement reports (telephone), WTDRD1 |
| DEMO_L.xpt | Aug 2021–Aug 2023 | demographics, design |

Download pattern (CDC/NCHS):
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.xpt
with year 2011, 2017, 2021 as in scripts/download_data.py.
Codebook: DSQIDS_L documentation (match-code definitions,
telephone mode, WTDRD1) and the NCHS March 2025 mode-change
whitepaper; links in README Sources. Analysis snapshot:
2026-12-30. The 2013–14 and 2015–16 cycles are not in the
committed results; reproduce.sh pins ONLY_CYCLES to the three
cycles above so a rerun compares like with like.
