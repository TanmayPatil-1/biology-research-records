# Preliminary: Chapman–Shaoxing shipped QTc matches undisclosed Bazett correction — 21.7% of adults labelled prolonged vs 8.7% by Fridericia in an arrhythmia-enriched cohort

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 30, 2026. Not peer-reviewed.
Not clinical guidance. Metadata audit only — no waveforms, no model trained.

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) ·
[Claim](#claim) · [Headline results](#headline-results) ·
[Recommendations](#recommendations) · [Methods](#methods) ·
[Limits](#limits--read-before-citing) · [Prior work](#prior-work) ·
[Reproduction](#reproduction) ·
[Data provenance and redistribution](#data-provenance-and-redistribution) ·
[AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) ·
[License](#license) · [Repository layout](#repository-layout)

## In plain language

The Chapman–Shaoxing ECG dataset ships a "corrected QT interval" (QTc)
for each of its 10,646 records, but its dictionary never says which
correction formula was used. Recomputing from the shipped QT interval
and heart rate shows it is Bazett's formula — every record matches
within 2 milliseconds, and no other standard formula comes close.
That matters because Bazett over-corrects at fast heart rates and
under-corrects at slow ones, and this cohort has many of both: using the shipped values, 21.4% of all records (21.7% of adults) cross standard "prolonged QTc" cutoffs, versus 8.5% (8.7% of adults) under Fridericia; in a restricted adult sinus-rhythm narrow-QRS subset the contrast is 12.7% vs 6.0%. Bazett is the standard GE MUSE device default — the finding is that the dictionary does not name it, not a hidden exotic choice. Anyone using
the shipped QTc as a label or feature inherits that distortion unless
they recompute it or name it.

**Public data:** [figshare collection](https://doi.org/10.6084/m9.figshare.c.4560497) (raw data not redistributed here; download script and provenance are in this package).
**Licenses:** code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures, and derived aggregate data CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)); source data remain under their own terms (see [Data provenance](#data-provenance-and-redistribution) — the figshare records state no license for these files).
**Reproduce (one command, from this folder):**

```bash
bash reproduce.sh
```

That downloads the three public metadata workbooks from figshare
(about 1 MB, no waveforms) into scratch outside this package, verifies
their hashes, reruns the audit and figure, and self-checks the headline
numbers against this record. Details in [Reproduction](#reproduction).
**Words used below:** *ECG* — electrocardiogram. *QT interval* — time
from Q-wave onset to T-wave end, in milliseconds. *QTc* — QT corrected
for heart rate; several correction formulas exist (Bazett, Fridericia,
Framingham, Hodges) and they disagree most at very fast or slow rates.
*RR* — seconds between beats (60 / rate in bpm). *Prolonged* here means
QTc >450 ms (men) or >470 ms (women); *severe* means ≥500 ms. These
are conventional adult cutoffs applied descriptively, not diagnoses.

## Claim

> In the Chapman–Shaoxing 12-lead ECG database (10,646 patients; Zheng
> et al., *Scientific Data* 2020), the shipped `QTCorrected` field —
> described in the attributes dictionary only as "Corrected QT interval
> in msec", with no formula named anywhere in the dictionary — is
> Bazett's correction (QT/√RR): recomputing it from the shipped QT
> interval and ventricular rate matches all 10,646 records within
> 2 ms (max |error| 1.78 ms), while Fridericia, Framingham, and Hodges
> miss by mean absolute errors of 23.8, 25.6, and 19.0 ms. Because the
> cohort is arrhythmia-enriched (37.6% ventricular rate <60 bpm, 29.8%
> >100 bpm), the formula choice changes who crosses standard
> prolonged-QTc thresholds for about 1 in 7 records (15.0% discordant
> shipped vs Fridericia): shipped (Bazett) labels 2,275 (21.4%)
> prolonged vs 910 (8.5%) by Fridericia.

Three qualifiers are load-bearing and should never be dropped when
citing this work:

1. **Identified within 2 ms, not recovered exactly.** Shipped QTc sits
   a systematic −0.88 ms below Bazett recomputed from the shipped
   (integer) QT and rate; 99.1% of residuals are negative. That offset
   is consistent with truncation or unrounded RR upstream, but the
   shipped fields cannot distinguish the mechanism. One visible
   consequence: thresholding Bazett *recomputed* from shipped fields
   labels 2,361 (22.2%) prolonged, not the shipped 2,275 (21.4%).
2. **Fridericia is a comparator, not truth.** No manual QT reads,
   outcomes, drugs, or electrolytes are in the file. This record does
   not show that any patient was misdiagnosed or harmed, and
   Bazett-vs-Fridericia discordance itself is well documented
   clinically — the finding is the undisclosed provenance in this
   widely reused dataset and its cohort-specific threshold flips.
3. **Prevalence does not generalise.** This is a single-centre,
   arrhythmia-enriched cohort (sinus bradycardia 36.5%, AFIB 16.7%,
   sinus tachycardia 14.7%, SVT 5.5%); the 21.4%/8.5% figures describe
   this file, not any population. The provenance point is what
   generalises to other users of the dataset.

## Headline results

All numbers below are in `results/summary.json` and
`results/table1`–`table3` CSVs, regenerated by `bash reproduce.sh`.
Denominator is 10,646 throughout (every record has rate, QT, and QTc
>0; sex is recorded only as MALE 5,956 / FEMALE 4,690).

### Formula identification

Shipped QTc minus recomputed from shipped QT + ventricular rate:

| Formula | Bias (ms) | MAE (ms) | Median \|err\| | p95 \|err\| | Max \|err\| | Within 2 ms |
|---|---|---|---|---|---|---|
| **Bazett** QT/√RR | −0.88 | 0.88 | 0.87 | 1.48 | 1.78 | **100%** |
| Fridericia QT/RR^⅓ | +18.3 | 23.8 | 15.3 | 69.9 | — | 3.4% |
| Framingham QT+154(1−RR) | +21.6 | 25.6 | 12.9 | 84.0 | — | 4.3% |
| Hodges QT+1.75(rate−60) | +7.8 | 19.0 | 17.3 | 41.0 | — | 1.9% |

Only Bazett fits. Inverting Bazett on shipped QT/QTc implies a heart
rate within 2 bpm of the shipped ventricular rate for 100% of records
(MAE 0.33 bpm). The attributes dictionary contains none of the words
"Bazett", "Fridericia", "Framingham", "Hodges", "sqrt", or "formula"
(checked programmatically; `results/summary.json`).

### Threshold consequences

Prolonged (>450 ms men, >470 ms women) and severe (≥500 ms):

| Source | Prolonged | ≥500 ms |
|---|---|---|
| Shipped (Bazett) | 2,275 (21.4%) | 577 (5.42%) |
| Bazett recomputed | 2,361 (22.2%) | 584 (5.49%) |
| Fridericia | 910 (8.5%) | 172 (1.62%) |
| Framingham | 723 (6.8%) | 129 (1.21%) |
| Hodges | 1,505 (14.1%) | 258 (2.42%) |

Discordance shipped vs Fridericia (prolonged): both 792, shipped-only
1,483 (65.2% of shipped-prolonged), Fridericia-only 118, neither
8,253. At ≥500 ms: shipped-only 423 vs Fridericia-only 18.

By ventricular-rate stratum (`results/table3_rate_strata.csv`,
`figures/fig1_prolonged_by_rate.png`):

| Rate (bpm) | n | Shipped prolonged | Fridericia prolonged | Median shipped−Fridericia |
|---|---|---|---|---|
| <60 | 4,003 | 6.6% | 9.5% | −5.9 ms |
| 60–100 | 3,473 | 19.2% | 8.1% | +16.4 ms |
| 101–120 | 1,720 | 38.1% | 7.2% | +40.9 ms |
| >120 | 1,450 | 47.6% | 8.6% | +65.3 ms |

All 118 Fridericia-only cases are at rate <60 (Bazett under-correction
in bradycardia); shipped-only cases occur only at rate ≥60.

Sensitivities: adult-only (≥18 y, n=10,381; 265 records are <18 y) shipped prolonged 21.7% vs Fridericia 8.7%, shipped-only 1,462. Sinus-rhythm-ish subset (SR/SB/SA/ST, n=7,682): 1,048 vs 533 prolonged, 621 shipped-only. Attacker-audit restricted sensitivities (2026-12-30): adult+sinus+QRS<120 ms (n=7,153) 12.7% vs 6.0%; adult sinus-rhythm-only (n=1,803) 11.0% vs 3.8%; whole cohort at 470/480 ms thresholds 12.3% vs 4.4%. The whole-cohort 21.4%/8.5% is the most inflated framing (arrhythmia cohort, children, wide QRS, lower thresholds) — quote it only with a restricted number beside it.

The expert condition label `QTIE` ("QT interval extension",
`ConditionNames.xlsx`) appears in only 58 records (54 shipped-prolonged,
46 Fridericia-prolonged) versus 2,275 shipped-prolonged by threshold —
the label vocabulary and the measurement field tell very different prevalence stories; these are different constructs (expert beat-condition label vs threshold count) and neither should be read as the other.

### Secondary provenance traps in the same file

- Fiducial offsets are sample indices, not ms: (TOffset−QOnset)×2 ms
  equals QTInterval exactly, and (QOffset−QOnset)×2 ms equals
  QRSDuration exactly, for all 10,646 records (500 Hz). The dictionary
  does say "(In samples)" — but the exact redundancy means these
  fields add no independent measurement information.
- Axis range mismatch: the dictionary states RAxis −179~180 and
  TAxis −179~181, but shipped values run −89..270 for both (RAxis
  >180: 54 records; TAxis >180: 477) — a (−90, 270] convention the
  dictionary does not state. Anyone wrapping or clipping to the
  dictionary range corrupts those records.

## Recommendations

- **Dataset curators / benchmark maintainers** (figshare record,
  PhysioNet Chapman–Shaoxing–Ningbo, ECGBench-style catalogues): name
  the Bazett formula in the dictionary, state the axis convention, and
  ideally ship QT with the unrounded RR/rate used (QT and integer ventricular rate are already shipped) so users can choose their correction.
- **Users:** recompute Fridericia (or state Bazett explicitly) before
  thresholding shipped `QTCorrected`, especially at rate >100 or <60;
  do not pool shipped QTc with other datasets' QTc without checking
  each source's formula; do not treat `QTIE` prevalence and
  threshold prevalence as interchangeable.

## Methods

Metadata-only audit of the three figshare workbooks (no waveforms).
Formulas: Bazett QT/√RR, Fridericia QT/RR^⅓, Framingham QT+154(1−RR)
(ms, RR in seconds), Hodges QT+1.75(rate−60), with RR = 60/ventricular
rate. Thresholds as defined above. Rate strata <60 / 60–100 / 101–120
/ >120 bpm. Sensitivities: age ≥18; rhythm in {SR, SB, SA, ST}. `QTIE`
counted as a whole-word code in the `Beat` condition field. Dictionary
formula-word check is a case-insensitive substring search over all
dictionary cells. Analysis code: `code/01_qtc_audit.py`; it writes
only aggregate results — no row-level derived file is produced.

## Limits — read before citing

- Fridericia is a comparator, not a gold standard; QT measurement
  accuracy itself is unverified (QTc in AFIB/SVT especially
  questionable), and there are no manual reads, outcomes, drugs, or
  electrolytes in the file.
- Thresholds are conventional adult cutoffs applied descriptively;
  265 records are <18 y (adult-only sensitivity above is unchanged in
  direction).
- Ventricular rate is integer bpm; the −0.88 ms offset mechanism
  (truncation vs unrounded RR) cannot be distinguished from shipped
  fields, and recomputed-Bazett thresholds differ slightly from
  shipped thresholds for that reason (22.2% vs 21.4% prolonged).
- Single-centre Chinese cohort, arrhythmia-enriched by design —
  prevalence numbers do not generalise.
- Implausible values exist in the file and were not excluded (rate
  >200 bpm: 61; QT >600 ms: 11; QTc >600 ms: 29; QRS >200 ms: 13;
  QT ≤ QRS: 2); they are part of the shipped field being audited.

## Prior work

Generic Bazett-vs-Fridericia discordance is saturated clinically (for
example cancer-cohort CTCAE discordance, paediatric surgery cohorts,
young-adult sudden-death cohorts). Searches on 2026-12-30 for a
Chapman–Shaoxing QTc-formula identification or threshold-flip audit
found the dataset paper (Zheng et al. 2020, measurements stored via a
GE MUSE system, formula not named) and catalogue pages noting eleven
automated measurements, but no source identifying the shipped QTc
formula or quantifying threshold flips in this cohort. This record
makes no first, discovery, or priority claim; if a prior identification
exists, the contribution reduces to the cohort-specific quantification
and the secondary traps above.

## Reproduction

```bash
bash reproduce.sh
```

From this folder. It downloads `Diagnostics.xlsx`,
`AttributesDictionary.xlsx`, and `ConditionNames.xlsx` from figshare
into scratch outside this package (`OPENBIOLOGY_SCRATCH`; set it to a
folder with room if your temp directory is small), verifies md5 hashes
against the figshare API values, runs `code/01_qtc_audit.py` and
`code/make_figure.py`, and self-checks: n=10,646; Bazett 100% within
2 ms, max |error| 1.78 ms; prolonged shipped 2,275 (21.4%) vs
Fridericia 910 (8.5%); shipped-only 1,483, Fridericia-only 118. It
exits nonzero on mismatch and prints `REPRODUCE_STATUS=FULL` on
success. Python 3.12.3 is the evidenced version; exact pins are in
`requirements.txt` (a clean-venv install of the combined set is not
yet verified for this record — see `CHANGELOG.md`). If the figshare
download fails, fetch the three files by hand from the URLs in
`reproduce.sh` into a folder outside this package and re-run with
`OPENBIOLOGY_SCRATCH=/that/folder`.

## Data provenance and redistribution

- Collection: Zheng et al., figshare collection
  10.6084/m9.figshare.c.4560497 (v2). Article: Zheng et al.,
  *Scientific Data* 7:48 (2020), doi:10.1038/s41597-020-0386-x,
  [dataset paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7016169/)
- `Diagnostics.xlsx`: figshare article 8360408 (v2), file 15653771,
  975,796 bytes, md5 `f9795256cd8590f8b22f2f8f6762d89e`, sha256
  `5c508faccf394bdeef092963ce3e6a8ce0bd7388f07a9ee6c25043375533a899`.
- `AttributesDictionary.xlsx`: article 8360405 (v2), file 15653762,
  md5 `7c12a7053721aadb292d2d56e9d7d372`, sha256
  `7aa157a0579ac0d72eb6c63b42bb6d7ef3a0d5aad181ad16f3ea042f340487e8`.
- `ConditionNames.xlsx`: article 8360411 (v1), file 15651293, md5
  `a37bbf63b9a179a89866f1879c6f824b`, sha256
  `c665fa6cb42f85d6ea3f84b64da96a466e3901580490e967427820fcd4d68b49`.
- **Licensing caution:** the figshare API records no license for these
  three workbooks (license name/url/value all null, checked
  2026-12-30). The *Scientific Data* article itself is CC BY 4.0,
  which does not by itself relicense the figshare files. Therefore
  this package redistributes no raw workbook and no row-level derived
  data; readers download from figshare and the script hash-verifies.
  Only aggregate results authored for this record ship, under CC BY
  4.0. If the curators state a data license, this section should be
  updated to cite it.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil), including an independent re-run from a fresh figshare
download on 2026-12-30 that reproduced every headline number above.
Responsibility for the work is Tanmay Patil's. This is not peer review
and not clinical guidance.

## How to cite

Patil, T. (2026). *Chapman–Shaoxing shipped QTc is undisclosed Bazett —
in an arrhythmia-enriched cohort it labels 21.4% prolonged vs 8.5% by
Fridericia* [Preliminary research record, not peer-reviewed].
Biology Research Records. Cite the repository URL, version, and the
commit you read, with the Preliminary status and the qualifiers in
[Claim](#claim) attached. Source data: Zheng et al. (2020),
doi:10.1038/s41597-020-0386-x; figshare
doi:10.6084/m9.figshare.c.4560497.

## License

Code MIT ([`LICENSE-MIT`](LICENSE-MIT)); written notes, figures, and
derived aggregate results/data CC BY 4.0
([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)). Third-party source data are
not covered by either license, remain under their own terms, and are
not relicensed here; no raw or participant-level source data are
included in this package.

## Repository layout

- `README.md` — this record. `CHANGELOG.md` — dated fixes and checks.
- `code/download_figshare.py` — hash-verified download to scratch.
- `code/01_qtc_audit.py` — formula identification + threshold audit
  (aggregate outputs only).
- `code/make_figure.py` — figure from `results/table3_rate_strata.csv`.
- `results/summary.json`, `results/table1_formula_identification.csv`,
  `results/table2_thresholds.csv`, `results/table3_rate_strata.csv` —
  aggregate results.
- `figures/fig1_prolonged_by_rate.png` / `.pdf` — prolonged share by
  rate stratum, shipped vs Fridericia.
- `data/README.txt` — provenance note only; no data files ship.
- `reproduce.sh`, `requirements.txt`, `LICENSE-MIT`,
  `LICENSE-CC-BY-4.0`, `.gitignore`.
