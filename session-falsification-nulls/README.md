# What did *not* move: falsification and nulls for the attended exam-session records (NHANES)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Settled** — digital research record, December 29, 2026.
Not peer-reviewed. Not clinical guidance. This is the honesty
anchor for the sibling session records linked at the end: it
reports the controls that were supposed to stay flat, including
the one cell that failed its pre-stated bound. Corrections and
reproduction / claims-audit evidence are recorded in
[`CHANGELOG.md`](CHANGELOG.md) and in the rerun notes below,
never silently overwritten.

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.

**Contents:** [Plain-language summary: why nulls matter](#plain-language-summary-why-nulls-matter) ·
[The failing cell, printed in full](#the-failing-cell-printed-in-full) ·
[Key numbers (results at a glance)](#key-numbers-results-at-a-glance) ·
[The discriminant nulls: PHQ-9 and calcium](#the-discriminant-nulls-phq-9-and-calcium) ·
[Balance: who actually attended](#balance-who-actually-attended) ·
[What this record does and does not license](#what-this-record-does-and-does-not-license) ·
[Cross-links: the session records this panel anchors](#cross-links-the-session-records-this-panel-anchors) ·
[Data source and reproduce it](#data-source-and-reproduce-it) ·
[AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) ·
[License](#license)

## Plain-language summary: why nulls matter

Sibling records report that several lab/screening **labels**
(share of people crossing a fixed cutoff) differ by whether
people attended a morning, afternoon, or evening exam session
in [NHANES](https://wwwn.cdc.gov/nchs/NHANES/continuousnhanes/overviewlab.aspx?BeginYear=2011),
a large U.S. health survey. The obvious objection:
people were not randomly *kept* in their assigned session —
switching was allowed — so maybe evening attendees are simply
different people, and every label difference is just who showed up.

This record tests that objection directly. It looks at measures
that **should not move with the clock** — trait-like quantities
such as HbA1c (a 2–3-month average of blood sugar), anti-TPO
antibodies (a thyroid-autoimmunity trait), sodium, red-cell size
(MCV), and adult height — plus a depression questionnaire
(PHQ-9) and a calcium label. Before running anything, we wrote
down how big a session difference would count as "material"
(the bounds in [`PRESTATE.md`](PRESTATE.md)). If these controls
moved as much as the headline labels, the headline claims would
inherit a selection explanation.

**What we found, honestly:**

- Most controls were flat: HbA1c, sodium, and MCV **passed** their
  pre-stated equivalence bounds; height **behaves** (adjusted
  evening −0.14 cm [−0.53, 0.25], p = .47) — not an equivalence
  pass.
- Two binary labels (HbA1c ≥ 6.5%, Na < 135) were
  **inconclusive**: point estimates inside the bound, but
  confidence intervals too wide to prove equivalence.
- **One cell failed strictly**: anti-TPO positivity among evening
  attendees vs morning attendees (adjusted −2.28 pp, adjusted n = 8,491, exceeding its
  ±2.0 pp bound; below, printed verbatim). Decomposing it shows it is
  one survey cycle with a small evening-attendee cell, not a general
  evening-attendee pattern — but the failure is real under the rules we
  set in advance, and it is printed here rather than hidden.
- Evening attendees **are** younger (standardized difference
  −0.27), so selection on observables exists for evening
  contrasts and is adjusted for in every sibling claim.
  Afternoon attendees look like morning attendees on everything
  measured (|SMD| ≤ 0.045).

The wording to use in all sibling records is therefore:

> **"No material selection detected in-cohort"** — never
> "selection excluded."

**Results at a glance** (adjusted attended-evening attendees − morning
attendees; full table
with afternoon contrasts, bounds, and intervals under
[Key numbers](#key-numbers-results-at-a-glance) below):

| Control | Adj. evening attendees − morning attendees | Verdict |
|---|---|---|
| HbA1c mean | −0.016 [−.056, .023], p=.42 | **PASS** |
| Sodium mean | −0.23 [−0.37, −0.08], p=.002 | **PASS** (sub-bound shift) |
| MCV mean | −0.46 [−0.72, −0.20], p=.001 | **PASS** |
| Height (positive control) | −0.14 [−0.53, 0.25], p=.47 | Behaves |
| PHQ-9 ≥ 10 | +0.12 pp [−1.37, 1.62], p=.88 | Clean null |
| Albumin-corrected calcium | +0.003 [−.012, .019], p=.66 | Clean falsification (evening) |
| HbA1c ≥ 6.5% / Na < 135 labels | −0.06 pp / +0.53 pp | Inconclusive (intervals too wide) |
| Anti-TPO > 9 IU/mL (attended sessions) | **−2.28 pp, p = .040** (adjusted n = 8,491) | **MATERIAL — exceeds ±2.0 pp bound** (decomposition below) |

Label-level equivalence is unproven, attended session is not
assigned session, and no within-person causal effect is
estimated anywhere in these records.

**Words used below:** *Session* — the morning/afternoon/evening exam
session a person actually attended (not assigned; switching was
allowed). *Draw time* — the time of day blood was drawn. *NHANES* —
the National Health and Nutrition Examination Survey. *Null* — a
measure that shows no meaningful session difference. *Falsification
control* — a measure that should stay flat if the headline pattern
is real; if it moved too, the headline would be suspect.
*Equivalence bound* — a limit, written down in advance, for how big
a difference still counts as "flat." *Inconclusive* — the estimate
is inside the bound but too imprecise to prove flatness. *HbA1c* —
a 2–3-month average of blood sugar. *Anti-TPO* — thyroid
antibodies. *MCV* — average red-blood-cell size. *PHQ-9* — a
depression questionnaire. *pp* — percentage points. *SMD*
(standardized difference) — group difference scaled so sizes are
comparable; near 0 means the groups look alike. *Selection* — the
possibility that session groups differ because different kinds of
people attend, not because of the clock.

## The failing cell, printed in full

Under the rule set before the analysis — a falsification
failure must be printed, with its decomposition, in any
external version — this attended-session cell (evening attendees
vs morning attendees) appears here in full:

> **Anti-TPO > 9 IU/mL: adj eve −2.28 pp (adjusted n = 8,491), p = .040, exceeds
> ±2.0 pp bound; decomposition 2007–08 −0.44, 2009–10
> −10.04 pp (20 eve events), 2011–12 +0.21; direction opposite
> TSH rebound.**

(ASCII copy: `adj eve -2.28pp (adjusted n=8,491) p=.040 exceeds ±2.0 bound;
decomposition 2007-08 -0.44, 2009-10 -10.04pp (20 eve events),
2011-12 +0.21; direction opposite TSH rebound.`)

Reading: pooled 2007–12, adjusted anti-TPO positivity among
evening attendees was 2.28 percentage points (adjusted
n = 8,491) below morning attendees — outside the ±2.0 pp
bound set in advance, so the strict verdict is a **material failure**.
But per cycle it is −0.44 / **−10.04** / +0.21 pp: the entire
signal is 2009–10, where the evening-attendee cell had only 20
events among 290 measured (raw 16.2% / 11.9% / 5.4% morning/
afternoon/evening attendees that cycle, vs ~11–13% in every other
cycle×attended-session cell). That pattern fits one noisy
cycle×attended-session cell (assay or subsampling artifact, or
chance), not a general evening-attendee selection gradient. Two further facts bound the damage:

- The **afternoon-attendee** contrast behind the TSH headline is
  −1.30 pp (p = .23), inside the bound and not significant.
- A TPO *deficit* among evening attendees predicts **lower**
  subclinical hypothyroidism among evening attendees — the opposite
  of the evening-attendee TSH rebound — so this cell cannot explain the rebound. And the
  only TPO cycle overlapping the 2011–18 evening-attendee claims
  (2011–12) is null (+0.21 pp).

No session claim is overturned by this battery; all of them
inherit the softened language above. Any version hiding this
cell would break the rule set in advance; printing it
satisfies that rule.

## Key numbers (results at a glance)

Settled (see banner above), including the one cell that failed
its pre-stated bound, printed in full in the section above: anti-TPO
positivity among evening attendees vs morning attendees (adjusted
−2.28 pp, p = .040, adjusted n = 8,491, exceeding the ±2.0 pp bound). The wording this panel licenses is "no material
selection detected in-cohort" — never "selection excluded";
label-level equivalence is unproven, and attended session is not
assigned session.

Adults ≥ 20, nonpregnant, attended session (morning/afternoon/
evening). Cohort A: NHANES 2011–18, n = 21,399 (the evening
claims' cohort). Cohort B: 2007–12, n = 16,903 (anti-TPO,
measured in a subsample: n = 8,613; adjusted model n = 8,491). Adjusted = age + age², sex,
race/ethnicity, cycle, BMI; survey-weighted, PSU-clustered SEs.
**PASS** = whole 95% CI inside the pre-stated bound on all three
contrasts; **Inconclusive** = estimate inside, CI not
contained; **MATERIAL** = |estimate| beyond the bound. †PHQ-9 row only: age ≥ 18
(not ≥ 20), adjusted for age, sex, race/ethnicity, education,
income-to-poverty ratio, and cycle (its origin specification; see
below). Calcium uses the standard cohort/adjustment above.

On a phone, this table scrolls sideways; read each control together with its bound and verdict.

| Control (bound) | Morning / afternoon / evening attendees | Adj. afternoon attendees − morning attendees | Adj. evening attendees − morning attendees | Verdict |
|---|---|---|---|---|
| HbA1c mean, % (±0.10) | 5.679 / 5.674 / 5.598 | −0.017 [−.052, .018], p=.35 | −0.016 [−.056, .023], p=.42 | **PASS** |
| HbA1c ≥ 6.5% label (±1.0 pp) | 9.55 / 9.32 / 8.05% | −0.61 pp, p=.30 | −0.06 pp [−1.40, 1.27], p=.92 | Inconclusive |
| Anti-TPO > 9 IU/mL (±2.0 pp; attended sessions) | 12.80 / 11.36 / 9.86% | −1.30 pp, p=.23 | **−2.28 pp [−4.45, −.11], p=.040** (adjusted n = 8,491) | **MATERIAL (eve)** |
| log10 anti-TPO titer (±0.10; attended sessions) | .055 / .027 / .008 | −0.025 | −0.038 [−.095, .018] | PASS (secondary) |
| Sodium mean, mmol/L (±0.5) | 139.49 / 139.38 / 139.24 | −0.16, p=.014 | −0.23 [−0.37, −0.08], p=.002 | **PASS** (sub-bound shift) |
| Na < 135 label (±1.0 pp) | 2.02 / 2.48 / 2.24% | +0.49 pp, p=.10 | +0.53 pp [−0.35, 1.42], p=.24 | Inconclusive |
| Na > 145 label (±0.5 pp) | 0.80 / 0.72 / 0.59% | −0.10 pp | −0.12 pp [−0.48, 0.25] | **PASS** |
| MCV mean, fL (±1.0) | 89.67 / 89.44 / 88.85 | −0.24, p=.027 | −0.46 [−0.72, −0.20], p=.001 | **PASS** (extra) |
| Height, cm — positive control | 168.47 / 167.68 / 169.10 | −0.29, p=.061 | −0.14 [−0.53, 0.25], p=.47 | Behaves (see below) |
| PHQ-9 ≥ 10 (2011–18, adj. n=18,570)† | 7.97 / 8.49 / 7.80% | **+0.36 pp [−0.64, 1.36], p=.48** | +0.12 pp [−1.37, 1.62], p=.88 | Clean null |
| Calcium label (2011–18, adj. n=19,775) | total Ca 9.331/9.417/9.412 mg/dL | total +0.085; corrected +0.050 (p<.001) | total +0.085; **corrected +0.003 [−.012, .019], p=.66** | Clean falsification (evening); small afternoon residual |

![Two panels. A: adjusted attended-evening-minus-morning attendee contrast per falsification control as fraction of its pre-stated bound, 95% confidence intervals; most controls inside bounds, binary labels wide intervals; anti-TPO positivity (adjusted -2.28 percentage points, adjusted n=8,491, vs +/-2.0 percentage-point bound) is the one material failure. B: anti-TPO failure by survey cycle, driven by 2009-2010 (-10.04 percentage points); 2007-2008 and 2011-2012 near zero.](figures/fig1_falsification_nulls.png)

*Figure 1. A: adjusted attended-evening-attendee−morning-attendee contrast
for each control
as a fraction of its pre-stated bound (shaded = inside bound;
whiskers = 95% CI; blue = PASS, orange = inconclusive, red =
material fail). Note the binary labels' wide intervals — that
width is the remaining uncertainty. B: the anti-TPO failure
(adjusted −2.28 pp, adjusted n = 8,491, vs ±2.0 pp bound) decomposed by cycle; only
2009–10 (20 events among evening attendees) is outside the bound.*

Machine-readable tables: [`results/falsification.csv`](results/falsification.csv)
(all contrasts, unadjusted and adjusted),
[`results/nulls_panel.csv`](results/nulls_panel.csv) (this table
plus PHQ-9/calcium/balance),
[`results/tpo_decomposition.csv`](results/tpo_decomposition.csv),
[`results/balance.csv`](results/balance.csv),
[`results/phq_calcium.csv`](results/phq_calcium.csv) (PHQ-9 and
calcium, all contrasts). No participant-level
data are included anywhere in this package.

## The discriminant nulls: PHQ-9 and calcium

- **PHQ-9 ≥ 10** (depression questionnaire, 2011–18, age ≥ 18,
  complete PHQ-9; adjusted n = 18,570): adjusted afternoon
  **+0.36 pp [−0.64, 1.36] (p = .48)**, evening +0.12 pp
  [−1.37, 1.62] (p = .88); total score flat (3.09/3.11/3.04;
  adj. afternoon +0.03, p = .75; evening +0.02, p = .84),
  item-level flat including fatigue (DPQ040 adj. +0.002/+0.002)
  and concentration (DPQ070 +0.003/+0.022) items. Adjustment here
  is the origin pass's set — age, sex, race/ethnicity, education,
  income-to-poverty ratio, cycle — not this package's BMI set, and
  its education coding puts missing education (including
  18–19-year-olds, who are not asked) in the reference category.
  Re-run under this package's standard spec (age ≥ 20, nonpregnant,
  BMI adjustment, adj. n = 18,998) the null is unchanged:
  PHQ-9 ≥ 10 afternoon +0.43 pp (p = .42), evening −0.34 pp
  (p = .67). A same-day questionnaire label does not swing with
  session — the session effects in sibling records are not
  "everything moves in the evening."
- **Calcium** (2011–18, standard cohort/adjustment, adj.
  n = 19,775): total calcium was higher in afternoon and evening
  (adjusted +0.085 mg/dL both; albumin itself +0.044 afternoon,
  +0.101 evening), which looked like a session effect — until
  albumin correction (corrected Ca = total + 0.8×(4.0 − albumin)):
  corrected calcium **evening** contrast **+0.003 [−.012, .019]
  (p = .66)**, corrected-Ca > 10.5 label evening +0.06 pp
  [−.09, .21] (p = .43). The evening total-Ca rise is
  albumin-mediated (hemoconcentration), so the evening calcium
  label is a clean falsification: the apparent signal dissolved
  under the right correction. Honesty note: the afternoon
  corrected contrast is not fully flat — +0.050 mg/dL
  [.037, .063] (p < .001), label +0.16 pp (p = .040) — a small
  residual the original transcription omitted. This is the
  discipline the headline labels were also subjected to.

## Balance: who actually attended

Cohort A (2011–18), survey-weighted: age **48.5 / 49.2 / 43.7
years** morning/afternoon/evening — evening attendees are about
4.8 years younger, **SMD −0.27** (cohort B: −0.24). Female share
50.9/53.1/48.8%, BMI 29.24/29.17/29.63, income-to-poverty ratio
2.95/3.00/3.06, race/ethnicity shares all |SMD| ≤ 0.03.
**Afternoon ≈ morning on every observable (|SMD| ≤ 0.045)**,
supporting the afternoon-vs-morning reading as close to the
assigned contrast; evening contrasts carry real composition
differences that adjustment must (and in sibling records does)
handle. Height shows the machinery working: unadjusted, evening
attendees are *taller* (+0.64 cm — younger composition); adjusted,
−0.14 cm, with the expected small attended-afternoon dip (−0.29 cm).
Likewise unadjusted HbA1c evening −0.081 (p < .001) and
HbA1c ≥ 6.5 −1.50 pp are fully erased by adjustment.

## What this record does and does not license

**Licensed:** trait-like controls are flat on means in the
evening claims' own cohort (HbA1c equivalent within ±0.06,
sodium/MCV sub-bound); afternoon attendees resemble morning
attendees; the one material failure is a single-cycle cell
outside the evening claims' data, in the direction opposite the
TSH rebound. Summary sentence: *no material selection detected
in-cohort.*

**Not licensed:**

- "Selection excluded" (in any wording). Binary-label CIs admit
  roughly ±1.4–3.4 pp of selection on label-type traits;
  label-level equivalence is **unproven**, and the anti-TPO
  attended-evening cell (adjusted −2.28 pp, adjusted n = 8,491, vs ±2.0 pp bound) is a
  standing strict failure, decomposed but not erased.
- Any causal claim. Attended ≠ assigned; morning sessions bundle
  overnight fasting; these are comparisons between different
  people, not within-person experiments.
- Treating small significant sub-bound shifts (sodium −0.23,
  MCV −0.46) as proof of selection or of physiology — either
  way they are bounded well below sibling claim sizes
  (K < 3.5 +3.64 pp, leukocytosis +5.35 pp, BP screening
  +6.49–6.67 pp, pulse ≥ 90 +2.76 pp).

**Caveats:** anti-TPO was measured in a subsample (~91% in
2007–08, ~30% in 2009–12); MEC weights were used rather than
subsample weights (subsample is random by design within cycle),
matching the adjustment set used in the sibling records. Lp(a) was pre-listed as a
candidate control but skipped — not in the already-downloaded
files. The decomposition and sensitivity checks (age spec,
no-BMI, +income, cutoffs >4/>9/>20) are post-hoc and labeled as
such in `code/02_sensitivity_tpo.py`; the bounds and decision
rule were
pre-stated in [`PRESTATE.md`](PRESTATE.md) before running.

## Cross-links: the session records this panel anchors

Every sibling record below carries this panel's language rule
and its remaining uncertainty. Cite this record alongside any of them
when selection is at issue. Status does not transfer or inherit
through these links; check each record's own status label in the
root index before quoting it (the bundle promotes last).

- [`../draw-time-labels/`](../draw-time-labels/) — bundle record:
  all session labels + nulls panel summary.
- [`../afternoon-tsh-nhanes/`](../afternoon-tsh-nhanes/) — TSH /
  subclinical hypothyroidism afternoon-attendee dip (afternoon-
  attendee anti-TPO contrast −1.30 pp ns is its relevant control;
  evening-attendee rebound direction is opposite the TPO cell).
- [`../iron-tsat-session/`](../iron-tsat-session/) — TSAT evening
  label, ferritin flat.
- [`../wbc-session-labels/`](../wbc-session-labels/) —
  leukocytosis/leukopenia both tails, 2011–18 (cohort A controls
  apply directly).
- [`../htn-session-screening/`](../htn-session-screening/) —
  single-visit BP ≥ 130/80 screening prevalence, 2011–18
  (cohort A controls apply directly).
- [`../pulse-session-panel/`](../pulse-session-panel/) — pulse
  rate and round-number cutoffs by session, 2011–18 (cohort A
  controls apply directly; family panel omitted from the bundle
  by scope).
- [`../evening-hypokalemia-session/`](../evening-hypokalemia-session/)
  — potassium (K < 3.5) label by attended session, 2011–18 with
  held-out replication (cohort A controls apply directly).

For the potassium record, cohort A controls (HbA1c/sodium/MCV
equivalence, evening-younger adjustment) are the relevant
falsification evidence for it. The calcium/PHQ-9 nulls above
come from the same 2011–18 labs/questionnaire passes.

## Data source and reproduce it

NHANES public-use data (CDC/NCHS). Raw participant-level data
are **not** included or redistributed. Start at the
[NHANES continuous survey overview and laboratory documentation](https://wwwn.cdc.gov/nchs/NHANES/continuousnhanes/overviewlab.aspx?BeginYear=2011);
public-use files are served from
`https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/`
(e.g. `.../Public/2011/DataFiles/GHB_G.xpt`).

One command, from this folder (needs Python 3 and an internet
connection; no other manual step):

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

That installs the Python requirements only if they are missing
(falling back to a `.venv` in scratch where system pip refuses),
downloads the public-use `.xpt` files from CDC/NCHS into scratch
outside the package (37 files, ~57 MB; files already in a kept
scratch are skipped), reruns
`01`–`04` and the figure script, and finishes with a self-check
of the regenerated anti-TPO cell against the committed record
(nonzero exit on mismatch). It regenerates
`results/falsification.csv`, `results/balance.csv`,
`results/tpo_decomposition.csv`, `results/phq_calcium.csv`,
`results/nulls_panel.csv`, `results/meta.json`, and
`figures/fig1_falsification_nulls.png`. The summary panel
(`results/nulls_panel.csv`) is generated by
`code/04_make_nulls_panel.py` from the other regenerated tables —
every number in it is script-produced, none transcribed by hand;
that script fails loudly if the source tables ever stop matching
the panel's verdict/reading wording. Downloaded `.xpt` files and local scratch (temp/cache files,
any `.venv`) live outside the package; never commit the raw data.

The equivalent manual steps, if you prefer them:

```bash
python3 -m venv .venv && . .venv/bin/activate   # PEP 668-safe; a bare pip install fails on externally-managed Pythons
pip install -r requirements.txt   # pinned versions
python3 code/download_data.py            # fetches .xpt files into scratch
python3 code/01_falsification_battery.py # -> results/falsification.csv + balance.csv + meta.json
python3 code/02_sensitivity_tpo.py       # post-hoc anti-TPO decomposition -> results/tpo_decomposition.csv
python3 code/03_phq_calcium.py           # PHQ-9 + calcium rows -> results/phq_calcium.csv
python3 code/04_make_nulls_panel.py      # summary panel from the tables above -> results/nulls_panel.csv
python3 code/make_figure.py              # Figure 1 from the aggregate CSVs
```

Verified end to end 2026-12-29 (internal clean-copy rerun, in its
original environment): `bash reproduce.sh` was run in a
clean copy of this package (no data files present), downloaded
all 37 public-use files from CDC/NCHS, and regenerated every
output above **byte-identical** to the committed files
(SHA-256 checked, figure included) *in that environment*, with the self-check printing
the failing attended-session cell verbatim (adjusted attended-evening
attendees −2.28 pp, adjusted n = 8,491, vs its ±2.0 pp bound) — adj eve −2.28pp (adjusted n=8,491), p=.040,
decomposition −0.44 / −10.04 / +0.21 — and the language rule:
"no material selection detected in-cohort", never "selection
excluded". A separate-team fresh-environment rerun later on
2026-12-29 (by a separate internal team; recorded in [`CHANGELOG.md`](CHANGELOG.md))
was numeric-exact rather than byte-identical — 4 of 7 outputs
byte-identical, two CSVs differing only at float-representation
level (max 1.2×10⁻¹¹), figure differing under a newer matplotlib —
with every headline value identical at printed precision.
`04` (added 2026-12-29) now generates
`results/nulls_panel.csv` from the regenerated tables, so no
number in the panel is transcribed by hand. The generated panel
matches the previously hand-maintained file except for three
last-digit rounding corrections, logged here rather than silently
overwritten: HbA1c ≥ 6.5% adjusted attended-evening −0.06 pp (was −0.07;
source −0.0648), anti-TPO afternoon-attendee CI lower bound −3.43 (was
−3.44; source −3.4349), and PHQ-9 ≥ 10 evening CI lower bound
−1.37 (was −1.38; source −1.3750) — each the direct rounding of
the script output. No verdict, bound, or reading changes. A full
cold `bash reproduce.sh` rerun after adding `04` (37 files
downloaded, exit 0; same internal environment) regenerated every
other output byte-identical in that environment and the panel
unchanged. Earlier the same day, the packaged `01`
script was
verified against the shipped `results/falsification.csv` (exact
match, max difference 0.0) and `02` reproduced
−0.44 / −10.04 / +0.21 pp. The PHQ-9
and calcium rows were originally summary-transcribed from sibling
labs/questionnaire passes; `03` (added 2026-12-29) now reproduces
them from the public-use files under their origin specifications,
and every transcribed value matches at printed precision
(PHQ-9 ≥ 10 +0.36/+0.12 pp, n = 18,570; total Ca 9.331/9.417/
9.412, adj. +0.085; corrected evening +0.003; label +0.06 pp).
Two transcription corrections from that rerun, logged here rather
than silently overwritten: (1) PHQ-9 did **not** use the same
adjustment set or age floor as the rest of this package (age ≥ 18;
education/income adjustment — see above); (2) the afternoon
corrected-calcium residual (+0.050 mg/dL, p < .001) was omitted
from the transcription and is now reported. No other numbers
changed.

Provenance: the falsification battery, its pre-stated bounds
([`PRESTATE.md`](PRESTATE.md)), and the PHQ-9/calcium nulls
were produced on December 29, 2026, as part of the session
records linked above. This package is the citable record of
that work.

## AI-use disclosure

This record — the underlying analyses, adversarial try-to-break reviews, this
write-up, and packaging this record — was produced with substantial AI
assistance (Muse agents directed by Tanmay Patil, December 29, 2026). All
numbers are outputs of the source analyses on the cited public-use data. This record is Settled (see CHANGELOG.md) and has not been peer-reviewed; independent checking is
welcomed and should precede any citation or clinical use. Responsibility for the
work is Tanmay Patil's.

## How to cite

> Patil, T. (2026). *What did not move: falsification and nulls
> for the attended exam-session records (NHANES).* Settled digital
> research record (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil), December 29, 2026. Biology Research Records,
> GitHub repository (`session-falsification-nulls/`). Source data:
> NHANES public-use files (CDC/NCHS), cycles as stated above. Cite
> the commit you read and the date you accessed it.

Please retain the "Settled" status, the attended-session
anti-TPO cell (adjusted −2.28 pp, adjusted n = 8,491, vs its ±2.0 pp bound) with its
decomposition, and the "no material selection detected
in-cohort" wording in any citation.

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

## License

Written notes, figures, and derived aggregate results in this
package are licensed under [CC BY 4.0](LICENSE-CC-BY-4.0).
Code is licensed under the [MIT License](LICENSE-MIT). NHANES
public-use data are not covered by either license, remain under
their own terms, and are not relicensed or redistributed here.

---

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#plain-language-summary-why-nulls-matter)
