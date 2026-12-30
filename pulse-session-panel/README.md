# Pulse is higher in attended afternoon/evening exam sessions — a methods panel (NHANES 2011–2018)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — digital research record, December 29, 2026.
Not peer-reviewed. Not clinical guidance. **Methods-panel
grade, not a standalone diagnosis claim:** this record quantifies how much
the *session* at which an adult attended the NHANES examination shifts
measured pulse and the share crossing round-number pulse thresholds, so
that pulse/tachycardia analyses can adjust or stratify by session. Crossing
90 or 100 bpm at one examination visit is a threshold label, not a
diagnosis, and a diurnal rise in resting heart rate is known physiology —
the contribution here is nationally representative measurement-bias
quantification, not new biology.

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.
Session family: this panel is omitted from the bundle
[`../draw-time-labels/`](../draw-time-labels/) by scope, not because it
was null; falsification panel
[`../session-falsification-nulls/`](../session-falsification-nulls/)
carries the selection language ("no material selection detected
in-cohort," never "selection excluded") — cite it alongside this record
when selection is at issue.

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Headline results](#headline-results) · [Robustness](#robustness) ·
[Anthropometry: killed, reported as a bounded null](#anthropometry-killed-reported-as-a-bounded-null) ·
[Limits and selection, stated softly](#limits-and-selection-stated-softly) ·
[Reproduce (one command)](#reproduce-one-command) · [Files](#files) ·
[How to cite](#how-to-cite) · [License](#license) ·
[AI-use disclosure](#ai-use-disclosure)

## Plain-language summary

In NHANES, adults attend a morning, afternoon, or evening exam session.
People who attended later in the day had a faster pulse: about **1.9 beats per
minute higher** in attended afternoon/evening sessions than in attended morning sessions,
after accounting for age, sex, race/ethnicity, and survey cycle. Because
the whole distribution shifts, more afternoon/evening attendees cross
round-number cutoffs: **7.0%** of morning attendees had a pulse of at
least 90 bpm, versus **9.4%** in the afternoon and **10.9%** in the
evening. The pattern appeared in every survey cycle and remained among
people who had fasted at least 8 hours. Body weight, BMI, and waist size,
by contrast, showed no detectable session difference. Practical point: if
you compare pulse — or the share above a pulse cutoff — across groups or
years without accounting for examination session, part of what you see may
just be the clock.

![Two bar charts. Left: weighted mean pulse rises from 71.3 bpm in attended morning sessions to 73.0 bpm in afternoon and 73.9 bpm in attended evening sessions (attended, not assigned). Right: the weighted share with pulse at least 90 bpm rises from 7.0% (morning) to 9.4% (afternoon) to 10.9% (evening), and the share at least 100 bpm rises from 1.6% to 2.4% to 2.6%.](figures/fig1_pulse_by_session.png)

*Figure 1. Weighted mean pulse by attended session (71.3 bpm morning,
73.0 afternoon, 73.9 evening) and share at or above 90 bpm
(7.0% / 9.4% / 10.9%) and 100 bpm (1.6% / 2.4% / 2.6%).*

**Words used below:** *Session* — the morning/afternoon/evening exam
session a person actually attended (not assigned). *NHANES* — the
National Health and Nutrition Examination Survey. *bpm* — beats per
minute. *Tachycardia* — a fast pulse; here only round-number
cutoffs (90/100 bpm) are counted, as labels, not diagnoses.
*BMI* — body mass index, a weight-for-height measure. *pp* —
percentage points. *Adjusted* — after statistical adjustment for
age, sex, race/ethnicity, and survey cycle. *Diurnal* — varying
over the course of the day.

## Headline results

Non-pregnant adults ≥20 with a recorded attended session, NHANES
2011–2018, n=21,399 (morning 10,329 / afternoon 7,952 / evening 3,118);
pulse available for n=20,592. Survey-weighted; adjusted for age + age²,
sex, race/ethnicity, cycle; Taylor-linearized SEs (cycle-nested
strata/PSU, MEC weight/4). Threshold contrasts are adjusted prevalence
differences (percentage points, pp) from a linear-probability model.

| Measure | Pulse, bpm | Pulse ≥90 bpm | Pulse ≥100 bpm |
|---|---|---|---|
| Morning | 71.3 | 7.0% | 1.6% |
| Afternoon | 73.0 | 9.4% | 2.4% |
| Evening | 73.9 | 10.9% | 2.6% |
| Adj. PM−AM [95% CI] (p) | **+1.88 [+1.46, +2.30]** (p = 1.1e-12) | **+2.76 pp [+1.79, +3.73]** (p = 3.4e-7) | **+0.86 pp [+0.29, +1.43]** (p = 0.0035) |

Afternoon vs morning: pulse +1.77 bpm, ≥90 +2.44 pp, ≥100 +0.83 pp.
Evening vs morning: pulse +2.12 bpm, ≥90 +3.50 pp, ≥100 +0.92 pp
(`results/table2_adjusted_contrasts.csv`). The shift is whole-distribution,
not just the tail (unweighted median 70→72→72 bpm; 90th percentile
86→88→90).

## Robustness

- **Every cycle positive** (adj. PM−AM pulse): 2011–12 +1.52, 2013–14
  +1.33, 2015–16 +1.14, 2017–18 +3.53 bpm. The larger 2017–18 estimate is
  unexplained heterogeneity (pulse remained palpated 30 s ×2 in that cycle;
  the oscillometric substudy was a separate file), but the effect does not
  depend on it: pooled 2011–16 alone is +1.32 bpm [+0.85, +1.79],
  ≥90 +2.06 pp, ≥100 +0.79 pp.
- **Persists among ≥8 h fasters:** +2.29 bpm [+1.33, +3.24], n=10,290 —
  not purely a fasting artifact. Caution: afternoon/evening attendees who
  fasted ≥8 h are an unusual selected subset (940 afternoon, 178 evening,
  vs 9,511 morning), so this is a sensitivity check, not a clean contrast.
- Sex: men +2.69 bpm, women +1.12 bpm (both p≤1.3e-4). Split-half:
  2011–14 +1.42, 2015–18 +2.32 bpm.
- Pre-stated kill floors (pulse ≥1.0 bpm, thresholds ≥0.5 pp, no split-half
  sign flip) were written before data download and are met; see
  `PRESTATED_CRITERIA.md`.

## Anthropometry: killed, reported as a bounded null

Weight, BMI, waist, sagittal abdominal diameter, waist-to-height ratio,
obesity (BMI ≥30), and high-waist labels show **no detectable PM−AM
difference** and are killed as session candidates (adj. weight +0.01 kg
[−0.95, +0.98]; BMI +0.08 [−0.26, +0.43]; waist +0.07 cm [−0.78, +0.91];
obesity +1.00 pp [−1.16, +3.16], sign-flipping across split halves;
`results/table4_anthropometry_nulls.csv`). Honest bounds: the CIs do not
exclude a sub-kg meal/fluid effect — absence of evidence at the ≥1 kg
scale, not proof of zero — but session mix is unlikely to materially bias
NHANES obesity/waist prevalence comparisons within those bounds. Height is
−0.24 cm PM−AM (p=0.050, CI touches 0): weak, textbook disc compression,
not a standalone candidate. Body temperature is unavailable in modern
NHANES (no such variable in the 2011–18 files) and is not proxied.

> **Bad-control warning — never claim the fasting-adjusted anthropometry
> numbers.** Adjusting for fasting hours flips weight to +1.25 kg, BMI to
> +0.53, waist to +1.09 cm, and obesity to +3.67 pp, with a *positive*
> fasting coefficient (+0.17 kg per fasting hour) — opposite the meal-mass
> mechanism. Fasting duration is a session mediator and a selection
> collider (median fast 11.8 h morning vs 3.5 h afternoon/evening), so
> conditioning on it manufactures the effect. Those models are retained in
> `results/` only as a cautionary exhibit, labelled `DO_NOT_CLAIM`.

## Limits and selection, stated softly

- **Attended ≠ assigned.** NHANES assigned morning vs afternoon/evening;
  afternoon-vs-evening was partly chosen and rescheduling was possible, so
  AM-vs-PM is a diluted quasi-intention-to-treat contrast and
  afternoon-vs-evening is observational.
- Evening attendees are much younger (weighted mean age 43.7 vs 48.5
  morning, 49.2 afternoon); models adjust for age, and race/ethnicity
  shares are balanced across sessions. In the wider set of session
  records, negative-control checks found **no material selection
  detected in-cohort** — selection is *not* claimed to be excluded.
- Unmeasured: time since waking, caffeine/activity before the examination,
  beta-blocker and other medication timing, sleep/shift work. The likely
  mechanism mix is circadian sympathetic rise plus daytime
  activity/food/caffeine; this record does not separate them.
- Novelty ceiling: diurnal resting-heart-rate variation is established
  (e.g. lowest 03:00–07:00 in wearable data; Speed et al., "Measure by
  measure: Resting heart rate across the 24-hour cycle", *PLOS Digit
  Health* 2023;2:e0000236, doi:10.1371/journal.pdig.0000236,
  https://journals.plos.org/digitalhealth/article?id=10.1371/journal.pdig.0000236);
  prior NHANES pulse work adjusted for examination time without headlining
  a session effect (Casagrande et al., "The Association Between Heart
  Rate and Glycemic Status in the National Health and Nutrition
  Examination Surveys", 2020,
  https://pmc.ncbi.nlm.nih.gov/articles/PMC7049265/).
  No claim of first discovery is made.

## Reproduce (one command)

```bash
./reproduce.sh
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

You need Python 3 and an internet connection; no other setup. The script
first checks for the pinned Python package versions in
`requirements.txt` (`numpy`, `pandas`, and `scipy` match the versions
that produced the committed results; `matplotlib` is pinned to 3.8.4
instead of the 3.6.3 used for the committed figure, because 3.6.3 has
no Python 3.12 wheel — it only draws the figure and does not affect any
number; clean install verified in a fresh virtual environment on
Python 3.12.3 only, December 29, 2026 — other Python versions are
untested for this record, though the script's fresh-install gate
accepts Python 3.9–3.12, where the pins have wheels, and refuses
3.13+ for a fresh install) and installs them if they
are missing — into a `.venv` in scratch automatically on systems that
refuse system-wide installs. It then runs `code/download_nhanes.py`
(fetches the 16 public-use NHANES files + codebooks from CDC/NCHS into
scratch outside the package) and `code/analysis.py`, which rewrites
`results/*.csv`, `results/summary.json`, and
`figures/fig1_pulse_by_session.png` and prints the headline table.

### Data provenance

Public-use NHANES files, CDC/NCHS, per cycle G=2011–12, H=2013–14,
I=2015–16, J=2017–18: `DEMO` (demographics/weights/design), `BPX`
(pulse `BPXPLS`), `BMX` (body measures), `FASTQX` (session `PHDSESN`,
fasting hours). URL pattern:
`https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{start_year}/DataFiles/{FILE}_{suffix}.xpt`
(e.g. https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/FASTQX_J.htm
for the session variable codebook). Raw data are **not** redistributed in
this package; only aggregate results are included. Note for replicators:
SAS transport files encode 0 as ~5e-79, so categorical variables must be
rounded before forming the PM indicator.

## Files

- `code/download_nhanes.py`, `code/analysis.py` — full pipeline.
- `results/table1_pulse_by_session.csv` — weighted means + adj. PM−AM.
- `results/table2_adjusted_contrasts.csv` — PM/afternoon/evening contrasts.
- `results/table3_per_cycle_and_sensitivities.csv` — per-cycle, split-half,
  sex, ≥8 h-faster pulse estimates.
- `results/table4_anthropometry_nulls.csv` — killed anthropometry panel
  with the `DO_NOT_CLAIM` fasting-adjusted column.
- `results/summary.json` — all aggregate models (incl. cautionary exhibit).
- `figures/fig1_pulse_by_session.png` — figure above (alt text inline).
- `PRESTATED_CRITERIA.md` — predictions and kill floors, pre-data.
- [`CHANGELOG.md`](CHANGELOG.md) — recorded independent rerun and
  claims audit (separate team within the same AI-assisted programme,
  not external peer review; numeric-exact at stated rounding, not
  byte-identical — see the byte-stability note there). Status remains
  Preliminary; no promotion is logged.

## How to cite

This is a preliminary, non-peer-reviewed research record. If you use
these results, cite the record and its status, e.g.:

> Patil T. Pulse is higher in attended afternoon/evening exam sessions — a methods panel (NHANES 2011–2018). Preliminary research record (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil),
> December 29, 2026. Analysis code and aggregate results in this
> repository; source data: NHANES 2011-2018 public-use files (CDC/NCHS).

Please also cite the source data above, and carry the preliminary
status and the limitations stated in this record with any reuse.

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

## License

© 2026 Tanmay Patil. Code is MIT-licensed ([`LICENSE-MIT`](LICENSE-MIT));
written notes, figures, and derived aggregate results are CC BY 4.0
([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)). Source NHANES data remain
under CDC/NCHS terms and are not relicensed here.

## AI-use disclosure

This record was produced with substantial AI assistance (Muse agents directed by
Tanmay Patil, December 29, 2026): the agents designed and ran the analysis
pipeline, drafted this record, and packaged it. All numbers are reproducible
from the public NHANES files with the one command above. This record is
Preliminary and has not been peer-reviewed. An independent rerun and claims
audit by a separate team within the same AI-assisted programme (not external
peer review) are recorded in [`CHANGELOG.md`](CHANGELOG.md); external
independent checking is still welcomed and should precede any citation or
clinical use. Not medical advice. Responsibility
for the work is Tanmay Patil's.

---

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#plain-language-summary)
