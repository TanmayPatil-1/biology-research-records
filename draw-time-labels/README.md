# Several labels are more or less common by attended exam session

[Back to Biology Research Records — index of all records and their status labels](../README.md)

New here? Start with the [plain-language summary](#plain-language-summary) below, then read the warnings in this record in full before quoting any number.

**Status: Preliminary** — digital research record, December 29, 2026.
Not peer-reviewed. Not clinical guidance. Numbers may change
after independent checking. This package has no separate
changelog; corrections will be noted in this README, never
silently overwritten.

Correction noted 2026-12-29: the copies of the thyroid and
white-blood-cell figures in this bundle were replaced with
fresh copies from their sibling records after those records'
figure titles were reworded to say the session was the one a
person attended, not a session assigned to them. Wording only;
no number, result, or status changed, and this record remains
**Preliminary**.

Correction noted 2026-12-29: wording only in this bundle's
summary, headings, and figure captions — session contrasts now
say the session was the one a person attended (for example, an
adjusted attended-evening contrast), not a session assigned to
them. No number, result, or status changed, and this record
remains **Preliminary**.

Addition noted 2026-12-30: a wounded cognition companion appendix
was added after the nulls panel (see Contents). It is a Preliminary
appendix inside this Preliminary bundle — not a component record, not
a standalone record, and not a label claim, because its
bottom-quartile composite (sample-defined, not a clinical cutoff) showed no detected move by attended session. No
record count or status changed.

**Data:** [NHANES public-use data (CDC/NCHS)](https://wwwn.cdc.gov/nchs/NHANES/continuousnhanes/overviewlab.aspx?BeginYear=2011)
— no participant-level data in this package.
**License:** notes/figures/results [CC BY 4.0](LICENSE-CC-BY-4.0);
any code [MIT license text](LICENSE-MIT).
**Reproduce:** this is a summary-only bundle with no analysis code
of its own; each label reproduces from its sibling record with the
one command given for it under [Reproduce it](#reproduce-it) below.
This bundle's own `bash reproduce.sh` is only an offline subset
transcription check against the siblings' committed results — it
reruns no analysis and is not a full audit, so its `MATCH` must be
read with the checker subset scope stated under
[Reproduce it](#reproduce-it).

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.
This bundle is promoted last, only after its component records; it does
not inherit Settled status from them, nor they from it.

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Component status](#component-status-components-settled-this-bundle-preliminary) ·
[Words used in this record](#words-used-in-this-record) ·
[Key numbers (results at a glance)](#key-numbers-results-at-a-glance) ·
[Each label, briefly](#each-label-briefly) ·
[Nulls panel: labels that did not move](#nulls-panel-labels-that-did-not-move) ·
[Cognition companion appendix (wounded)](#companion-appendix-wounded-an-afternoon-episodic-memory-dip-that-may-be-interview-order-not-clock-time) ·
[How many labels could move? (illustrative counts)](#how-many-labels-could-move-illustrative-counts) ·
[Claim discipline: what this record does and does not claim](#claim-discipline-what-this-record-does-and-does-not-claim) ·
[Limits (read before citing)](#limits-read-before-citing) ·
[Data source](#data-source) · [Reproduce it](#reproduce-it) ·
[AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) ·
[License](#license)

## Plain-language summary

Many lab and screening labels use one fixed cutoff, no matter
what time of day the blood was drawn or the measurement taken.

In large U.S. health surveys (NHANES, explained below), several
common labels changed a lot depending on whether people were
attended a **morning, afternoon, or evening** exam session:

- A thyroid (subclinical hypothyroidism) label differed by
  attended session (not assigned session): **4.15% in the
  morning, 2.07% in the afternoon, and 4.21% in the evening**
  — an attended-evening rebound to about the morning level.
- An iron label was **far more common among evening attendees** — in
  1999–2002, about half of evening attendees crossed the cutoff,
  versus under a third in the morning (the same pattern, at lower
  levels, appears in 2017–Mar 2020).
- High white-blood-cell labels were **more common among
  evening attendees**, and low white-blood-cell labels were less common.
- A high blood-pressure *screening* label was **more common
  among evening attendees**.
- A low-potassium label was **about twice as common among
  evening attendees** as among morning attendees (attended
  session, not assigned session).

Other labels did **not** move with attended session (a depression
questionnaire score and, among evening attendees, a calcium label —
see the nulls panel, including its small afternoon residual).
That pattern matters: it argues the moving labels are not just
"evening attendees are sicker in every way."

> **Attended session is not assigned session.** People could
> switch sessions, and morning sessions are bundled with
> overnight fasting. Everything below compares different
> people who attended different sessions — it is not a
> within-person experiment and estimates no causal effect of
> appointment time. The correct selection summary is
> **"no material selection detected in-cohort"** — never
> "selection excluded" (see the falsification panel below,
> including its one flagged exception).

This bundle is a scoped synthesis of exemplar labels: it does
not include every session record in the family. In particular,
the pulse methods panel
([`../pulse-session-panel/`](../pulse-session-panel/)) is
omitted here by scope, not because it was null — cite that
record for pulse numbers. A wounded cognition companion appendix
follows the nulls panel: a memory score differed by attended
session while the bottom-quartile composite (sample-defined, not a clinical cutoff) showed no detected move, and
interview order changed between cycles, so it is a protocol-order
caution, not a label claim and not a component record. This
bundle is also not the primary claim: the thyroid (TSH) record
([`../afternoon-tsh-nhanes/`](../afternoon-tsh-nhanes/)) is the
standalone primary record, and each label below should be cited
from its own component record.

The takeaway is narrow: **near a cutoff, the label a person
gets can depend on when they were tested.** This record does
not say which session is "correct," does not diagnose anyone,
and does not claim anyone was harmed or misdiagnosed.

## Component status (components Settled; this bundle Preliminary)

The seven component records below (and pulse) are **Settled**
(promotions logged 2026-12-30; Settled is not peer review). This
bundle itself remains **Preliminary**: it has no independent re-run
or claims audit of its own recorded, and status does not inherit
from its components. Status does not transfer or
inherit through citation, grouping, or linking, in either
direction: a component record's checking does not settle this
bundle, and this bundle does not settle any component. This bundle
is promoted **last**, only after its component records, and is
blocked until then. "Independent" below means a separate team
within the same AI-assisted programme re-ran and checked the work;
it does not mean external peer review, and a "Settled" label would
likewise not mean peer review or clinical guidance. Passing both
Settled checks (independent re-run + claims audit) alone does not
make a record Settled by itself — each component's promotion is
logged in its own `CHANGELOG.md` (2026-12-30); no promotion is
logged for this bundle.

Read each entry in full before quoting a checking status.

- **Thyroid — [`../afternoon-tsh-nhanes/`](../afternoon-tsh-nhanes/)**

  - Checking recorded in its package: Both checks recorded in its `CHANGELOG.md` (independent re-run + claims-audit pass, 2026-12-29); promotion logged 2026-12-30. Recording both checks alone did not make it Settled; the logged promotion did.
- **Iron — [`../iron-tsat-session/`](../iron-tsat-session/)**
  - **Status: Settled**
  - Checking recorded in its package: Both checks recorded in its `CHANGELOG.md` (independent rerun + claims audit, 2026-12-29); promotion logged 2026-12-30. Recording both checks alone did not make it Settled; the logged promotion did.
- **White blood cells — [`../wbc-session-labels/`](../wbc-session-labels/)**
  - **Status: Settled**
  - Checking recorded in its package: Both checks recorded in its `CHANGELOG.md` (independent rerun + claims audit, 2026-12-29); panel record, not a standalone claim; promotion logged 2026-12-30.
- **Blood-pressure screening — [`../htn-session-screening/`](../htn-session-screening/)**
  - **Status: Settled**
  - Checking recorded in its package: Both checks recorded in its `CHANGELOG.md` (rerun check recorded two distinct ways, count each once: one own-code independent reimplementation, 51/51 rows exact, and one as-written rerun, numeric-exact; plus claims audit, 2026-12-29); screening prevalence only, never diagnosis; promotion logged 2026-12-30.
- **Potassium — [`../evening-hypokalemia-session/`](../evening-hypokalemia-session/)**
  - **Status: Settled**
  - Checking recorded in its package: Both checks recorded in its `CHANGELOG.md` (independent rerun including figures + claims audit, 2026-12-29); promotion logged 2026-12-30.
- **Nulls / falsification — [`../session-falsification-nulls/`](../session-falsification-nulls/)**
  - **Status: Settled**
  - Checking recorded in its package: Both checks recorded in its `CHANGELOG.md` (independent rerun numeric-exact + claims audit, anti-TPO exception verbatim, 2026-12-29); promotion logged 2026-12-30.
- **Pulse — [`../pulse-session-panel/`](../pulse-session-panel/)**
  - **Status: Settled**
  - Checking recorded in its package: Family member omitted from this bundle by scope, not because it was null. Both checks recorded in its `CHANGELOG.md` (independent rerun + claims audit, 2026-12-29); methods panel; promotion logged 2026-12-30.
- **This bundle — `draw-time-labels/`**
  - **Status: Preliminary**
  - Checking recorded in its package: Components are Settled and the bundle promotes last, separately. No re-run or claims audit of the bundle itself is recorded in this package (it has no `CHANGELOG.md` yet; see below), and its offline checker (`bash reproduce.sh`) is a partial transcription guard, not a full claims audit. It inherits no status from its components and remains Preliminary.

Changelog status: each component above (and pulse) now has a
`CHANGELOG.md` in its own package recording the rerun and
claims-audit evidence in the list above; this bundle has no
`CHANGELOG.md` yet — a draft recording its transcription audit is
ready and installs last, after the components. Still owed before
any bundle status change: a bundle-level checking record (its own
re-run/claims-audit basis, not transcription alone) and a logged
promotion. Component promotions logged 2026-12-30 do not promote
this bundle. The cognition companion appendix is not a component
record: it has no separate status, checking record, or promotion
path, is not counted among this family's records, and inherits
nothing from the components; it is read only as part of this
Preliminary bundle, wound first.

## Words used in this record

- **NHANES** — the National Health and Nutrition Examination
  Survey, a nationally representative U.S. survey. Participants
  attend an exam session in the morning, afternoon, or evening.
  "Session" below means the session a person actually attended.
- **TSH** — thyroid-stimulating hormone. **Subclinical
  hypothyroidism (SCH)** here means TSH above 4.5 mIU/L with
  normal free T4, on a single measurement.
- **TSAT** — transferrin saturation, an iron measure. The label
  is TSAT below 20%. **Ferritin** is a second iron measure used
  as a comparison that should not move much by time of day.
- **WBC** — white blood cell count. **Leukocytosis** = WBC
  above 11 (high). **Leukopenia** = WBC below 4 (low).
- **HTN** — hypertension (high blood pressure). Here it is only
  a single-visit *screening* label: measured blood pressure at
  or above 130/80 mmHg. That is not a diagnosis.
- **K** — potassium (the chemical symbol). **Hypokalemia** =
  low potassium, here K below 3.5.
- **pp** — percentage points. Example: 3.49% vs 6.90% is a
  difference of about 3.4 pp (not 3.4 percent).
- **Adjusted** — the estimate after statistical adjustment for
  differences between session groups (such as age and sex).
  Exact adjustment sets are in the source records below.
- **Null** — a label that showed no meaningful session pattern.

## Key numbers (results at a glance)

Preliminary (see banner above). Percentages are survey-weighted
shares of each session group crossing the cutoff. Adjusted contrasts
are evening vs. morning unless stated otherwise. Attended session is
not assigned session (see the plain-language summary), the blood-
pressure row is a single-visit screening label only, and the thyroid
evening-vs.-afternoon odds ratio is shown for both the demographic
model and the demographic + socioeconomic + health model (
covariates, smaller complete-case sample) — do not quote either
without its label. The n in each row label is the cohort or measured
count named there — not the adjusted-model sample. Each adjusted
contrast carries its own adjusted n (complete cases for that model)
in the contrast cell; where the two differ, quote the adjusted n
with the adjusted estimate, not the row-label n.

On a phone, this table scrolls sideways. Quote a number only with its row label and qualifiers — read the component record first.

| Label (survey years, sample size) | Morning | Afternoon | Evening | Adjusted contrast |
|---|---|---|---|---|
| Subclinical hypothyroidism, TSH > 4.5 (2007–2012, cohort n = 8,534) | 4.15% | 2.07% | 4.21% | Afternoon vs. morning OR 0.50 (95% CI 0.31–0.79, demographic model, adjusted n = 8,534); evening vs. afternoon OR 2.104 (1.180–3.753, demographic model, adjusted n = 8,534; demographic + socioeconomic + health model 1.82, 0.96–3.46, adjusted n = 7,216) |
| TSAT < 20% (1999–2002, cohort n = 8,918) | 28.9% | 32.4% | 50.2% | Evening **+21.73 pp** (p = 1.5e-48, adjusted n = 8,043) |
| TSAT < 20%, modern-era replication (2017–Mar 2020, TSAT measured n = 7,786) | 20.2% | 22.1% | 39.8% | Evening **+19.14 pp** (SE 2.52, adjusted n = 7,661) — two-era replication, era gate closed; see Iron below |
| Leukocytosis, WBC > 11 (2011–2018, cohort n = 20,422; era-split, see note) | 2.41% (2011–12); 3.46–5.06% (2013–18 cycles) | 3.78%; 5.79–7.20% | 6.89%; 9.69–11.05% | Evening **+5.35 pp** pooled adjusted (p = 1.9e-10, adjusted n = 20,158); era-split adjusted +4.26 pp (2011–12, adjusted n = 4,915) / +5.71 pp (2013–18, adjusted n = 15,243) |
| Leukopenia, WBC < 4 (2011–2018, cohort n = 20,422; era-split, see note) | 3.93% (2011–12); 2.55–3.59% (2013–18 cycles) | 1.89%; 1.35–1.77% | 1.07%; 0.36–0.88% | Evening **−2.45 pp** pooled adjusted (adjusted n = 20,158); era-split adjusted −2.66 pp (2011–12, adjusted n = 4,915) / −2.37 pp (2013–18, adjusted n = 15,243) |
| Blood pressure ≥ 130/80, single visit, untreated adults — screening only (2011–2018, attended cohort n = 15,308) | 29.42% | 32.28% | 33.84% | Evening **+6.49 pp** (95% CI 4.01–8.97, adjusted n = 14,564), positive 4/4 cycles; oscillometric device check +6.77 pp (2017–18 paired substudy, adjusted n = 3,133) — gate PASS. All-adults context: 35.9% / 39.0% / 38.9%, evening +6.67 pp (adjusted n = 20,317) |
| Hypokalemia, K < 3.5, by attended session (2011–2018, measured n = 20,059) | 3.49% | 4.95% | 6.90% | Attended evening **+3.64 pp** (p = 1.3e-6, adjusted n = 19,802); afternoon +1.32 pp (p = .001, same adjusted n) |

The white-blood-cell percentages above are era-split, not pooled:
the blood-count analyzer changed after 2011–12 and shifted absolute
levels, so a single pooled percentage would mix analyzer eras (and
no pooled raw prevalence for the whole sample is reported in the
component record; its sole pooled raw pair is the descriptive
non-Hispanic Black subgroup note under White blood cells below,
inseparable from its analyzer-era caution). Ranges
are the per-cycle survey-weighted percentages across the three
2013–18 cycles; read the within-cycle values in Figure 3 and the
component record (the session gradient is the same sign in 4/4
cycles). The pooled *adjusted* evening contrasts (+5.35 / −2.45 pp)
are cycle-adjusted and are reported in the component record. Machine-readable copies of this table and the nulls panel are
in [`results/`](results/) (`headline-labels.csv`,
`nulls-panel.csv`); in both, `n` is the cohort or measured count
and `adjusted_n` is the adjusted-model sample for the contrast in
that row (for a few nulls rows the shipped `n` already equals the
adjusted n). No participant-level data are included
anywhere in this package.

![Two panels. A: subclinical hypothyroidism label (TSH above 4.5 mIU/L, normal free T4) by attended session: morning 4.15% (95% CI 3.11 to 5.20), afternoon 2.07% (1.29 to 2.85), evening 4.21% (2.06 to 6.36). B: TSH percentiles (mIU/L) by attended session — median 1.68 morning, 1.36 afternoon, 1.72 evening; 75th 2.45, 2.02, 2.38; 90th 3.40, 2.91, 3.34; 95th 4.28, 3.56, 4.20; against 4.5 cutoff line. Afternoon below morning and evening at every percentile shown.](figures/fig1_tsh_session.png)

*Figure 1. Thyroid label by attended session (NHANES 2007–2012,
n = 8,534): SCH prevalence was 4.15% (morning), 2.07%
(afternoon), 4.21% (evening), and the whole TSH distribution
shifted down in the afternoon (median 1.68 / 1.36 / 1.72 mIU/L),
not just the part near the cutoff. Copied unchanged from the
sibling record `afternoon-tsh-nhanes`
(`figures/fig1_session_sch_quantiles.png`), where the generating
script lives; values are in that record's
`results/by_session.csv` and `results/results_robustness.json`.*

![Bars: five labels by morning (solid)/afternoon (diagonal hatch)/evening (cross-hatch) attended session (not assigned), NHANES adults 1999-2002, weighted %. Morning/afternoon/evening TSAT <20%: 28.9, 32.4, 50.2. Ferritin <30 ng/mL (control): 17.6, 17.0, 19.9. Iron-deficiency (ferritin <30 or TSAT <20%): 36.3, 39.9, 55.9. Discordant (TSAT <20%, ferritin ≥30): 18.6, 22.8, 36.2. Iron-deficiency anemia: 3.2, 4.2, 4.0. Preliminary, replicated 2017-March 2020; four named checks run (iron record).](figures/fig2_iron_labels_by_session.png)

*Figure 2. Iron labels by attended session (NHANES 1999–2002 adults):
TSAT < 20% was 28.9% / 32.4% / 50.2% (morning / afternoon /
evening) while ferritin < 30 ng/mL was 17.6% / 17.0% / 19.9%
and iron-deficiency anemia was 3.2% / 4.2% / 4.0%. Sessions are
distinguished by hatch pattern as well as color. Copied
unchanged from the sibling record `iron-tsat-session`
(`figures/fig1_labels_by_session.png`), where the generating
script lives; values are in that record's
`results/session_contrasts.csv`.*

![Two line panels, leukocytosis and leukopenia percent by morning, afternoon, and evening attended session (not assigned) in each NHANES cycle 2011-12 to 2017-18. Leukocytosis rises and leukopenia falls toward evening in every cycle. Full numbers in the paragraph below.](figures/fig3_wbc_prevalence_by_session.png)

**Figure in words and numbers:** Two line panels, survey-weighted percent by morning, afternoon, and evening attended session (not assigned) within each NHANES cycle; cycles are distinguished by marker shape and line style as well as color (2011-12 circle/solid, 2013-14 square/dashed, 2015-16 triangle/dash-dot, 2017-18 diamond/dotted). Left, leukocytosis (WBC above 11), morning/afternoon/evening percent: 2011-12: 2.41, 3.78, 6.89; 2013-14: 5.06, 5.79, 9.69; 2015-16: 3.46, 7.20, 11.05; 2017-18: 4.09, 6.60, 10.02. Right, leukopenia (WBC below 4): 2011-12: 3.93, 1.89, 1.07; 2013-14: 3.22, 1.41, 0.88; 2015-16: 2.55, 1.77, 0.83; 2017-18: 3.59, 1.35, 0.36. Leukocytosis rises and leukopenia falls from morning to evening in every cycle; leukocytosis levels are higher from 2013-14 onward (analyzer-era level shift) while the within-cycle gradient is similar.

*Figure 3. White-blood-cell labels by attended session within each cycle
(NHANES 2011–2018, n = 20,422): leukocytosis rose from morning
to evening in every cycle (evening 6.89–11.05% vs. morning
2.41–5.06%; pooled adjusted attended-evening +5.35 pp, adjusted
n = 20,158 of cohort n = 20,422) and leukopenia
fell in every cycle (evening 0.36–1.07% vs. morning
2.55–3.93%; pooled adjusted attended-evening −2.45 pp, same adjusted n). Cycles are
encoded by marker shape + line style + color, so the figure is
readable in grayscale. Copied unchanged from the sibling record
`wbc-session-labels` (`figures/fig2_prevalence_by_session.png`),
where the generating script lives; plotted values are in that
record's per-cycle table and `results/per_cycle.csv`.*

## Each label, briefly

### Thyroid (TSH): the attended-afternoon dip

SCH prevalence by attended session (not assigned session) was
4.15% in the morning, 2.07% in the afternoon, and 4.21% in the
evening — an attended-evening rebound to about the morning level. The whole
TSH distribution shifted down by about 17% in the afternoon,
while free T4 was essentially flat — the pattern expected if
the gradient is specific to TSH rather than to who showed up.
In the model adding socioeconomic and health covariates to demographics, the
evening-vs.-afternoon odds ratio was 1.82 (95% CI 0.96–3.46, which
includes 1), so that contrast is less certain than the attended-afternoon dip.
That model uses a smaller complete-case sample (n = 7,216 of
8,534; the demographic-only odds ratio on that same sample is
1.697), so part of the drop from 2.104 is the sample change, not
the added covariates alone.
Afternoon and evening attendees had near-identical fasting
times, yet very different SCH rates, so fasting alone does
not explain the rebound. Full record:
[`../afternoon-tsh-nhanes/`](../afternoon-tsh-nhanes/).

### Iron (TSAT): the largest attended-evening effect

In 1999–2002 adults (cohort n = 8,918), TSAT < 20% rose from 28.9% (morning) and
32.4% (afternoon) to 50.2% (evening); adjusted attended-evening
contrast **+21.73 pp** (adjusted n = 8,043). Ferritin < 30 ng/mL was flat by session
(+1.36 pp, not significant, adjusted n = 8,084), so an iron-deficiency label
defined as "ferritin < 30 ng/mL or TSAT < 20%" rose +19.46 pp in the
evening (adjusted n = 8,032), driven by people whose ferritin was not low
(discordant TSAT < 20 with ferritin ≥ 30 ng/mL: +18.34 pp, same adjusted n).
Iron-deficiency *anemia* barely moved. The claim is therefore
about label instability and disagreement between two iron
measures — not about anemia. A modern-era replication in
2017–March 2020 (TSAT measured n = 7,786) found the same pattern at lower
levels: TSAT < 20% was 20.2% / 22.1% / 39.8% by session, adjusted
evening +19.14 pp (adjusted n = 7,661), ferritin < 30 ng/mL flat (−0.99 pp, not significant, adjusted n = 7,774),
and the combined iron-deficiency label rose +16.71 pp in the evening (adjusted n = 7,640)
while iron-deficiency anemia did not move. So the pattern rests on
two eras about 18 years apart: the era gate — whether the finding
still held in newer data — is closed. The iron record's four named
checks are also now run (2026-12-29): after balance/reweighting of
the modern-era session groups the attended-evening excess was +19.35 pp
(reweighted n = 4,862);
in the low-inflammation subset it was +19.13 pp (adjusted n = 7,012); the modern-minus-
1999–2002 difference was −2.58 pp (p = .38, no evidence the eras
differ, though exact equality is not proven); and a documented
conference-abstract search found no earlier abstract reporting this
same representative-sample label quantification. The iron record
still stays **Preliminary** — not peer-reviewed, sessions attended
not assigned, fasting bundled with session, and a cutoff near the
population middle. Levels must not be compared across eras (assays
changed), and in the pooled women 20–49 analysis the flat ferritin
average masks opposite per-cycle contrasts either side of a 2004
ferritin assay change (disclosed in the iron record). Full record:
[`../iron-tsat-session/`](../iron-tsat-session/).

### White blood cells (WBC): both tails move

Leukocytosis rose across the day in every cycle (morning →
evening: 2.41% → 6.89% in 2011–12; 3.46–5.06% → 9.69–11.05%
across the 2013–18 cycles; pooled adjusted attended-evening +5.35 pp
(adjusted n = 20,158 of cohort n = 20,422),
era-split adjusted +4.26 pp (adjusted n = 4,915) / +5.71 pp
(adjusted n = 15,243)) while leukopenia fell
(3.93% → 1.07% in 2011–12; 2.55–3.59% → 0.36–0.88% in 2013–18;
pooled adjusted attended-evening −2.45 pp, era-split −2.66 / −2.37 pp,
same adjusted n values).
Whole-sample prevalences are era-split because the analyzer change after
2011–12 shifted levels; no pooled raw percentage for the whole
sample is quoted. The pattern
replicated in a held-out cycle (2017–2018: +5.59 / −3.07 pp, adjusted n = 4,903).
The leukopenia drop was concentrated in non-Hispanic Black
participants (the sole pooled raw pair quoted, descriptive only:
pooled 8.23% morning → 2.06% evening, inseparable from the
analyzer-era caution — it mixes eras and reads only as a
within-subgroup session ordering; pooled
adjusted −6.13 pp, adjusted n = 4,467). Per-cycle numbers for this subgroup are
descriptive only (1–6 evening events per cycle), and the
subgroup finding is hypothesis-generating, not confirmatory.
**Analyzer check PASS:** the blood-count analyzer changed
after 2011–12 and shifted overall levels only (adjusted
morning level +0.46k in 2013–14, persisting), not the
session gradient — same sign in 4/4 cycles for both labels,
heterogeneity I² = 0%, and the cycle×session interaction is
not significant. Absolute prevalence levels are therefore
era-aware; the within-cycle gradients are not an analyzer
artifact. Full record:
[`../wbc-session-labels/`](../wbc-session-labels/).

### Blood pressure (HTN): screening prevalence only

Measured blood pressure ≥ 130/80 on a single visit was more
common in the evening. **Untreated-adult gate PASS:** among
adults not taking blood-pressure medication (attended cohort
n = 15,308), prevalence was 29.42% / 32.28% / 33.84% by session, adjusted
evening **+6.49 pp** (95% CI 4.01–8.97, adjusted n = 14,564), positive in 4/4
cycles — so medication timing does not explain it. The
gradient also held on the oscillometric device in the same
people (2017–18 paired substudy, untreated evening
+6.77 pp, p = .023, adjusted n = 3,133), so it is not a mercury-device artifact.
All-adults context: evening +6.67 pp (adjusted n = 20,317). Held-out cycles (all
adults, a different group from the untreated headline) point the
same way: 2007–2010 evening +12.95 pp (95% CI 9.65–16.24, adjusted n = 10,969) and
2021–2023 non-morning +3.19 pp (0.27–6.10, adjusted n = 5,766), while a
diagnosed-hypertension falsification check was −2.39 pp
(−4.81 to 0.03, interval including 0, adjusted n = 21,066). In Aug 2021–Aug 2023,
where only morning vs. afternoon/evening combined is recorded,
the untreated label contrast was attenuated and not significant
on its own (non-morning +1.44 pp, 95% CI −2.26 to 5.14, adjusted n = 3,941; the
systolic gradient persisted) — disclosed alongside the
headline, as in the component record. These checks are
consistent with the
summary "no material selection detected in-cohort," not with
selection being ruled out. This is a screening-prevalence
finding only: one visit never diagnoses hypertension, and
because the session mix is stable over time, this does not
explain trends over time. The risk it points to is comparing
prevalence across surveys or clinics with different session
mixes. Full record:
[`../htn-session-screening/`](../htn-session-screening/).

### Potassium (K): hypokalemia label by attended session

Hypokalemia (K < 3.5) was 3.49% among morning attendees,
4.95% among afternoon attendees, and 6.90% among evening
attendees (attended session, not assigned session; measured
n = 20,059); adjusted attended-evening-vs.-morning-attendee contrast
+3.64 pp (adjusted n = 19,802),
with the same sign in all four cycles studied (2011–2018).
Evening attendees vs. afternoon attendees (+2.32 pp, same adjusted n) compares groups with
near-equal fasting, and the fasting-adjusted attended-evening contrast
was +2.33 pp (fasting-adjusted n = 18,083). **Replication PASS:** a pre-stated held-out replication in
1999–2010 found **+2.90 pp** (95% CI 2.01–3.78, adjusted n = 27,027), positive
in 6/6 replication survey cycles — **10/10 survey cycles positive** with
discovery. Aug 2021–Aug 2023 (afternoon/evening combined,
adjusted n = 5,301)
was +0.27 pp, not significant — the label attenuates in that
era (the continuous potassium shift replicates), so it is
weak/attenuated for the label, not confirmation. Full record:
[`../evening-hypokalemia-session/`](../evening-hypokalemia-session/).

## Nulls panel: labels that did not move

Reporting the labels that did *not* move is part of the
record. A session effect on everything would suggest the
session groups simply differ; selective movement is more
informative.

Read each result together with its reading.

- **Depression questionnaire, PHQ-9 ≥ 10 (adjusted n = 18,570)**
  - Result: Adjusted afternoon +0.36 pp (p = .48); evening +0.12 pp (p = .88)
  - Reading: Clean null. A questionnaire score collected the same day does not swing with session.
- **Calcium label (adjusted n = 19,775 for albumin-corrected calcium)**
  - Result: No evening session label effect; a small rise in total calcium was explained by albumin, and albumin-corrected calcium was flat in the evening (small afternoon corrected residual: +0.050 mg/dL, p < .001; corrected-Ca > 10.5 label +0.16 pp, p = .040)
  - Reading: Clean evening falsification: the apparent evening signal dissolved under the right correction; the small afternoon residual is disclosed, not hidden.
- **Ferritin < 30 ng/mL (iron comparison)**
  - Result: +1.36 pp evening, not significant (1999–2002, adjusted n = 8,084; cohort n = 8,918)
  - Reading: Flat while TSAT swung — the iron effect is measure-specific.
- **Free T4 (thyroid comparison)**
  - Result: Essentially flat across sessions (cohort n = 8,534)
  - Reading: Flat while TSH dipped — the thyroid effect is measure-specific.
- **HbA1c mean, sodium, MCV (pre-stated equivalence battery)**
  - Result: **PASS** — flat by session within pre-stated bounds (HbA1c mean adj eve −0.016, adjusted n = 20,150; sodium adjusted n = 19,807; MCV adjusted n = 20,158); binary HbA1c ≥ 6.5% / Na < 135 labels inconclusive (intervals too wide), so label-level equivalence is unproven
  - Reading: Trait-like measures do not swing with session. Full panel: [`../session-falsification-nulls/`](../session-falsification-nulls/).
- **Adult height, cm (positive control; adjusted n = 21,093)**
  - Result: Adjusted afternoon −0.29 cm (p = .061); evening −0.14 cm [−0.53, 0.25] (p = .47)
  - Reading: Behaves after adjustment (unadjusted, evening attendees are taller because they are younger). No pre-stated equivalence bound was set for height, so this is not an equivalence PASS — see the component record.
- **Anti-TPO positivity > 9 IU/mL (2007–2012; attended sessions)**
  - Result: **Anti-TPO > 9 IU/mL: adj eve −2.28 pp (adjusted n = 8,491), p = .040, exceeds ±2.0 pp bound; decomposition 2007–08 −0.44, 2009–10 −10.04 pp (20 eve events), 2011–12 +0.21; direction opposite TSH rebound**
  - Reading: The one flagged exception — printed verbatim, not hidden. One noisy cycle×attended-session cell, not a general evening-attendee selection gradient; afternoon-attendee contrast −1.30 pp (p = .23) is inside the bound.

One further measure is reported separately, as a wounded companion
appendix rather than a null or a label: cognition in older
attendees, where a memory score differed by attended session but
the bottom-quartile composite (sample-defined, not a clinical cutoff) showed no detected move. It is omitted from
this bundle's label claims for that reason, and because cognition's
position in the private interview changed between cycles, session
and interview order cannot be separated there.

See [appendix-cognition.md](appendix-cognition.md) — wounded companion, not a finding; interview order is confounded with cycle. Reproduce with `python3 code/cognition_appendix.py` (downloads public NHANES files; aggregate CSV in `results/cognition-appendix.csv`).

## How many labels could move? (illustrative counts)

If everyone had been tested in one session instead of another, the
label counts would differ by millions — these are counts of *labels*
under a hypothetical session change, not diagnoses, harms, or people
misdiagnosed, and the eras differ so the counts must not be added
together:

- Thyroid: all-morning testing implies about 8.15 million SCH labels
  versus about 4.06 million under all-afternoon testing (difference
  about 4.09 million) in the 2007–2012 population.
- Iron: at the 1999–2002 adult population size, all-evening instead
  of all-morning draws imply about 39.2 million additional
  TSAT < 20% labels (about 35.1 million additional combined
  iron-deficiency labels).
- No counterfactual label count is printed for white blood
  cells or for the modern-era iron replication: earlier draft
  estimates were not scripted in the component records and
  have been removed rather than carried forward unverified.

Machine-readable copies, with era and provenance for each count, are
in `results/counterfactual-label-counts.csv`.

## Claim discipline: what this record does and does not claim

**It claims:** in these NHANES samples, the share of people
crossing several fixed cutoffs differed substantially by
attended exam session, in label-specific directions, after
adjustment, with flat comparison measures where checked.

**It does not claim:**

- That any session gives the "true" value, or that morning
  testing is correct and evening testing is wrong (or the
  reverse). There is no gold-standard session here.
- That anyone was misdiagnosed, falsely labeled, or harmed.
  These are single-measurement labels, not diagnoses.
- A single pooled "draw-time effect." Each label has its own
  size, direction, era, and evidence strength; they are
  bundled because the *question* is shared, not because the
  numbers can be averaged.
- That changing appointment times would change any person's
  result by the amounts shown. These are comparisons between
  different people who attended different sessions, not
  within-person experiments (see Limits).

### Prior work and novelty ceiling (searched December 29, 2026)

**This bundle makes no priority or novelty claim** — not for the
bundle, and not for any single label's time-of-day gradient. The
underlying daily ("diurnal") variation in every measure here was
already known, in most cases for decades. A dated search for this
bundle (13 web queries on December 29, 2026, covering each label
plus NHANES session-as-exposure and multi-analyte diurnal reviews;
not a systematic review, and conference abstracts are incompletely
indexed) found the nearest prior work below. Each component
record's own prior-work ceiling also governs its label.

- **Many lab measures at once.** A systematic review identified
  30 clinical-chemistry analytes with diurnal variation and warned
  that unregulated collection time degrades diagnostic utility
  (Abou El Hassan et al., *Critical Reviews in Clinical Laboratory
  Sciences* 2018;55:516–534,
  https://cscc-sccc.ca/wp-content/uploads/PDP_TEMP_FOR_IMPORT/uploads/1554148896/diurnal-rhythm-in-clinical-chemistry-2018.pdf).
  Earlier, 25 biochemical and haematological measurements in 7,685
  British middle-aged men sampled 9 a.m.–7 p.m. mostly varied by
  time of day — potassium higher in the morning, white-cell count
  higher in the afternoon (Pocock et al., *Journal of Clinical
  Pathology* 1989;42:172–179,
  https://pmc.ncbi.nlm.nih.gov/articles/PMC1141821/).
- **Thyroid (TSH).** Within-person studies already showed about
  half of morning subclinical-hypothyroidism diagnoses not meeting
  the cutoff in the afternoon (Sviridonova et al., "Clinical
  significance of TSH circadian variability in patients with
  hypothyroidism", *Endocrine Research* 2013;38(1):24–31,
  https://pubmed.ncbi.nlm.nih.gov/22857384/), and large outpatient
  series showed clinically significant diurnal TSH variation
  (Andersen et al., *PLoS ONE* 2015;10(10):e0140475,
  doi:10.1371/journal.pone.0140475,
  https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0140475).
  See the thyroid record for the fuller list (Razvi 2020; Zhang
  2021; 2013 ETA same-time-repeat guidance).
- **Iron (TSAT).** Median TSAT by time of blood collection in
  NHANES III was already reported by Looker et al. (1995; figure
  reproduced at
  <https://med.libretexts.org/Bookshelves/Nutrition/Principles_of_Nutritional_Assessment_3e_(Gibson_et_al.)/14%3A_Iron_(Chapter_17)/14.06%3A_Serum_iron_TIBC_transferrin_and_transferrin_saturation_(17.6)>),
  and draw-time TSAT differences were known in dialysis studies.
  The iron record's own December 29, 2026 conference-abstract
  search (10 queries) found no earlier abstract reporting the same
  representative-sample, session-based label quantification with a
  ferritin control — "none found," not proof none exists.
- **White blood cells (WBC).** Diurnal WBC variation is
  long-established, and time- and ancestry-specific reference
  intervals were already proposed from 13,332 samples in 7,157
  healthy volunteers, with total WBC rising over the day (Coates
  et al., "Time- and Race-Specific Haematological Reference Intervals
  for Healthy Volunteer Trials", *Frontiers in Pharmacology* 2020;11:314,
  doi:10.3389/fphar.2020.00314,
  https://www.frontiersin.org/journals/pharmacology/articles/10.3389/fphar.2020.00314/full).
- **Blood pressure (HTN screening).** In over 2 million primary-
  care measurements, the odds of an elevated reading already
  varied by time of day (evening vs. midday OR 1.32 for systolic
  ≥ 120 mmHg; Thomas et al., *Journal of Human Hypertension*
  2008;22:755–760, https://www.nature.com/articles/jhh200844).
- **Potassium (K).** Plasma potassium's diurnal rhythm — peak
  around midday, trough around midnight, peak-to-trough about
  0.62 mmol/L — and the dependence of hypokalemia frequency
  (there, K ≤ 3.0) on measurement time were reported in 1991 in
  8 volunteers and 10 people with essential hypertension
  (Solomon, Weinberg & Dubey, *Journal of Cardiovascular
  Pharmacology* 1991;17:854–859,
  https://pubmed.ncbi.nlm.nih.gov/1714003/). A 24-hour study in
  24 healthy young men likewise found a significant potassium
  rhythm (Sennels et al. 2012,
  https://pubmed.ncbi.nlm.nih.gov/22397709/). So the evening
  attended-session hypokalemia label here is not the first report
  that potassium, or a low-potassium label, varies with when
  blood is drawn.
- **NHANES session itself.** That NHANES examines people in
  morning, afternoon, and evening sessions, with assignment to
  morning vs. afternoon/evening, is survey design, not a finding
  (https://pmc.ncbi.nlm.nih.gov/articles/PMC3109249/;
  https://wwwn.cdc.gov/Nchs/Nhanes/continuousnhanes/overview.aspx?BeginYear=2007),
  and session has been used as a covariate or exposure for other
  analytes before.

**What is left, stated narrowly:** quantifying, in nationally
representative NHANES samples, how much the share crossing each
fixed cutoff differs by *attended* session — with flat comparison
measures and null labels reported alongside — and bundling those
exemplars under one question. The December 29, 2026 searches
above found no earlier multi-label NHANES session synthesis of
exactly that form, but they were not systematic, so that absence
must not be quoted as established priority. "Discovery" wording
carried over from a component record is that record's sample label
(the era in which it first computed its contrast), not a discovery
claim by this bundle.

## Limits (read before citing)

- **Attended session is not assigned session.** NHANES
  assigned sessions, but switching was allowed, and morning
  sessions are bundled with overnight fasting. Adjustment,
  flat comparison measures, and afternoon-vs.-evening
  contrasts at similar fasting support the summary
  **"no material selection detected in-cohort"** (never
  "selection excluded"): the falsification battery passes on HbA1c mean,
  sodium, and MCV, its binary labels are inconclusive, and
  anti-TPO among evening attendees (adjusted −2.28 pp, adjusted n = 8,491, vs its
  ±2.0 pp bound) is the one flagged exception (verbatim in the
  nulls panel above). No within-person causal effect is
  estimated.
- **Era caveats.** Iron is shown in two eras separately
  (adults 1999–2002 and 2017–Mar 2020; in 2003–2006 the
  relevant iron measures cover females aged ≤ 59 only, so
  those years must not be pooled naively). The attended-evening excess
  replicated across the two eras, but label *levels* must not
  be compared across eras (assays changed), and 1999–2002
  levels do not describe today's population. Thyroid data
  are 2007–2012; WBC, blood pressure, and potassium data are
  2011–2018.
- **WBC analyzer check PASS (level-only).** The analyzer
  change after 2011–12 shifted levels (morning +0.46k in
  2013–14, persisting), not gradients: same sign 4/4 cycles,
  I² = 0%, cycle×session interaction not significant, and
  excluding 2013–14 makes both label effects larger. Read
  absolute prevalence era-aware (within cycle); pooled raw
  percentages mix analyzer eras (the sole pooled raw pair quoted
  is the descriptive non-Hispanic Black subgroup note above,
  with that caution attached). WBC is a panel record, not
  a standalone claim.
- **Potassium replication PASS, era-dependent label.**
  Held-out 1999–2010 replicates (+2.90 pp, 10/10 cycles
  positive with discovery); Aug 2021–Aug 2023 label is weak
  (+0.27 pp, not significant, afternoon/evening combined)
  while the continuous shift replicates — absolute pp are
  platform/era-dependent, so compare within era only.
- **Threshold placement.** The TSAT < 20% cutoff sits near
  the middle of the TSAT distribution, so small shifts move
  many people across it. That is exactly why the iron claim
  is framed as label instability and ferritin discordance,
  not as a surge in iron deficiency.
- **Single measurements.** Under existing clinical practice,
  diagnosis of thyroid, iron, potassium, white-cell, and
  blood-pressure conditions requires repeat and confirmatory
  testing. Nothing here changes that, and this bundle makes no
  recommendation about any individual's testing or care.
- **Cognition appendix (wounded).** The companion appendix makes
  no circadian, diagnostic, or testing-time claim: its
  bottom-quartile composite (sample-defined, not a clinical cutoff) showed no detected move by attended session,
  its memory-score difference was concentrated in the cycle where
  cognition came at the end of the private interview, and evening
  attendees were few. Quote it only with that wound attached, and
  never as a ninth family member or a standalone record.

## Data source

All results come from NHANES public-use data (U.S. Centers for
Disease Control and Prevention / National Center for Health
Statistics). Raw participant-level data are **not** included
in this package and are not redistributed here.

- [NHANES continuous survey overview and laboratory
  documentation](https://wwwn.cdc.gov/nchs/NHANES/continuousnhanes/overviewlab.aspx?BeginYear=2011)
- Public-use data files are served from
  `https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/`
  (for example, the thyroid record downloads the 2007, 2009,
  and 2011 cycles from that path).

## Reproduce it

This bundle is a summary record: its tables are transcribed
from the source analyses below, and it ships no analysis code
of its own. Every member label has its own sibling record with
methods, code, results, and limits, and each reproduces from
the public NHANES files with the commands below (run from this
package's folder, `draw-time-labels/`, after cloning — the
commands use `cd ../<sibling>` paths; each downloads public-use data
from CDC/NCHS into scratch outside that package — raw data are
not redistributed here). Cite the sibling record, not this
bundle, for any single label's numbers. Each component record
below (thyroid, iron, white blood cells, blood pressure,
potassium, and the nulls panel) now records in its own package
an independent re-run (a separate team within the same
AI-assisted programme, not external peer review) and a
claims-audit pass, both completed 2026-12-29 — see each
package's `CHANGELOG.md` for the exact scope and match
tolerance (numeric-exact at printed precision, not
byte-identical overall, except where a package states
otherwise). Recording those checks does not make any component
Settled: every component stays **Preliminary**, no promotion is
logged for any of them, and this bundle — which records no
re-run or claims audit of its own — is promoted last, only
after its components, inheriting no status from them.

**Checker subset scope (read before treating `MATCH` as a full
audit).** This bundle's own `bash reproduce.sh` is an offline
transcription check of a subset only: thyroid percentages; iron
1999–2002 percentages and adjusted attended-evening contrast; white-blood-cell
per-cycle percentages and per-cycle adjusted attended-evening contrasts;
untreated blood-pressure percentages and adjusted attended-evening contrast;
potassium percentages, adjusted attended-evening contrast, and the 1999–2010
replication contrast; and the anti-TPO −2.28 pp (adjusted n = 8,491; vs ±2.0 pp bound) cell verbatim in both
nulls panels. Mechanically, it compares values in this package's
`results/headline-labels.csv` (and the anti-TPO string in
`results/nulls-panel.csv`) with the siblings' committed result files
at printed rounding — it does not read this README, so a number
mistyped only in the prose, tables, captions, or alt text above
would still print `MATCH`; a few adjusted contrasts (iron, blood
pressure, potassium) are checked against constants written in the
script rather than against this package's CSV, and sample sizes (including the `adjusted_n` column),
intervals, p-values, definitions, and source fields in the CSVs are
not checked. A missing sibling *file* fails the check, but for some
labels a missing sibling *row* is silently skipped rather than
failed, so `MATCH` alone does not prove every item in the subset
above was present and checked — count the `ok` lines. It does
**not** script-check, among other things: the
modern-era iron replication; pooled or subgroup white-blood-cell
contrasts; blood-pressure oscillometric, all-adults, held-out, or
2021–2023 values; potassium afternoon, evening-vs.-afternoon,
fasting-adjusted, interval, or 2021–2023 values; thyroid odds ratios;
the PHQ-9, calcium, equivalence-battery, and height rows; the
illustrative label counts; figure bytes, captions, or alt text; or
the prior-work citations. No transcription audit of those unchecked
items is recorded in this package, so expanding the script or
recording such an audit is a freeze decision still owed. `MATCH` therefore
means only that the checks that ran matched the siblings' committed
results — not that every bundle number was script-verified, not
that this README was checked, and not that any analysis was rerun.

### Thyroid (TSH) — `afternoon-tsh-nhanes`

```bash
cd ../afternoon-tsh-nhanes && bash reproduce.sh
```

Expected check: SCH 4.15% / 2.07% / 4.21% by attended session in
`results/by_session.csv`; afternoon-vs.-morning OR 0.50 in
`results/adjusted_odds_ratios.csv`. Figure 1 above is that
record's `figures/fig1_session_sch_quantiles.png`.

### Iron (TSAT) — `iron-tsat-session`

```bash
cd ../iron-tsat-session && bash reproduce.sh
```

That installs requirements, downloads the public files, reruns
the 1999–2006 and modern-era (2017–Mar 2020) analyses,
regenerates the figures, and prints a headline check. Expected
check: adults 1999–2002 TSAT < 20% = 28.9% / 32.4% / 50.2%,
adjusted attended-evening +21.73 pp, in `results/session_contrasts.csv`;
modern-era evening +19.14 pp in `results/modern_results.txt`.
Figure 2 above is that record's
`figures/fig1_labels_by_session.png`. The record stays
Preliminary (attended, not assigned sessions) with its four
named checks now run and no named check outstanding
(see Iron above); its independent re-run and claims audit are
recorded in the iron package's `CHANGELOG.md`, with no promotion
logged (see the per-component status list above).

### White blood cells (WBC) — `wbc-session-labels`

```bash
cd ../wbc-session-labels && bash reproduce.sh
```

Expected check: analytic n = 20,422 and pooled adjusted
evening +5.35 pp (leukocytosis) / −2.45 pp (leukopenia) in
`results/pooled_sensitivities.csv`; per-cycle values plotted in
Figure 3 are in `results/per_cycle.csv`. Figure 3 above is that
record's `figures/fig2_prevalence_by_session.png`.

### Blood pressure screening (HTN) — `htn-session-screening`

```bash
cd ../htn-session-screening && bash reproduce.sh
```

Expected check: untreated 2011–2018 adjusted attended-evening
+6.49 pp in `results/htn_session_results.csv`; held-out
2007–2010 evening +12.95 pp, 2021–2023 non-morning +3.19 pp,
and diagnosed-hypertension falsification −2.39 pp in
`results/htn_heldout_falsification.csv`.

### Potassium (K) — `evening-hypokalemia-session`

```bash
cd ../evening-hypokalemia-session && bash reproduce.sh
```

Expected check: discovery 2011–2018 hypokalemia by attended
session 3.49% / 4.95% / 6.90%, adjusted attended-evening +3.64 pp, in
`results/discovery_2011_2018.csv`; held-out 1999–2010
replication +2.90 pp (10/10 cycles positive with discovery)
and Aug 2021–Aug 2023 +0.27 pp (not significant) in
`results/replication_primary.csv`. Replication status:
**passed** for 1999–2010; the 2021–2023 label is
weak/attenuated, not confirmation.

### Nulls / falsification panel — `session-falsification-nulls`

```bash
cd ../session-falsification-nulls && bash reproduce.sh
```

Expected check: equivalence battery and anti-TPO exception
(adj. evening attendees −2.28 pp, p = .040, adjusted n = 8,491, exceeding the ±2.0 pp bound;
decomposition −0.44 / −10.04 / +0.21 pp) in
`results/falsification.csv` and `results/tpo_decomposition.csv`.
That record's one command also regenerates its PHQ-9 and
calcium rows from the public-use files and self-checks the
anti-TPO cell against the committed record.

This bundle supersedes an earlier four-label draft of the same
synthesis (December 29, 2026); that draft's unique content —
the modern-era iron replication, the fuller thyroid model, and
the illustrative label counts — is merged above, and there is
now one canonical draw-time bundle record.

## AI-use disclosure

This record — the underlying analyses, adversarial try-to-break reviews, this
write-up, and packaging this record — was produced with substantial AI
assistance (Muse agents directed by Tanmay Patil, December 29, 2026). All
numbers are outputs of the source analyses on the cited public-use data. This
record is Preliminary and has not been peer-reviewed; independent checking is
welcomed and should precede any citation or clinical use. Responsibility for the
work is Tanmay Patil's.

## How to cite

> Patil, T. (2026). *Several labels are more or less common by
> attended exam session.* (Thyroid, iron, white-blood-cell,
> blood-pressure screening, and potassium thresholds in NHANES.)
> Preliminary digital research record (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil),
> December 29, 2026. Biology Research Records, GitHub repository
> (`draw-time-labels/`). Source data: NHANES public-use files
> (CDC/NCHS), cycles as stated for each member record. Cite the
> commit you read and the date you accessed it.

Please cite the member record (for example
`afternoon-tsh-nhanes`) rather than this bundle when using a
single label's numbers, and retain the "Preliminary" status
and the attended-session caveat in any citation. Cite the
cognition companion appendix only as part of this bundle (it has
no standalone citation entry), retaining "Preliminary",
"wounded", and the interview-order caveat.

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

## License

Written notes, figures, and derived aggregate results in this
package are licensed under
[CC BY 4.0](LICENSE-CC-BY-4.0). Any code is licensed under
the [MIT License](LICENSE-MIT). NHANES public-use data are
not covered by either license, remain under their own terms,
and are not relicensed or redistributed here.

---

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#plain-language-summary)
