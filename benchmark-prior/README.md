# Always answering "C" scores 37.7% on the JAMA benchmark in Gu et al. — NEJM is balanced, and no deposit file is identifiable as model output

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — exploratory research record, not peer reviewed, not clinical guidance.
Prepared 2026-12-30.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil);
responsibility for the work is Tanmay Patil's. This record makes no first,
discovery, or priority claim. Status does not transfer or inherit through
citation, grouping, or linking.

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Scope partition](#scope-partition--core-vs-exploratory-appendix) ·
[Claim (exact wording)](#claim-exact-wording) ·
[Key numbers](#key-numbers) · [Figures](#figures) ·
[Methods in brief](#methods-in-brief) · [Limits](#limits) ·
[Data provenance](#data-provenance--aggregate-counts-only) ·
[Reproduce](#reproduce-one-command) ·
[AI-use disclosure](#ai-use-disclosure) · [License](#license) ·
[How to cite](#how-to-cite)

## Plain-language summary

Gu et al. (*Nature Medicine*, 2026) tested large frontier models on medical
benchmarks, including Gu et al.'s deposited 1,314-item JAMA Clinical Challenge subset in presented order (not the full JAMA archive) (four options,
A–D) and 947 NEJM Image Challenge questions (five options, A–E). Their open
Zenodo deposit removes the copyrighted question and option text but keeps
each question's correct-answer letter. Counting those letters — aggregate
counts only; no answer key is redistributed here — gives three findings:

1. **(Core) The JAMA correct answers lean hard toward "C".** A 156 (11.9%),
   B 396 (30.1%), **C 496 (37.7%)**, D 266 (20.2%). A strategy that always
   answers "C" and reads nothing scores 37.7%, which is 12.7 percentage
   points above the 25% uniform-guessing level. The skew is broad but not
   uniform across specialties: in the ten field strata with n ≥ 47, the C
   share ranges from 25.4% (Diagnostic Test Interpretation, where B is the
   modal letter) to 47.9% (Surgery); C is the sole modal letter in seven
   strata and tied-modal in one. Removing any single field leaves always-C
   between 36.8% and 38.5%.
2. **(Core) The NEJM set in the same paper is balanced.** A 199, B 194,
   C 172, D 194, E 188 (n = 947) — statistically consistent with uniform
   (p = 0.68); the best constant answer scores 21.0% against 20% chance.
   So the two benchmarks do not share a practical "chance level": comparing
   raw accuracies across them, or JAMA text-only accuracy against a 25%
   chance line, understates what a position-preferring model can gain
   without reading the question.
3. **(Core) No deposit file is identifiable as model output.** Of its 118 files,
   none is identifiable as a result/output/prediction/response file and there is no
   `result/` directory. The deposited notebooks scan result directories on
   the authors' local machines and embed aggregate run accuracies (80 JAMA
   and 90 NEJM run-level values), but the headline accuracies cannot be
   recomputed per item or per run from the deposit alone. The
   question/option redaction is disclosed and copyright-driven; the missing
   model outputs are a separate reproducibility gap.

This is a property of the benchmark as constructed. It is **not** proof that
any tested model exploited the prior, and not an estimate of how much any
headline accuracy is inflated — that would require the models' per-item
answers, which are not in the deposit. Chen et al.'s shuffle experiments on this JAMA dataset bound realized position inflation as small in tested models (accuracy changes −1.44/−0.65/+0.01 pp across three models), so the prior's existence does not imply large realized inflation. Position bias in multiple-choice
evaluation is well known in general; what appears unreported is this exact
instance, its contrast with the balanced NEJM set in the same paper, and the
deposit audit.

**Words used below:** *position prior* — how often each letter is the
correct answer before you read the question. *Content-blind selector* — a
rule that picks letters without reading the question. *Deposit* — the open
Zenodo archive accompanying the paper.

## Scope partition — core vs exploratory appendix

- **Core:** JAMA/NEJM overall distributions, field strata with n ≥ 47,
  leave-one-field-out range, deposit file census, notebook-reference audit,
  content-blind selector arithmetic.
- **Exploratory appendix (never headline without the tag):** question-type
  strata (GPT-4o labels in the deposit; type is near-deterministic by field,
  so not independent evidence), NEJM era / relevant-context subsets, tiny
  field strata (n ≤ 5), illustrative selector shares. Unlisted = appendix.

## Claim (exact wording)

In the Gu et al. (*Nat Med* 2026) open deposit (Zenodo record 20047324,
v1.0.0), the JAMA Clinical Challenge correct-answer distribution over
n = 1,314 items is A 156 (11.9%), B 396 (30.1%), C 496 (37.7%, Wilson 95%
CI 35.2–40.4%), D 266 (20.2%) — chi-square vs uniform 201.8, df 3,
p ≈ 1.8×10⁻⁴³ — so an always-C content-blind selector scores 37.7% vs 25%
uniform guessing. The NEJM Image Challenge distribution over n = 947 items
is A 199, B 194, C 172, D 194, E 188 — chi-square 2.3, df 4, p = 0.68 —
consistent with uniform. The 118-file deposit contains zero model-output
files; its notebooks reference 80 JAMA and 90 NEJM local result files that
are not deposited, so headline accuracies are transcribed aggregates, not
recomputable from the deposit alone. No claim is made that any model
exploited the JAMA prior.

## Key numbers

Every number below is in `results/results.json` / `results/aggregate_counts.csv`.

| Benchmark | n | A | B | C | D | E | Best constant | Uniform | χ² (df) | p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| JAMA | 1,314 | 156 (11.9%) | 396 (30.1%) | **496 (37.7%)** | 266 (20.2%) | — | 37.7% (C) | 25% | 201.8 (3) | 1.8×10⁻⁴³ |
| NEJM | 947 | 199 (21.0%) | 194 (20.5%) | 172 (18.2%) | 194 (20.5%) | 188 (19.9%) | 21.0% (A) | 20% | 2.3 (4) | 0.68 |

JAMA by field (deposited field labels; C% is the C share, not the modal
share — they differ where B is modal):

| Field stratum | n | A | B | C | D | C% | Modal |
|---|---:|---:|---:|---:|---:|---:|---|
| Ophthalmology Clinical Challenge | 362 | 34 | 109 | 143 | 76 | 39.5 | C |
| Clinical Challenge | 215 | 25 | 70 | 83 | 37 | 38.6 | C |
| Dermatology Clinicopathological Challenge | 162 | 22 | 55 | 55 | 30 | 34.0 | B=C |
| JAMA Clinical Challenge | 143 | 26 | 33 | 52 | 32 | 36.4 | C |
| Surgery Clinical Challenge | 117 | 8 | 30 | 56 | 23 | 47.9 | C |
| Oncology Clinical Challenge | 72 | 9 | 26 | 22 | 15 | 30.6 | B |
| Diagnostic Test Interpretation | 71 | 14 | 24 | 18 | 15 | 25.4 | B |
| Cardiology Clinical Challenge | 66 | 5 | 21 | 26 | 14 | 39.4 | C |
| Pediatrics Clinical Challenge | 50 | 5 | 18 | 19 | 8 | 38.0 | C |
| Neurology Clinical Challenge | 47 | 5 | 9 | 20 | 13 | 42.6 | C |
| Three tiny strata (n = 5, 3, 1) | 9 | — | — | — | — | — | appendix |

Content-blind selector expected accuracy on JAMA: uniform 25.0%, always-C
37.7%, always-A 11.9%, pick-C-40%-rest-equal 27.6%. Position-balanced
reweight factors: A ×2.11, B ×0.83, C ×0.66, D ×1.24 (NEJM: 0.95–1.10).
Prior-matched random guessing: JAMA 28.8%, NEJM 20.1%. Effective options
(entropy): JAMA 3.69 of 4, NEJM 4.99 of 5.

Deposit audit: 149 zip entries / 118 files (py 41, sh 26, json 19, md 10,
jpg 9, ipynb 7, txt 3, other 3); zero filenames containing
result/output/prediction/response/accuracy/summary/analysis_result; no
`result/` directory; 19 JSONs are benchmark inputs/variants/samples.
Embedded notebook aggregates: JAMA 80 run accuracies, median 77.1%, range
43.0–87.6%; NEJM 90, median 66.5%, range 32.1–82.3% — always-C sits far
below headline scores, so this is a baseline/comparability correction, not
an explanation of model performance.

## Figures

![Two bar charts of correct-answer letter share with Wilson 95% confidence
intervals and a dashed uniform line. Left, JAMA n=1,314: A 11.9%, B 30.1%,
C 37.7%, D 20.2% against a 25% uniform line (core). Right, NEJM n=947:
A 21.0%, B 20.5%, C 18.2%, D 20.5%, E 19.9% against a 20% uniform line
(core).](figures/fig1_answer_position_300dpi.png)

Figure 1 (core). Correct-answer position in the two benchmarks. Data:
`results/figure_data.csv`. PDF: `figures/fig1_answer_position_300dpi.pdf`.

## Methods in brief

Fresh download of the open deposit (hashes in `DATA_PROVENANCE.md`);
aggregate counting of the deposited correct-answer letter per benchmark,
field, and (appendix) type/era/context; Wilson intervals; chi-square vs
uniform; leave-one-field-out; exhaustive filename/extension/directory
census of all 118 files; notebook embedded-output parsing for referenced
result filenames and run accuracies; text search of deposited code for
option shuffling (zero `shuffle` hits; the JAMA prompt builder emits fixed
"A. opa B. opb C. opc D. opd" order, so `answer_idx` is the presented
position). No per-item key, question, option, or link is written by the
analysis or shipped in this package.

## Limits

- Benchmark property only: without per-item model outputs, exploitation and
  accuracy inflation are untestable from the deposit — the same gap that
  powers finding 3 caps finding 1.
- Cross-benchmark comparison is confounded (4 vs 5 options, text+image case
  mix); the claim is about chance baselines, not difficulty.
- The skew may be inherited from the journal archive / earlier JAMA dataset
  (Chen et al.) rather than introduced by Gu et al.; JAMA year is not in the
  deposit, so no year stratification.
- "NEJM balanced" is a full-set statement: the relevant_context=no subset
  (n = 258, p = 0.036) and the 197-item stress subset are appendix wrinkles,
  not a JAMA-like prior.
- Generic position/selection bias is established literature (Zheng et al.
  2024; Pezeshkpour & Hruschka 2024); novelty here is the exact instance +
  contrast + deposit audit, stated as "appears unreported as of 2026-12-30".
- Whether notebook aggregates satisfy the paper's data-availability promise
  ("minimum dataset to interpret, verify and extend") is a judgment call;
  this record states the file facts, not misconduct.

## Data provenance — aggregate counts only

See `DATA_PROVENANCE.md`. Primary sources: Gu et al.,
https://doi.org/10.1038/s41591-026-04501-8 ; deposit concept
https://doi.org/10.5281/zenodo.20047288 , v1.0.0 record
https://doi.org/10.5281/zenodo.20047324 . JAMA/NEJM content remains under
its publishers' copyright; the deposit's MIT license covers code, not
benchmark datasets. This package ships aggregate counts only.

## Reproduce (one command)

```sh
bash reproduce.sh
```

Downloads the deposit to scratch outside the package tree
(`${OPENBIOLOGY_SCRATCH:-~/.cache/openbiology}`), verifies byte count and
MD5/SHA256, asserts every headline count, and regenerates `results/` and
`figures/`. Exit 0 with `REPRODUCE_STATUS=FULL` only on full regeneration;
any assertion failure exits non-zero. Figure PDFs embed creation dates and
are not byte-identical across runs; all numbers are.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil, 2026-12-30). Preliminary, not peer-reviewed; independent checking is
welcomed and should precede citation. An independent rerun (fresh deposit
download, hash verification, full census, field-table correction) was
performed 2026-12-30 and is recorded in `CHANGELOG.md`; it covers the core
claim. Responsibility for the work is Tanmay Patil's.

## License

Code: MIT (`LICENSE-MIT`). Notes, figures, and derived aggregates:
CC BY 4.0 (`LICENSE-CC-BY-4.0`). Third-party benchmark content is not
relicensed and remains under its publishers' terms; none is redistributed
here.

## How to cite

Patil, T. (2026). *Always answering "C" scores 37.7% on the JAMA benchmark
in Gu et al. — NEJM is balanced, and no deposit file is identifiable as model output.*
Biology Research Records, Preliminary record, 2026-12-30. Cite with the
Preliminary label; status does not transfer through citation.

Sources: Gu Y. et al. *Nat Med* 2026,
https://doi.org/10.1038/s41591-026-04501-8 · Deposit
https://doi.org/10.5281/zenodo.20047288 ·
Zheng C. et al. ICLR 2024, https://arxiv.org/abs/2309.03882 ·
Pezeshkpour P., Hruschka E. NAACL 2024, https://arxiv.org/abs/2308.11483 ·
Chen H. et al. 2024, https://arxiv.org/html/2402.18060v1
