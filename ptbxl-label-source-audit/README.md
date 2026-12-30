# One in four PTB-XL records is not certainly human-validated — and that quarter is essentially one site, one device, and absent from the official test fold

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Settled** — research record / working analysis, December 29, 2026. Not peer-reviewed.
Not clinical guidance. Metadata audit only — no waveforms, no model trained.

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) · [Claim](#claim) ·
[Headline results](#headline-results) ·
[Recommendations for benchmark users](#recommendations-for-benchmark-users) ·
[Methods](#methods) · [Limitations](#limitations) · [Prior work](#prior-work) ·
[Reproduction](#reproduction) ·
[Data provenance and redistribution](#data-provenance-and-redistribution) ·
[AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) ·
[License](#license) · [Repository layout](#repository-layout)

## In plain language

PTB-XL is a widely used public ECG dataset for training AI models. About one in four of its records may have only machine-generated labels rather than human-checked ones, and those records come almost entirely from one site and one device and appear in training data but not in the official test set. That is a warning about what benchmark scores mean, not proof the labels are wrong.

**Public data:** https://physionet.org/content/ptb-xl/1.0.3/ (raw data not redistributed here; download scripts and provenance are in this package).
**Licenses:** code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures, and derived aggregate data CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)); source data remain under their own terms.
**Reproduce (one command, from this folder):**

```bash
bash reproduce.sh
```

That downloads the two public metadata CSVs from PhysioNet (a few MB, no
waveforms), reruns the audit and figures, and self-checks the headline
numbers against this record. Details in [Reproduction](#reproduction).
**Words used below:** *ECG* — electrocardiogram, a recording of the
heart's electrical activity. *Label* — the diagnosis annotation
attached to a record, used to train and test AI models.
*Human-validated* — checked by a person; "not certainly
human-validated" means the dataset cannot confirm a human checked
it, not that nobody did. *Fold* — one of the dataset's pre-made
splits of records into training, validation, and test sets.
*Stratum* — a subgroup of records. *Confounded* — two differences
travel together so their effects cannot be separated (here, label
source travels with site and device). *Benchmark* — a standard
dataset/task used to compare models. *Metadata* — information
about the records (site, device, label source), not the ECG
waveforms themselves. *SCP code* — one of the standard diagnostic
statement codes attached to a record (e.g. NORM, MI); a record can
carry several, each with a recorded likelihood. *Cramér's V* — a
0-to-1 measure of association between two categorical variables
(0 = none, 1 = perfect); here it measures how strongly label source
travels with site (V = 0.72) and device (V = 0.96).

## Claim

> In PTB-XL v1.0.3, 26.3% of records (5,743/21,799) are not certainly
> human-validated (`validated_by_human = False`; Wagner et al. 2020 define
> this conservatively as *potentially* only automatically annotated). This
> stratum is near-perfectly confounded with acquisition site and device
> (100% one device, 5,741/5,743 one site), differs sharply in diagnosis and
> sex composition from the human-validated stratum, and is present in the
> official training folds (33.0% of folds 1–8) but absent from the official
> validation/test folds (0% of folds 9–10). Benchmark train→test evaluation
> on PTB-XL therefore mixes a label-provenance difference with a
> site/device domain shift that is invisible in standard label/demographic
> stratification tables. This audit cannot show that any label is wrong.

Three qualifiers are load-bearing and should never be dropped when citing
this work:

1. **"Potentially" / "not certainly human-validated"** — never flat
   "machine-only." Wagner et al. state the flag is a conservative estimate:
   second-validation records were lost, so a large fraction of the 26.3% may
   in fact have been human-checked. Initial reports were 67.13% manual,
   31.2% automatic (4.45% human-validated, 26.75% incomplete validation
   info), and 1.67% none.
2. **Domain shift, not label error** — label source is near-perfectly confounded
   with site/device/era/case-mix. Every compositional difference below is
   equally consistent with a different patient population recorded on a
   different pipeline. No causal claim about label correctness is
   defensible from metadata.
3. **Metadata only** — no model was trained and no performance claim is
   made. A performance contrast would need waveforms and a custom split,
   because the official test fold contains zero not-certainly-validated
   records by design (folds 9–10 were constructed as high-label-quality;
   the point here is the side effect, not a mistake).

**Differentiation from prior work.** The broad 26.3% flag is already
published — it is not a discovery of this audit. Wagner et al. (2020)
defined the conservative flag and the 73.7%/26.3% split; de Vos et al.
(2023) already treated PTB-XL training labels as noisier than its
expert-checked validation/test folds; and Chatterjee, Chan & Komeili
(PatchECG, *Sci Rep* 2026;16:11793, doi:10.1038/s41598-026-41549-5,
PMC13066006) already restated the 26.3% figure in print and questioned
using those labels as ground truth (see [Prior work](#prior-work)).
What this audit adds is only the **composition audit** of that known
stratum: `validated_by_human` × site / device / sex / diagnostic
superclass / per-fold composition. In searches dated 2026-12-29, no
prior analysis of that composition was found — a search-bounded
statement about those searches only, not a claim of priority, and not
"first" or "discovered" in any unqualified sense.

> **⚠️ Claims this record does not support — do not quote this package as saying any of these:**
> - Flat "machine-only" / "never human-validated" for the 26.3% stratum
>   (only "potentially machine-only" / "not certainly human-validated").
> - "Discovered" / "first" for the 26.3% flag (Wagner et al. 2020;
>   de Vos et al. 2023; Chatterjee, Chan & Komeili 2026 published it
>   before this audit).
> - Any label-error or label-quality-harm claim — domain shift ≠ label
>   error; metadata cannot separate label error from
>   site/device/case-mix.
> - Any model-performance claim (no model was trained).
> - The vocabulary contrast (59 vs 71 SCP codes) without its
>   counting-rule caveat (likelihood > 0: 50 vs 52 codes).
> - Folds 9–10 at 0% dramatized as a finding — that is by design
>   (high-label-quality folds); the point is the train/test side effect.
> - "PatchECG" cited by name alone — always cite authors + DOI
>   (Chatterjee, Chan & Komeili, doi:10.1038/s41598-026-41549-5);
>   an unrelated arXiv preprint shares the PatchECG name.

## Headline results

PTB-XL v1.0.3 metadata: 21,799 records, 18,869 patients; human-validated
n = 16,056 (73.7%), not-certainly-validated n = 5,743 (26.3%).
Superclass rule: a record counts toward a superclass if any SCP code
mapping to it appears in `scp_codes`, at any recorded likelihood including
0 (records can count in several superclasses; rows do not sum to 100%).
Differences are not-certainly-validated minus validated, in percentage
points (pp), record-level 95% CIs.

On a phone, this table may scroll sideways; read each row in full, with
its labels and qualifiers, before quoting a number. Full tables are
linked below this table.

| Measure | Validated % | Not certainly validated % |
|---|---|---|
| NORM (normal ECG) | 48.8 | 29.2 |
| MI (myocardial infarction) | 21.7 | 34.7 |
| STTC (ST/T changes) | 23.2 | 26.3 |
| HYP (hypertrophy) | 11.2 | 14.8 |
| CD (conduction disturbance) | 22.4 | 22.7 |
| Female | 53.1 | 33.3 |

Same rows, remaining columns:

| Measure | Diff (pp, 95% CI) | Odds ratio |
|---|---|---|
| NORM (normal ECG) | −19.6 (−21.0 to −18.2) | 0.43 |
| MI (myocardial infarction) | +13.0 (11.6 to 14.4) | 1.92 |
| STTC (ST/T changes) | +3.2 (1.9 to 4.5) | 1.19 |
| HYP (hypertrophy) | +3.6 (2.6 to 4.7) | 1.38 |
| CD (conduction disturbance) | +0.4 (−0.9 to 1.6) | 1.02 |
| Female | −19.8 (−21.2 to −18.3) | 0.44 |

Mean age 57.4 (not certainly validated) vs 60.3 years (validated); mean
recording year 1995.2 vs 1992.5 (PTB-XL recording dates were shifted
by a per-patient random offset for de-identification, so years are
approximate — read era contrasts as approximate, not exact calendar
history).
Full tables: [`results/`](results/) (`table1`–`table7`, `summary.json`).

![Bars: PTB-XL composition by label source, % per stratum (human-validated n=16,056; not certainly human-validated n=5,743; superclass rows overlap, multiple SCP codes/record). Validated vs not-certainly-validated: female 53.1 vs 33.3 (difference -19.8 percentage points); NORM (normal ECG) 48.8 vs 29.2 (-19.6); MI (myocardial infarction) 21.7 vs 34.7 (+13.0); HYP (hypertrophy) 11.2 vs 14.8 (+3.6); STTC (ST/T changes) 23.2 vs 26.3 (+3.2); CD (conduction disturbance) 22.4 vs 22.7 (+0.4).](figures/fig1_composition_by_label_source.png)

**Figure in words and numbers:** Bar chart, PTB-XL composition by label source, percent of records in each stratum (human-validated n=16,056; not certainly human-validated n=5,743, which is 26.3% of all 21,799 records; superclass rows overlap because a record can carry several SCP codes). Female 53.1 percent validated versus 33.3 percent not certainly validated (difference -19.8 percentage points); NORM (normal ECG) 48.8 versus 29.2 (-19.6); MI (myocardial infarction) 21.7 versus 34.7 (+13.0); HYP (hypertrophy) 11.2 versus 14.8 (+3.6); STTC (ST/T changes) 23.2 versus 26.3 (+3.2); CD (conduction disturbance) 22.4 versus 22.7 (+0.4).

*Figure 1: Composition by label source. The not certainly human-validated stratum (26.3% of records) is more male and carries more MI and less NORM than the human-validated stratum; superclass rows overlap and do not sum to 100%. Generated by `code/make_figures.py` from `results/table2_superclass_by_label_source.csv` only.*

### Near-perfect confounding with site and device

- **100% of not-certainly-validated records (5,743/5,743) come from a
  single device model (CS100 3)**; 5,741/5,743 (99.97%) are from a single
  site (site 0; the other 2 are site 47). Site Cramér's V = 0.72, device
  V = 0.96. CS100 3 records are 93.5% not-certainly-validated (5,743 of
  6,140); every other device is 0.0%.
- No flagged records before 1990; by recording year 2000, 73.8% of records
  are flagged (recording years are shifted/approximate — see above).
- Height is 100% missing and weight 99.9% missing in the flagged stratum
  (vs 56.6% / 41.3% validated) — the signature of a different data
  pipeline, not random missingness.
- Stratification cannot rescue a label-source effect: within site 0 the
  gaps *grow* (NORM 29.2% vs 72.3%; MI 34.7% vs 12.5%) because site-0
  validated records are mostly a different device and much younger; within
  the CS100 device only (validated n = 397, a selected subset with MI
  53.7%) the gaps *reverse* (NORM +5.8 pp, MI −19.0 pp). See
  `results/table7_within_site_device.csv`.

![Bar chart, percent of each device's records that are not certainly human-validated. CS100 3: 93.5 percent (n=6,140 records), and all 5,743 not-certainly-validated records come from this one device model. Every other device is 0.0 percent: CS-12 (n=4,048), AT-6 C 5.5 (n=3,950), CS-12 E (n=2,878), AT-6 6 (n=2,273), AT-60 3 (n=966), AT-6 C 5.8 (n=824), AT-6 C (n=514), AT-6 C 5.0 (n=80), AT-6 C 5.3 (n=67), and AT-6 C 5.6 (n=59). Label source is near-perfectly confounded with device.](figures/fig2_device_confounding.png)

**Figure in words and numbers:** Bar chart, percent of each device's records that are not certainly human-validated. CS100 3: 93.5 percent (n=6,140 records), and all 5,743 not-certainly-validated records come from this one device model. Every other device is 0.0 percent: CS-12 (n=4,048), AT-6 C 5.5 (n=3,950), CS-12 E (n=2,878), AT-6 6 (n=2,273), AT-60 3 (n=966), AT-6 C 5.8 (n=824), AT-6 C (n=514), AT-6 C 5.0 (n=80), AT-6 C 5.3 (n=67), and AT-6 C 5.6 (n=59). Label source is near-perfectly confounded with device.

*Figure 2: Device confounding. Every not certainly human-validated record comes from the CS100 3 device model, and every other device model is at 0.0 percent. Generated by `code/make_figures.py` from `results/table3_site_device_confounding.csv` only.*

### Label structure, vocabulary, signal quality

- Labels per record 2.84 vs 2.79; any uncertain likelihood
  (0 < likelihood < 100) 31.5% vs 31.7% — near-identical. Mean positive
  likelihood 86.9 vs 89.2.
- Counting every SCP code present (including likelihood-0 entries), only
  59 of 71 codes ever appear in flagged records; 12 codes never appear
  (e.g. STD_ in 1,009 validated records, QWAVE 548, LOWT 438, NT_ 423) —
  mostly form statements a device report apparently does not emit. This is
  counting-rule-sensitive: restricted to likelihood > 0 codes the
  vocabularies are 50 vs 52 codes. State the rule next to the number.
- Signal-quality flags: "any flag" here and in the tables
  (`any_signal_flag`) means any of **four** of the six flags —
  baseline drift, static noise, burst noise, or electrodes problems —
  and excludes extra beats and pacemaker, which are reported
  separately in this bullet and in `table5`. On that four-flag
  definition: any flag 30.0% (not certainly validated) vs 20.5%
  (validated), +9.5 pp; static noise +11.8 pp, burst noise OR 3.5,
  pacemaker flag 3.3% vs 0.6% (OR 5.6), but baseline drift −7.4 pp —
  a pipeline/device signature in both directions. (Counting all six
  flags instead would give 41.5% vs 26.3%, +15.1 pp — same direction;
  the four-flag figure is the one in the tables, so do not quote it
  as "any of the six.")
- NORM-plus-disease contradictions (NORM with MI/STTC/HYP): 0 flagged vs
  38 validated records (odds ratio undefined with a 0-event cell, hence
  blank in `table5`; the pp-difference CI there is a Wald interval).

### Benchmark folds: balanced on labels, shifted on provenance

On a phone, read each column in full, with its labels and qualifiers, before quoting a number.

| Measure | Folds 1–8 (train) | Fold 9 (validation) | Fold 10 (test) |
|---|---|---|---|
| n | 17,418 | 2,183 | 2,198 |
| % not certainly validated | 33.0 | 0.0 | 0.0 |
| % site 0 | 45.6 | 23.0 | 22.2 |
| % CS100 | 34.6 | 2.9 | 2.7 |
| % NORM | 43.6 | 43.7 | 43.8 |
| % MI | 25.1 | 24.7 | 25.0 |
| % female | 47.8 | 48.1 | 48.5 |
| Mean age | 59.4 | 59.9 | 60.7 |

Per-fold flagged share in folds 1–8 ranges 31.9–35.8%. Stratification
matched what it targeted (superclass prevalence, sex, age) while label
provenance, site, and device shift by roughly 33, 23, and 32 pp
respectively between train and test.

Corollary: filtering to validated-only — a step some published studies
take — is not a neutral quality filter. It moves the full-data population
from NORM 43.6% → 48.8%, MI 25.1% → 21.7%, female 47.9% → 53.1%. Studies
using it are evaluating on a different population and should report that,
the way any cohort definition is reported. Patient level: 4,524/18,869
patients have ≥1 flagged record; only 106 are mixed
validated/not-certainly-validated.

![Two-panel bar chart, official PTB-XL fold composition, % of records. Left, what shifts (training folds 1-8 / validation fold 9 / test fold 10): not certainly validated 33.0, 0.0, 0.0%; site 0: 45.6, 23.0, 22.2%; CS100 device 34.6, 2.9, 2.7%. Right, what stratification matched: NORM 43.6, 43.7, 43.8%; MI 25.1, 24.7, 25.0%; female 47.8, 48.1, 48.5%. Folds balanced on labels and sex, shifted on label provenance, site, and device.](figures/fig3_fold_composition.png)

**Figure in words and numbers:** Two-panel bar chart of official PTB-XL fold composition, percent of records. Left panel, what shifts — training folds 1-8 versus validation fold 9 versus test fold 10: not certainly validated 33.0, 0.0, 0.0 percent; site 0: 45.6, 23.0, 22.2 percent; CS100 device: 34.6, 2.9, 2.7 percent. Right panel, what stratification matched: NORM 43.6, 43.7, 43.8 percent; MI 25.1, 24.7, 25.0 percent; female 47.8, 48.1, 48.5 percent. Folds are balanced on labels and sex but shifted on label provenance, site, and device.

*Figure 3: Official fold composition. The folds are balanced on labels and sex but shifted on label provenance (not certainly human-validated records appear only in training folds 1-8), site, and device. Generated by `code/make_figures.py` from `results/table4_fold_composition.csv` only.*

## Recommendations for benchmark users

1. Report label-source, site, and device composition of
   train/validation/test alongside standard label and demographic tables.
2. If you filter to validated-only, report the population shift the filter
   induces.
3. If you use random splits instead of the official folds, note that you
   are redistributing into test a stratum the official design kept out of
   it.
4. Whether the train/test provenance gap helps, hurts, or is irrelevant to
   model scores is **untested here**; testing it needs waveforms and a
   custom split (e.g. train validated-only vs all-data under matched
   site/device composition, evaluate on held-out records from the same
   site/device).

## Methods

- **Data.** PTB-XL v1.0.3 metadata only (`ptbxl_database.csv`,
  `scp_statements.csv`; PhysioNet open access; no waveforms, no controlled
  data). Raw data are **not** redistributed here; see
  [Reproduction](#reproduction).
- **Exposure.** `validated_by_human` (True vs False), per Wagner et al.'s
  conservative definition above.
- **Outcomes.** Diagnostic superclass prevalence (NORM/MI/STTC/CD/HYP via
  `scp_statements.csv` diagnostic codes and `diagnostic_class`); sex
  (coding 0 = male / 1 = female inferred — overall 47.9% female matches
  the dataset paper's 48%); age (300 codes age ≥90 for privacy and is
  treated as missing — 290 validated vs 3 flagged records, so the
  mean-age gap is if anything understated); site;
  device (whitespace-normalized); recording year (dates shifted by a
  per-patient random offset, so years are approximate); label count and
  likelihood uncertainty; signal-quality flags (six flags reported
  individually; the `any_signal_flag` composite is any of the first
  four — baseline drift, static noise, burst noise, electrodes
  problems — excluding extra beats and pacemaker); field missingness;
  official `strat_fold` composition.
- **Statistics.** Record-level pp differences with 95% CIs and odds
  ratios; Cramér's V for site/device association. Materiality criteria
  were pre-stated before distributional analysis
  ([PRESTATED_CRITERIA.md](PRESTATED_CRITERIA.md)): superclass difference
  ≥5 pp crude, or sex ≥5 pp / age ≥3 y / site-device V ≥ 0.10; kill rule
  all stratified superclass differences <2 pp with trivial composition.
  The audit met the crude component of the superclass criterion and
  passed on the composition criterion under the pre-stated ANY-of rule,
  and failed the label-uncertainty criterion (near-identical); the
  within-strata component of the superclass criterion is degenerate
  (the flagged stratum is a single site/device), so that criterion as
  written was not cleanly passed — which is why the headline is
  confounding/domain shift rather than label error.
- **Counting-rule sensitivity.** Headline NORM/MI gaps persist under
  likelihood > 0 (identical), ≥50 (NORM −19.5 pp, MI +9.6 pp), and = 100
  (NORM −16.8 pp, MI +10.6 pp), but absolute MI prevalence moves
  (`results/table6_counting_rule_sensitivity.csv`; its `unit` column
  distinguishes percent rows from `VOCABULARY_CODES` rows, whose values
  are code counts, not percents). Always state the rule.

## Limitations

- **No label was shown to be wrong.** The flag is conservative; many
  flagged records may have been human-checked (lost records). All
  differences are equally consistent with case-mix (the site-0/CS100
  cohort is more male, more MI) as with labeling behavior.
- **Near-perfect confounding.** With essentially one site and one device,
  no adjustment or
  stratification in metadata can isolate a label-source effect;
  within-stratum contrasts reverse sign depending on the stratum chosen.
- **Metadata only.** No waveforms, no model, no performance claim.
- **Record-level CIs.** Patient clustering is small (106 mixed patients)
  but patient-cluster-bootstrap CIs should replace record-level CIs in any
  final version. Sex coding is inferred (above).
- **Single dataset, single era.** PTB-XL recordings come from a specific
  set of sites/devices and years; this audit describes this benchmark,
  not ECG labeling in general.
- **Novelty is narrow and search-bounded.** The broad 26.3% flag was
  already published (Wagner et al. 2020; de Vos et al. 2023; Chatterjee,
  Chan & Komeili 2026) and prior work filters on it; the contribution
  claimed is only the composition audit (`validated_by_human` ×
  site/device/sex/superclass/per-fold), and only as "none found" in the
  searches dated 2026-12-29 below — not an unqualified priority claim.

## Prior work

Credit order for the flag itself: Wagner et al. (2020, origin) →
de Vos et al. (2023, train-noisy / validation+test-expert framing) →
Chatterjee, Chan & Komeili (2026, restates 26.3%, questions
ground-truth use) → this composition audit. None of the three
predecessors quantifies source × site/device/sex/superclass or exact
per-fold composition (in the searches below); that composition audit
is the only contribution claimed here, search-bounded as above.

- **Wagner et al. 2020** (dataset paper, *Sci Data* 2020;7:154,
  PMC7248071) describe the provenance fields, define the conservative
  `validated_by_human` flag and the 73.7%/26.3% split, and designed
  folds 9–10 as high-label-quality.
- **de Vos BD, Jansen GE, Išgum I. Stochastic co-teaching for training
  neural networks with unknown levels of label noise. *Sci Rep*.
  2023;13:16875. doi:10.1038/s41598-023-43864-7 (PMC10558560)** already
  framed PTB-XL (older 21,837-record release) as: only some training
  labels expert-scrutinized, so training data contains label noise,
  while validation/test data were expert-checked with minimal label
  noise. Their "label noise" assertion is theirs — this audit does not
  adopt it (domain shift ≠ label error; see qualifier 2 above).
- **Chatterjee M, Chan ADC, Komeili M. Toward robust automated
  cardiovascular arrhythmia detection using self-supervised learning
  and 1-dimensional vision transformers (PatchECG). *Sci Rep*.
  2026;16:11793. doi:10.1038/s41598-026-41549-5 (PMC13066006)** already
  restated in print that a conservative estimate puts 26.3% of samples
  as never having received human validation (their wording is stronger
  than Wagner et al.'s conservative flag; this audit keeps "not
  certainly human-validated" / "potentially machine-only" in its own
  voice and attributes "never" only to them), in a passage noting
  ~31.2% of ECG report strings were automatically assigned. No
  validated-only filter was found in it — do not cite it as a filter
  example. Cite it by authors + DOI, never by the PatchECG name alone:
  an unrelated arXiv preprint (Aug 2025, ECG-image layout digitization,
  arXiv:2508.09165) shares the PatchECG name. Their 26.3% passage was
  re-verified by direct read of PMC13066006 on 2026-12-29; the
  paraphrase above is accurate, and this record still does not adopt
  their stronger "never" wording in its own voice.

Closest other prior uses found (citation-checked 2026-12-29): papers
that *filter* to validated-only — Gustafsson S, et al. A deep learning
ECG model for identification and localization of occlusion myocardial
infarction. *Nat Commun* 2026;17:4336. doi:10.1038/s41467-026-73023-1
(supplement: PTB-XL external-validation set restricted to
`validated_by_human=True` with no electrode problems, n = 16,065 —
on the older 21,837-record release, which is why that n exceeds this
package's 16,056 validated records in v1.0.3; the two are not the
same denominator);
Maurer MC, et al. xGNN4MI: explainability of graph neural networks in
12-lead electrocardiography for cardiovascular disease classification.
*npj Digit Med* 2026;9:256. doi:10.1038/s41746-026-02367-1
(MI-localization task: "only cases validated by human raters were
used"); a Hugging Face model card (yunussgultekiin/ptbxl-ecg,
https://huggingface.co/yunussgultekiin/ptbxl-ecg) reporting the
human-validated share (74.3%) and validated/certain evaluation subsets
without a distribution audit; and demographic (age/sex) performance
audits that do not use label source. Search terms (2026-12-29):
`PTB-XL validated_by_human label source`,
`PTB-XL label quality human validated benchmark`,
`"validated_by_human" filter`, plus fairness/label-noise variants.

## Reproduction

Raw PTB-XL data are not included in this package. PTB-XL v1.0.3 is open
access on PhysioNet under CC BY 4.0 (DOI 10.13026/kfzx-aw45); check the
PhysioNet page for current terms and cite Wagner et al. in any reuse.

One command, from this folder:

```bash
bash reproduce.sh
```

Raw downloads (and any participant-level intermediates) go to a scratch
directory **outside this package** — by default a fresh temporary
directory that `reproduce.sh` deletes when it finishes. Nothing raw is
written into the package folder; only aggregate `results/` and
`figures/` are written here. If your temp directory is small or full,
choose the scratch location yourself (a directory you set is kept after
the run, so downloads can be reused):

```bash
OPENBIOLOGY_SCRATCH=/path/with/room bash reproduce.sh
```

It needs Python 3 and an internet connection, and does everything with no
other manual step: (1) checks the packages in `requirements.txt` are
importable, installing them into a `.venv` in scratch only if they are not (a
bare `pip install` fails on PEP 668 externally-managed Pythons, e.g.
Debian/Ubuntu system Python); (2) downloads the two metadata CSVs
(`ptbxl_database.csv`, `scp_statements.csv`; a few MB, no waveforms) from
PhysioNet into scratch outside the package, skipping files already
there that pass verification — the download streams in chunks in
bounded Range segments, retries transient failures with backoff
(alternating between the canonical PhysioNet URL and the same object
in PhysioNet's public S3 bucket), resumes a partial (`.part`) file where
the server allows, and verifies each finished file against the SHA-256
in PhysioNet's `SHA256SUMS.txt` for v1.0.3 before accepting it, so a
dropped connection fails loudly or resumes rather than leaving a
truncated CSV to be analysed; (3) runs
`code/01_label_source_audit.py` (tables 1–5 + `summary.json`),
`code/02_robustness_counting_rules.py` (tables 6–7), and
`code/make_figures.py` (fig1–fig3), overwriting the committed copies in
`results/` and `figures/`; and (4) self-checks the regenerated headline
numbers — 21,799 records, 5,743 (26.3%) not certainly human-validated,
33.0% of training folds 1–8 vs 0% of validation/test folds 9–10, all
5,743 on one device (CS100 3) — exiting nonzero on any mismatch. Runtime
is about a minute once dependencies are present.

If the download cannot reach PhysioNet, the script stops and prints the
public links; fetch `ptbxl_database.csv` and `scp_statements.csv` by hand
from https://physionet.org/content/ptb-xl/1.0.3/ (direct files:
https://physionet.org/files/ptb-xl/1.0.3/ptbxl_database.csv and
https://physionet.org/files/ptb-xl/1.0.3/scp_statements.csv) into a
folder outside the package and re-run with `OPENBIOLOGY_SCRATCH` set to
that folder. Scripts write only aggregate tables to `results/` in the
package (`RESULTS_DIR` remains an override; `PTBXL_DATA_DIR` is still
honoured as the scratch location). The committed
`results/*.csv`, `summary.json`, and figures are the outputs of exactly
these scripts on the v1.0.3 metadata; the result tables regenerate
byte-identically, while figure PNG bytes differ under the pinned
matplotlib 3.8.4 versus the 3.6.3 that drew the committed copies
(same figures, same numbers — see [AI-use disclosure](#ai-use-disclosure)).

## Data provenance and redistribution

Source: Wagner P, Strodthoff N, Bousseljot R-D, Samek W, Schaeffter T.
*PTB-XL, a large publicly available electrocardiography dataset*
(version 1.0.3). PhysioNet, 2022. DOI: 10.13026/kfzx-aw45. License:
CC BY 4.0. Dataset paper: Wagner P, Strodthoff N, Bousseljot R-D,
Kreiseler D, Lunze FI, Samek W, Schaeffter T. *Scientific Data*
2020;7:154 (PMC7248071).

**No raw PTB-XL data are redistributed in this package** — no waveforms and
no record-level metadata rows, only aggregate results (counts,
percentages, differences). Use `code/download_ptbxl.py` to fetch the
metadata from PhysioNet under its terms.

## AI-use disclosure

This analysis — hypothesis screening, pre-stated criteria, code, statistical
checks, figures, this write-up, and packaging this record — was produced with
substantial AI assistance (Muse agents directed by Tanmay Patil, December 29,
2026), including adversarial self-review passes designed to kill the finding
before it was kept. All numbers above are outputs of the committed scripts on
the cited public data and can be reproduced end-to-end. This record is Settled (see CHANGELOG.md) and has not been peer-reviewed; independent checking is welcomed and
should precede any citation or benchmark-policy use. An independent rerun (2026-12-29, audit by a separate internal team; fresh download, result CSVs and `summary.json` byte-identical) is recorded in [`CHANGELOG.md`](CHANGELOG.md). Figure PNGs are **not** expected to be byte-identical on a rerun: the committed figures were drawn with matplotlib 3.6.3, while `requirements.txt` pins 3.8.4 (3.6.3 has no Python 3.12 wheel), so a rerun regenerates the same figures with different PNG bytes — the numbers in `results/` are unaffected, as is a claims-audit pass (2026-12-29, audit by a separate internal team, with fixes by a further internal team applied and verified); the label is Settled (promotion logged in [`CHANGELOG.md`](CHANGELOG.md)), and the record is not peer-reviewed. Responsibility for the work
is Tanmay Patil's.

## How to cite

This is a Settled, non-peer-reviewed research record. If you use
these results, cite the record and its status, e.g.:

> Patil T. One in four PTB-XL records is not certainly human-validated — and that quarter is essentially one site, one device, and absent from the official test fold. Settled research record (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil),
> December 29, 2026. Analysis code and aggregate results in this
> repository; source data: PTB-XL v1.0.3 public metadata (PhysioNet).

Please also cite the source data above, and carry the Settled status and the limitations stated in this record with any reuse.

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

<a id="licence"></a>

## License

Code: MIT ([LICENSE-MIT](LICENSE-MIT)). Written notes, figures, and
derived aggregate results: CC BY 4.0
([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)). PTB-XL itself remains under its
PhysioNet CC BY 4.0 terms and is not relicensed here.

## Repository layout

```
README.md                  this file
reproduce.sh               one-command reproduction (download -> audit -> figures -> self-check)
PRESTATED_CRITERIA.md      materiality/kill criteria fixed before analysis
requirements.txt
LICENSE-MIT / LICENSE-CC-BY-4.0
code/
  download_ptbxl.py                  fetch PTB-XL v1.0.3 metadata from PhysioNet
  01_label_source_audit.py           headline tables 1-5 + summary.json
  02_robustness_counting_rules.py    counting-rule + within-stratum tables 6-7
  make_figures.py                    figures from results/ tables only
figures/                   fig1-fig3 (generated by make_figures.py)
results/                   table1-table7 CSVs + summary.json (aggregate only)
data/                      provenance note only; PTB-XL metadata CSVs are
                           downloaded to scratch outside the package
```

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#in-plain-language)
