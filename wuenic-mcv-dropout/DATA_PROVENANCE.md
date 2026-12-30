# Data provenance

## WUENIC (primary)
- Source: UNICEF SDMX public API, IMMUNISATION dataflow, indicators
  IM_DTP1/IM_DTP3/IM_MCV1/IM_MCV2, fresh download 2026-12-30 (independent
  re-pull for this deepened package; byte-identical size to an earlier pull).
  URL: https://sdmx.data.unicef.org/ws/public/sdmxapi/rest/data/UNICEF,IMMUNISATION,1.0/.IM_DTP1+IM_DTP3+IM_MCV1+IM_MCV2.?format=csv
  Docs: https://data.unicef.org/sdmx-api-documentation/
- DATA_SOURCE field: "WHO/UNICEF estimates of national immunization
  coverage, 2025 revision" (34,679 rows, 1980-2025; sha256 of the pulled
  CSV 3586bdbb73aaec77c42cf8cc0c5b5110292084cda43ad03bcf29ed2050b50859).
  Country rows = 3-letter REF_AREA; regional aggregates excluded.
- Definitions: MCV1 among 12-23 mo (AGE=M12T23); MCV2 "by the nationally
  recommended schedule" (AGE Y02-Y14 in data).
  https://www.who.int/data/gho/indicator-metadata-registry/imr-details/3451
  (also states highest coverage estimate is 99%).
- License/terms: UNICEF Data Warehouse data are published as open data under
  CC BY 3.0 IGO (UNICEF open-data statement,
  https://data.unicef.org/data-for-action/unicef-indicators-on-the-state-of-children-and-women-now-100-percent-open-data-compliant/);
  WHO datasets are CC BY 4.0 (https://data.who.int/about/data/terms-and-conditions).
  Attribution: WHO/UNICEF Estimates of National Immunization Coverage
  (WUENIC), 2025 revision, via UNICEF SDMX, accessed 2026-12-30.
  No WHO/UNICEF endorsement is implied. Raw CSV is not redistributed in this
  package; reproduce.sh re-downloads it. Only derived aggregates included.

## Birth-cohort weights (sensitivity)
- World Bank API: SP.POP.TOTL (total population) and SP.DYN.CBRT.IN (crude
  birth rate per 1,000), 2000-2025, downloaded 2026-12-30.
  https://api.worldbank.org/v2/country/all/indicator/SP.POP.TOTL?date=2000:2025&per_page=20000&format=json
  https://api.worldbank.org/v2/country/all/indicator/SP.DYN.CBRT.IN?date=2000:2025&per_page=20000&format=json
- Weight = population x birth rate / 1000 (approximate annual births; not
  the WUENIC surviving-infant target population). World Bank data CC BY 4.0.
  2025 crude birth rates were unavailable at pull time.

## Literature census (Table 5)
- Europe PMC REST search 2026-12-30, 6 queries: MCV1+MCV2+dropout+WUENIC
  (24 hits), MCV1+MCV2+dropout+"WHO/UNICEF" (38), "MCV1-MCV2"+dropout (36),
  "drop-out"+MCV1+MCV2 (44), "MCV1 to MCV2"+dropout (69),
  measles+MCV1+MCV2+"dropout rate"+coverage (51); 107 unique records.
  13 had WUENIC/WHO-UNICEF in title/abstract; full texts (PMC) coded for
  those with MCV dropout computation. Plus earlier-found items (GVAP 2017, Mwale 2026,
  Mohammed 2026) and web search for WHO/UNICEF/Gavi/IA2030 documentation.
- Screened out (WUENIC use without MCV1-MCV2 dropout computation):
  COVID-19 coverage changes (Vaccine 2023), WHO African Region routine
  coverage status (Vaccines 2024, dropout mentioned generically), Somalia
  zero-dose review (2025) and perspective (2026), herd-immunity attractor
  (2026, DTP dropout only), Horn of Africa inequalities preprint (2026,
  DTP dropout only), Lesotho Gavi appraisal (DTP1-to-last-MCV KPI).
- Coding: single coder; full-text second-check (word search for
  "negative"/"cohort" + dropout contexts) for 6 of 8 same-year items.
  Mwale 2026 abstract-only; GVAP 2017 report-text only. Not a systematic
  review; grey literature beyond WHO/Gavi/IA2030 docs not exhaustively
  searched.
