# Data provenance

Source dataset: Avetisyan, Khachaturov, Asatryan, Tigranyan & Markin,
"ISP ECG delineation dataset", Zenodo concept record 11472365,
CC BY-ND 4.0. No waveforms, headers, or record-level source data are
redistributed in this package — aggregate counts only.

| Version | Zenodo record | DOI | Published | Zip | Size (bytes) | MD5 (Zenodo metadata) |
|---|---|---|---|---|---|---|
| v1 | 11472366 | 10.5281/zenodo.11472366 | 2024-06-04 | isp_segmentation_dataset.zip | 43,091,833 | 1ccd51e502d1af69b26e7e2b8af0cce7 |
| v2 | 14679837 | 10.5281/zenodo.14679837 | 2025-01-17 | isp_delineation_dataset.zip | 41,016,366 | a070d5f7d5ff88ce823dbedc7412ee28 |

Concept DOI: 10.5281/zenodo.11472365. Metadata and zips retrieved and
MD5-verified 2026-12-30 (independent rerun). Version descriptions as
retrieved that day are identical except the record count ("499 records"
in v1, "475 records" in v2); neither mentions renumbering, dropped
records, or a changelog, and `notes` is empty in both. Whether v2 is
the latest version is unresolved: OpenAIRE lists three version entries
for this dataset (possibly duplicate index records), so this record
audits the v1->v2 transition between the two records above and makes
no latest-version claim.

The original paper (arXiv:2406.02711) describes 530 records, so counts
were already drifting before v1 (530 -> 499 -> 475), consistent with
progressive quality filtering as a benign mechanism for the drops.
