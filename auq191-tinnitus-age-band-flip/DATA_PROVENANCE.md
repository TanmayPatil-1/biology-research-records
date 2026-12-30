# Data provenance

- NHANES public-use files (CDC/NCHS, public domain; cite NCHS): AUQ_G/DEMO_G (2011–12), AUQ_I/DEMO_I (2015–16), AUQ_J/DEMO_J (2017–18), downloaded to a temp directory by `code/reproduce.py` and deleted; aggregates only retained.
- Codebooks: https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/AUQ_J.htm · https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2015/DataFiles/AUQ_I.htm · https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_AUQ.htm
- Literature census: EuropePMC full-text phrase queries + abstract coding, 2026-12-30; per-paper codes in `results/census.csv` (PMID/PMCID given). Paper full texts were not retained.
