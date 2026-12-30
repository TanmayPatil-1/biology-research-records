# Data provenance

**Status: Preliminary** research record (see `README.md`). All data are
open federal public-use files. **No participant-level data are in this
package** — aggregates and scripts only. `reproduce.sh` re-downloads the
source files from the public URLs below into scratch outside the package
tree (`OPENBIOLOGY_SCRATCH`); the ~205 MB of raw zips/extracts from the
original audit working directory were excluded from this package by
design and must never be staged with it.

| Source | File | Public URL | First pulled |
|---|---|---|---|
| NHIS 2023 Sample Adult | `adult23csv.zip` | https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/2023/adult23csv.zip | 2026-12-30 |
| NHIS 2022 Sample Adult | `adult22csv.zip` | https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/2022/adult22csv.zip | 2026-12-30 |
| BRFSS 2023 combined landline/cell | `LLCP2023XPT.zip` | https://www.cdc.gov/brfss/annual_data/2023/files/LLCP2023XPT.zip | 2026-12-30 |
| BRFSS 2022 combined landline/cell | `LLCP2022XPT.zip` | https://www.cdc.gov/brfss/annual_data/2022/files/LLCP2022XPT.zip | 2026-12-30 |
| NHIS 2023 codebook (construct check) | `Adult-codebook.pdf` | https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHIS/2023/Adult-codebook.pdf | 2026-12-30 |

Download sizes and SHA-256 hashes from the independent fresh-download
rerun are recorded in `CHANGELOG.md` (2026-12-30 rerun entry);
`code/download_data.py` prints them on every run. If CDC/NCHS revises a
file, hashes will differ and `code/verify_claims.py` asserts are the
drift check.

Design variables: NHIS weight `WTFA_A`, strata `PSTRAT`, PSU `PPSU`
(Taylor linearization); BRFSS weight `_LLCPWT`, strata `_STSTR`, PSU
`_PSU`. BRFSS 2023 public file contains 48 states + DC + Guam, Puerto
Rico, USVI (Kentucky and Pennsylvania absent); headline harmonized
estimates restrict to 48 states + DC, all-jurisdiction figures also in
`results/results.json`. The BRFSS column extract
(`code/extract_brfss.py`) deliberately does not extract the respondent
ID column (`SEQNO`); extracts live only in scratch.

Published comparators (exploratory appendix; transcribed, **not**
re-analyzed from microdata): CDC Household Pulse Survey long COVID
estimates (MMWR 2023;72:866–870; NCHS Pulse long COVID page) and MEPS-HC
long COVID estimates (AHRQ Statistical Brief #557, spring 2023;
Research Findings #53, early 2024). Published BRFSS/NHIS comparators:
Ford et al. MMWR 2024;73:1142–1143 (BRFSS 2023) and 2024;73:135–136
(BRFSS 2022 ever); Vahratian et al. JAMA Network Open 2024;7:e2451151
(NHIS 2023); Adjaye-Gbewonyo et al. NCHS Data Brief 480 (NHIS 2022).

Terms: NHIS/BRFSS public-use files are distributed by CDC/NCHS for
research use under their respective data-use terms; they are not
relicensed by this package (see `LICENSE-MIT` / `LICENSE-CC-BY-4.0`
scope headers). Cite the original surveys alongside this record.
