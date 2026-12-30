# MedQA (USMLE) answer-key imbalance: the last option is correct least often

**Status: Preliminary** — exploratory research record, **not peer
reviewed**. Census pulled 2026-12-30. Numbers may change as checking
continues; verify with the reproduction command below before citing.

Produced with substantial AI assistance (see
[AI disclosure](#ai-disclosure)).
**Aggregates only:** this record contains counts and percentages. It
redistributes **no benchmark questions** and no question text.

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Key numbers](#key-numbers) · [Figure](#figure) ·
[What this means in practice](#what-this-means-in-practice) ·
[Why the deficit exists](#why-the-deficit-exists-the-5-option-source) ·
[Other MedQA variants](#other-medqa-variants) ·
[Claim and non-claims](#claim-and-non-claims) ·
[Words used](#words-used) · [Reproduce](#reproduce-one-command) ·
[Sources, public links, and licenses](#sources-public-links-and-licenses) ·
[AI disclosure](#ai-disclosure) · [How to cite](#how-to-cite)

## Plain-language summary

MedQA is a public set of medical multiple-choice questions, widely used
as a scoreboard ("benchmark") for medical AI. Its USMLE part — questions
in the style of the United States medical licensing exam — has a test
set of 1,273 questions, each with four options labelled A, B, C, D.

The correct answers are **not spread evenly** across the four positions:

- **A is correct 27.7% of the time.**
- **D is correct only 20.8% of the time.**
- An even spread would be 25% each.

So a system that always answers "A" scores 27.7% — 2.7 percentage
points above the 25% expected from uniform random guessing — with no
medical knowledge at all. Always answering "D" scores 20.8%, which is
4.2 points *below* uniform guessing. A is the post-hoc maximum letter
on this fixed key (C is nearly as high); uniform random guessing still
expects exactly 25%, and even a strongly A-leaning guesser
(40/20/20/20 letter shares) gains only +0.55 points.

This is not only true of the test set. The training set (D = 23.4%) and
the development set (D = 21.5%) show the same last-position deficit.
Across all 12,723 USMLE questions, the key is A 25.7% / B 25.8% /
C 25.6% / D 23.0%.

The deficit is inherited in the released files. MedQA originally had
**five** options, where the last option, E, was correct only 17.7% of
the time instead of an even 20%. In the released 4-option files, one
wrong option was deleted while keeping the order, which maps the E
deficit into D. This sits oddly with Jin et al.'s stated procedure —
they say option order was shuffled before deletion, which would have
uniformized the key — an unresolved provenance discrepancy detailed
below; the census itself is verified against the canonical release.

The practical effect on strong models is small — an illustrative
ceiling well under half a point at 85% knowledge, with sign depending
on the model's own letter preferences (see
[What this means in practice](#what-this-means-in-practice)). No model
was evaluated here and no published MedQA score is shown to be wrong
or inflated by any specific amount. But the effective baseline on
this test depends on *which* positions a system prefers, and a single
fixed option order mixes key placement with knowledge for weaker or
uncertain systems. Averaging over multiple shuffled option orders
(as in Medprompt's answer-choice shuffled ensembling) removes the
key-position component; a single shuffle only uniformizes it in
expectation.

## Key numbers

USMLE 4-option answer-key census. A "split" is one part of the dataset:
*train* (used to train models), *dev* (development, used for tuning),
and *test* (the scored set). *Pooled* means all three combined.

| Split | Questions (n) | A | B | C | D |
|---|---:|---:|---:|---:|---:|
| Train | 10,178 | 25.4% | 26.1% | 25.1% | 23.4% |
| Dev | 1,272 | 25.9% | 24.8% | 27.7% | 21.5% |
| **Test** | **1,273** | **27.7%** | **24.3%** | **27.2%** | **20.8%** |
| Pooled | 12,723 | 25.7% | 25.8% | 25.6% | 23.0% |

Test-set counts: A 353, B 309, C 346, D 265 (total 1,273).
95% confidence intervals (Wilson): A 25.3–30.3%, D 18.7–23.1%. The
counts themselves are an exact census of the released files, with no
sampling uncertainty; intervals and p-values below address only a
hypothetical even-spread process, assume independent keys, and are
anti-conservative if keys cluster by source. A's interval barely
excludes 25% and would not under a Bonferroni-4 adjustment; D's would.

Statistical tests against an even spread (chi-square test; see
[Words used](#words-used)):

| Split | Chi-square (df = 3) | p-value |
|---|---:|---:|
| Train | 15.64 | 0.0013 |
| Dev | 10.19 | 0.017 |
| Test | 15.39 | 0.0015 |
| Pooled | 28.16 | 0.0000034 |

The test split is also more skewed than train+dev combined
(heterogeneity chi-square = 7.81, p = 0.050) — borderline, so treat
"worst in the test split" as descriptive, not firmly established.

Source verification: counts were verified directly against the
canonical release — `data_clean.zip` (131,741,885 bytes) from the
Google Drive link in the original repository
([github.com/jind11/MedQA](https://github.com/jind11/MedQA); Drive file
`1ImYUSLk9JbgHXOemfvyiDiirluZHPeQw`), pulled 2026-12-30 — by an
independent recount of the US 4-option and 5-option files. All counts
match the Hugging Face mirrors
([GBaker/MedQA-USMLE-4-options](https://huggingface.co/datasets/GBaker/MedQA-USMLE-4-options),
[bigbio/med_qa, en-4options config](https://huggingface.co/datasets/bigbio/med_qa),
and [openlifescienceai/medqa](https://huggingface.co/datasets/openlifescienceai/medqa))
exactly; the GBaker train/test files are byte-identical to the
canonical files. The Drive release is unversioned; file name, byte
size, and Drive ID pin the version. The USMLE test split is the
pre-eminent scored split and is treated here as the primary endpoint.

Full counts for every variant and split are in
[`aggregates.csv`](aggregates.csv) (also
[`results/aggregates.csv`](results/aggregates.csv)); derived
quantities are in [`results/summary.json`](results/summary.json) and
[`results/key_numbers.csv`](results/key_numbers.csv).

## Figure

![Grouped bar chart of correct-answer shares by option position in the
MedQA USMLE 4-option set. Test split (1,273 questions): A 27.7%,
B 24.3%, C 27.2%, D 20.8%. All splits pooled (12,723 questions):
A 25.7%, B 25.8%, C 25.6%, D 23.0%. A dashed line marks 25%, the share
expected if correct answers were spread evenly. D is below the line in
both series; A and C are above it in the test split.](figures/fig1.png)

*Figure 1. Share of questions whose correct answer sits at each option
position. Dashed line = 25% (even spread). The last position, D, is
correct least often in both the test split and all splits pooled.
Regenerate an SVG version from the CSVs with
`python3 code/make_figure.py`.*

**Text version of the figure** (same numbers, for screen readers and
small screens):

| Series | A | B | C | D |
|---|---:|---:|---:|---:|
| Test split (n = 1,273) | 27.7% | 24.3% | 27.2% | 20.8% |
| All splits pooled (n = 12,723) | 25.7% | 25.8% | 25.6% | 23.0% |
| Even spread (reference) | 25.0% | 25.0% | 25.0% | 25.0% |

## What this means in practice

Fixed-letter baselines on the test split (score with no knowledge):

| Strategy | Score | vs. blind guessing (25%) |
|---|---:|---:|
| Always A | 27.7% | +2.7 points |
| Always C | 27.2% | +2.2 points |
| Always B | 24.3% | −0.7 points |
| Always D | 20.8% | −4.2 points |

As an illustrative bound only: a hypothetical system that knows a
fraction *k* of the answers perfectly and guesses "A" on the rest
gains (1 − *k*) × 2.7 points over a balanced key — +2.7 points if it
knows nothing, +1.4 at *k* = 0.5, +0.4 at *k* = 0.85. Real systems
do not guess a fixed letter, a model scoring 85% does not "know 85%",
and the sign of any real effect depends on the model's own letter
preferences on its uncertain items (a D-leaning system loses). So the
imbalance matters most when comparing weak systems, measuring
"chance" performance, or interpreting small score gaps — not as an
explanation of strong models' scores, none of which is shown wrong
or inflated by any specific amount here.

Secondary, descriptive only: always picking the longest option scores
27.3% on the test split (ties split evenly, "tie-credit"). This record
makes no claim about why.

## Why the deficit exists: the 5-option source

The original MedQA USMLE set has five options (A–E). Its pooled key
(n = 12,723) is A 20.1% / B 21.5% / C 20.3% / D 20.3% / **E 17.7%**,
against an even spread of 20% each (chi-square = 48.8, df = 4,
p = 6.5 × 10⁻¹⁰). In the test split, E is correct only 15.9% of the
time (202 of 1,273).

Matching questions between the released 5-option and 4-option files
(duplicate-aware matching; option-text subsequence verified for all
12,723 USMLE items) shows the conversion deletes exactly one wrong
option and preserves order: an answer at A stays at A, and an answer
at E always moves to D. So the E deficit is carried into D by
construction in the released files. If the deleted wrong option were
chosen uniformly at random, the predicted test key would be A 26.9% /
B 26.2% / C 25.8% / D 21.2% vs the actual A 27.7% / B 24.3% /
C 27.2% / D 20.8%: deletion explains about 92% of the D deficit but
not the full pattern (B is predicted above an even spread yet actual
B is below it; residuals A +0.8, B −2.0, C +1.4, D −0.3 points).

**Provenance discrepancy.** Jin et al. state that they shuffled the
order of answer options and randomly deleted one wrong option. A
uniform shuffle would destroy the E-to-D inheritance and uniformize
the 4-option key in expectation. The released canonical files instead
show order-preserving deletion. Either the shuffle was not applied to
the released order, was applied before the 5-option release, or was
non-uniform/constrained (for example, shuffling only distractors).
This record does not assert which; it censuses the released files as
verified above. Imbalance *despite* a claimed shuffle is part of the
finding, and the mechanism wording here is tied to the released
files, not to the paper's stated procedure.

## Other MedQA variants

Pooled keys for the non-USMLE variants (same census):

- Mainland-China 4-option (n = 34,251): A 22.8% / B 26.3% / C 26.9% /
  D 24.0%. Its 5-option source has E = 18.5%.
- Taiwan 4-option (n = 14,123): A 21.6% / B 25.8% / C 27.5% / D 25.0%.

Across all 15 variant-by-split keys, 14 reject an even spread at
p < 0.05, and the USMLE test result survives Bonferroni correction
across those 15 (adjusted p = 0.023). That family is correlated and
post-hoc (the 4- and 5-option versions are the same questions
transformed), so 14/15 is not 15 independent confirmations; it is
reported descriptively, with the USMLE test split as the a-priori
primary endpoint. The pattern is not a universal last-position
deficit: A is the *least* common key in the mainland-China and Taiwan
4-option sets and Taiwan D = 25.0% is balanced. The last-position
story is USMLE-specific. Within USMLE, the D deficit appears in both
step 1 (test D = 21.8%, n = 679) and step 2&3 (test D = 19.7%,
n = 594) subgroups; train step 2&3 alone is compatible with an even
spread (D = 24.0%, p = 0.41).

## Claim and non-claims

**Claim:** the exact key-position census above, its pattern across
splits and variants, and the deletion-transform mechanism that carries
the 5-option E deficit into the 4-option D position.

**Non-claims:**

- No model was evaluated here.
- No published MedQA score is shown to be wrong.
- That language models themselves have position bias is prior
  literature (Zheng et al. 2024; Gupta & Chong 2024 on MedQA), not a
  finding of this record.
- Answer-key skew in MedQA was previously reported in a 500-item
  5-option sample (ReasonLab 2026: A 22.0 / B 20.6 / C 23.2 / D 18.8 /
  E 15.4%), the train-split distribution was already in public, and
  model position bias is prior literature. Exam-key non-uniformity is
  a known phenomenon; the contribution here is the exact,
  split-resolved census and the released-file mechanism. We found no
  prior exact USMLE 4-option test-split census (search 2026-12-30) —
  an absence-of-evidence statement, not a priority claim.
- Non-uniformity is not fraud and not benchmark invalidity: per Jin
  et al.'s collection description the questions came from
  exam-preparation/board-exam sources, and the released key was not
  balanced by construction. This is a dataset artifact affecting
  single-fixed-order score comparability.

## Words used

- **Benchmark** — a standard test set used to score and compare systems.
- **Split** — one part of a dataset: train (for training), dev
  (development, for tuning), test (the scored set).
- **Pooled** — all splits combined into one count.
- **Answer key** — the list of correct options, one per question.
- **pp / points** — percentage points: the arithmetic difference
  between two percentages (27.7% vs 25% is +2.7 points).
- **Chi-square test** — a standard test of whether observed counts
  differ from an expected pattern (here, an even spread) more than
  chance would produce. **df** = degrees of freedom (options − 1).
- **p-value** — if the key really were evenly spread, the probability
  of seeing a skew at least this large by chance. Smaller = stronger
  evidence against an even spread. p = 0.0015 means about 15 in 10,000.
- **95% confidence interval (Wilson)** — a range that plausibly
  contains the true share, allowing for sampling noise.
- **Bonferroni correction** — a conservative adjustment when running
  many tests at once, so that one "significant" result is not just the
  luckiest of many tries.
- **Heterogeneity test** — checks whether two groups (here, test vs
  train+dev) have genuinely different key distributions.
- **Harness** — the software that runs a model on a benchmark and
  scores it.
- **Tie-credit** — when several options tie (e.g. for longest), credit
  is split evenly among them instead of picking one arbitrarily.

## Reproduce (one command)

```bash
bash reproduce.sh
```

Requirements: Python 3 (standard library only — nothing to install)
and an internet connection. `reproduce.sh` runs
`python3 code/reproduce.py --out results`, which pulls public rows
from the
[Hugging Face datasets-server API](https://huggingface.co/docs/datasets-server)
(about 1,330 pages, roughly 5 minutes), counts correct-answer
positions in memory, and writes aggregate CSVs and `summary.json`
into `results/`, overwriting the copies there. Running it is subject
to the source datasets' terms. **No question text is written to
disk** — only aggregate counts. The committed `summary.json` train
transition matrix is duplicate-aware (A→A 2031, D→C 1494, no D→A or
E→C cells); the script's question-hash matching now pairs duplicates
by answer text to match.

Expected output includes this line (the headline test row):

```text
bigbio_en4     test       n=  1273 A=27.73 B=24.27 C=27.18 D=20.82  chi2=15.393 p=0.00151
```

To regenerate an SVG figure from the CSVs (also standard library
only): `python3 code/make_figure.py` (writes `figures/fig1.svg`).

Files in this record are listed in [`ALLOWLIST.md`](ALLOWLIST.md);
headline aggregates are in [`aggregates.csv`](aggregates.csv) and
[`results/key_numbers.csv`](results/key_numbers.csv), full
machine-readable aggregates in
[`results/summary.json`](results/summary.json), provenance in
[`DATA_PROVENANCE.md`](DATA_PROVENANCE.md), and disclosure in
[`AI_DISCLOSURE.md`](AI_DISCLOSURE.md).

## Sources, public links, and licenses

**Original dataset:**

- Jin et al. 2020, "What Disease does this Patient Have?"
  ([arXiv:2009.13081](https://arxiv.org/abs/2009.13081); journal
  version *Applied Sciences* 2021, 11, 6421); original repository:
  [github.com/jind11/MedQA](https://github.com/jind11/MedQA). Its MIT
  license covers the code, not the questions. Data are distributed
  via the Drive link in that README (canonical `data_clean.zip`,
  131,741,885 bytes, Drive file `1ImYUSLk9JbgHXOemfvyiDiirluZHPeQw`,
  verified 2026-12-30). Per Jin et al., the questions were compiled
  from exam-preparation/board-exam sources; underlying rights belong
  to those sources.

**Public mirrors counted here** (Hugging Face):

- [GBaker/MedQA-USMLE-4-options](https://huggingface.co/datasets/GBaker/MedQA-USMLE-4-options)
  — dataset card states CC BY 4.0; a mirror card cannot license the
  underlying third-party questions, and this record does not claim
  the questions are CC BY.
- [bigbio/med_qa](https://huggingface.co/datasets/bigbio/med_qa)
  — license listed as unknown on the card.
- [openlifescienceai/medqa](https://huggingface.co/datasets/openlifescienceai/medqa)
  — no license stated.

Because the underlying question rights are unclear, this record
redistributes **no questions, options, or per-item keys** — only
aggregate counts, percentages, the figure, and scripts that fetch the
public data themselves (subject to the sources' terms).

**Prior art cited:** ReasonLab ([arXiv:2607.14109](https://arxiv.org/abs/2607.14109),
Table 6); Gupta & Chong 2024 (SIIM); Zheng et al.
([arXiv:2309.03882](https://arxiv.org/abs/2309.03882)); Med-PaLM 2,
*Nature Medicine* 2025
([doi:10.1038/s41591-024-03423-7](https://doi.org/10.1038/s41591-024-03423-7)).

**License of this record:** code (`code/reproduce.py`,
`code/make_figure.py`) under the MIT License
([`LICENSE-MIT`](LICENSE-MIT)); written text, figure, and aggregate
data under CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)).
Third-party source data are not covered by these licenses and remain
under their own terms; they are not relicensed here.

## Gates owed before Settled

Human second coding / external review; resolution of the
shuffle-provenance discrepancy with the dataset authors (nobody has
been contacted); checking Jin et al. Appendix Table A.2 dev
percentages against this census; a later-vintage rerun if the
canonical Drive file changes. Preliminary/Settled are internal house
labels; Settled would still not be peer review.

## AI disclosure

This record was produced with substantial AI assistance (Muse
agents directed by Tanmay Patil) as part of an autonomous research
hunt on 2026-12-30. Before publication it passed separate AI-agent
checks within the same programme — independent fresh-download rerun,
canonical-source recount, claims/novelty audit, falsification/screen,
and a binding attacker review — which are not external peer review
and not human review. Status is **Preliminary** and the record is
**not peer reviewed**. Verify with the reproduction command before
citing. See [`AI_DISCLOSURE.md`](AI_DISCLOSURE.md).

## How to cite

> MedQA (USMLE) answer-key imbalance: the last option is correct least
> often. Preliminary research record, census pulled 2026-12-30.
> Aggregates only; no benchmark questions redistributed. Status:
> Preliminary, not peer reviewed — quote the status with the numbers.
