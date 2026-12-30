# A heart-sound dataset changed 73 patients' age groups between versions, unmentioned in the release notes

> **Status: Preliminary.** Not peer-reviewed, not clinical guidance.
> Numbers may change as checking continues. This record was made with
> substantial AI assistance directed by Tanmay Patil (see
> [AI-use disclosure](#ai-use-disclosure)). No claim of being first, a
> discovery, or priority is made. "Settled" in this repository is an
> internal checking label; Settled is not peer review, and this record
> is not Settled.

## Plain-language summary

CirCor DigiScope is a public dataset of heart-sound recordings from
942 children and young people, used as the training set for a 2022
research challenge. Between version 1.0.1 (January 2022) and version
1.0.2 (April 2022), the age group of 73 of the 942 patients (7.7%)
changed — for example, 65 patients moved from "Infant" to "Child" — and
the "Young Adult" group disappeared from the training set entirely. The
release notes only mention adding a clinical outcome label; they say
nothing about age ("silent" in this record means exactly that: absent
from the PhysioNet v1.0.2 release notes and codebook; Challenge forum
posts were not checked).
Nothing else about those patients changed. So any result broken down by age group depends on which version was
used, and papers that cite "the" training set without a version are
ambiguous (versions have their own DOIs, which helps only if cited).
This record claims an undocumented revision, not an error and not
concealment: which version's age groups are correct cannot be
adjudicated from the release (no numeric age is provided), and a
correction or boundary reapplication during the official-phase data
update would produce exactly this pattern. Age group is a covariate;
the murmur and outcome labels did not change.

## Key numbers

| Measure | Value |
|---|---|
| Patients, both versions | 942 |
| Age group changed | 73 (7.7% of 942; 8.4% of 868 non-missing) |
| Infant → Child | 65 |
| Young Adult → Adolescent | 7 |
| Adolescent → Child | 1 |
| Young Adult group | 7 → 0 patients |
| Other shared fields changed | 0 of 942 |

## Exact claim

Joining the CirCor DigiScope training metadata (`training_data.csv`,
PhysioNet `circor-heart-sound`) on Patient ID, versions 1.0.1
(2022-01-28) and 1.0.2 (2022-04-29) contain the same 942 patients.
Every shared column is identical for all 942 patients — sex, height,
weight, pregnancy status, murmur (an extra heart sound) and all murmur
descriptors, campaign, recording locations — except Age, which changed
for 73/942 patients (7.7%): Infant→Child 65, Young Adult→Adolescent 7,
Adolescent→Child 1. Age distribution changed from Neonate 6, Infant 191,
Child 598, Adolescent 66, Young Adult 7, missing 74 (v1.0.1) to Neonate 6,
Infant 126, Child 664, Adolescent 72, Young Adult 0, missing 74 (v1.0.2).
The documented v1.0.2 change is adding clinical Outcome (Normal 486,
Abnormal 456); the release notes do not mention age, and the v1.0.2/v1.0.3
codebook still lists "Young adult" as a possible Age value although no
patient has it. Version 1.0.3 (2022-05-10) has a byte-identical
`training_data.csv` to v1.0.2 (SHA-256, a file fingerprint,
`ed10e63a…`; v1.0.1 is `29a1ffa9…`).

## What this does not claim

- It does not claim v1.0.2 ages are wrong, or that v1.0.1 ages are right.
  There is no numeric age in the release, so correctness cannot be
  adjudicated from the release alone. (Corrected anthropometry check:
  Infant→Child patients' median height/weight 78.0 cm / 10.5 kg vs
  stable-Infant 63.0 cm / 7.4 kg, which favours v1.0.2 being a
  correction for that block; the Young Adult block remains ambiguous.)
- It does not claim intent or misconduct by the dataset creators;
  "silent" means only "not mentioned in the release notes."
- It does not claim any specific paper's conclusions are overturned;
  it shows age-conditioned numbers are version-dependent.
- No audio is redistributed here; only aggregate counts ship.

## Qualifiers that must travel with any quoted number

1. **Training set, these versions.** 942 patients, v1.0.1 vs v1.0.2 of
   `circor-heart-sound`. Version 1.0.0 had 474 patients; v1.0.3 metadata
   match v1.0.2.
2. **Timing.** The revision was released 2022-04-29, during the
   Challenge's planned 2022-04-09–30 hiatus between the unofficial and
   official phases, two days before organizers announced "updated data"
   for the official phase — without itemizing an age change in the
   release notes. It was an announced data update; only the age change
   was unitemised.
3. **Materiality is about subgroup/feature use.** Age group is an
   available model feature and subgroup axis in this benchmark; this
   record does not claim any specific entry's score changed (that would
   need a retrain), and the stratum-rate shifts below are within
   stratum standard errors (about 2–6 pp).
   Age-stratified abnormal-outcome rates shift, e.g. Infant 61.3%
   (117/191, v1.0.1 ages) → 62.7% (79/126, v1.0.2 ages); Child 47.2%
   (282/598) → 48.3% (321/664); Adolescent 57.6% (38/66) → 55.6%
   (40/72); the Young Adult stratum (3/7 abnormal) disappears from the
   training set (validation/test sets unknown; 74 missing-age patients,
   including 70 pregnant patients, are excluded from these strata).
4. **Novelty ceiling.** Dataset-version label revisions are a known
   category (other records in this repository cover other datasets).
   A dated, search-bounded check (2026-12-30) found no prior
   quantification of this CirCor age change; that is not proof of
   priority, and none is claimed.

## Methods in brief

Downloaded only the metadata CSVs for v1.0.0–v1.0.3 from PhysioNet
(https://physionet.org/content/circor-heart-sound/1.0.2/ and sibling
version pages; files at
`https://physionet.org/files/circor-heart-sound/<version>/training_data.csv`),
joined on Patient ID, and compared every shared column patient by
patient (`code/01_reproduce_circor.py`, standard library only, asserts
the headline numbers). File-level check from the published SHA256SUMS
lists: v1.0.1→v1.0.2 both have 10,434 files, 0 added/removed, 943
changed hashes (942 patient `.txt` metadata files + `training_data.csv`);
all `.wav` audio, `.hea`, and `.tsv` files are identical, so recordings
did not change — only metadata text. The 73 age-changed patients'
`.txt` files were checked in both versions: age transitions match the
CSV (with one patient whose v1.0.1 `.txt` had no metadata lines),
Outcome line added for 73/73; age transitions match the CSV exactly
for 72/73 (one patient's v1.0.1 `.txt` had no metadata lines). The 943
changed hashes are the Outcome addition (942 `.txt` + CSV); the age
changes are 73 rows within that. Pre-stated kill
criteria (materiality ≥1% of joined records, silence in release notes,
public access, aggregates-only packaging) were written before downloads;
this candidate passed, and several other datasets screened in the same
pass were killed as documented or single-version (details in the hunt
report, not shipped). Dataset license: Open Data Commons Attribution
(ODC-By) 1.0.

## Results

![Grouped bar chart of CirCor training-set age groups in version 1.0.1
versus 1.0.2, out of 942 patients. Neonate stays 6, Infant falls from
191 to 126, Child rises from 598 to 664, Adolescent rises from 66 to
72, Young Adult falls from 7 to 0, and missing stays 74. The same
patients are in both versions; only their age-group labels
changed.](figures/age-groups-v101-v102.png)

| Age group | v1.0.1 | v1.0.2 |
|---|---|---|
| Neonate | 6 | 6 |
| Infant | 191 | 126 |
| Child | 598 | 664 |
| Adolescent | 66 | 72 |
| Young Adult | 7 | 0 |
| Missing | 74 | 74 |

Supporting aggregate outputs: `results/summary.csv` (headline counts),
`results/reproduce-run.txt` (fresh-download rerun, headline asserts
pass), `results/circor-101-102-allcols.txt` (every column, changed
counts), `results/circor-txt-verify.txt`. Release-notes exhibit
(verified 2026-12-30 at https://physionet.org/content/circor-heart-sound/1.0.2/):
"Version 1.0.2 made the following changes. The clinical outcomes are
added to the text files (`.txt`) of the training set for the PhysioNet
2022 Challenge on Heart Murmur Detection. The overall data description
file `training_data.csv` is also updated with the clinical outcomes."
No mention of age; the codebook still lists "Young Adult: 19 to 21
years old" among Age values.

## Limitations

- Which version's ages are correct cannot be adjudicated from the
  release (no numeric age); corrected height/weight medians favour
  v1.0.2 as a correction for the Infant→Child block.
- The file-hash and `.txt` checks are shipped as aggregate outputs but
  are not re-run by `reproduce.sh` (see Reproduce status).
- Novelty is search-bounded (2026-12-30), not exhaustive.
- The dataset paper's full-cohort age shares resemble v1.0.1 training
  shares, but full cohort vs training set differ, so that is context,
  not adjudication.

## Reproduce

```sh
./reproduce.sh
```

REPRODUCE_STATUS: **FULL for the headline claim, PARTIAL overall.**
The script downloads the four small metadata CSVs from PhysioNet (no
audio), joins v1.0.1 vs v1.0.2 on Patient ID, asserts 942 patients,
73 age changes with the exact transition counts, 0 changes in every
other shared column, and v1.0.2 = v1.0.3 metadata fingerprint, then
regenerates the figure. It exits non-zero on drift. Expected runtime:
under a minute plus download. Not re-run by the script: the SHA256SUMS
file-level diff and the per-patient `.txt` verification (aggregate
outputs shipped in `results/`). Requirements: Python 3 standard library
for the reproduce script; `matplotlib` only for the figure.

## Files in this package

- `README.md` — this file. `CHANGELOG.md` — dated changes.
- `code/` — reproduce script and figure generator, in run order.
- `results/` — aggregate outputs every number above traces to.
- `figures/` — figure with alt text above.
- `reproduce.sh`, `requirements.txt` — rebuild route.
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0` — see Licensing.
- `ALLOWLIST.txt` — every staged file; assembled from an explicit
  allowlist. No patient-level rows, no audio/waveforms, no scratch.

## Status gates (Preliminary → Settled)

Settled requires all of: (1) independent re-run from source data,
(2) claims audit of this README against `results/`, (3) the
record-specific gates below, (4) promotion logged in `CHANGELOG.md`.
Passing (1)+(2) alone does not make this record Settled, and Settled is
not peer review.

- [x] Independent re-run from fresh PhysioNet downloads (2026-12-30): exact match.
- [x] Claims/attacker audit (2026-12-30): timing, anthropometry, and denominator fixes applied pre-publish.
- [ ] Fold SHA256SUMS diff + `.txt` verification into `reproduce.sh`,
      or explicitly scope them out of the claim.
- [ ] Re-check release notes/codebook wording at staging time.

## Glossary

- **Murmur**: an extra heart sound; a label in this dataset, not a
  diagnosis made here.
- **One-hot encoding**: turning a category into separate yes/no columns
  for a model.
- **SHA-256**: a file fingerprint; identical fingerprint means identical
  file contents.
- **Stratum**: a subgroup (here, an age group) results are reported for.

## AI-use disclosure

This record was produced with substantial AI assistance (analysis, code,
and drafting) directed and reviewed by Tanmay Patil. Checking recorded:
real downloads joined on Patient ID, all-column comparison, file-hash diff, `.txt` verification for the 73 changed patients, an independent fresh-download rerun (exact match), and a claims/attacker audit whose fixes were applied before publishing. Not yet done: the remaining Settled gates above. Status labels (Preliminary/Settled) follow the
repository definitions; status does not transfer through citation or
linking.

## How to cite

Cite this component record, not a synthesis/theme/guide page, for any
specific number: Tanmay Patil, "A heart-sound dataset changed 73
patients' age groups between versions, unmentioned in the release
notes," Biology Research Records,
https://github.com/TanmayPatil-1/biology-research-records — cite the
version and commit you read. No DOI is assigned.

## Licensing

Code: MIT (`LICENSE-MIT`). Writing and figures: CC BY 4.0
(`LICENSE-CC-BY-4.0`). Source data: CirCor DigiScope Phonocardiogram Dataset, PhysioNet,
DOI 10.13026/qcpr-xg17, under ODC-By 1.0 (attribution as here); no source-data rights are granted by this package, and
no recordings or patient-level rows are redistributed here.

## Contact

Repository issue tracker:
https://github.com/TanmayPatil-1/biology-research-records/issues
Corrections welcome; please cite the commit and the exact number or
table cell.
