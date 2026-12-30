# Subclinical hypothyroidism labels differ by attended exam session: near-threshold TSH classification in NHANES 2007–2012

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Settled** — research record / working analysis, December 29, 2026. Not peer-reviewed.
Not clinical guidance.

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.
Session family: bundle [`../draw-time-labels/`](../draw-time-labels/);
falsification panel [`../session-falsification-nulls/`](../session-falsification-nulls/)
carries the selection language ("no material selection detected
in-cohort," never "selection excluded") — cite it alongside this record
when selection is at issue. Cite this record, not the bundle, for its numbers.

<a id="contents"></a>

**Contents:** [In plain language](#in-plain-language) ·
[Summary (structured, plain language, 290 words)](#summary-structured-plain-language-290-words) ·
[Claim](#claim) · [Headline results](#headline-results) ·
[Supporting checks](#supporting-checks) · [Methods](#methods) ·
[Limitations](#limitations) · [Prior work](#prior-work) ·
[Reproduction](#reproduction) · [AI-use disclosure](#ai-use-disclosure) ·
[Repository layout](#repository-layout) · [How to cite](#how-to-cite) ·
[License](#license)

## In plain language

Thyroid blood tests are often judged against one fixed cutoff, no matter
what time of day the blood was drawn. But the main thyroid signal hormone,
TSH, naturally rises and falls over the day. In this US survey (NHANES
2007–2012, 8,534 adults), the subclinical hypothyroidism label
(a mildly underactive-thyroid label) differed by attended session
(not assigned session): **4.15%** of morning attendees, **2.07%** of
afternoon attendees, and **4.21%** of evening attendees crossed the
threshold — an attended-evening rebound to about the morning level — while
free T4 did not change.

| Exam session | People (n) | Labeled subclinical hypothyroid |
|---|---|---|
| Morning | 4,160 | 4.15% |
| Afternoon | 3,032 | 2.07% |
| Evening | 1,342 | 4.21% |

*Percentages are survey-weighted (adjusted so the sample represents the US
adult population); n is the actual number of people.*

![Preview of Figure 1, repeated under Headline results. Two panels by attended morning, afternoon, and evening exam session (not assigned). Left: subclinical hypothyroidism prevalence is 4.15% in the morning, 2.07% in the afternoon, and 4.21% in the evening. Right: TSH quantiles are lower in the afternoon than in the morning or evening, relative to the dashed 4.5 mIU/L threshold.](figures/fig1_session_sch_quantiles.png)

This does not prove afternoon testing misses disease, or that morning
testing is "wrong" — it shows the label depends a lot on appointment time,
so draw session is part of the context of a borderline result.
That is consistent with existing guidance (2013 European Thyroid
Association, cited below) to repeat borderline tests at a
standardized time; this record itself makes no recommendation about
any individual's testing. Session was the one a person actually
attended, not strictly the session assigned to them (switching was
allowed), and fasting differs by session (morning visits bundled
overnight fasting; afternoon and evening fasting was similar). Earlier studies in smaller, selected patient groups found
similar time-of-day patterns (see [Prior work](#prior-work)); this record
estimates the pattern in a nationally representative sample.

**Words used below:** *NHANES* — the National Health and Nutrition
Examination Survey. *Session* — the morning/afternoon/evening exam
session a person actually attended (not assigned). *Draw time* —
the time of day blood was drawn. *TSH* — thyroid-stimulating hormone, the blood signal
that rises when the thyroid is underactive. *Free T4* — the thyroid hormone
itself. *Subclinical hypothyroidism (SCH)* — TSH above the cutoff
(> 4.5 mIU/L) while free T4 is still normal; a borderline label, not overt
disease. *Odds ratio (OR)* — how the odds of the label compare between
groups (0.50 ≈ half the odds). *Survey-weighted* — statistics adjusted for
how NHANES sampled people, so results estimate the whole US population.
*95% CI* — the range the true value plausibly lies in.

**Public data:** https://wwwn.cdc.gov/nchs/nhanes/ (raw data not redistributed here; download scripts and provenance are in this package).
**Licenses:** code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures, and derived aggregate data CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)); source data remain under their own terms.
**Reproduce (one command, from this folder):**

```bash
bash reproduce.sh
```

That downloads the public data and runs the full analysis pipeline; see
[Reproduction](#reproduction) for what each step does.

## Summary (structured, plain language, 290 words)

**Background:** TSH, a thyroid signal in blood, varies by time of day, yet screening often uses one fixed cutoff. Timing differences were reported in selected groups (Razvi 2020; Andersen 2015; Zhang 2021), and 2013 European Thyroid Association guidance advises same-time repeat testing. We asked whether subclinical hypothyroidism (SCH: high TSH, normal free T4) labels depend on attended session nationally.
**Methods:** NHANES 2007–2012 adults aged 18+, not pregnant, not taking thyroid medication, with TSH, free T4, and attended session (n = 8,534; 296 SCH cases). Sessions began 08:30, 13:30, and 17:30; switching was allowed, so attended session was not strictly assigned session. SCH meant TSH above 4.5 mIU/L with free T4 0.6–1.6 ng/dL. Analyses were population-weighted and adjusted for age, sex, race/ethnicity, season, and cycle.
**Results:** SCH prevalence by attended session was 4.15% morning, 2.07% afternoon, and 4.21% evening. Demographic-adjusted odds were 0.50 (95% CI 0.31–0.79) for afternoon versus morning, and demographic-adjusted 2.10 (1.18–3.75) for evening versus afternoon (fuller SES/health model: 1.82, 0.96–3.46, CI includes 1). Fasting was near-identical afternoon/evening (3.44 vs. 3.35 hours), so fasting alone cannot explain the attended-evening rebound; morning visits bundled overnight fasting, so a partial fasting contribution there is not excluded. The whole afternoon TSH distribution shifted ~17% lower; free T4 was flat. The dip was similar by thyroid-antibody status (adjusted odds ratios 0.50 positive, 0.47 negative), stronger in women than men (TSH ratios 0.77 vs. 0.89), mirrored in subclinical hyperthyroidism (2.12% afternoon, 1.42% morning), and absent at TSH ≥10, with few events.
**Conclusions:** Near-threshold SCH labels depend substantially on attended session. This is consistent with existing guidance (2013 ETA) to repeat borderline tests at a standardized time before labeling or treatment; it is not itself clinical guidance. This extends selected-population predecessors to a nationally representative sample; it does not identify a "correct" session.

## Claim

In NHANES 2007–2012 (n = 8,534 untreated, nonpregnant adults), the prevalence of
subclinical hypothyroidism (SCH; TSH > 4.5 mIU/L with normal free T4) was
**4.15% in attended morning exam sessions, 2.07% in attended afternoon sessions, and 4.21% in
attended evening sessions** (survey-weighted). The demographic-adjusted odds ratio for
afternoon vs. morning was **0.50 (three-decimal value 0.496, 95% CI 0.31–0.79)**.
Evening vs. afternoon: **demographic-adjusted OR 2.10 (three-decimal value 2.104,
95% CI 1.18–3.75)**; in the demographic + SES/health model
(complete-case n = 7,216) the evening OR was **1.82 (three-decimal value 1.824,
0.96–3.46, CI includes 1)**. Adding fasting hours to that set
(demographic + SES/health + fasting hours, `all_fast` in
`results_robustness.json`, same complete-case n = 7,216) gave an evening
OR of 1.82 (three-decimal value 1.819, 0.97–3.42, CI includes 1) and an
afternoon-vs.-morning OR of 0.69 (three-decimal value 0.694, 0.24–1.98); fasting is
near-collinear with the morning session, so that specification
extrapolates (see Supporting checks). The 2.104 figure is
demographic-adjusted and the 1.824 figure is demographic + SES/health,
and most of the attenuation from 2.104 to 1.824 is complete-case sample
composition (same-sample demographic-only refit 1.70). The whole TSH
distribution shifts multiplicatively by ~17% in the afternoon (unadjusted
geometric-mean ratio 0.83, 95% CI 0.79–0.87; demographic-adjusted 0.831,
0.795–0.869) — this is not only a threshold artifact — while
free T4 is essentially flat across sessions, as a falsification check would
predict if the gradient is TSH-specific. Near-threshold thyroid labels, on both
tails, appear to depend substantially on appointment session. The afternoon
dip is absent at TSH ≥ 10, but that tail has only 20 events (with the evening
point estimate highest) and is too imprecise for a session conclusion.

No prior NHANES analysis treating exam session as the exposure for TSH/SCH was
found in searches dated 2026-12-29 (see [Prior work](#prior-work)). That is a
statement about those searches, not a claim of priority.

## Headline results

Survey-weighted percentages/means (n and event counts are unweighted);
Taylor-linearized SEs over masked strata/PSU (strata nested in cycle,
design df = 49). Sessions began ~08:30 / ~13:30 / ~17:30 (2007–08
documentation; see limitations).

**TSH and free T4 levels, by session:**

| Session | n | TSH geometric mean (95% CI) | Free T4 GM |
|---|---|---|---|
| Morning | 4,160 | 1.647 (1.591–1.705) | 0.793 |
| Afternoon | 3,032 | 1.366 (1.313–1.422) | 0.781 |
| Evening | 1,342 | 1.691 (1.596–1.791) | 0.779 |

**Label prevalence, by session:**

| Session | SCH % (SE) [events] | TSH > 5.6 % | TSH ≥ 10 % [events] |
|---|---|---|---|
| Morning | 4.15 (0.52) [175] | 1.87 | 0.12 [8] |
| Afternoon | 2.07 (0.39) [64] | 0.88 | 0.32 [5] |
| Evening | 4.21 (1.07) [57] | 3.22 | 0.76 [7] |

- Afternoon − morning SCH difference: **−2.08 percentage points (95% CI −3.36 to −0.81, p = 0.002)**.
  Evening − afternoon: +2.14 pp (0.02 to 4.26, p = 0.049). Evening − morning: +0.05 pp (p = 0.96).
- TSH GM ratios (unadjusted): afternoon/morning 0.830 (0.792–0.869);
  evening/afternoon 1.237 (1.170–1.309); evening/morning 1.027 (p = 0.42).
- Adjusted SCH odds ratios (weighted logistic, survey sandwich):
  afternoon vs. morning unadjusted 0.488 (0.309–0.770); + age (quadratic)/sex/
  race-ethnicity/season/cycle **0.496 (0.312–0.788)**; + SES/health covariates
  0.547 (0.330–0.906), with a same-sample demographic-only refit of 0.557 —
  i.e., SES/health adjustment itself moves the OR by ~0.01; the rest is
  complete-case sample composition; demographic + SES/health + fasting
  hours (`all_fast`, complete-case n = 7,216) 0.694 (0.243–1.978), a
  specification that extrapolates because fasting is near-collinear with
  the morning session. Evening vs. afternoon OR: unadjusted
  2.079 (1.157–3.735); **demographic-adjusted 2.104 (1.180–3.753, p = 0.013)**
  — the headline evening contrast; demographic + fasting hours 2.104
  (1.182–3.744); demographic + SES/health (complete-case n = 7,216) 1.824
  (0.962–3.456, p = 0.065, CI includes 1), where the same-sample
  demographic-only refit is 1.697, so most of that attenuation is sample
  composition, not the added covariates; demographic + SES/health +
  fasting hours (`all_fast`, same n = 7,216) 1.819 (0.967–3.422,
  p = 0.063, CI includes 1), essentially unchanged from the
  SES/health estimate of 1.824. Every evening estimate above is labeled
  by its exact adjustment set: 2.104 is demographic-adjusted and 1.824
  is demographic + SES/health.
Adjusted odds ratios for the SCH label (from
`results/adjusted_odds_ratios.csv`):

| Comparison | Model | OR (95% CI) |
|---|---|---|
| Afternoon vs. morning | Unadjusted | 0.488 (0.309–0.770) |
| Afternoon vs. morning | Demographic-adjusted | **0.496 (0.312–0.788)** |
| Afternoon vs. morning | Demographic + SES/health (n = 7,216) | 0.547 (0.330–0.906) |
| Afternoon vs. morning | Demographic + SES/health + fasting hours (`all_fast`, n = 7,216) | 0.694 (0.243–1.978) |
| Evening vs. afternoon | Demographic-adjusted | **2.104 (1.180–3.753)** |
| Evening vs. afternoon | Demographic + fasting hours | 2.104 (1.182–3.744) |
| Evening vs. afternoon | Demographic + SES/health (n = 7,216) | 1.824 (0.962–3.456) |
| Evening vs. afternoon | Demographic + SES/health + fasting hours (`all_fast`, n = 7,216) | 1.819 (0.967–3.422) |

- Full machine-readable results: [`results/`](results/) (`by_session.csv`
  from `01_primary_analysis.py`; `adjusted_odds_ratios.csv` and
  `exceedance_by_session.csv` generated from the JSONs by
  `04_make_csvs.py`, each row carrying its source JSON key; and the complete
  JSON outputs of each analysis script). In `by_session.csv`, percentages
  and geometric means are survey-weighted; `n` and event counts are
  unweighted.

![Figure 1 repeated: subclinical hypothyroidism prevalence by attended session (not assigned) is 4.15% morning, 2.07% afternoon, and 4.21% evening, and TSH quantiles are lower in the afternoon than in the morning or evening.](figures/fig1_session_sch_quantiles.png)

*Figure 1. (A) SCH prevalence by attended session (survey-weighted %, 95% CI;
4.15 / 2.07 / 4.21%). (B) Survey-weighted TSH quantiles by attended session
(PSU-bootstrap 95% CIs); dashed line = 4.5 mIU/L SCH threshold.*

![Line chart of the share with normal free T4 and TSH above each threshold, by attended session (not assigned). The afternoon line is below the morning and evening lines at every threshold from 2.5 to 7.0 mIU/L; for example, above 2.5 it is 14.7% afternoon versus 23.0% morning and 21.8% evening, and above the 4.5 subclinical-hypothyroidism cutoff it is 2.07% versus 4.15% and 4.21%. Above 10 mIU/L there are only 20 events total, too few for an attended-session conclusion.](figures/fig2_exceedance.png)

*Figure 2. Survey-weighted % with normal free T4 and TSH strictly above
each threshold, by attended session. At >10 mIU/L there are only 20 events total
(8 / 5 / 7), too few for an attended-session conclusion.*

![Forest plot of afternoon-attendee-versus-morning-attendee odds ratios for subclinical hypothyroidism. The headline demographic-adjusted odds ratio is about 0.50, with a 95% confidence interval of about 0.31 to 0.79; most subgroup and sensitivity estimates are also below 1, though several confidence intervals include 1. The bottom mirror outcome, subclinical hyperthyroidism, is above 1 at about 1.48.](figures/fig3_forest.png)

*Figure 3. Attended-afternoon-vs-morning SCH odds ratios, demographic-adjusted
(age +quadratic, sex, race/ethnicity, season, cycle) except the
+SES/employment/health row, which adds those covariates (complete-case
n = 7,216). Whiskers = 95% CI; several subgroup CIs include 1. Bottom row
is the subclinical-hyperthyroidism mirror outcome.*

## Supporting checks

- **Fasting alone does not explain the rebound.** Survey-weighted mean fasting
  was 11.54 h (morning) vs. 3.44 h (afternoon) vs. 3.35 h (evening);
  fasting ≥8 h shares were 93.1 / 7.0 / 3.2% survey-weighted
  (91.6 / 7.7 / 4.1% unweighted). Afternoon and evening fasting is
  near-identical yet SCH odds differ by demographic-adjusted OR 2.10.
  Restricted to fasting < 8 h (n = 4,434 unweighted), survey-weighted SCH
  was 3.90 / 2.18 / 3.81% and the demographic-adjusted afternoon OR was
  0.62 (0.30–1.30). Adding fasting hours to the demographic model gives
  afternoon OR 0.565
  (0.242–1.321), but fasting is near-collinear with the morning session, so
  that specification extrapolates and is weakly identified; the clean
  contrasts are afternoon-vs.-evening at equal fasting plus morning-vs.-
  afternoon covariate balance.
- **Free T4 falsification.** Free T4 GM (unadjusted ratios): afternoon −1.4%,
  evening −1.7% vs. morning; evening/afternoon −0.3% (p = 0.70) — no
  rebound, ~10× smaller than the TSH gradient. Survey-weighted total T4 GM
  (7.71 / 7.60 / 7.63) and free T3 GM (3.22 / 3.11 / 3.17) move only a few
  percent across sessions, versus the
  ~17% afternoon TSH dip and ~24% attended-evening rebound.
- **Whole-distribution shift.** Weighted TSH quantiles (morning/afternoon/
  evening): median 1.68/1.36/1.72; 75th 2.45/2.02/2.38; 90th 3.40/2.91/3.34;
  95th 4.28/3.56/4.20. The afternoon/morning ratio is ~0.81–0.86 at every
  quantile. Exceedance gaps persist from TSH > 2.5 through > 7; at ≥ 10 the
  attended-afternoon dip is absent/reversed (0.12 / 0.32 / 0.76%, only 20 events), so
  the extreme tail is too imprecise to call session-invariant.
- **Anti-TPO strata.** Survey-weighted SCH by attended session
  (morning / afternoon / evening attendees) within anti-TPO-positive
  (> 9 IU/mL, n = 753): 14.5 / 7.7 / 17.7%, demographic-adjusted
  afternoon-attendee OR 0.50 (0.23–1.09); within anti-TPO-negative
  (n = 7,723; anti-TPO measured in 8,476 of 8,534):
  2.79 / 1.34 / 2.58%, afternoon-attendee OR 0.47 (0.26–0.87).
  Attended-session×anti-TPO interaction p = 0.99 (afternoon-attendee
  term, demographic +
  anti-TPO model). The antibody-positive point estimate is similar in size, though
  that stratum alone is imprecise (its CI includes 1).
  Anti-TPO positivity itself shows only a weak, largely compositional
  attended-session gradient, as expected for a trait marker.
- **Subgroups.** Demographic-adjusted afternoon log-TSH ratio within sex:
  women 0.77, men 0.89 (afternoon×female interaction p = 0.0016 in the
  demographic + sex-interaction model, `results_addendum.json`);
  age-invariant (<50 / 50–69 / ≥70 demographic-adjusted ratios all ≈ 0.83).
  Women 20–44 (n = 1,722): survey-weighted SCH 4.37 / 1.68 / 3.92%,
  demographic-adjusted OR 0.36 (0.14–0.93). Demographic-adjusted afternoon
  OR is near-identical within employed (0.47) and not-employed (0.47)
  strata. The attended-afternoon dip appears in every cycle (demographic-adjusted
  ORs 0.55 / 0.46 / 0.44 for 2007–08 / 2009–10 / 2011–12); the evening
  rebound is absent in 2009–10 (5 evening SCH events, unweighted) — the
  evening arm is the noisy one.
- **Mirror image.** Subclinical hyperthyroidism (TSH < 0.4, normal free T4;
  156 events): survey-weighted 1.42 / 2.12 / 1.33%, demographic-adjusted
  afternoon OR 1.48 (0.96–2.28,
  p = 0.073). TSH < 0.1 and overt hyperthyroidism show no session pattern.
- **Balance** (survey-weighted unless noted). Morning vs. afternoon are
  near-identical on age (45.9 vs. 46.3 y), female share (48.2 vs. 49.1%),
  race/ethnicity, season, cycle mix, PIR, education, marital status, BMI,
  smoking, diabetes, and self-rated health; the one gap is employment
  (63.2 vs. 58.9%, p = 0.045), and within-employment-strata
  demographic-adjusted ORs are near-identical (above). Evening attendees
  are younger (41.7 y) and more often employed (71.8%) — evening assignment
  is not
  ignorable, and adjustment strengthens rather than weakens the evening
  contrast.
- **Label-burden arithmetic (extrapolation; assumptions stated).** The analytic universe
  represents 196.1M US adults (2007–12 average). Applying session prevalences
  to the whole universe: all-morning testing implies ~8.15M SCH labels,
  all-afternoon ~4.06M, difference 4.09M (95% CI 1.58–6.59M). This assumes
  session prevalences transport to the counterfactual session for the same
  people, counts single-measurement screen-positive labels (guidelines require
  repeat testing), and describes the 2007–12 population, not today's.

## Methods

- **Data.** NHANES 2007–08, 2009–10, 2011–12 public-use files: THYROD
  (TSH `LBXTSH1`, free T4 `LBXT4F`, anti-TPO `LBXTPO`), DEMO, FASTQX (exam
  session `PHDSESN`: 0 = morning, 1 = afternoon, 2 = evening; fasting hours),
  RXQ_RX (past-month prescriptions); robustness covariates from OCQ, BMX, SMQ,
  DIQ, HUQ. Raw data are **not** redistributed here; see
  [Reproduction](#reproduction) for download instructions.
- **Sample flow.** THYROD pooled 11,638 → age ≥ 18: 10,038 → TSH + free T4 +
  session nonmissing: 9,207 → exclude pregnant (87): 9,120 → exclude
  thyroid-medication users (past-month levothyroxine/liothyronine/desiccated
  thyroid/methimazole/propylthiouracil etc. in RXQ_RX, 586): **analytic
  n = 8,534** (morning 4,160 / afternoon 3,032 / evening 1,342; 296 SCH
  events). No covariate missingness in the primary models.
- **Definitions.** SCH = TSH > 4.5 mIU/L with free T4 in 0.6–1.6 ng/dL (CDC
  NHANES reference interval for this assay; the codebook gives no range).
  Sensitivity thresholds > 5.6 and ≥ 10 also reported.
- **Weights.** 2007–08 THYROD covered all age ≥ 12 (MEC weight `WTMEC2YR`);
  2009–10/2011–12 THYROD was a 1/3 subsample (`WTSA2YR`). Primary 6-year
  weight = appropriate 2-year weight / 3. Sensitivity using `WTMEC2YR`/3 for
  all cycles: same pattern, slightly larger prevalences (4.55 / 2.42 / 4.76%).
- **Estimation.** Design-based SEs by Taylor linearization over masked
  strata/PSU with strata nested in cycle. Adjusted models: survey-weighted
  logistic regression (IRLS) and weighted linear models for log TSH / log free
  T4, both with survey sandwich variance. Model labels: "demographic-adjusted"
  = age (+quadratic), sex, race/ethnicity, season, cycle; "demographic +
  fasting hours" adds linear fasting hours (the spec keyed `full` in
  `results_primary.json`); "demographic + SES + health" adds education,
  income-to-poverty ratio, work status, marital status, BMI, smoking,
  diabetes, and self-rated health (complete-case n = 7,216);
  "demographic + SES/health + fasting hours" adds linear fasting hours
  to that set (the spec keyed `all_fast` in `results_robustness.json`,
  same complete-case n = 7,216). Quantile CIs: 500-rep PSU bootstrap
  (seed 20261229). Implemented directly in numpy/pandas/scipy — no survey
  package — so the variance machinery is auditable in
  [`analysis/`](analysis/).

## Limitations

- **Attended session ≠ assigned session.** NHANES randomly assigned
  participants to morning or afternoon/evening sessions, but switching was
  allowed, and people unable to fast (e.g., some diabetes-medication users)
  were excluded from morning sessions. The exposure is the session attended.
  Balance checks and adjustment mitigate but cannot eliminate selection
  concerns; evening attendees in particular are younger and more employed.
- **Fasting bundle.** Morning session is bundled with overnight fasting
  (survey-weighted mean 11.54 h vs. 3.44 h afternoon / 3.35 h evening;
  ≥8 h shares 93.1 / 7.0 / 3.2% weighted, 91.6 / 7.7 / 4.1% unweighted).
  The fasting-adjusted morning contrast is weakly identified;
  identification rests on the afternoon-vs.-evening contrast at
  near-identical fasting plus morning-vs.-afternoon balance.
- **No within-session clock time.** Only the session (start ~08:30 / ~13:30 /
  ~17:30 in 2007–08 documentation; no documentation was found that 2009–12
  differed, so equal start times are assumed) is recorded, and exam components
  were not in fixed order, so actual draw time spreads across the ~4-hour
  session. No clock-time cutoff can be estimated from these data. The evening
  rebound to full morning levels is earlier/larger than textbook TSH-nadir
  timing (16:00–20:00) alone predicts; late-skewed draw times within the
  evening session and evening composition may contribute.
- **Cross-sectional, single measurement.** No within-person counterfactual is
  estimated. SCH here is a single-measurement label; clinical diagnosis
  requires repeat testing. Nothing here identifies a "correct" session or
  supports a treatment claim.
- **Other.** Pregnancy ascertainment (`RIDEXPRG`) covers women 20–44 only
  (40 "cannot ascertain" retained); thyroid-medication exclusion is past-month
  prescription capture only; age is topcoded at 80; data are from 2007–12, so
  burden numbers do not describe the current US population. Extreme-value
  cells are small (20 SCH events at TSH ≥ 10).

## Prior work

TSH circadian variation is well documented in small paired physiology studies,
including within-person SCH cohorts where roughly half of morning SCH diagnoses
are lost on afternoon retesting, and in large clinical-lab time-of-day
reference-interval work. NHANES thyroid-profile papers (NHANES III; 1999–2002;
2007–2012) do not report exam session. The closest prior NHANES result found:
a 2025 NHANES 2007–2012 antioxidant–hypothyroidism paper whose Table 1 shows
exam session differing by hypothyroidism status (p = 0.003) and which includes
session as a covariate without reporting or interpreting session effects
(Chang et al., *BMC Endocrine Disorders* 2025;25:50,
https://pmc.ncbi.nlm.nih.gov/articles/PMC11853717/). Session-as-exposure
precedents in NHANES exist for other analytes (testosterone, ALT, fasting
glucose). One large infertility-cohort report found no AM/PM
TSH difference (Briton-Jones et al., *Fertility and Sterility* 2019;
not a full peer-reviewed paper — treat accordingly); the directly
comparable subgroup here (women 20–44) shows a large difference, with
candidate reconciliations including its noon AM/PM split vs. NHANES session
separation, arithmetic-mean reporting, and a selected, possibly treated
population. Note the other large infertility cohort, Zhang et al. (2021),
found the opposite: SCH prevalence fell with later sampling time
(28.57% → 10.67%). Key references (citation-checked 2026-12-29):

- Razvi S, et al. Sample timing, diagnosis of subclinical thyroid
  dysfunction and mortality in acute myocardial infarction: ThyrAMI1 study.
  *J Clin Endocrinol Metab* 2020;105(4):e1299–e1306.
  doi:10.1210/clinem/dgz143 (SCH risk highest 00:01–06:00, lowest
  12:01–18:00 in AMI patients).
- Andersen IB, et al. Standardised resting time prior to blood sampling and
  diurnal variation associated with risk of patient misclassification:
  Results from Selected Biochemical Components. *PLoS ONE*
  2015;10(10):e0140475. doi:10.1371/journal.pone.0140475
  (~20,000 outpatient TSH samples; clinically significant diurnal variation).
- Ehrenkranz J, et al. Circadian and circannual rhythms in thyroid
  hormones: determining the TSH and free T4 reference intervals based upon
  time of day, age, and sex. *Thyroid* 2015;25(8):954–961.
  https://pubmed.ncbi.nlm.nih.gov/26061389/
- Zhang Y, et al. Analysis of basal serum TSH, FT3, and FT4 levels based on
  age, sampling time in women with infertility. *BMC Women's Health*
  2021;21:317. doi:10.1186/s12905-021-01453-8
- Pearce SHS, et al. 2013 ETA Guideline: Management of Subclinical
  Hypothyroidism. *Eur Thyroid J* 2013;2(4):215–228.
  doi:10.1159/000356507 (several tests, ideally on blood drawn at the same
  time of day, are needed to establish a representative TSH baseline).
- Within-person SCH diurnal variation: Sviridonova MA, et al. Clinical
  significance of TSH circadian variability in patients with
  hypothyroidism. *Endocrine Research* 2013;38(1):24–31.
  https://pubmed.ncbi.nlm.nih.gov/22857384/ (n = 20 SCH women; ~50% not
  diagnosed in the afternoon).
- NHANES thyroid profiles: Hollowell JG, et al. *J Clin Endocrinol Metab*
  2002;87(2):489–499 (NHANES III),
  https://pubmed.ncbi.nlm.nih.gov/11836274/ ; Aoki Y, et al. *Thyroid*
  2007;17(12):1211–1223 (NHANES 1999–2002),
  https://pubmed.ncbi.nlm.nih.gov/18177256/
- Session timing/assignment: https://pmc.ncbi.nlm.nih.gov/articles/PMC3109249/ ,
  https://wwwn.cdc.gov/nchs/NHANES/continuousnhanes/overviewlab.aspx?BeginYear=2011

## Reproduction

Raw NHANES data are not included in this repository. One command
(downloads the public data, then runs every analysis step and prints a
headline check against the numbers above):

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

`reproduce.sh` needs Python 3 and an internet connection; clean
install is verified on Python 3.12.3 only, and other Python
versions are untested for this record, though the script's
fresh-install gate accepts Python 3.9–3.12, where the pins have
wheels, and refuses 3.13+ for a fresh install — that range is
wheel availability, not a verified-version claim. It uses your `python3`
only if it already has the exact pinned versions in `requirements.txt`;
otherwise it installs those pins into a `.venv` inside the scratch
directory and uses that — it never runs a bare `pip install`, which
fails on PEP 668 externally-managed Pythons (e.g. Debian/Ubuntu system
`python3`). If creating the virtual environment fails on Debian/Ubuntu,
install the venv support first (`sudo apt install python3-venv`, or the
the version-matched package, e.g. `python3.12-venv`)
and re-run. It then downloads the public data into scratch
(skipping files already there), and runs `analysis/01`–`04` in order, overwriting the
committed copies in `results/` and `figures/`, and checks the headline
numbers at printed precision (SCH 4.15 / 2.07 / 4.21% to two decimals;
adjusted ORs 0.496 / 2.104 / 1.824 each within 0.001), exiting nonzero
if they do not match within that tolerance. Step by step, the same thing is:

Environment record: the committed results were produced and verified
with Python 3.12.3, numpy 1.26.4, pandas 2.1.4, scipy 1.11.4, and
matplotlib 3.6.3 (an OS package; matplotlib 3.6.3 has no Python 3.12
wheel on PyPI, so it cannot be pip-installed into a fresh 3.12 venv).
`requirements.txt` therefore pins numpy/pandas/scipy to the verified
versions and matplotlib to 3.8.4, which installs on Python 3.12.
Numbers do not depend on the matplotlib version; figure rendering may
differ in minor details between 3.6.3 and 3.8.4, so figure bytes are
not expected to be byte-identical under the pinned 3.8.4. In the
pinned-environment cold run recorded in [`CHANGELOG.md`](CHANGELOG.md)
(internal rerun team), the 3 result CSVs were byte-identical, the 3 JSONs differed
only in float noise (max relative difference 1.1e-9), and the headline
numbers matched exactly at printed precision — numeric-exact overall,
not byte-identical overall. (An earlier independent rerun by a separate internal team,
did reproduce all 6 result files and 3 figures byte-identically in
that rerun's environment; see the changelog.)

```bash
python3 -m venv /path/with/room/.venv       # in scratch, outside this package
/path/with/room/.venv/bin/python -m pip install -r requirements.txt
export OPENBIOLOGY_SCRATCH=/path/with/room
/path/with/room/.venv/bin/python download_data.py            # fetches .xpt + codebooks from CDC/NCHS into scratch
/path/with/room/.venv/bin/python analysis/01_primary_analysis.py     # headline results; writes analytic_sample.csv.gz to scratch
/path/with/room/.venv/bin/python analysis/02_robustness.py           # SES/health adjustment, TPO strata, burden, etc.
/path/with/room/.venv/bin/python analysis/03_addendum_figures.py     # sex/employment strata + figures/
/path/with/room/.venv/bin/python analysis/04_make_csvs.py            # flat CSVs from the JSON outputs
```

`download_data.py` fetches, for each cycle suffix E (2007–08), F (2009–10),
G (2011–12), the files THYROD, DEMO, FASTQX, RXQ_RX, OCQ, BMX, SMQ, DIQ, HUQ
from `https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{2007|2009|2011}/DataFiles/`.
Equivalent manual download from the CDC NHANES website into your
scratch directory works the same (set `OPENBIOLOGY_SCRATCH` to it).
Scripts write aggregates to `results/` and `figures/` in the package;
raw files and the analytic sample stay in scratch. Runtime is a few minutes
total on a laptop. The committed `results/*.json` and figures are the outputs
of exactly these scripts on the public-use files.

## AI-use disclosure

This analysis — hypothesis screening, code, statistical checks, figures, this
write-up, and packaging this record — was produced with substantial AI
assistance (Muse agents directed by Tanmay Patil, December 29, 2026), including
adversarial self-review passes designed to kill the finding before it was kept.
All numbers above are outputs of the committed scripts on the cited public-use
data and can be reproduced end-to-end. This record is Settled (see CHANGELOG.md) and has not
been peer-reviewed; independent checking is welcomed and should precede any
citation or clinical use. An independent rerun (2026-12-29, audit by a separate internal team; fresh download) reproduced all 6 result files and 3 figures byte-identically in that rerun's environment; byte-identity is not claimed under the currently pinned environment, where a later cold run (2026-12-29, by another internal team) reproduced the 3 result CSVs byte-identically and the headline numbers exactly at printed precision, while the 3 JSONs differed only in float noise (max relative difference 1.1e-9) and figure bytes differed under matplotlib 3.8.4 vs. the committed 3.6.3 rendering. Both reruns are recorded in [`CHANGELOG.md`](CHANGELOG.md), as is a claims-audit pass (2026-12-29, audit by a separate internal team, with fixes by a further internal team applied and verified); the label is Settled (promotion logged in [`CHANGELOG.md`](CHANGELOG.md)), and the record is not peer-reviewed. Responsibility for the work is Tanmay Patil's.

## Repository layout

```
README.md                  this file
reproduce.sh               one-command reproduction (bash reproduce.sh)
download_data.py           fetch NHANES public-use files from CDC/NCHS
requirements.txt
analysis/
  01_primary_analysis.py   sample construction, headline estimates, primary models
  02_robustness.py         balance, SES/health adjustment, TPO/sex/age strata, burden
  03_addendum_figures.py   additional strata + figure generation
  04_make_csvs.py          adjusted_odds_ratios.csv + exceedance_by_session.csv
                           generated from the JSONs (with source keys)
figures/                   fig1–fig3 (generated by 03_addendum_figures.py)
results/                   by_session.csv, adjusted_odds_ratios.csv,
                           exceedance_by_session.csv, full JSON outputs
(scratch, outside package) downloaded NHANES files + derived analytic sample
```

## How to cite

This is a Settled, non-peer-reviewed research record. If you use these
results, cite the record and its status, e.g.:

> Patil T. Subclinical hypothyroidism labels differ by attended exam
> session: near-threshold TSH classification in NHANES 2007–2012.
> Settled research record (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil), December 29, 2026.
> Analysis code and aggregate results in this repository; source data:
> NHANES 2007–2012 public-use files (CDC/NCHS).

Please also cite the NHANES source data and the predecessor work in
[Prior work](#prior-work) (Razvi et al. 2020; Andersen et al. 2015;
Zhang et al. 2021; Pearce et al. 2013 ETA guideline) rather than presenting
the timing gradient itself as new.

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
public-use data) are not covered by either license, remain under their own
terms, and are not relicensed here; no raw participant-level source data
are included in this package.

---

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#in-plain-language)
