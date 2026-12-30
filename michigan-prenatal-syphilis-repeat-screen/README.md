# Michigan prenatal syphilis repeat screening: process gain, no consistent congenital syphilis reduction vs synthetic control

**Status: Preliminary. Not peer reviewed.**
This is a short research record, not medical advice and not a clinical guideline.

**AI disclosure:** AI-assisted synthesis and recomputation of public aggregate
sources. No individual-level data were used. Every number below can be
recomputed from the published aggregates with one command (see
[Reproduce](#reproduce)).

**Provenance:** Diesel & Macomber (2026) own the Michigan Medicaid screening
receipt; Cahill et al. (2026) own the synthetic-control congenital syphilis
evaluation. This record's contribution is only joining those two published
halves, adding the national secular counter below, and recomputing the
descriptive counterfactual arithmetic. It is a synthesis, not a new cohort
study.

## Plain-language summary

Syphilis is a bacterial infection. If a pregnant person has it and is not
treated in time, the baby can be born with it. That is called congenital
syphilis (CS). It can cause stillbirth and serious harm to the baby. A blood
test during pregnancy, followed by antibiotic treatment at least 30 days
before delivery, can prevent most cases.

Michigan Public Act 538 of 2018 took effect 28 March 2019. The statute
(MCL 333.5123) requires syphilis testing at the initial examination and again
in the third trimester, plus a delivery test if no record is readily
available, with refusal and medical exceptions. Michigan Department of
Health and Human Services guidance — separate from the statute — places the
repeat test at weeks 28–32. The source authors characterize the regime as
opt-out (done by default unless declined).

This record compares 2017 (before the law) with 2023 (after it), using
published data on 211,289 Michigan Medicaid deliveries from 2017 to 2023
(age 12 or older, Michigan residents, continuously enrolled in Medicaid for
the year before delivery; deliveries, not unique women). Medicaid is the
public health insurance program for people with low income. Screening
results describe this Medicaid cohort only — not all Michigan births.
Attribution is unproven throughout: there is one pre-law year, no screening
comparison state, and provider education, a 2023 Medicaid quality push,
secular awareness, coding changes, and COVID-era enrollment changes all sit
inside the window (details below).

What we found:

- **Almost everyone was already tested at least once, and that fell
  slightly.** About 92% were screened at some point each year on average,
  down 1.8 percentage points from 2017 to 2023. Early (first/second
  trimester) screening fell 4.0 percentage points. The source authors'
  "<10 percentage points = stable" rule is arbitrary; with about 30,000
  deliveries a year these moves are not noise.
- **The repeat test rose.** Screening in the study's early-third window
  (93 to 30 days before delivery — a proxy, defined below, not statutory
  compliance) rose from 37.1% in 2017 to 53.7% in 2023 (+16.6 percentage
  points on rounded cells; authors report +16.7 unrounded). Screening in
  both the early window and the early-third window rose from 30.1% to
  45.0% (+14.9 percentage points).
- **That rise is about the size of the national rise.** In US commercial
  claims, multiple syphilis tests in pregnancy rose from 28.8% to 43.9%
  (+15.1 percentage points, 2017–2021) — essentially Michigan's both-window
  gain, achieved nationally in four years without Michigan's mandate.
  Definitions and payer differ, so do not pool or subtract these series;
  but a ~15-point repeat rise does not need the Michigan law to explain it.
- **Descriptive counterfactual, not law-caused:** about 5.1k more 2023
  deliveries had at least one early-third-window screen than at 2017 rates
  (5,133 using the rounded +16.6 points; about 5,164 using the authors'
  unrounded +16.7). These are deliveries with a screen, not tests, not
  people treated, and not law-attributable. Even so, 46.3% of 2023
  deliveries still had no early-third-window screen, and 55.0% were not
  screened in both windows.
- **Gains were smallest where burden was highest.** Wayne County gained
  under 10 percentage points and crossed from above the state level in
  2017–18 to below it in 2023, while lower-risk/non-Wayne counties gained
  over 20 points (subgroup cells are figure-only in the source; no exact
  subgroup percentages are quoted here). Non-Hispanic Black women gained
  less from a higher 2017 baseline; their 2023 level is unpublished, so no
  level-disparity claim is made. Geographic risk was classified by 2023
  rates and applied to all years.
- **Congenital syphilis showed no consistent reduction.** Statewide CS rose
  from 9.0 to 53.8 cases per 100,000 live births, 2017–2023 (authors:
  +498%; +497.8% recomputed from the rounded rates). Cahill et al.'s
  synthetic control (Michigan vs a weighted blend of 18 states matching
  Michigan's pre-expansion requirement, 2020–2023) found +1.3% in the main
  model (p = 0.64) and +19.2% on a log scale in an augmented model
  (p = 0.02; not significant without the log scale) — no consistent
  reduction, and not a clean null either. The augmented increase does not
  show the law raised CS (ascertainment and small counts, about 55 CS
  births in Michigan in 2023, make log-scale estimates fragile; comparator
  states adopting mandates after 2018 may also contaminate the blend toward
  null). This is an underpowered, model-sensitive null: absence of a
  detected divergence, not proof of no effect and not proof of harm.

In short: repeat screening rose in Michigan Medicaid, by about as much as it
rose nationally; gains lagged in the highest-burden county; early and
ever-screening fell; and CS showed no consistent divergence from synthetic
control. This record does **not** show that any CS cases were prevented.
Getting a test is not the same as getting treated in time, and treatment
timing is not measured here.

## Results

Counts marked "~" are recomputed from published rounded percentages times
that year's deliveries, so they are approximate. Screening percentages use
eligible Medicaid deliveries that year as the denominator. The CS rate uses
all Michigan live births. Do not divide one by the other.

| Measure | 2017 | 2023 | Change |
|---|---|---|---|
| Eligible Medicaid deliveries (denominator) | 28,898 | 30,923 | 211,289 total, 2017–2023 |
| Screened at any point in pregnancy | ~92%/yr average (endpoint unpublished) | endpoint unpublished | −1.8 percentage points |
| Screened in first or second trimester | ~82.3%/yr average; implied 83.9% in 2017 | implied 79.9% in 2023 | −4.0 percentage points |
| Screened in early-third window (93–30 days before delivery) | 37.1% (~10,721 deliveries) | 53.7% (~16,606 deliveries) | +16.6 pp rounded (+16.7 authors, unrounded) |
| Screened in both windows (early + early-third; proxy, see below) | 30.1% (~8,698) | 45.0% (~13,915) | +14.9 percentage points |
| Early screen but no repeat (the gap) | 53.8% | 34.9% | −18.9 percentage points |
| Only screen under 30 days before delivery (too late for the ≥30-day adequate-treatment criterion) | 7.7% | 9.5% | +1.8 percentage points |
| US commercial claims: multiple syphilis tests in pregnancy (secular counter; different definitions/payer) | 28.8% (2017) | 43.9% (2021) | +15.1 percentage points |
| Congenital syphilis, statewide, per 100,000 live births (all births, not Medicaid cohort) | 9.0 | 53.8 | +498% authors (+497.8% from rounded rates) |
| Synthetic-control estimate, CS, 2020–2023 (statewide vs 18-state blend) | — | +1.3% main model (p = 0.64); +19.2% log-scale augmented (p = 0.02), non-log not significant | No consistent reduction |

Notes on the table:

- "Percentage points" (pp) is the simple difference between two percentages.
  The source paper labels several pp changes as "%"; they are pp here.
- Descriptive counterfactual: 30,923 deliveries in 2023 × 16.6% ≈ 5,133
  more deliveries with an early-third-window screen than at 2017 rates
  (about 5,164 at the authors' unrounded +16.7 pp), and × 14.9% ≈ 4,608
  more both-window deliveries. Deliveries, not tests; descriptive
  difference, not law-attributable.
- Window proxy honesty: the study's windows are 280–94 days (early),
  93–30 days (early-third), and under 30 days (late-only) before delivery.
  Both-window is the authors' proxy, not statutory or guideline concordance:
  the early window includes the second trimester, and 93–30 days is roughly
  weeks 26.7–35.7 at term, versus MDHHS guidance of weeks 28–32. There is
  no gestational-age data, so preterm deliveries are misclassified by
  days-before-delivery timing. True guideline-concordant share is below
  45.0% by an unknown amount. "Concordant" is not used unqualified here.
- Cohort composition changed: federal COVID continuous coverage
  (March 2020–March 2023) mechanically expanded the one-year-continuous-
  enrollment filter. Denominators rose to 32,334 in 2022 (+11.9% vs 2017)
  even as Michigan births fell. Retained enrollees differ from churn-prone
  enrollees; the sign of any bias in measured screening is unknown. The
  cohort is not a stable sentinel population as stated.
- Screening is identified from Medicaid claims (proprietary algorithm, no
  lab validation in the source). Claims may undercount screening, and
  repeat-targeted coding or order-set changes could raise measured repeat
  screening while ever-screened stays flat. That cannot be ruled out here.

![Bar chart comparing 2017 and 2023 for Michigan Medicaid deliveries. Early-third-window screening rose from 37.1 percent to 53.7 percent. Screening in both windows rose from 30.1 percent to 45.0 percent. The gap group, screened early with no repeat, fell from 53.8 percent to 34.9 percent. All values are also in the results table above.](figure.png)

*Figure: repeat screening rose and the no-repeat gap shrank, 2017 vs 2023,
in Michigan Medicaid deliveries. The same numbers are in the table above,
so the figure is not needed to get the results. The national secular rise
and the CS outcome are in the table, not the figure.*

## Words we use, defined

- **Congenital syphilis (CS):** syphilis passed from a pregnant person to
  the baby during pregnancy or delivery.
- **Trimester:** one third of a pregnancy. The third trimester is roughly
  weeks 28 to delivery.
- **Early-third window (in this record):** 93 to 30 days before delivery,
  the window the source study used, chosen so a positive test can still
  leave time for treatment at least 30 days before delivery. It is not
  identical to the MDHHS 28–32-week guidance window.
- **Both windows:** screened in the early window (280–94 days before
  delivery) and again in the early-third window. A proxy, not proof of
  statutory compliance.
- **Opt-out screening:** the test is done by default; the patient can
  decline. The statute also has refusal and medical exceptions.
- **Medicaid:** the joint federal–state health insurance program for people
  with low income. This record covers continuously enrolled Michigan
  Medicaid deliveries only.
- **Claims:** billing records sent to the insurer. Screening timing here is
  estimated from claim dates relative to the delivery date, not charts.
- **Synthetic control:** a comparison built by weighting other states so
  the blend matches Michigan before the law; Michigan's later path is
  compared with that blend. Here the blend used 18 comparator states.
- **p-value:** how surprising a result would be if there were truly no
  effect. p = 0.64 is not surprising; results are usually called
  "statistically significant" only below p = 0.05.

## What this record does not show

- **It does not show cases prevented.** No CS cases averted were
  demonstrated. Screening receipt is not a health outcome, and the CS null
  does not falsify screening efficacy in general — only that this mandate
  as implemented produced no detectable population CS divergence by 2023.
- **Treatment is not measured.** Positives, treatment at least 30 days
  before delivery, partner treatment, and penicillin supply are all
  unmeasured. Screens near 30 days before delivery can also be too late
  for the adequate-treatment criterion.
- **Medicaid cohort only, with exclusions.** Age 12+, Michigan residents,
  one year of continuous enrollment — excluding late enrollees and people
  with no prenatal care. Nationally, 37.9% of 2022 US CS cases (1,426 of
  3,761) had no documented prenatal care — a group a clinic screening law
  cannot reach. Results may not apply to privately insured or uninsured
  patients. Do not pool these levels with New York City, Illinois, other
  Medicaid, or commercial-claims levels, which use different windows.
- **Cause is not proven, for screening or CS.** Before-and-after, one
  pre-law year, no screening comparator, no confidence intervals in the
  source. Rivals: provider education, the 2023 Medicaid quality push,
  secular awareness as CS surged nationally (US CS +333.6%, 2017–2023),
  coding/capture change, and COVID continuous-coverage composition.
  "Coincided with" is the strongest defensible verb.
- **Outcome and process populations differ.** Screening is Medicaid-only;
  CS and the synthetic control are statewide, all births. The join is
  ecological.
- **Late-only screening rose** from 7.7% to 9.5%, and a majority of 2023
  deliveries (55.0%) were still not screened in both windows, about
  4.75 years after the law took effect.

## The law, in layers

- **Statute:** Michigan Public Act 538 of 2018 (MCL 333.5123), passed
  December 2018, effective 28 March 2019: syphilis testing at the initial
  examination and in the third trimester, delivery test if no record is
  readily available, refusal/medical exceptions.
- **Guidance:** MDHHS places the repeat test at weeks 28–32.
- **Characterization:** the source authors describe the regime as opt-out.
  That word is theirs, not quoted statute text here.

## Reproduce

One command, from this folder:

```bash
python3 reproduce.py
```

It recomputes every headline number from the published aggregates, checks
them against `data/aggregates.csv`, and redraws `figure.png` if matplotlib
is installed. It prints `All checks passed.` on success. No downloads and
no individual-level data are involved. The national secular counter and
synthetic-control cells are transcribed published aggregates, labelled as
such in the CSV, not recomputed from microdata.

## Data

- `data/aggregates.csv` — aggregate numbers used here, one row per measure,
  with units, denominators, and notes. Aggregates only; no
  participant-level data.

## Sources

- Diesel & Macomber (2026), Michigan Medicaid prenatal syphilis screening
  trends 2017–2023 (the screening receipt):
  <https://pmc.ncbi.nlm.nih.gov/articles/PMC12890260/>
- Cahill et al. (2026), synthetic-control evaluation of Michigan's law and
  congenital syphilis (the outcome half):
  <https://scholarworks.gvsu.edu/mjph/vol13/iss1/5/>
- US commercial-claims multiple-test trend 2017–2021 (secular counter;
  different definitions/payer, do not pool):
  <https://pmc.ncbi.nlm.nih.gov/articles/PMC13823188/>
- Michigan law, MCL 333.5123:
  <http://www.legislature.mi.gov/Laws/MCL?objectName=MCL-333-5123>
- CDC MMWR on congenital syphilis and prenatal care (37.9% no documented
  prenatal care, US 2022):
  <https://www.cdc.gov/mmwr/volumes/72/wr/pdfs/mm7246e1-H.pdf>
- CDC summary of prenatal syphilis screening laws:
  <https://www.cdc.gov/syphilis/media/pdfs/2025/09/Prenatal-Syphilis-Screening-Laws-2025.pdf>

## Licenses

- Code (`reproduce.py`): MIT License — see `LICENSE`.
- Written text, figure, and derived aggregate data: Creative Commons
  Attribution 4.0 International (CC BY 4.0) — see `LICENSE-CC-BY-4.0`.
- Source publications and government data remain under their own terms and
  are not relicensed here.

**Status reminder: Preliminary, AI-assisted, not peer reviewed.**
