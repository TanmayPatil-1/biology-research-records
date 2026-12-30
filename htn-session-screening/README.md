# Measured hypertension screening prevalence differs by attended exam session (NHANES)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Settled** — digital research record, December 29, 2026.
Not peer-reviewed. Not clinical guidance. Independent rerun and
claims-audit evidence and the promotion are recorded in [`CHANGELOG.md`](CHANGELOG.md).
The outcome is single-visit **screening prevalence** (measured blood
pressure ≥130/80 mmHg at one exam visit) — never a clinical diagnosis
claim, and not an explanation of published prevalence trends.

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.
Session family: bundle [`../draw-time-labels/`](../draw-time-labels/);
falsification panel [`../session-falsification-nulls/`](../session-falsification-nulls/)
carries the selection language ("no material selection detected
in-cohort," never "selection excluded") — cite it alongside this record
when selection is at issue. Cite this record, not the bundle, for its numbers.

**Contents:** [In plain language](#in-plain-language) ·
[Claim, and what is not claimed](#claim-and-what-is-not-claimed) ·
[Headline results](#headline-results) ·
[Held-out cycles and falsification checks (all adults)](#held-out-cycles-and-falsification-checks-all-adults) ·
[Prior work, and novelty stated narrowly](#prior-work-and-novelty-stated-narrowly) ·
[Methods](#methods) · [Data and provenance](#data-and-provenance) ·
[Limitations](#limitations) · [Reproduction](#reproduction) ·
[AI-use disclosure](#ai-use-disclosure) ·
[Repository layout](#repository-layout) · [How to cite](#how-to-cite) ·
[License](#license)

## In plain language

In a large U.S. health survey (NHANES), more people screened positive
for high blood pressure when they attended an **evening** exam
session than a **morning** one — including people who were not taking blood
pressure medication, so medication timing cannot explain it, and with
both kinds of blood-pressure device, so it is not a device artifact.
Among adults not taking blood pressure medication in 2011–2018,
29.4% screened positive in attended morning exams, 32.3% in attended afternoon exams,
and 33.8% in attended evening exams; after accounting for differences between
the groups (age, sex, race/ethnicity, survey cycle, body mass index),
the evening rate was **6.49 percentage points** higher than the
morning rate. A single visit's screening number is **not a
diagnosis** — diagnosis needs confirmation, usually with repeat or
out-of-office measurement. The point is comparability: surveys and
screening programs that examine people at different times of day may
report different screening rates for that reason alone, so session
mix should be standardized or reported when comparing prevalence.
The same pattern also appeared in earlier survey years that were
not used to find it (2007–2010, all adults: evening 12.95 percentage
points above morning after adjustment; see
[Held-out cycles](#held-out-cycles-and-falsification-checks-all-adults)).
That blood pressure varies by time of day was already known from
primary-care records (Thomas et al. 2008; see
[Prior work](#prior-work-and-novelty-stated-narrowly)) — the narrow
point here is the survey screening rate itself. One disclosed caveat:
in the later 2021–23 survey era, where afternoon and evening cannot
be separated, the screening-label gradient was smaller and not
statistically significant on its own (see below).

![Bar chart of single-visit measured blood pressure at or above 130/80 by attended exam session (not assigned), NHANES 2011–2018 mercury device. Adults not taking blood pressure medication: 29.4% morning, 32.3% afternoon, 33.8% evening. All adults: 35.9% morning, 39.0% afternoon, 38.9% evening. Whiskers show 95% confidence intervals.](figures/fig1_prevalence_by_session.png)

*Figure 1. Survey-weighted screening prevalence (measured BP ≥130/80
at one visit) by attended exam session, NHANES 2011–2018 (mercury
device). The same numbers are in the table below, so the figure is
not needed to read the result.*

| Exam session | People not taking BP medication (n with BP measured) | Screened positive (≥130/80 mmHg) | All adults screened positive (≥130/80 mmHg) |
|---|---|---|---|
| Morning | 7,011 | 29.42% | 35.87% |
| Afternoon | 5,320 | 32.28% | 38.99% |
| Evening | 2,359 | 33.84% | 38.94% |

*Percentages are survey-weighted (adjusted so the sample represents
the U.S. adult population); n is the actual number of people.
Adjusted differences vs morning are in [Headline results](#headline-results).*

**Public data:** NHANES public-use files from CDC/NCHS,
https://wwwn.cdc.gov/nchs/nhanes/ — raw participant-level data are
**not** redistributed here; [`download_data.py`](download_data.py)
fetches them from CDC (see [Data and provenance](#data-and-provenance)).
**Licenses:** code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures,
and derived aggregate results CC BY 4.0
([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)); source data remain under
their own terms.
**Reproduce (one command chain, from this folder):**

```bash
bash reproduce.sh
```

Raw downloads and trial/participant-level intermediates go to a scratch
directory **outside this package** — by default a fresh temporary
directory that `reproduce.sh` deletes when it finishes. Nothing raw is
written into the package folder; only aggregate `results/` and
`figures/` are written here. If your temp directory is small or full,
choose the scratch location yourself (a directory you set is kept after
the run, so downloads can be reused):

```bash
OPENBIOLOGY_SCRATCH=/path/with/room bash reproduce.sh
```

**Words used below:** *Session* — the morning/afternoon/evening exam
session a person actually attended (attended, not assigned).
*NHANES* — the National Health and Nutrition Examination Survey.
*Hypertension (HTN)* — high blood pressure. *SBP/DBP* —
systolic/diastolic blood pressure (the top/bottom numbers), in mmHg.
*pp* — percentage points (the arithmetic difference between two
percentages). *95% CI* — the range the true value plausibly lies in.
*NS* — not statistically significant. *Adjusted* — after statistical
adjustment for age, sex, race/ethnicity, survey cycle, and BMI.
*Mercury / oscillometric* — the two blood-pressure measurement
devices NHANES has used (a mercury column read by a clinician vs an
automated cuff device). *Untreated* — not currently taking prescribed
blood-pressure medication (definition in [Methods](#methods)).
*BMI* — body mass index. *MEC weight / PSU* — NHANES survey-design
terms (exam weights and clustered sampling units) used so percentages
represent the US population with honest uncertainty.

## Claim, and what is not claimed

**Claim (screening prevalence only).** In NHANES 2011–2018, among
adults not taking blood-pressure medication, single-visit measured
BP ≥130/80 (mercury device) was more common in attended evening than attended morning
exam sessions: 29.42% / 32.28% / 33.84% morning/afternoon/evening
(survey-weighted), adjusted attended-evening excess **+6.49 pp (95% CI 4.01 to
8.97, p = 2.9×10⁻⁷)**, afternoon +2.87 pp (0.80 to 4.95), positive in
**4 of 4 cycles**. The gradient is also present with the
oscillometric device in the same people (2017–18 paired substudy,
untreated evening **+6.77 pp**, 0.93 to 12.62, p = .023), so it is
not a mercury-device artifact, and it is present in untreated adults,
so medication timing cannot be its explanation.

**Not claimed:** that evening attendees have more diagnosed
hypertension (single-visit screening ≠ diagnosis; confirmation /
out-of-office measurement is required); that any session gives the
"correct" rate; that session mix explains published prevalence
trends (the session mix is broadly stable over time — the risk is
cross-survey/clinic comparability, not trend-driving); or that
selection into sessions has been excluded (see
[Limitations](#limitations) — the supported statement is that no
material selection was detected on the control traits checked in this
cohort, not that selection is excluded).

## Headline results

Adjusted differences are vs morning, from survey-weighted linear
models adjusting age + age², sex, race/ethnicity, cycle, and BMI,
with PSU-cluster sandwich standard errors (strata nested in cycle).
Full machine-readable output: [`results/htn_session_results.csv`](results/htn_session_results.csv)
and [`results/meta.json`](results/meta.json) (column definitions
and units in [`results/DATA-DICTIONARY.md`](results/DATA-DICTIONARY.md)), written by
`analysis/01_htn_session.py`. Every number below is in those files.

### Untreated adults, mercury device, 2011–2018 (headline)

15,308 untreated adults attended a session (7,294 morning / 5,556
afternoon / 2,458 evening); 14,690 had BP measured (table above);
the adjusted model uses 14,564 with complete covariates.

*(units: % for label rows, mmHg for mean rows; adjusted differences in pp or mmHg to match the row)*

**Levels, by session:**

| Outcome | Morning | Afternoon | Evening |
|---|---|---|---|
| Measured BP ≥130/80 mmHg (%) | 29.42% | 32.28% | 33.84% |
| Measured BP ≥140/90 mmHg (%) | 11.46% | 12.38% | 12.43% |
| Systolic BP, mean (mmHg) | 119.45 | 120.06 | 120.56 |
| Diastolic BP, mean (mmHg) | 70.66 | 71.36 | 72.89 |

**Adjusted differences vs morning:**

| Outcome | Adj. afternoon vs morning | Adj. evening vs morning |
|---|---|---|
| Measured BP ≥130/80 mmHg (%) | +2.87 pp [0.80, 4.95], p=.007 | **+6.49 pp [4.01, 8.97], p=2.9×10⁻⁷** |
| Measured BP ≥140/90 mmHg (%) | +0.68 pp [−0.62, 1.98], NS | +2.67 pp [0.59, 4.76], p=.012 |
| Systolic BP, mean (mmHg) | +0.49 mmHg [−0.20, 1.18], NS | +2.16 mmHg [1.16, 3.16], p=2.2×10⁻⁵ |
| Diastolic BP, mean (mmHg) | +0.85 mmHg [0.33, 1.37], p=.001 | +2.15 mmHg [1.61, 2.70], p=8×10⁻¹⁵ |

Per-cycle adjusted attended-evening excess (≥130/80, untreated): 2011–12
**+9.03 pp** [2.79, 15.26]; 2013–14 **+3.99** [−0.23, 8.20];
2015–16 **+9.80** [5.28, 14.33]; 2017–18 **+3.27** [−0.98, 7.52] —
positive in 4/4 cycles, weakest in 2017–18. The label excess is the
threshold consequence of a ~2 mmHg level shift in both pressures,
not a rounding artifact.

![Forest plot of adjusted attended-evening-attendee-versus-morning-attendee excess screening prevalence in percentage points for adults not taking blood pressure medication. Pooled 2011–2018 mercury: +6.49. By cycle: 2011–12 +9.03, 2013–14 +3.99, 2015–16 +9.80, 2017–18 mercury +3.27, 2017–18 oscillometric in the same people +6.77. Bottom row, 2021–23 oscillometric with afternoon and evening pooled versus morning: +1.44, confidence interval crossing zero. Whiskers show 95% confidence intervals.](figures/fig2_evening_excess_forest.png)

*Figure 2. Adjusted attended-evening-vs-morning excess (pp, 95% CI), untreated
adults, by cycle and device. The 2021–23 row is a different contrast
(afternoon+evening pooled vs morning — evening cannot be separated
in that era) and is attenuated; see below. All values are also in
the text and in `results/htn_session_results.csv`.*

### All adults, and treated adults (context, not the headline)

All adults 2011–2018 (21,399 attended; adjusted model n = 20,317):
35.87% / 38.99% / 38.94% morning/afternoon/evening; adjusted
afternoon +2.75 pp [0.98, 4.52], evening **+6.67 pp [4.34, 9.00],
p = 2×10⁻⁸**. Treated adults (taking BP medication) show a larger
attended-evening excess (+10.03 pp [3.10, 16.95], evening n = 626 with BP
measured, so imprecise — do not headline it), consistent with
medication-timing amplification (a morning dose wearing off by
evening) layered on top of the underlying session effect. The
untreated gradient above is what rules medication timing out as the
explanation of the headline claim.

### Device check: oscillometric, same people (2017–18)

NHANES 2011–2018 main BP files are all mercury. In 2017–18 a
methodology substudy also measured the same participants with an
oscillometric device (Omron HEM-907XL), order randomized. Untreated
adults, oscillometric ≥130/80: 30.72% / 33.48% / 37.71%
morning/afternoon/evening; adjusted attended-evening **+6.77 pp [0.93, 12.62],
p = .023** (≥140/90: +4.30 pp [0.66, 7.94]). The device×session
interaction (session gradient of the within-person
oscillometric-minus-mercury label difference) was +4.36 pp
[−1.24, 9.96], p = .13 — no evidence the gradient is a
mercury/auscultation artifact; if anything the oscillometric
gradient is larger. Reading counts are session-balanced in every era
(mercury 2.82–2.92 readings by cycle×session; oscillometric 2017–18
2.59–2.65), and harmonization sensitivities (mean of readings 2–3
only; mean of all readings) leave the untreated attended-evening excess at
+6.43 pp / +8.24 pp.

### 2021–23 oscillometric era: attenuated label, disclosed

In Aug 2021–Aug 2023 (oscillometric only), session is recorded only
as morning vs afternoon/evening combined — there is no separate
evening contrast. Untreated adults, non-morning vs morning:
≥130/80 **+1.44 pp [−2.26, 5.14], NS**; systolic BP **+1.12 mmHg
[0.15, 2.09], p = .024**. This attenuation must be disclosed
alongside the headline: pooling afternoon (+2.87 pp in the mercury
era) with evening (+6.49 pp) dilutes the contrast — the mercury-era
benchmark for this pooled coding is +4.05 pp [2.22, 5.88], which lies
inside the 2021–23 confidence interval — and the systolic gradient
persists significantly, but the 2021–23 untreated *label* gradient
on its own is not significant. The paired 2017–18 comparison above
is the clean device test; 2021–23 is a power/dilution limitation, not a
refutation of the device-era result, and it is not hidden.

## Held-out cycles and falsification checks (all adults)

These robustness checks use **all adults**, not the untreated
headline population, and are reproduced by
`analysis/03_heldout_falsification.py` into
[`results/htn_heldout_falsification.csv`](results/htn_heldout_falsification.csv)
(same adjustment set and survey design as above). They were
pre-stated kill criteria in the original screening analysis: the
claim was to be dropped if the held-out attended-evening excess was under
2 pp or non-significant, or if control traits showed evening
attendees were simply sicker people.

Each check below is for all adults, adjusted vs morning. Read each check together with its full result.

- **Held-out 2007–2010, mercury, ≥130/80 (11,641 attended; model n = 10,969; crude 31.17% / 36.17% / 40.93% morning/afternoon/evening)**
  - Result: afternoon +4.13 pp [1.73, 6.54], p = .0008; **evening +12.95 pp [9.65, 16.24], p = 1.4×10⁻¹⁴**; by cycle evening +14.62 pp (2007–08) and +11.23 pp (2009–10); systolic evening +4.26 mmHg [3.33, 5.18]
- **Held-out Aug 2021–Aug 2023, oscillometric, ≥130/80 (6,023 attended; model n = 5,766; crude 37.22% morning vs 40.29% afternoon/evening combined)**
  - Result: **non-morning +3.19 pp [0.27, 6.10], p = .032**; systolic +1.53 mmHg [0.81, 2.24], p = 3.1×10⁻⁵
- **Falsification 2011–2018: ever told they had hypertension (model n = 21,066)**
  - Result: afternoon −1.16 pp [−2.71, 0.38], NS; **evening −2.39 pp [−4.81, 0.03], p = .053**
- **Falsification 2011–2018: now taking BP medication (model n = 21,066)**
  - Result: afternoon −1.65 pp [−3.17, −0.13], p = .033; evening −2.70 pp [−4.80, −0.60], p = .012
- **Falsification 2011–2018: measured height (model n = 21,093)**
  - Result: afternoon −0.29 cm [−0.55, −0.03], p = .029; evening −0.14 cm [−0.53, 0.25], NS

Reading these honestly: the 2007–2010 held-out gradient is larger
than the 2011–2018 headline, so the effect is not an artifact of
the cycles used to find it, but its size varies by era (see
[Heterogeneity](#limitations)). The 2021–23 all-adult +3.19 pp is a
**different estimand** from the untreated-only +1.44 pp (NS)
reported above — different population, same pooled
afternoon/evening coding — so the two do not contradict each other,
and neither replaces the disclosed untreated attenuation. The
falsification rows run opposite to simple selection: evening
attendees were, if anything, *less* likely to have been diagnosed
or medicated for hypertension, yet screened positive more often.
That supports "no material selection detected on these traits"; it
does not prove selection is excluded (the diagnosed-hypertension
interval includes 0 and admits a few pp either way).

## Prior work, and novelty stated narrowly

Time-of-day blood-pressure differences in primary-care records are
already known — e.g. Thomas et al. (2008), using >2 million Geisinger
primary-care measurements, found the odds of an elevated reading
varied by time of day (evening vs midday OR 1.32 for systolic
≥120 mmHg). **That caps the novelty here:** this record does not
claim discovery that blood pressure varies by time of day. The
narrow wedge is session dependence of the *nationally representative
screening-prevalence estimand itself* — the number surveys report —
estimated in untreated adults, replicated across 4 cycles, and shown
with both devices in the same people. No priority claim beyond that
is made.

- Thomas C, Wood GC, Langer RD, Stewart WF. Elevated blood pressure
  in primary care varies in relation to circadian and seasonal
  changes. *J Hum Hypertens* 2008;22:755–760.
  doi:10.1038/jhh.2008.44 — https://www.nature.com/articles/jhh200844
- Ostchega Y, Nwankwo T, Chiappa M, Wolz M, Graber J, Nguyen DT
  (2021). Comparing blood pressure values obtained by two different
  protocols: National Health and Nutrition Examination Survey,
  2017–2018. *Vital Health Stat* 2(187) — the 2017–18
  mercury/oscillometric paired substudy.
  https://doi.org/10.15620/cdc:104185
  (archival copy: https://stacks.cdc.gov/view/cdc/104185)

## Methods

- **Sample.** NHANES adults aged ≥20, nonpregnant, with an attended
  exam session and positive MEC weight. 2011–2018: 21,399 attended
  (10,329 morning / 7,952 afternoon / 3,118 evening), of whom 15,308
  untreated, 6,053 treated, 38 medication status unknown (excluded
  from strata). 2017–18 oscillometric substudy: 4,528 adults
  (3,152 untreated). 2021–23: 6,023 with session (untreated 2,304
  morning / 1,791 non-morning). Adjusted models are complete-case
  (BMI etc.), hence the slightly smaller model n's above.
- **Held-out / falsification sample.** `analysis/03_heldout_falsification.py`
  applies the same sample rules to all adults in 2007–2010
  (11,641 attended) and Aug 2021–Aug 2023 (6,023), and to the
  2011–2018 control traits above (diagnosed hypertension BPQ020;
  medication use among those answering BPQ020; measured height
  BMXHT).
- **Outcome.** BP = mean of readings 2 to last nonzero (fallback:
  reading 1 if no later reading); diastolic 0 treated as missing.
  Screening-positive = systolic ≥130 or diastolic ≥80 mmHg
  (sensitivity: ≥140/90). Single visit only — a screening label,
  never a diagnosis.
- **Untreated** = never told they had hypertension (BPQ020 = 2), or
  told but never advised medication (BPQ040A = 2), or advised but not
  now taking it (BPQ050A = 2 in 2011–18; BPQ150 = 2 in 2021–23).
  Treated = now taking (BPQ050A/BPQ150 = 1). Caveat: blood-pressure
  drugs taken for other indications (e.g. a beta-blocker for
  migraine) are misclassified as untreated; that would bias the
  untreated gradient toward the treated pattern only if such use
  were session-correlated, which is implausible.
- **Estimation.** Survey-weighted linear probability models (labels,
  reported in pp) and weighted least squares (SBP/DBP), adjusting age
  + age², sex, race/ethnicity (RIDRETH1), cycle, and BMI; MEC
  weights (divided by 4 when pooling 2011–18); PSU-cluster sandwich
  variance with strata nested in cycle. Implemented directly in
  numpy/pandas/scipy so the variance machinery is auditable in
  [`analysis/01_htn_session.py`](analysis/01_htn_session.py).
- **Pre-stated gate.** Before running, the headline was required to
  clear: (i) untreated attended-evening excess ≥2 pp with 95% CI excluding 0,
  and (ii) gradient present with both devices. Both prongs passed
  (+6.49 pp; oscillometric +6.77 pp, interaction NS). The 2021–23
  attenuation above was found in the same run and is disclosed, not
  gated away.

## Data and provenance

Source: NHANES public-use files, CDC/NCHS. **No raw
participant-level data are redistributed in this repository**;
`download_data.py` fetches the 36 files below into scratch outside
the package (never `data/`)
(git-ignored), and each file's documentation page is the same URL
with `.htm` in place of `.xpt`.

- **2007–08 (E), 2009–10 (F)**
  - Files (per cycle): `DEMO`, `FASTQX`, `BPX`, `BPQ`, `BMX` (suffix `_E/_F`)
  - Used for: held-out cycles (`analysis/03_heldout_falsification.py`)
- **2011–12 (G), 2013–14 (H), 2015–16 (I), 2017–18 (J)**
  - Files (per cycle): `DEMO`, `FASTQX`, `BPX`, `BPQ`, `BMX` (suffix `_G/_H/_I/_J`)
  - Used for: demographics/weights/design, exam session (`PHDSESN`), mercury BP readings, medication questions, BMI
- **2017–18**
  - Files (per cycle): `BPXO_J`
  - Used for: oscillometric substudy readings (same participants)
- **Aug 2021–Aug 2023 (L)**
  - Files (per cycle): `DEMO_L`, `FASTQX_L`, `BPXO_L`, `BPQ_L`, `BMX_L`
  - Used for: oscillometric era; session `PHDSESNZ` (morning vs afternoon/evening)

Download URL pattern (verified live 2026-12-29):
`https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{2007|2009|2011|2013|2015|2017|2021}/DataFiles/{FILE}.xpt`,
e.g. https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/BPX_G.xpt
(documentation: https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/BPX_G.htm).
Key documentation: BPXO_J substudy
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/BPXO_J.htm ;
CDC hypertension definition / device history (mercury 1999–2018,
oscillometric from the 2017 substudy / 2019+)
https://www.cdc.gov/nchs/hus/sources-definitions/hypertension.htm
(device history also in the NHANES codebook:
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/BPXO_L.htm) ;
2021–23 session coding
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/FASTQX_L.htm .
NHANES home: https://wwwn.cdc.gov/nchs/nhanes/

## Limitations

- **Attended session ≠ assigned session.** People were not randomly
  assigned to the session they attended (switching was allowed), and
  evening attendees differ on observables (younger, more employed);
  adjustment handles measured differences, not unmeasured ones.
  Control-trait (falsification) checks in this 2011–18 cohort
  (all adults, list above) found evening attendees *less* likely
  to report diagnosed hypertension (−2.39 pp [−4.81, 0.03],
  p = .053) or BP-medication use (−2.70 pp, p = .012), with
  evening height −0.14 cm (NS), supporting **"no material
  selection detected in-cohort"** — but binary-trait equivalence
  was not proven (the intervals admit a few pp of selection on
  binary traits), so **"selection excluded" is not claimed**.
  Activity, caffeine, food, and workday timing before the exam are
  unmeasured and remain candidate contributors.
- **Single visit ≠ diagnosis.** Confirmation / out-of-office
  measurement is required clinically; nothing here identifies a
  "correct" session or supports changing anyone's care.
- **Heterogeneity.** The attended-evening excess varies by cycle (+3.27 to
  +9.80 pp untreated; 2017–18 weakest in every stratum, on its
  mercury file too, so not a device artifact), and the 2021–23
  untreated label gradient is attenuated/non-significant under
  pooled afternoon/evening coding (disclosed above).
- **No clock time.** Only the session is recorded, and exam
  components were not in fixed order, so no time-of-day cutoff can
  be estimated from these data.
- **Not a trend explanation.** Session mix is broadly stable, so
  this does not explain published prevalence trends; the implication
  is comparability across surveys/clinics with different session
  mixes. Standardize or report session mix when comparing screening
  prevalence.

## Reproduction

One command chain, from this folder (downloads the public data from
CDC, then runs every analysis step; a few minutes total):

```bash
bash reproduce.sh
```

Step by step, the same thing is:

```bash
python3 -m venv .venv && . .venv/bin/activate   # PEP 668-safe; a bare pip install fails on externally-managed Pythons
pip install -r requirements.txt          # numpy, pandas, scipy, matplotlib (pinned)
python3 download_data.py                 # fetch 36 NHANES .xpt files from CDC into scratch
python3 analysis/01_htn_session.py       # all estimates -> results/htn_session_results.csv, results/meta.json
python3 analysis/02_make_figures.py      # figures/fig1, fig2 from the results CSV
python3 analysis/03_heldout_falsification.py  # held-out + falsification -> results/htn_heldout_falsification.csv
```

Outputs are aggregate only; no participant-level data are written.
Expected checks after a rerun: in `results/htn_session_results.csv`,
the untreated 2011–18 mercury ≥130/80 row shows adjusted attended-evening
+6.49 pp and afternoon +2.87 pp vs morning; in
`results/htn_heldout_falsification.csv`, the 2007–10 all-adult
evening contrast is +12.95 pp, the 2021–23 all-adult non-morning
contrast is +3.19 pp, and the 2011–18 diagnosed-hypertension
evening contrast is −2.39 pp.
**Verification status (2026-12-29):** this package was re-run
end-to-end in a fresh directory from a fresh CDC download, and the
resulting `htn_session_results.csv` matched the original gate
analysis outputs exactly (77 rows, max numeric difference 0.0).
The held-out/falsification script was likewise re-run against the
original screening analysis outputs and reproduced +12.946 pp
(2007–10 evening), +3.188 pp (2021–23 non-morning), and −2.389 pp
(diagnosed-hypertension evening) exactly at the reported
precision.
That re-run was internal. Independent checking has since been
completed and is recorded in [`CHANGELOG.md`](CHANGELOG.md): one
own-code independent reimplementation (by a separate internal team) from fresh CDC
downloads reproduced 51/51 result rows exactly (untreated evening
+6.49 pp; held-out 2007–10 evening +12.95 pp), one fresh-venv
as-written `reproduce.sh` rerun (by another internal team — a distinct rerun event
of a different kind, running the shipped code rather than new code)
exited 0 with the headline self-check MATCH (regenerated results
numeric-exact, max numeric difference 1.4×10⁻¹¹ — not
byte-identical; both figures regenerated under the pinned
matplotlib 3.8.4), and a claims audit (by that same internal team) traced every README
number to the results files. Count each once: there is one own-code
reimplementation here, not two. "Independent" there means a separate
team within the same AI-assisted programme, not external peer
review, and a "Settled" label would likewise not mean peer review
or clinical guidance. The record is **Settled** (promotion logged in
[`CHANGELOG.md`](CHANGELOG.md)); recording the checking alone was not a promotion.
External independent checking is still welcomed and should precede
any citation or clinical use.
Environment record: the committed results were produced and verified
with Python 3.12.3, numpy 1.26.4, pandas 2.1.4, scipy 1.11.4, and
matplotlib 3.6.3 (an OS package; matplotlib 3.6.3 has no Python 3.12
wheel on PyPI, so it cannot be pip-installed into a fresh 3.12 venv).
`requirements.txt` therefore pins numpy/pandas/scipy to the verified
versions and matplotlib to 3.8.4, which installs on Python 3.12.
That same internal team's fresh-venv as-written rerun under those pins
(2026-12-29, recorded in [`CHANGELOG.md`](CHANGELOG.md) — detailed
here, not an additional rerun) exited 0 with the headline
self-check MATCH (+2.87 / +6.49 pp; held-out +12.95 pp; 2021–23
+3.19 pp); the regenerated 77-row results CSV matched the committed
copy numeric-exactly (maximum numeric difference 1.4×10⁻¹¹, not
byte-identical), the held-out CSV matched at reported precision,
and `meta.json` was byte-identical. Numbers do not depend on the
matplotlib version; figure rendering may differ in minor details
between 3.6.3 and 3.8.4 (same 1600×960 dimensions).

## AI-use disclosure

This analysis — hypothesis screening, adversarial try-to-break checks (including
the pre-stated untreated/device gate), code, figures, this write-up, and
packaging this record — was produced with substantial AI assistance (Muse agents
directed by Tanmay Patil, December 29, 2026). All numbers above are outputs of
the committed scripts on the cited public-use data and can be reproduced
end-to-end as shown. Responsibility for the work is Tanmay Patil's. This record is Settled (see CHANGELOG.md) and has not been peer-reviewed; the independent rerun
and claims audit recorded in [`CHANGELOG.md`](CHANGELOG.md) were by a
separate team within the same AI-assisted programme, not external
peer review; the promotion is logged in [`CHANGELOG.md`](CHANGELOG.md). External independent
checking is welcomed and should precede any citation or clinical use.

## Repository layout

```
README.md                  this file
CHANGELOG.md               recorded independent rerun + claims audit; promotion logged
download_data.py           fetch NHANES public-use files from CDC/NCHS
requirements.txt           numpy, pandas, scipy, matplotlib
analysis/
  01_htn_session.py        sample construction, all estimates -> results/
  02_make_figures.py       fig1 + fig2 from results/htn_session_results.csv
  03_heldout_falsification.py  held-out 2007-10 / 2021-23 + control traits
figures/                   fig1_prevalence_by_session.png
                           fig2_evening_excess_forest.png
results/                   htn_session_results.csv, htn_heldout_falsification.csv (aggregate), meta.json
(scratch, outside package) downloaded NHANES files; not shipped
LICENSE-MIT                code license
LICENSE-CC-BY-4.0          notes/figures/aggregate-results license
```

## How to cite

Settled, non-peer-reviewed research record. If you use these
results, cite the record, its status, and the commit you read, and
carry the qualifiers with the numbers (screening prevalence only;
untreated headline; 2021–23 attenuation; selection not excluded):

> Patil T. Measured hypertension screening prevalence differs by
> attended exam session (NHANES) (`htn-session-screening/`). Biology Research
> Records, GitHub repository. Settled research record
> (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil), December 29, 2026. Cite the commit you read and
> the date you accessed it. Source data: NHANES 2011–2018 and
> Aug 2021–Aug 2023 public-use files (CDC/NCHS).

Please also cite Thomas et al. (2008) for the prior primary-care
time-of-day result rather than presenting time-of-day BP variation
itself as new.

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

## License

Code in this package is licensed under the MIT License (see
[`LICENSE-MIT`](LICENSE-MIT)). Written notes, figures, and derived
aggregate results authored for this package are licensed under
[CC BY 4.0](LICENSE-CC-BY-4.0). Third-party source data (NHANES
public-use data) are not covered by either license, remain under
their own terms, and are not relicensed here; no raw
participant-level source data are included in this package.

---

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#in-plain-language)
