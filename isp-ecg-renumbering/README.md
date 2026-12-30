# ISP ECG delineation dataset: record renumbering between Zenodo v1 and v2, undocumented in the version descriptions (Preliminary audit)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, 2026-12-30. Not
peer-reviewed. Inconsistency is not fraud; this is a dataset-versioning
audit, not a claim about the depositors' intent or about any model's
accuracy. Produced with substantial AI assistance (Muse agents directed
by Tanmay Patil); responsibility for the work is Tanmay Patil's. No first,
discovery, or priority claim is made. Status does not transfer through
citation, grouping, or linking.

**Contents:** [Plain language](#plain-language-summary) · [Results](#results)
· [Methods](#methods) · [Limitations](#limitations) · [Prior work](#prior-work)
· [Reproduction](#reproduction) · [How to cite](#how-to-cite) · [License](#license)

## Plain-language summary

The ISP ECG delineation dataset on Zenodo went from 499 records (v1,
2024-06-04) to 475 records (v2, 2025-01-17). The version descriptions as
retrieved 2026-12-30 are identical except the record count; neither
mentions renumbering or dropped records. The 24 dropped records were
removed and the rest renumbered: **432 of 475 v2 records (90.9%) are a
different waveform/record under the same split + file_name as v1**
(exact-matched to a different v1 record). Every v2 record exactly matches
exactly one v1 record by waveform hash and age/sex/target (475/475; all
hashes and all age/sex/target triples are unique within each version), so
v2 is internally consistent — but any cross-version merge, split
reproduction, or per-record error analysis keyed on `file_name` silently
pairs 90.9% of ECGs with a different record's waveform and delineation
target. The literature is already split across versions (see Prior work).

![Bar chart: of 475 v2 records, 432 (90.9%) have a different waveform under the same split and file name as v1; 43 (9.1%) keep identity.](figures/renumbering.svg)

Qualifiers that must travel with the headline: `file_name` (the numeric
record ID in the metadata CSVs, matching the `.dat`/`.hea` basenames) is
the record key inside both zips as downloaded 2026-12-30; splits keep the
same names (train/test); "just cite the version DOI" wounds but does not
kill the finding because papers already use different versions. Whether
v2 is the latest version is unresolved (OpenAIRE lists three version
entries, possibly duplicate index records); this audit covers the
v1->v2 transition between the two records cited and makes no
latest-version claim. Do not redistribute waveforms (CC BY-ND 4.0); this
package ships aggregate counts only.

**Words used below:** split — train/test partition. `file_name` — numeric
record ID within a split (IDs restart per split). `.dat` — waveform file.
`.hea` — header file. `target` — the delineation-target column in the
metadata CSV, compared by exact string equality.

## Results

| Quantity | Value |
|---|---|
| v1 records (train/test) | 499 (422/77) |
| v2 records (train/test) | 475 (403/72) |
| Records dropped / added | 24 / 0 |
| v2 records with different waveform under same split+file_name | 432/475 (90.9%) |
| v2 records keeping identity | 43/475 (9.1%) |
| Same-ID age changed | 422/475 (88.8%) |
| Same-ID sex changed | 210/475 (44.2%) |
| Same-ID delineation target changed | 432/475 (90.9%) |
| Same-ID `.hea` header changed | 432/475 (90.9%) |
| v2 records exactly matching exactly one v1 record (hash + age/sex/target) | 475/475 |
| Unique waveform hashes (v1 / v2) | 499 / 475 |
| Unique age/sex/target triples (v1 / v2) | 499 / 475 |
| ID offset (v1 − v2) range | 0–19 (110 records offset by 17; no negative offsets) |

## Sources

Avetisyan, Khachaturov, Asatryan, Tigranyan & Markin, "ISP ECG delineation
dataset", Zenodo concept record 11472365 (DOI 10.5281/zenodo.11472365),
CC BY-ND 4.0. v1: record 11472366 (DOI 10.5281/zenodo.11472366,
2024-06-04, 499 records). v2: record 14679837 (DOI
10.5281/zenodo.14679837, 2025-01-17, 475 records). Metadata and zips
retrieved and MD5-verified 2026-12-30; see `DATA_PROVENANCE.md` for zip
names, sizes, checksums, and the retrieved descriptions. The original
paper (arXiv:2406.02711) describes 530 records, so counts were already
drifting before v1 (530 -> 499 -> 475), consistent with progressive
quality filtering as a benign mechanism for the drops; the ID move is
what no source found explains.

## Methods

Both version zips downloaded from Zenodo; SHA256 of each `.dat` waveform
and `.hea` header keyed by parsed (split, file_name) — never full zip
path, because the top folder was renamed between versions
(`isp_segmentation_dataset/` -> `isp_delineation_dataset/`). Same-ID joins
compared hash, age, sex, and target; identity proof by unique exact
hash + (age, sex, target) match of each v2 record against all v1 records
(uniqueness counts in Results). An independent fresh-download rerun on
2026-12-30 reproduced every headline number exactly, including MD5
verification against Zenodo metadata. See `code/01_renumbering_audit.py`.

## Limitations

- Two version records only; latest-version currency unresolved (above).
- "Different record/waveform" is proven by hash; "different patient" is
  inferred (one record per subject is reported for v1 by SemiSegECG,
  499 subjects/499 ECGs, but is not asserted from the zips alone).
- `.hea` contents were hashed, not parsed field-by-field; whether
  matched-identity headers differ in gain/baseline across versions is
  not established here, and no such claim is made.
- Search-bounded novelty: searches on 2026-12-30 for the dataset and its
  record IDs found no published renumbering crosstab or changelog; that
  is a statement about those searches, not a priority claim.

## Prior work

Downstream use is split across versions: SemiSegECG (arXiv:2507.18323,
Jul 2025) uses 499 records with the v1 test split (77); FFCResNet
(arXiv:2608.00058) cites the v2 DOI with 475 records / 403 train. No
single paper is shown mixing versions within itself. This record is
distinct from label-redefinition revisions (labels changed, IDs stable):
here waveforms and labels are stable per record, IDs were reassigned.

## Reproduction

```bash
bash reproduce.sh
```

Downloads both zips to a temp directory (nothing redistributed),
MD5-verifies them against Zenodo metadata, runs the audit, asserts the
headline numbers, and diffs against `results/summary.json`, printing
`MATCH` and `REPRODUCE_STATUS=FULL`. Python 3 standard library only.

Owed before Settled: publish the v2->v1 ID map (factual identifier
metadata; no waveforms/headers/labels), check SemiSegECG preprocessed
ISP split provenance, resolve latest-version currency, claims re-audit
after any change. Independent rerun and claims/accessibility/attacker
audits were completed 2026-12-30 for this Preliminary publish.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil), including literature search, code drafting, and analysis
execution. Responsibility for the work is Tanmay Patil's.

## Repository layout

- `README.md` — this record. `DATA_PROVENANCE.md` — sources/checksums.
- `code/01_renumbering_audit.py` — audit (aggregates out only).
  `reproduce.sh` — one command. `requirements.txt` — stdlib only.
- `results/summary.json` — derived aggregates only.
- `figures/renumbering.svg` — headline figure. `data/README.txt` — why
  raw data are not redistributed. `CHANGELOG.md` — dated changes.

## How to cite

Cite this record folder in the Biology Research Records repository, with
its Preliminary status and date (2026-12-30), and quote the headline only
with its qualifiers. Cite the source dataset by version DOI
(10.5281/zenodo.11472366 for v1, 10.5281/zenodo.14679837 for v2).

## License

Code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures, and derived
aggregate data CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0));
source dataset CC BY-ND 4.0, not relicensed here, no waveforms
redistributed.
