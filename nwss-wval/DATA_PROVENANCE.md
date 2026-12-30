# Data provenance
- Source: CDC NWSS dataset `atcp-73re`, "CDC Wastewater Viral Activity Level for SARS-CoV-2, Influenza A and RSV".
  Landing: https://data.cdc.gov/Public-Health-Surveillance/CDC-Wastewater-Viral-Activity-Level-for-SARS-CoV-2/atcp-73re
  API: https://data.cdc.gov/resource/atcp-73re.json ; metadata: https://data.cdc.gov/api/views/atcp-73re
  Methods: https://www.cdc.gov/wastewater/about/wval.html (updated Aug 25, 2026; checked in full 2026-12-30 — no floor/point-mass, exponential-transform, or anti-averaging documentation).
- Fresh pull 2026-12-30 (paginated 50,000, $order=week_end,pathogen_target,site; columns state_territory, site, population_served, source, week_end, site_wval, site_wval_category, pathogen_target, date_included_in_wval): 603,133 rows; SARS-CoV-2 290,860 / Influenza A 164,485 / RSV 147,788; weeks 2022-01-01–2026-12-19 (RSV from 2022-03-05); 0 missing site_wval; 0 duplicate site×week×pathogen; category-vs-threshold mismatches 0/603,133.
- Vintage: metadata rowsUpdatedAt 2026-12-29T16:03:07Z (same vintage as the earlier pull — exact reproduction, not independent-vintage). CDC recalibrates annually and applies updates to all history; numbers will drift.
- Raw site-level rows held outside this package only, NOT bundled (no raw bulk sweep/redistribution). Bundled aggregates/ are derived aggregates; top-30 tail site IDs SHA-256 hashed (10 hex chars).
- SHA-256 of bundled aggregates (2026-12-30):
  - aggregates/distribution.csv 4c6b30f614a464edf3dc2724c2cbcffa4cb60d52ff0ee041bb6c4137c256e33f
  - aggregates/by_source.csv d53d3bf70e11f50a16fd465bd3dfd71bbadfa0b1ebb0647fc83ef3a87a5f39d9
  - aggregates/by_year.csv 936a5bdbec8bb5ad22b897749df6177c3a394f62b776ed9370926131bdce0cc5
  - aggregates/weekly_national.csv 25dc657eb40cf93b73e4aef69315bde3f3be26e27368310c7cbac13b2d512213
  - aggregates/state_week_2024plus_n5_flu.csv 41e05c3e7f1eccae3629adc72e7131947725d10a6d4b70bd711bce290d097a2c (float precision rounded for file size; split by pathogen)
  - aggregates/state_week_2024plus_n5_rsv.csv 670f8f5443392850c5c57a49b08fcd93e45c2713b5aeb3308362727558fec5d4 (float precision rounded for file size; split by pathogen)
  - aggregates/state_week_2024plus_n5_sars2.csv 91ba0675a0ab4ba2e24a66a63c6e368a36d0cfc141835a0cd5e1d8a7c4d89fe9 (float precision rounded for file size; split by pathogen)
  - aggregates/top30_tail.csv 75b245c898637ca164d78b8d81d5ce1d85e77e3cfb4acfd2c71beb8c5c3aed35
  - aggregates/pull_summary.json 75ce9a1028826556cdcf2d641f875f2b2111d14405413b46241eb2d235805230
- Terms: CDC source data under CDC terms, credited not relicensed. Derived aggregates/notes/figures CC BY 4.0; code MIT.
