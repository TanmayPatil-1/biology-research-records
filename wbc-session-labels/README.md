# White-blood-cell labels at both tails differ by attended exam session (NHANES 2011–2018)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Settled** — digital research record / working analysis,
December 29, 2026. Not peer-reviewed. Not clinical guidance.
**Panel record, not a standalone claim** (see [Standing](#standing-panel-not-standalone)).

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.
Session family: bundle [`../draw-time-labels/`](../draw-time-labels/);
falsification panel [`../session-falsification-nulls/`](../session-falsification-nulls/)
carries the selection language ("no material selection detected
in-cohort," never "selection excluded") — cite it alongside this record
when selection is at issue. Cite this record, not the bundle, for its numbers.

**Contents:** [In plain language](#in-plain-language) ·
[Headline results](#headline-results) ·
[Consistency and the analyzer question](#consistency-and-the-analyzer-question) ·
[Race/ethnicity note (descriptive)](#raceethnicity-note-descriptive) ·
[Standing: panel, not standalone](#standing-panel-not-standalone) ·
[Limitations and selection language](#limitations-and-selection-language) ·
[Methods](#methods) · [Reproduction](#reproduction) ·
[AI-use disclosure](#ai-use-disclosure) ·
[Repository layout](#repository-layout) · [How to cite](#how-to-cite) ·
[License](#license)

## In plain language

White blood cell (WBC) counts naturally rise over the course of the day.
In this large US health survey (NHANES 2011–2018, 20,422 adults), people
who attended an **evening** exam session were much more likely than people
who attended a **morning** session to cross the "high WBC" cutoff (leukocytosis, WBC > 11 ×10⁹/L),
and much less likely to fall below the "low WBC" cutoff (leukopenia,
WBC < 4 ×10⁹/L). After adjusting for age, sex, race/ethnicity, and body mass
index, attended-evening examination was associated with **+5.35 percentage points**
more leukocytosis labels and **−2.45 percentage points** fewer leukopenia
labels than morning examination. The same pattern appeared in every one
of the four survey cycles. This does not mean evening patients are sicker
or morning patients healthier — it means a fixed cutoff applied at
different times of day labels different people, so draw session is
part of the context of a borderline WBC value. Under existing
clinical practice, such labels are confirmed with repeat testing;
this record makes no recommendation about any individual's testing.
Two caveats up front: that WBC counts rise during the day is textbook
physiology, not a new discovery here (this record quantifies how many
people cross fixed cutoffs by exam session), and NHANES changed its
blood-count analyzer after 2011–12, which shifted overall levels —
so compare sessions within a cycle, not raw levels across cycles
(see [Standing](#standing-panel-not-standalone) and the analyzer
section below).

![Forest plot: adjusted attended-evening-attendee-minus-morning-attendee effects per cycle. Leukocytosis effects are positive in all four cycles (+4.26, +4.38, +7.20, +5.59 percentage points); leukopenia effects are negative in all four (−2.66, −2.25, −1.84, −3.07), with all 95% confidence intervals excluding zero.](figures/fig1_per_cycle_forest.png)

*Figure 1. Adjusted attended-evening − morning label effects by cycle (95% CI).
Same sign in 4/4 cycles for both labels; heterogeneity I² = 0%.
The alt text above and the per-cycle table below give every value,
so the figure is not needed to read the result.*

**Public data:** https://wwwn.cdc.gov/nchs/nhanes/ (raw data not
redistributed here; `download_data.py` fetches the public-use files).
**Licenses:** code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures, and
derived aggregate data CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0));
source data remain under their own terms.
**Reproduce (one command, from this folder):**

```bash
bash reproduce.sh
```

**Words used below:** *NHANES* — the National Health and Nutrition
Examination Survey. *Session* — the morning/afternoon/evening exam
session a person actually attended (not assigned). *Draw time* —
the time of day blood was drawn. *WBC* — white blood cell count (×10⁹/L, written
"k" here). *Leukocytosis* — WBC above the cutoff (> 11). *Leukopenia* —
WBC below the cutoff (< 4). *Percentage points (pp)* — the arithmetic
difference between two percentages. *Survey-weighted* — statistics
adjusted for how NHANES sampled people, so results estimate the whole US
population. *95% CI* — the range the true value plausibly lies in.
*Adjusted* — statistically accounting for age, sex, race/ethnicity, BMI
(body mass index), and survey cycle. *CBC* — complete blood count, the
lab panel WBC comes from. *MEC weight / PSU* — NHANES survey-design
terms (exam weights and clustered sampling units) used so percentages
represent the US population with honest uncertainty. *I²* — a measure
of how much cycle-to-cycle effects disagree (0% = no detectable
disagreement beyond chance).

## Headline results

Nonpregnant adults ≥ 20 with a WBC measurement and an attended exam
session, NHANES 2011–12 / 2013–14 / 2015–16 / 2017–18: analytic
n = 20,422 (morning 9,887 / afternoon 7,551 / evening 2,984); adjusted
models n = 20,158 (complete BMI). Survey-weighted linear models, MEC
weights ÷ 4, strata nested in cycle, PSU sandwich standard errors;
adjustment: age + age², sex, race/ethnicity, BMI (+ cycle fixed effects
when pooled).

| Contrast (adjusted, vs morning) | Leukocytosis (WBC > 11 ×10⁹/L) | Leukopenia (WBC < 4 ×10⁹/L) | WBC mean change (×10⁹/L) |
|---|---|---|---|
| Afternoon, pooled 2011–18 | +2.15 pp | −1.76 pp | +0.73 k |
| **Evening, pooled 2011–18** | **+5.35 pp [3.71, 7.00], p = 1.9×10⁻¹⁰** | **−2.45 pp [−3.16, −1.73], p = 2.1×10⁻¹¹** | **+1.23 k [1.09, 1.37]** |
| Evening, held-out 2017–18 cycle | +5.59 pp [2.10, 9.08] | −3.07 pp [−4.23, −1.91] | +1.27 k [0.99, 1.54] |
| Evening, excluding 2013–14 | +5.68 pp [3.85, 7.52] | −2.52 pp [−3.42, −1.61] | +1.30 k |

Per-cycle detail (survey-weighted % morning/afternoon/evening = M/A/E;
adjusted attended-evening − morning; WBC means in ×10⁹/L):

**Leukocytosis, by cycle:**

| Cycle | n M/A/E | Leukocytosis % M/A/E | adj. eve (pp) |
|---|---|---|---|
| 2011–12 | 2,474/1,814/697 | 2.41/3.78/6.89 | +4.26 [2.06, 6.45] |
| 2013–14 | 2,561/1,976/796 | 5.06/5.79/9.69 | +4.38 [0.79, 7.96] |
| 2015–16 | 2,421/1,904/798 | 3.46/7.20/11.05 | +7.20 [3.69, 10.71] |
| 2017–18 | 2,431/1,857/693 | 4.09/6.60/10.02 | +5.59 [2.10, 9.08] |

**Leukopenia, by cycle:**

| Cycle | n M/A/E | Leukopenia % M/A/E | adj. eve (pp) |
|---|---|---|---|
| 2011–12 | 2,474/1,814/697 | 3.93/1.89/1.07 | −2.66 [−4.58, −0.74] |
| 2013–14 | 2,561/1,976/796 | 3.22/1.41/0.88 | −2.25 [−3.14, −1.36] |
| 2015–16 | 2,421/1,904/798 | 2.55/1.77/0.83 | −1.84 [−3.33, −0.34] |
| 2017–18 | 2,431/1,857/693 | 3.59/1.35/0.36 | −3.07 [−4.23, −1.91] |

**WBC mean, by cycle:**

| Cycle | n M/A/E | WBC mean M/A/E (×10⁹/L) | adj. eve (×10⁹/L) |
|---|---|---|---|
| 2011–12 | 2,474/1,814/697 | 6.56/7.20/7.84 | +1.24 |
| 2013–14 | 2,561/1,976/796 | 6.99/7.57/8.05 | +1.01 |
| 2015–16 | 2,421/1,904/798 | 6.88/7.65/8.32 | +1.39 |
| 2017–18 | 2,431/1,857/693 | 6.86/7.75/8.18 | +1.27 |

![Line plots: survey-weighted leukocytosis/leukopenia prevalence by morning/afternoon/evening attended session (not assigned), one line/cycle (2011-12 circle/solid, 2013-14 square/dashed, 2015-16 triangle/dash-dot, 2017-18 diamond/dotted; also marker/line style). Leukocytosis rises morning to evening every cycle (2.41–5.06% to 6.89–11.05%); leukopenia falls every cycle (2.55–3.93% to 0.36–1.07%). Leukocytosis higher 2013-14 onward vs 2011-12 (analyzer-era shift); within-cycle gradient similar.](figures/fig2_prevalence_by_session.png)

*Figure 2. Survey-weighted label prevalence by attended session, within each cycle.
Cycles are encoded by marker shape + line style + color (not color alone),
so the figure is readable in grayscale. Levels differ by analyzer era
(see below); the attended-session gradient does not.
All plotted values are in the per-cycle table above.*

## Consistency and the analyzer question

- **Same sign 4/4 cycles** for the evening gradient on all three outcomes
  (WBC mean, leukocytosis, leukopenia); afternoon gradients are also
  same-sign 4/4. Heterogeneity of per-cycle attended-evening effects: **I² = 0%**
  for all three outcomes (Q p = 0.42 / 0.54 / 0.58).
- **Cycle × session interaction is not significant**: joint Wald (6 df)
  p = 0.46 (WBC), 0.23 (leukocytosis), 0.61 (leukopenia). The gradient
  does not detectably differ by cycle.
- **Analyzer change shifted levels, not gradients.** NHANES changed CBC
  analyzers after 2011–12. Adjusted morning WBC level in 2013–14 was
  +0.46 k [0.24, 0.68] vs 2011–12, persisting in later cycles
  (+0.34 k, +0.32 k), and morning leukocytosis level was +3.14 pp in
  2013–14. But the 2013–14 session gradient is, if anything, the
  *smallest* of the four cycles, and excluding 2013–14 makes both label
  effects slightly *larger* (+5.68 / −2.52 pp). **Claim language:
  gradients are era-invariant; absolute prevalence levels are
  analyzer-era-dependent.** For that reason this record reports **no
  pooled raw (unadjusted) prevalence for the whole sample** — a single
  2011–18 percentage would mix analyzer eras. Whole-sample raw
  percentages are per-cycle only (table and Figure 2 above;
  `results/per_cycle.csv`); every pooled whole-sample number in this
  record is a cycle-adjusted contrast
  (`results/pooled_sensitivities.csv`). The one exception is the
  descriptive non-Hispanic Black subgroup note below: its pooled
  survey-weighted leukopenia percentages (8.23% / 4.61% / 2.06%) are
  shown only because the per-cycle evening cells have 1–6 events.
  Those pooled subgroup levels also mix analyzer eras, so read them
  only as a within-subgroup session ordering, not as era-comparable
  levels; the reportable subgroup estimate is the cycle-adjusted
  evening contrast (−6.13 pp).
- The weighted evening share of examinations is stable across cycles
  (15.3–15.9%), so session-mix drift does not carry the level shift into
  the pooled gradient.

## Race/ethnicity note (descriptive)

Among non-Hispanic Black adults — who have lower average WBC counts —
leukopenia prevalence was 8.23% morning / 4.61% afternoon / 2.06% evening
(survey-weighted, pooled across analyzer eras — the sole pooled raw
prevalence in this record, the exception noted above; the `pooled`
leukopenia row of
`results/nhblack_by_cycle.csv`, written by
`analysis/01_wbc_session_analysis.py` — read with the same analyzer-era
caution as any pooled level), adjusted attended-evening
**−6.13 pp [−7.62, −4.65]**.
The direction is the same in all four cycles (adjusted attended-evening
−7.70 / −4.77 / −5.21 / −6.65 pp), **but per-cycle evening leukopenia
event counts are only 1 / 6 / 3 / 2**, so per-cycle numbers are
descriptive only and no single cycle is powered for this subgroup. The
pooled estimate is the reportable one; treat the subgroup finding as
hypothesis-generating, not confirmatory.

## Standing: panel, not standalone

This record is a **panel entry** in the broader set of draw-time-label
records, not a standalone discovery claim. Two objections are conceded
up front and untouched by anything here:

1. **Textbook peak.** Diurnal WBC variation — counts lowest in the
   morning, rising through the day — is long-established physiology, and
   time- and ancestry-specific reference intervals have been proposed
   before — Coates et al., "Time- and Race-Specific Haematological
   Reference Intervals for Healthy Volunteer Trials", *Frontiers in
   Pharmacology* 2020;11:314, doi:10.3389/fphar.2020.00314,
   https://www.frontiersin.org/journals/pharmacology/articles/10.3389/fphar.2020.00314/full;
   Busza et al., "Systematic review: differences in complete blood
   count component rhythms", *Sleep Advances* 2024;5(1):zpae086,
   doi:10.1093/sleepadvances/zpae086,
   https://pubmed.ncbi.nlm.nih.gov/39735739/; and, for
   ancestry/ethnic differences in neutropenia prevalence, Hsieh et
   al., "Prevalence of neutropenia in the U.S. population: age, sex,
   smoking status, and ethnic differences", *Annals of Internal
   Medicine* 2007;146:486–492,
   doi:10.7326/0003-4819-146-7-200704030-00004. The contribution here is narrow: representative
   label burden at *both* tails by attended exam session, with
   cycle-by-cycle consistency and an analyzer-era check.
2. **Low stakes.** A WBC label near a cutoff usually triggers a repeat
   count, not treatment. Nothing here shows harm, missed disease, or a
   "correct" session, and this record makes no recommendation about
   any individual's testing; its implication is only that draw
   session is part of the context of a borderline value.

## Limitations and selection language

- **Attended session ≠ assigned session.** NHANES assigned participants
  to sessions but switching was allowed, and morning sessions bundled
  overnight fasting. Evening attendees differ demographically (younger,
  more often employed in these records' balance checks); adjustment
  mitigates but cannot eliminate selection. **No material selection was
  detected in-cohort on the checks run for these records, but selection
  is not excluded** — that stronger claim is not made anywhere in this
  record.
- **No within-session clock time.** Only the session is recorded; actual
  draw time spreads across the session. No clock-time cutoff can be
  estimated.
- **Cross-sectional, single measurement.** No within-person counterfactual
  is estimated; labels here are single-measurement classifications, not
  diagnoses.
- Absolute prevalence levels are analyzer-era-dependent (above); only
  within-era/session contrasts should be compared across cycles.
- Subgroup cells (notably non-Hispanic Black evening leukopenia per
  cycle) have very few events and are descriptive only.

## Methods

- **Data.** NHANES 2011–12 (G), 2013–14 (H), 2015–16 (I), 2017–18 (J)
  public-use files: CBC (`LBXWBCSI`), DEMO (age, sex, race/ethnicity,
  pregnancy, MEC weight, masked strata/PSU), FASTQX (exam session
  `PHDSESN`: 0 = morning, 1 = afternoon, 2 = evening), BMX (BMI). Raw
  data are **not** redistributed here; see [Reproduction](#reproduction).
- **Sample.** Age ≥ 20, not pregnant, WBC measured, attended session
  recorded: n = 20,422. Adjusted models use complete cases for BMI
  (n = 20,158 pooled).
- **Definitions.** Leukocytosis WBC > 11 ×10⁹/L; leukopenia WBC < 4.
- **Estimation.** Survey-weighted linear (probability) models; MEC
  weight ÷ 4; Taylor/sandwich variance over masked PSUs with strata
  nested in cycle. Implemented directly in numpy/pandas/scipy — no
  survey package — so the variance machinery is auditable in
  [`analysis/`](analysis/). Full machine-readable outputs:
  [`results/`](results/) (`per_cycle.csv`, `pooled_sensitivities.csv`,
  `interactions.csv`, `nhblack_by_cycle.csv`, `results.json`;
  column definitions and units in
  [`results/DATA-DICTIONARY.md`](results/DATA-DICTIONARY.md)).

## Reproduction

Raw NHANES data are not included in this repository. One command
(needs Python 3 and an internet connection; installs the pinned
packages in `requirements.txt` if missing — into a `.venv` in scratch
automatically on systems that refuse system-wide installs,
for example Debian/Ubuntu — then downloads the public data into
scratch outside the package and
runs the analysis and figures):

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

`download_data.py` fetches, for each cycle suffix G (2011–12), H
(2013–14), I (2015–16), J (2017–18), the files CBC, DEMO, FASTQX, BMX
from `https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{2011|2013|2015|2017}/DataFiles/`
(e.g. https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/CBC_G.xpt).
Equivalent manual download from https://wwwn.cdc.gov/nchs/nhanes/ into
your scratch directory works the same (set `OPENBIOLOGY_SCRATCH` to
it). Step by step, the same chain is:
install the pinned `requirements.txt` (numpy, pandas, scipy, matplotlib), run
`download_data.py`, then `analysis/01_wbc_session_analysis.py`
(writes `results/`), then `analysis/02_figures.py` (writes
`figures/` from `results/`). Runtime is about a minute
on a laptop. Expected check after a rerun: analytic n = 20,422 and
pooled adjusted attended-evening +5.35 pp (leukocytosis) / −2.45 pp
(leukopenia) in `results/pooled_sensitivities.csv`. The committed
`results/` (except `results/DATA-DICTIONARY.md`, which is
hand-maintained documentation, not written by the scripts) and
`figures/` are the outputs of these scripts on the
public-use files. Clean rerun verified 2026-12-29 (`bash
reproduce.sh` as written, fresh virtual environment, Python 3.12.3,
pinned requirements): analytic n = 20,422; pooled evening +5.35 /
−2.45 pp; every count and raw prevalence matched exactly and every
adjusted estimate, interval, and p-value in `results/` matched to
within 6.1×10⁻¹¹ (floating-point last digits, not byte-identical
files). Figures regenerated at the same dimensions; their bytes
differ from the committed ones because the pinned matplotlib
(3.8.4) is newer than the version that drew them (3.6.3).

## AI-use disclosure

This analysis — hypothesis screening, code, statistical checks, figures, this
write-up, and packaging this record — was produced with substantial AI
assistance (Muse agents directed by Tanmay Patil, December 29, 2026), including
adversarial self-review passes designed to kill the finding before it was kept
(the cycle × session / analyzer-era gate above was pre-stated before it was
run). All numbers above are outputs of the committed scripts on the cited
public-use data and can be reproduced end-to-end. This record is Settled (see CHANGELOG.md) and has not been peer-reviewed; independent checking is welcomed and should precede
any citation or clinical use. An independent rerun (2026-12-29, by a separate internal team
audit — a separate team within the same AI-assisted programme, not
external peer review; fresh download, numeric-exact within
6.09×10⁻¹¹, not byte-identical) and a claims-audit pass (2026-12-29,
that same internal team) are recorded in [`CHANGELOG.md`](CHANGELOG.md); the label
is Settled (promotion logged in [`CHANGELOG.md`](CHANGELOG.md)), and the Settled
label is not peer review or clinical guidance. Responsibility
for the work is Tanmay Patil's.

## Repository layout

```
README.md                  this file
CHANGELOG.md               rerun + claims-audit recording; status Settled (promotion logged there)
reproduce.sh               one-command reproduction
download_data.py           fetch NHANES public-use files from CDC/NCHS
requirements.txt
analysis/
  01_wbc_session_analysis.py   per-cycle, pooled, interaction, subgroup models
  02_figures.py                fig1–fig2 from results/*.csv
figures/                   fig1_per_cycle_forest.png, fig2_prevalence_by_session.png
results/                   per_cycle.csv, pooled_sensitivities.csv,
                           interactions.csv, nhblack_by_cycle.csv, results.json,
                           DATA-DICTIONARY.md (hand-maintained)
(scratch, outside package) downloaded NHANES files
LICENSE-MIT                code
LICENSE-CC-BY-4.0          notes, figures, derived aggregate data
```

## How to cite

This is a Settled, non-peer-reviewed research record. If you use
these results, cite the record and its status, e.g.:

> Patil T. White-blood-cell labels at both tails differ by attended
> exam session (NHANES 2011–2018). Settled research record (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil),
> December 29, 2026. Analysis code and aggregate results in this
> repository; source data: NHANES 2011–2018 public-use files (CDC/NCHS).

Please also cite the NHANES source data and the prior diurnal-WBC /
reference-interval literature rather than presenting the time-of-day
gradient itself as new.

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

## License

Code in this package is licensed under the MIT License (see
[`LICENSE-MIT`](LICENSE-MIT)). Written notes, figures, and derived
aggregate results/data authored for this package are licensed under
[CC BY 4.0](LICENSE-CC-BY-4.0). Third-party source data (e.g. NHANES
public-use data) are not covered by either license, remain under their
own terms, and are not relicensed here; no raw participant-level source
data are included in this package.

---

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#in-plain-language)
