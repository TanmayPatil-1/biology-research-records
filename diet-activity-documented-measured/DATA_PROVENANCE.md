# DATA_PROVENANCE — diet-activity-documented-measured
NHANES 2021-23 public files, CDC/NCHS, fresh-downloaded 2026-12-30 from
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/ (one .xpt per file listed below)
Aggregates only shipped; raw participant data never enters the package.
download_data.py refetches and prints SHA-256 per file. Files used:
DEMO_L (demographics, weights WTMEC2YR/WTSAF2YR, SDMVSTRA/SDMVPSU),
BMX_L (BMI), BPQ_L (told/medicated items), BPXO_L (exam BP),
TCHOL_L (total cholesterol), HDL_L (HDL), DIQ_L (diabetes), SMQ_L
(smoking), TRIGLY_L (fasting LDL/triglycerides). Merged rows 11,933;
adults n=8,153; complete-case adults n=5,496.
Payer documents: results/payer_census.csv with URLs, retrieved 2026-12-30
(F15 wave 16 documents, F16 wave 13; 26 codable, 2 restatement-only, 1 dropped).
Receipt: GAO Nov 2026 G0446 claims (390,309/25.3M, 1.5%, 2025);
Zwald et al., Am J Prev Med 2019 (brief advice ceiling).
Guideline: USPSTF 2020 healthy diet/physical activity counselling,
Grade B. Prior art: Mozaffarian, JAMA 2022 (no-RF complement, not claimed).
