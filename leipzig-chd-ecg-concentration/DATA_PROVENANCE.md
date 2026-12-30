# Data provenance

- Dataset: Leipzig Heart Center ECG-Database: Arrhythmias in Children and
  Patients with Congenital Heart Disease, version 1.0.0, PhysioNet.
  Landing page: https://physionet.org/content/leipzig-heart-center-ecg/1.0.0/
  File root: https://physionet.org/files/leipzig-heart-center-ecg/1.0.0/
  DOI: 10.13026/7a4j-vn37. Published 2025-03-19 (deposit page).
  Access: open, no login. License: Open Data Commons Attribution
  License (ODC-By) v1.0 (LICENSE.txt in the deposit; attribution required).
- Attribution (PhysioNet-required): Klehs, S., Franke, D., Alhamad, B.,
  Gebauer, R., Teich, L., Teich, T., & Paech, C. (2025). Leipzig Heart
  Center ECG-Database (version 1.0.0). PhysioNet. RRID:SCR_007345.
  https://doi.org/10.13026/7a4j-vn37 (ODC-By v1.0; attribution
  preserved, derived aggregates indicate changes from source).
- Paper: Klehs, S., Franke, D., Alhamad, B., Gebauer, R., Teich, L.,
  Dähnert, I., Teich, T., & Paech, C., Physiol Meas 2026;47:085024,
  DOI 10.1088/1361-6579/ae9033 (CC BY 4.0).
  https://iopscience.iop.org/article/10.1088/1361-6579/ae9033
- Fresh download for this record: 2026-12-30, a second download within
  this project, independent of earlier
  internal passes. Files pulled: RECORDS, README.md, LICENSE.txt,
  ANNOTATORS, SHA256SUMS.txt, children-subject-info.csv,
  adults-subject-info.csv, dataset_info.csv,
  dataset_info_data_dictionary.csv, subject_data_dictionary.csv, and all
  39 .hea + 39 .atr files. No .dat waveforms were downloaded.
- Integrity: 87/87 downloaded non-waveform files match the deposit's
  SHA256SUMS.txt exactly (verified 2026-12-30; the 39 .dat entries were
  not downloaded). `code/00_fetch_parse.py` re-verifies this on every run.
- Derived aggregates bundled here (SHA-256, 2026-12-30):
  - data/concentration_ranked.csv
    7d7610a7185418dabd7aae7e250bcc33fb9ffd8c6299b1a9c7988d71a8833564
  - data/label_by_group.csv
    a43216a2c7f17efafce373cc0fc22e036c06deca0b490d2d3c144e3abd43296b
  - data/group_diagnosis.csv
    f7c63fd622177dd6c4a85abf5ff885e75442e9eae6ae6a2f8e132944e0f0c0f1
  - data/duration_reconciliation.json
    5b45b74fb013f6e1c54ccd4d4e883c08a2345afef24e5ef625c1f12d4c62c4f5
  - data/uptake_census.csv (hand-coded from the URLs in the file;
    structured census, accessed 2026-12-30; OpenAlex/Semantic Scholar rate-limited, two full texts inaccessible, one GitHub repo unidentified)
    a96804b0b7d8f06fa9a119e7ce063fbacd4e22e8fe433fe8910f1fb6c71f1235
  Regenerate the first four with: python3 code/00_fetch_parse.py
- Aggregates only: this package redistributes ranked share vectors
  (no record identifiers), label-by-group counts, group×diagnosis totals,
  and duration/channel summaries. No waveforms, no per-patient rows,
  no beat-level rows.
- Ethics (deposit page): written informed consent; ethics approval
  120/23-ek; Declaration of Helsinki.
- Upstream check (report only, no contact made): v1.0.0 file list contains
  no CHANGELOG/CONTRIBUTING/version-history file; no author code
  repository was found in web searches dated 2026-12-30. The paper's
  data-availability statement points only to PhysioNet.

- Deposit README channel wording (quoted 2026-12-30 from
  https://physionet.org/files/leipzig-heart-center-ecg/1.0.0/README.md):
  "Every recording of the children (x001 - x0029) includes the standard
  12-lead electrocardiogram (ECG) channels (I, II, III, aVR, aVL, aVF,
  V1, V2, V3, V4, V5, V6) as well as intracardiac electrograms (IEGMs)
  from the following: a hexapolar coronary sinus catheter (5 leads), a
  catheter positioned in the right ventricular apex (1 lead), and an
  ablation catheter (1 lead)." That is 12+7=19 channels uniformly for
  children; headers show 18x4 / 19x23 / 20x2. The same README's
  "x001 - x0029" range is mistyped (x001-x029 elsewhere).
