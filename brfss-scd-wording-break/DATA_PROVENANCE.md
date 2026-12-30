# Data provenance — no raw data in this record

Source: CDC Behavioral Risk Factor Surveillance System (BRFSS), public-use
files, survey years 2019–2025. This package contains aggregates and code
only; no respondent-level microdata.

Canonical CDC locations (per year): 
`https://www.cdc.gov/brfss/annual_data/{year}/files/LLCP{year}XPT.zip`
(main combined landline/cell file) and the multiple-questionnaire-version
files `LLCP{yy}V1/V2/V3` linked from
`https://www.cdc.gov/brfss/annual_data/annual_{year}.html`, with version
weights `_LCPWTV1/_LCPWTV2/_LCPWTV3`. Module-by-state/file/weight mapping:
`https://www.cdc.gov/brfss/questionnaires/modules/category{year}.htm`.

What was actually downloaded for this rerun (2026-12-30): CDC direct
downloads returned HTTP 403 (Akamai) from the analysis VM for main and
version files alike, so two public mirrors of the same CDC files were used:
- Main files 2019–2025: parquet conversions of the CDC LLCP XPTs from
  https://github.com/muntasirmasum/brfssdata/releases (per-year
  `data-{year}` releases; the mirror manifest records the CDC source URL
  and sha256 of each CDC zip).
- Version files 2019–2023 (`LLCP{yy}V{1,2,3}.XPT`, unmodified SAS
  transport files): University of Montana mirror of the CDC annual-data
  tree, https://topofire.dbs.umt.edu/public_data/federal_public_datasets/
  (CDC Behavioral Risk Factor Surveillance System / {year} Annual Survey
  Data / ... / Version {v} Data/).
- 2024–2025 version files were not on either mirror and CDC was
  unreachable, so 2024–2025 estimates are main-file only. This is stated
  wherever those years are used; the 2022→2023 headline and the
  2019–2022 era side are fully version-inclusive, the 2023–2024 era side
  is version-inclusive for 2023 and main-only for 2024.

File sizes and sha256 hashes of the exact downloads used are recorded in
`results/provenance.json`. Codebooks consulted (verbatim wording in
README): 2022 codebook USCODE22_LLCP and 2023 codebook USCODE23_LLCP
(HTML, via the same mirror; canonical CDC annual-data pages above),
CDC BRFSS Statistical Brief: Cognitive Decline Optional Module
(https://www.cdc.gov/healthy-aging-data/media/pdfs/2024/08/BRFSS-statistical-brief-cognitive-decline-5081.pdf),
and the 2023-onward module text
(https://www.alz.org/getmedia/4cfbf5b7-157c-4b5f-bfa5-012e1d3cbcd3/cognitive-decline-module-2023-onward.pdf).

BRFSS data are public-use and de-identified by CDC. Suggested citation:
Centers for Disease Control and Prevention. Behavioral Risk Factor
Surveillance System Survey Data. Atlanta, Georgia: U.S. Department of
Health and Human Services, Centers for Disease Control and Prevention.
