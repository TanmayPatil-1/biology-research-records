# Brugada-HUCA label revision: 86/287 (30.0%) v1 controls are v2 cases, on recordings verified byte-identical across versions

[Back to Biology Research Records](../README.md)

New here? Start with the plain-language summary, then read the caveats before quoting any number.

**Status: Preliminary** — research record / working analysis, December 30, 2026. Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. No first/discovery/priority claim. Status does not transfer through citation, grouping, or linking.

## Contents

- [Plain-language summary](#plain-language-summary)
- [Claim](#claim)
- [Key numbers](#key-numbers)
- [Supporting checks](#supporting-checks)
- [Methods](#methods)
- [Limitations](#limitations)
- [Prior work](#prior-work)
- [Pending gates](#pending-gates)
- [Reproduction](#reproduction)
- [How to cite](#how-to-cite)
- [Data provenance and redistribution](#data-provenance-and-redistribution)
- [AI-use disclosure](#ai-use-disclosure)
- [License](#license)
- [Repository layout](#repository-layout)

## Plain-language summary

Brugada-HUCA is a public PhysioNet dataset of 363 twelve-lead ECG records (electrocardiograms) with a Brugada-syndrome diagnosis code per record: in v1.0.0 (Feb 2026), 287 coded control (0), 69 coded case (1) and 7 coded other/atypical (2) — the v1 deposit page pooled the latter two as "76 diagnosed"; in v2.0.0 (23 Nov 2026) the code is binary, 162/363 (44.6%) case and 201 control.

Between versions the waveform/header files are byte-identical — the depositors state this, and we independently verified it: all 726 `.dat`/`.hea` SHA256 hashes match across the v1 and v2 manifests, with byte-level spot-checks identical. The diagnosis labels — which the depositors describe in v2 as verified against the clinical source — changed a lot. Joining the two metadata files record-by-record, **86 of the 287 records labelled control in v1 (30.0%) are labelled case in v2**.

This is a label revision between dataset versions. It does not by itself show that clinicians misdiagnosed these patients, that v1 users erred beyond using since-superseded labels, or that v2 is ground truth; "verified" is the depositors' description of v2. This does not show v2 is wrong, and it is not a diagnostic-accuracy claim. Models evaluated against v1 labels were scored against a label set the depositors have since superseded; as the depositors warn, v1 and v2 model scores are not directly comparable without controlling the annotation version and evaluation cohort.

Unit note: 363 records contain 359 unique waveform hashes — 4 pairs of distinct record IDs share identical waveform+calibration+labels — so the unit throughout is the record, not a guaranteed-unique person/ECG. Deduplicating, the headline is 85/284 = 29.9%, so the finding is not driven by the duplicates; the duplicates are also a train/test leakage hazard if split by record ID. Record IDs are not named here.

**Words used below.** *Brugada syndrome*: an inherited cardiac condition associated with a characteristic ECG pattern and arrhythmia risk; diagnosis may rest on history and drug-challenge testing, not only the resting ECG. *Basal pattern*: pattern on a baseline/resting ECG. *Type I*: the diagnostic Brugada ECG pattern; "prominent type I" is the depositors' qualitative code. *Spontaneous vs drug-challenge*: pattern present without vs provoked by a sodium-channel-blocking drug. *Atypical*: v1 code 2, neither confirmed case nor control. *Metadata*: the per-record label/field file, as opposed to waveform files. *Crosstab*: cross-tabulation of v1 label against v2 label. *Twelve-lead*: standard 12-view ECG.

## Claim

> Joining Brugada-HUCA v1.0.0 and v2.0.0 metadata record-by-record (363/363 matched; waveform/header files independently verified byte-identical across versions), 86/287 (30.0%) records labelled control in v1 are labelled case in v2; 93/363 (25.6%) diagnosis codes changed in total. Preliminary, AI-assisted, not peer-reviewed.

**Do not quote this record as** showing v2 is wrong, showing diagnostic error or misdiagnosis, measuring diagnostic accuracy, showing v1 users erred beyond using superseded labels, or as a discovery/priority claim. The depositors themselves announced the revision; the joined quantification is the addition (search-bounded, see Prior work).

## Key numbers

Unweighted counts; unit = record in the deposit (see unit note above).

| v1 label | v2 control | v2 case | Total |
|---|---:|---:|---:|
| Control (0) | 201 | 86 | 287 |
| Case (1) | 0 | 69 | 69 |
| Atypical (2) | 0 | 7 | 7 |
| **Total** | **201** | **162** | **363** |

93/363 (25.6%) diagnosis codes changed (86 control→case plus 7 atypical→case; under v1 analyses that pooled codes 1+2 as positive, only the 86 are binary-label flips). No case→control flips.

![Bar chart of the v1-to-v2 label crosstab for 363 records: control-to-control 201, control-to-case 86 (30.0% of 287 v1 controls), case-to-case 69, atypical-to-case 7.](figures/fig1-crosstab.svg)

*Figure 1. V1→v2 diagnosis-label crosstab, counts of records (n=363).*

Figure in words and numbers: of 287 v1 controls, 201 stay control and 86 (30.0%) become cases in v2; all 69 v1 cases and all 7 v1 atypical records are v2 cases; v2 totals are 201 control / 162 case.

## Supporting checks

- **Same-named field, documented meaning vs stored values:** the values stored as `basal_pattern` in v1 (46 positive) are preserved row-for-row in v2 as `any_basal_pattern` (history of spontaneous type I; 0/363 mismatches, asserted in code), even though the v1 deposit page described `basal_pattern` as the baseline ECG's pattern — the documentation described the included ECG while the values were history. V2 `basal_pattern` instead describes the included ECG (329 non-pathological / 27 pathological / 7 prominent type I). Joining versions on the field name mixes history with included-ECG pattern; 44/363 rows differ on the same-named field (40 binary differences plus 4 refinements to code 2).
- **Diagnosis ≠ included ECG:** 128/162 v2 cases (79.0%) have a non-pathological basal pattern on the distributed ECG; only 7/162 (4.3%) prominent type I; 116/162 (71.6%) have no documented spontaneous type I history. All 86 switchers have non-pathological basal pattern on the included ECG and 63/86 have no type-I history. "Detect Brugada pattern on this ECG" and "predict the depositors' v2 clinical-diagnosis label (which may rest on history/challenge information not in the distributed ECG; no per-record spontaneous-vs-drug-provoked context is supplied)" are different tasks sharing one file. Note the case definition also drifted in wording: v1 counted `brugada>0` = 76 diagnosed with 0 as "healthy" control; v2 code 0 means no Brugada diagnosis, which does not establish freedom from other cardiac conditions.
- **V1 users handled code 2 differently:** one CinC 2026 analysis excluded the 7 atypical (69 vs 287), while other 2026 classifiers pooled 69+7=76 positives vs 287 controls; see Prior work. Either way, the 86 v1 controls now labelled case were in the negative class.
- **Manifest residue:** v1 `RECORDS` has 364 lines with one record duplicated (v2 clean); `sudden_death` unchanged 363/363.

| V2 group | Non-pathological basal | Pathological | Prominent type I | No type-I history |
|---|---:|---:|---:|---:|
| Case (162) | 128 | 27 | 7 | 116 |
| Control (201) | 201 | 0 | 0 | 201 |

## Methods

Downloaded `metadata.csv` for v1.0.0 and v2.0.0 anonymously from PhysioNet on December 30, 2026, joined on `patient_id` (363/363 matched, raw row counts asserted before joining), crosstabulated diagnosis and basal-pattern fields. Metadata only in the shipped analysis; no row-level data redistributed. Waveform byte-identity: depositors state same subjects/recordings with `.dat`/`.hea` byte-identical to v1.0.0; an independent check compared both versions' SHA256SUMS manifests in full (726/726 waveform/header hashes identical, same names) plus byte-level spot-checks (5 records × `.dat`/`.hea` × both versions, all identical and matching their manifests), and counted 359 unique waveform hashes among 363 records. An independent fresh-download rerun with separate code reproduced every headline number exactly.

## Limitations

Single centre, n=363 records (359 unique waveforms). No per-record spontaneous-vs-drug-challenge context; "prominent" is a qualitative code. V1's dictionary defines no code values, so "1=case, 2=atypical" rests on the v1 deposit page and v2 documentation (counts are exact regardless). Novelty is search-bounded: the depositors already state the revision, byte-identical waveforms, v2 counts, basal-field meaning change and cross-version non-comparability, and Atlas briefings of 25 and 29 Nov 2026 already summarized the revision. In web searches on December 30, 2026 (16 queries, listed in the audit trail) we found no published record-level joined v1→v2 crosstab (86/287, 93/363, 44/363); that joined quantification is the only addition claimed. No first/priority claim. Do not imply v1 users erred beyond using superseded labels.

## Prior work

- [Brugada-HUCA v1.0.0 deposit, PhysioNet](https://physionet.org/content/brugada-huca/1.0.0/) (Feb 2026, DOI 10.13026/0m2w-dy83; pools "76 diagnosed / 287 healthy control").
- [Brugada-HUCA v2.0.0 deposit, PhysioNet](https://physionet.org/content/brugada-huca/2.0.0/) (23 Nov 2026, DOI 10.13026/9gvk-m592) and its [README](https://physionet.org/content/brugada-huca/2.0.0/README.md): verified-against-clinical-source labels, byte-identical waveforms, non-comparability warning. A Zenodo release is mentioned by the depositors but no record was located in search, so none is cited here.
- Atlas/TickerBell revision briefings, [25 Nov 2026](https://atlas.tickerbell.biz/medical-data/archive/2026-11-25/) and [29 Nov 2026](https://atlas.tickerbell.biz/medical-data/archive/2026-11-29/) (third-party summaries of the revision; neither contains the joined 86/287 counts).
- V1 users: [CinC 2026 preprint 542](https://cinc.org/2026/Program/accepted/542_Preprint.pdf) (excluded code 2: 69 vs 287); [CinC 2026 preprint 545](https://cinc.org/2026/Program/accepted/545_Preprint.pdf) (69/7/287 described, pooling not excluded); [interpretable classifier, July 2026](https://sanjeetjayaseelan.com/papers/brugada-syndrome-ecg-classifier.pdf) (76 vs 287); [ECG foundation models using HUCA 76/363](https://bytez.com/docs/arxiv/2607.03009/paper).
- General ECG label-revision prior art (method not novel): [PhysioNet/CinC 2017 mid-competition relabeling](https://archive.physionet.org/challenge/2017/Clifford_et-al-challenge_2017_CinC_paper.pdf); [PTB-XL label-error identification, CinC 2022](https://pure.ulster.ac.uk/ws/portalfiles/portal/114932837/CinC_2022_Paper_3.pdf); [ECG label-noise correction, CinC 2021](https://iopscience.iop.org/article/10.1088/1361-6579/ac89cb).

## Pending gates

Preliminary until a logged promotion. Done for this release: independent fresh-download rerun (exact), full SHA256 waveform-identity check, claims/novelty audit, accessibility audit, attacker falsification attempt (headline survived; unit/duplicate and wording fixes applied). Still owed before Settled: external review and any depositor clarification of the 4 duplicate-waveform record pairs and v1 code-value definitions. Promotion is logged, not automatic; status does not transfer through citation.

## Reproduction

From this folder:

```bash
bash reproduce.sh
```

Needs Python 3 (stdlib only) and internet. Downloads both metadata files fresh in memory (nothing raw written into the package), asserts the headline crosstab and supporting counts, rewrites `results/summary.json`, `results/tables.csv` and the figure. Expected output ends `HEADLINE_ASSERTS=PASS` and `REPRODUCE_STATUS=FULL`. Version-pinned sources, so an exact match is expected; if PhysioNet is unreachable, download `metadata.csv` manually from the v1/v2 deposit pages above.

## How to cite

Cite as a Preliminary, AI-assisted research record: Tanmay Patil, "Brugada-HUCA label revision: 86/287 (30.0%) v1 controls are v2 cases," Biology Research Records, December 30, 2026, with the repository URL and commit. No DOI is assigned to this record. Cite the Brugada-HUCA depositors (PhysioNet v2 DOI 10.13026/9gvk-m592) for the source data.

## Data provenance and redistribution

Source: Brugada-HUCA on PhysioNet, v1.0.0 (DOI 10.13026/0m2w-dy83) and v2.0.0 (DOI 10.13026/9gvk-m592), accessed December 30, 2026. Metadata only; no waveforms and no row-level data are redistributed here — only aggregate counts derived from the public metadata. Source data remain under PhysioNet/depositor terms and are not relicensed.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil), including literature search, analysis code, and drafting. Independent checks completed before this Preliminary release: fresh-download rerun with separate code, full waveform-hash identity check, claims/novelty audit, accessibility audit, and an attacker pass that tried to falsify the headline. External peer review has not occurred.

## License

Code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes/figures/derived aggregates CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)); source data remain under PhysioNet/depositor terms.

## Repository layout

- `README.md` — this record. `CHANGELOG.md` — status and checks log.
- `code/01_primary_analysis.py` — stdlib analysis; `reproduce.sh` — one-command rerun; `requirements.txt` — stdlib only.
- `results/summary.json`, `results/tables.csv` — aggregate results (labelled).
- `figures/fig1-crosstab.svg` — Figure 1. `data/README.txt` — provenance pointer; no raw data shipped.
