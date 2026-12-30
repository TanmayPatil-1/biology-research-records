# Crossover retest capture in NHANES audiometry: only 55.7% of reconstructed triggers have a released retest — and substituting them moves prevalence by ≤0.14 pp (Preliminary, wounded)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary, wounded** — research record / working
analysis, December 30, 2026. Not peer-reviewed. Not clinical
guidance. "Wounded" means: the capture gap is real in the
released files, but its consequence for headline prevalence is
below the pre-stated 1 pp materiality bar. Quote the capture
rate only together with the substitution impact.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This
record makes no first, discovery, or priority claim. Status does not
transfer or inherit through citation, grouping, or linking. Settled
is an internal reproducibility/claims status, not peer review.

**Plain summary:** NHANES audiometry protocol says that when one
ear hears much worse than the other (≥25 dB asymmetry at
500/1000 Hz, ≥40 dB at higher frequencies), the poorer ear is
retested with insert earphones. Reconstructing those triggers
from the released primary thresholds across 9 cycles, only
**55.7%** of 3,456 trigger ear-frequencies (61.1% in complete
exams) have a released crossover retest value. Capture is
person-level all-or-none: whole persons' retests are absent.
**Inseparable qualifier:** substituting the captured retests
moves better-ear hearing-loss prevalence by about −0.004 pp
and worse-ear/asymmetry measures by at most ~0.14 pp. This is
a released-file completeness record, not a prevalence-error
record. Cause — not done, not released, or overwritten — is
inseparable in public data; nothing here implies error or
misconduct by NCHS or analysts.

**Contents:** [In plain language](#in-plain-language) ·
[Claim](#claim) · [Headline results](#headline-results) ·
[Supporting checks](#supporting-checks) ·
[Context appendix](#context-appendix-1-khz-repeat-below-materiality) ·
[Methods](#methods) · [Limitations](#limitations) ·
[Prior work](#prior-work) · [Reproduction](#reproduction) ·
[Files in this package](#files-in-this-package) ·
[AI-use disclosure](#ai-use-disclosure) ·
[How to cite](#how-to-cite) · [License](#license)

## In plain language

NHANES contains two different audiometry repeats. The universal
one repeats the 1 kHz threshold in every ear (context appendix
below; its classification impact is <1 pp). The sparse one is
the crossover retest: insert-earphone retesting of the poorer
ear when asymmetry crosses protocol thresholds. Analyses that
assume the crossover correction is available wherever protocol
required it cannot be carried out as specified for ~44% of
reconstructed triggers in the released data.

![Preliminary bar chart. Horizontal axis: NHANES cycle, 1999-2000
to 2017-2020 pre-pandemic, nine cycles. Vertical axis: percent
of reconstructed crossover triggers with a released retest value.
Bars range from 40 percent in 2007-08 (adolescents only, 80
triggers) to 69 percent in 2001-02; every cycle is below 70
percent. A dashed line marks the pooled 55.7 percent. Substituting
captured retests moves prevalence by at most about 0.14
percentage points.](figures/fig1_capture_by_cycle.png)

*Figure 1 (Preliminary, wounded). Capture by cycle. Counts are
in [`results/capture_by_cycle.csv`](results/capture_by_cycle.csv).*

## Claim

Across 9 NHANES cycles (1999–00, 2001–02, 2003–04, 2005–06,
2007–08, 2009–10, 2011–12, 2015–16, 2017–Mar2020pre;
2017–18 excluded as a subset of the pre-pandemic file),
55.7% of reconstructed crossover triggers have a released
retest value (61.1% in complete exams), capture is
person-level all-or-none, and substitution impact is ≤0.14 pp.
Analysts using worse-ear or asymmetry measures, or assuming
complete protocol correction, should state which released
values they used; prevalence analysts should not expect the
gap to move their headline.

## Headline results

Counts are unweighted trigger ear-frequencies/persons (capture
is a file-completeness quantity); substitution shifts are
survey-weighted with Taylor SEs. Full table:
[`results/headline.csv`](results/headline.csv).

Table 1. Capture and substitution impact (pooled 9 cycles).

| Measure | Result |
|---|---|
| Reconstructed triggers | 3,456 ear-frequencies / 1,616 persons |
| Released retest present | 1,925 (55.7%) |
| Capture, complete exams | 61.1% (1,794/2,937) |
| Trigger persons with no capture | 625/1,616 (38.7%); any capture 991, all captured 942 |
| Retests without reconstructed trigger | 19/1,944 (1.0%) |
| Substitution: better-ear PTA4 ≥20 dB | −0.004 pp |
| Substitution: worse-ear PTA4 >25 dB | −0.14 pp |
| Substitution: 1 kHz asymmetry ≥15 dB | −0.06 pp |

PTA4 is the pure-tone average over 500/1000/2000/4000 Hz.
Exact person-level any/all/none counts, per-frequency and
per-excess capture, and sensitivities are in
`results/headline.csv`.

## Supporting checks

- **Trigger reconstruction validates.** Protocol text states
  the ≥25/≥40 dB asymmetry rule; only 1.0% of released
  retests occur without a reconstructed trigger, so the
  reconstruction is not over-generating. Strict-> threshold
  sensitivity: 53.5% capture. Including 666 "no response"
  primaries in the denominator lowers capture further.
- **Not an edge artifact.** Capture is flat across
  excess-over-threshold bins and 52–58% at every frequency.
- **Person-level all-or-none.** Among trigger persons, 38.7% have zero captured retests, while 942 of the 991
  persons with any capture have all of theirs — whole persons' crossover
  retests are absent, which rules out frequency-level
  misreconstruction and partial-release stories. Complete
  exams still capture only 61.1%, so exam time alone does
  not explain it.
- **Every cycle below 70%** (40.0% in adolescent-only
  2007–08, n=80 triggers, to 69.0% in 2001–02).

## Context appendix: 1 kHz repeat (below materiality)

The universal 1 kHz second reading averages −0.418 dB
(SE 0.022, n=24,156) below the first, negative in all 9
cycles — tiny against the 5 dB step size. Better-ear PTA4
≥20 dB prevalence moves 15.10% → 14.79% (−0.30 pp, ages
20–69) and 77.07% → 76.36% (−0.71 pp, ages 70+) using the
second reading: below the pre-stated 1 pp materiality bar,
~2% of labels. Unlike `single-reading-abi` (42.9% of flagged
change category), this repeat does not materially reclassify
prevalence; it is included only so analysts choosing first vs
second vs mean vs ≥10 dB-exclusion know the size of the
choice. Protocol rejects audiograms with >10 dB discrepancy
(literature often excludes ≥10 dB); >10 dB occurs in 0.01%
of ears, consistent with repeat-until-accepted editing.
Mechanism (learning vs editing) is inseparable. Pooled
estimates are synthetic across rotating age modules;
cycle-by-cycle values are in `results/headline.csv`.

## Methods

Public CDC NHANES AUX + DEMO files for the 9 cycles above.
Thresholds cleaned to −10…120 dB (666/888 codes dropped,
except the stated sensitivity). Triggers reconstructed from
released primaries assuming protocol thresholds applied to
released values — if primaries were edited in release,
reconstruction could be biased; the 1.0% non-triggered-retest
rate bounds that concern. Independent rerun from fresh
downloads reproduced capture, person counts, and context
numbers exactly. Adversarial review aborted the original
two-headline framing and required this capture-only form.

## Limitations

Below-materiality consequence (≤0.14 pp substitution) is the
wound and travels with every quote. Cause of the capture gap
inseparable. Pooled quantities mix rotating age-eligibility
modules. Novelty search-bounded: no published AUXR
capture-completeness audit was located; the variables are in
active use in recent literature. No priority claim.

## Prior work

- CDC AUX documentation — 1 kHz twice per ear, >10 dB
  rejection, crossover triggers and insert earphones.
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/AUX_J.htm
- Schlauch & Carney 2011/2012 — retest-averaging reduces
  false-positive notches (generic retest-label effect is
  published). https://pubmed.ncbi.nlm.nih.gov/20844255/
- Su et al. — standard ≥10 dB exclusion practice in
  prevalence analyses.
  https://jamanetwork.com/journals/jamaotolaryngology/fullarticle/2643552

## Reproduction

```bash
bash reproduce.sh
```

Downloads public CDC XPTs to scratch outside the package,
recomputes results and figure, asserts 3,456 triggers /
55.7% capture, prints `REPRODUCE_STATUS=MATCH`. Data: CDC
NHANES public files, https://wwwn.cdc.gov/nchs/nhanes/ .

## Files in this package

- `README.md` — this record.
- `code/analysis.py` — download + analysis + figure.
- `results/headline.csv`, `results/capture_by_cycle.csv`,
  `results/results.json` — aggregates and source hashes.
  No participant rows.
- `figures/fig1_capture_by_cycle.png` — Figure 1.
- `reproduce.sh`, `requirements.txt`, `CHANGELOG.md`,
  `LICENSE-MIT`, `LICENSE-CC-BY-4.0`.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed
by Tanmay Patil), including independent rerun, claims audit,
and adversarial review by separate agents in the same
programme. "Independent" means separate audit team within the
programme, not external peer review.

## How to cite

> Patil, T. (2026). Crossover retest capture in NHANES
> audiometry: only 55.7% of reconstructed triggers have a
> released retest — and substituting them moves prevalence
> by ≤0.14 pp (Preliminary, wounded) [Preliminary, not
> peer-reviewed; produced with substantial AI assistance
> (Muse agents directed by Tanmay Patil); licenses: code
> MIT, written notes/figures/derived aggregate results/data
> CC BY 4.0] (`audiometry-retest-capture/`). Biology Research
> Records, GitHub repository
> https://github.com/TanmayPatil-1/biology-research-records
> (cite the commit you read). December 30, 2026.

## License

Code: [MIT](LICENSE-MIT). Written notes, figures, and derived
aggregate results: [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under CDC/NHANES terms and are not relicensed here.
