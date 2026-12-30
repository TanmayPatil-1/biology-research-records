# Anaemia haemoglobin cutoffs above age 65 — NHANES healthy-reference check

[Back to Biology Research Records — index of all records and their status labels](../README.md)

New here? Start with the [plain-language summary](#plain-language-summary), then read the
preliminary warnings and caveats in full before quoting any number.

**Status: Preliminary** — research record / working analysis, December 29, 2026. Not
peer-reviewed. Not clinical guidance. Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil). This record makes no first, discovery, or priority claim.

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Key numbers](#key-numbers) · [Question](#question) ·
[Reframed claim (preliminary, conditional, Braat-inspired)](#reframed-claim-preliminary-conditional-braat-inspired) ·
[⚠️ Caveats — read first](#caveats-read-first) · [Results](#results) ·
[Methods (summary)](#methods-summary) ·
[Replication / adversarial checks](#replication-adversarial-checks) ·
[Reproduce (one command)](#reproduce-one-command) ·
[How to cite](#how-to-cite) · [Reproduce details](#reproduce-details) ·
[Data provenance and redistribution](#data-provenance-and-redistribution) ·
[AI-use disclosure](#ai-use-disclosure) · [References](#references) ·
[License](#license)

## Plain-language summary

Anaemia (anemia in U.S. spelling) means too little haemoglobin
(hemoglobin, the oxygen-carrying protein in blood). The World
Health Organization (WHO) cutoff is below 130 g/L for men and below 120 g/L for
women — but that cutoff was only evidenced up to age 65. Above 65 there
is no WHO cutoff, so the younger cutoff is often just carried over.

This record asks what "healthy" haemoglobin looks like above 65 in
NHANES (the National Health and Nutrition Examination Survey)
2015–2023, after excluding people with signs of illness. The
answer depends on age: at 66–70 the healthy low end is close to the
carried-over cutoff, but by 76–80 it is lower — men 116.5 g/L, with
15.3% of healthy men below 130; women 118.4 g/L, whose uncertainty
range (115.0–122.0) includes 120, so the women's result does not rule
out the carried-over cutoff. An earlier single pooled number for all
ages 66–80 has been **withdrawn** — it hid this age pattern and changed
too much with definitions. This describes a healthy distribution; it
does not by itself say where treatment cutoffs should sit.

**Words used below:** *5th centile (p5)* = the value below which 5% of
healthy people fall (the statistical basis of the WHO cutoff);
*CI* = confidence interval (uncertainty range); *Braat-inspired
(MCV≥80 proxy), mmc1 unverified* = this record takes its question from
Braat et al., who could not estimate healthy haemoglobin above 65, but
uses its own, looser "healthy" rules — including red-cell size (MCV) as
a stand-in for iron status — and has not human-checked Braat's exact
supplement codings. It is not a replication of Braat's method.

| Age 76–80, healthy reference | p5 (g/L) | 90% CI | Below carried-over cutoff |
|---|---|---|---|
| Men | 116.5 | 116.0–120.1 | 15.3% below 130 |
| Women | 118.4 | 115.0–122.0 (includes 120) | 5.5% below 120 |

![Preview of Figure 1, repeated under Results: three panels, preliminary healthy-reference haemoglobin 5th centile, NHANES 2015–2023. A by age: men fall 129.2 g/L at 66–70 to 123.7 at 71–75 and 116.5 at 76–80 including 80+ (Rao–Wu 90% CI 116.0–120.1, below carried-over 130 cutoff); women 124.0, 124.0, 118.4 g/L (115.0–122.0, includes carried-over 120 cutoff). B and C: per-cycle heterogeneity and exclusion-definition sensitivity. The centile is not a clinical cutoff.](results/figure1_p5_by_age_sex.png)

*Figure 1 preview (repeated under Results): healthy-reference
haemoglobin 5th centile falls with age above 65 (full caption under
Results).*

> **PRELIMINARY — Braat-inspired, age-graded reframe after replication and adversarial
> checks.** This is an unreviewed, AI-assisted research record, not a proposed clinical
> cutoff and not a claim ready for citation as a finding. It is **Braat-inspired, not
> Braat-exact and not a Braat replication**: the question and estimand (healthy-reference
> haemoglobin 5th centile above age 65, where WHO 2024 published no cutoff and Braat et al.
> reported insufficient data) follow Braat et al. (*Lancet Haematology* 2024), but the
> exclusion set is our own pre-stated approximation — it retains diabetes, medications,
> alcohol use, and recent illness, which Braat's general rules excluded, and it uses MCV ≥80
> as a proxy for iron status because ferritin above 65 exists in NHANES only for 2017–Mar
> 2020. Whether Braat's NHANES-specific codings in the supplement (mmc1) match ours is
> **unverified**; a human check of mmc1 is the outstanding gate, and it could change the
> label or the numbers. The original pooled 66–80 headline has been **withdrawn** (see
> below); the reframed claim is age-graded only. Age-band confidence intervals under full
> survey-design variance are computed (table 8) and the replication scripts are packaged in
> `code/` (scripts 04–13); those two former gates are closed, the mmc1 gate is not. Read the
> caveats before the results; several of them could change the numbers materially. Home: the standalone `biology-research-records` repository (relative links only; this
> package is not part of any upstream fork). First released in
> `biology-research-records` v0.1.0-preliminary, 2026-12-29.

> **⛔ Claims this record does not support — do not quote this package as showing any of
> these:**
> 1. **Pooled 66–80 headline** in any form ("men 124 / women 122", "sex gap collapses to ~2
>    g/L", "130 too high above 65", pooled "refuted–too high" verdict). Pooled numbers are
>    quotable only inside the definition ladder (raw pooled MEC, table 7: 124.0 → 127.2 →
>    129.0 → 131.5 g/L, men) with CI + per-cycle heterogeneity.
> 2. **"Braat-exact" / "Braat method" / "Braat replication"** for our estimates — only
>    "Braat-inspired (own pre-stated exclusions, MCV≥80 proxy; not a Braat replication),
>    mmc1 codings unverified". Even "Braat-like" overstates the closeness: our set retains
>    diabetes, medications, alcohol, and recent illness.
> 3. **Women 76–80 below 120** — the design estimate is 118.4 g/L with 90% CI 115.0–122.0,
>    which **includes** 120 and does not exclude it.
> 4. **p5 ≠ clinical cutoff** — no "lower the cutoff" recommendation follows from a
>    healthy-reference centile (see caveat 8; Zakai 2005, Culleton 2006). A lower
>    healthy-reference p5 does not show that haemoglobin between the p5 and 130/120 g/L is
>    safe in older adults.

Responsibility for the work is Tanmay Patil's. Status does not transfer or inherit through
citation, grouping, or linking.

## Key numbers

Preliminary and conditional (see the banner and caveats above and
below): pooled NHANES 2015–2023, Braat-inspired healthy-reference
exclusions (own pre-stated set, MCV≥80 proxy; not a Braat replication),
mmc1 codings unverified, duration-pooled
with the 2021–23 phlebotomy weight (primary scheme), full-design
variance. The 76–80 band includes everyone top-coded at 80 (80+).
A healthy-reference 5th centile (p5) is not a clinical cutoff.

Read each row in full, with its labels and qualifiers, before quoting a number. Each row gives, in order: n_healthy; p5 (g/L); Rao–Wu 90% CI; Woodruff 90% CI; % healthy below carried-over cutoff.

- **66–70 men:** n_healthy 214; centile (g/L) 129.2; Rao–Wu CI 126.6–136.0; Woodruff CI 114.5–136.0; below cutoff 5.0% below 130.
- **66–70 women:** n_healthy 213; centile (g/L) 124.0; Rao–Wu CI 121.9–126.0; Woodruff CI 117.4–126.0; below cutoff 2.5% below 120.
- **71–75 men:** n_healthy 143; centile (g/L) 123.7; Rao–Wu CI 113.9–131.3; Woodruff CI 112.8–129.1; below cutoff 8.4% below 130.
- **71–75 women:** n_healthy 150; centile (g/L) 124.0; Rao–Wu CI 121.5–124.2; Woodruff CI 120.0–124.5; below cutoff 1.8% below 120.
- **76–80* men:** n_healthy 174; centile (g/L) 116.5; Rao–Wu CI 116.0–120.1; Woodruff CI 115.0–120.2; below cutoff 15.3% below 130.
- **76–80* women:** n_healthy 194; centile (g/L) 118.4; Rao–Wu CI 115.0–122.0 (includes 120); Woodruff CI 115.0–122.0 (includes 120); below cutoff 5.5% below 120.

The 76–80 minus 66–70 decline is men −12.7 g/L (Rao–Wu 90% CI
−19.0 to −7.6) and women −5.6 g/L (−9.3 to −1.5); the men's 71–75
step is inconclusive (−5.4, −17.5 to +3.1), and at 66–70 in men the
two CI methods disagree materially (Rao–Wu 126.6–136.0 vs Woodruff
114.5–136.0). The earlier pooled 66–80 headline is **withdrawn** and
is not a key number here — pooled values are reported below only
inside their definition ladder, with CIs and per-cycle heterogeneity.
Source tables:
[results/table8_age_bands_design_cis.csv](results/table8_age_bands_design_cis.csv),
[results/table9_age_band_contrasts_rao_wu.csv](results/table9_age_band_contrasts_rao_wu.csv).

## Question

The WHO 2024 *Guideline on haemoglobin cutoffs to define anaemia* defines
anaemia as haemoglobin (Hb) <130 g/L in men and <120 g/L in non-pregnant
women **for ages 15–65 only**. No WHO cutoff is published above age 65;
Braat et al. (*Lancet Haematology* 2024), the WHO-commissioned analysis
behind the guideline, state there were insufficient data for adults older
than 65. In practice, 130/120 g/L is extrapolated to older adults (e.g.
CDC/NCHS Data Brief 519 applies <13.0/<12.0 g/dL to ages "15 and older";
KDIGO's anaemia-in-CKD definition (<13.0 g/dL males, <12.0 g/dL females,
adults and children >15 years; KDIGO 2012, retained 2026) and laboratory
reference intervals likewise carry no upper age term).

We asked: in a modern open healthy-reference sample aged over 65, what is
the 5th centile of Hb (the statistical definition underlying the WHO
cutoffs), and does a single extrapolated cutoff describe it? Criteria,
exclusions, and verdict rules were written down before downloading data
([PRESTATED_CRITERIA.md](PRESTATED_CRITERIA.md), 2026-12-29). A replication
check later the same day (proper survey weights/design variance,
per-cycle heterogeneity, exclusion-set sensitivity, novelty check, and an
independent recomputation) withdrew the original pooled
headline and reframed the claim as age-graded. This README reflects that replication check;
[CHANGELOG.md](CHANGELOG.md) lists what changed and why.

## Reframed claim (preliminary, conditional, Braat-inspired)

> Using our own pre-stated healthy-reference exclusions in NHANES
> 2015–2023 — Braat-inspired, not Braat-exact and not a Braat
> replication (MCV≥80 proxy for iron status; diabetes, medications,
> alcohol, and recent illness retained; Braat supplement codings in
> mmc1 unverified) — haemoglobin 5th centiles decline with age above
> 65: men 129.2 (66–70) → 123.7 (71–75) → 116.5 g/L (76–80, including
> everyone top-coded at 80; Rao–Wu 90% CI 116.0–120.1, 15.3% of healthy
> men below 130); women 124.0 → 124.0 → 118.4 g/L (76–80 90% CI
> 115.0–122.0, which includes 120 and does not exclude it; 5.5% below
> 120). The 76–80 minus 66–70 decline is −12.7 g/L in men (90% CI
> −19.0 to −7.6) and −5.6 g/L in women (−9.3 to −1.5). A single
> extrapolated cutoff with no age term does not describe the healthy
> older distribution in men under this exclusion definition; the
> women's 76–80 estimate does not by itself exclude the extrapolated
> 120 g/L cutoff. Neither statement is a proposed clinical cutoff: a
> healthy-reference 5th centile is not a treatment threshold (caveat 8).

Supporting points, all preliminary:

- **Age gradient (the reframed headline).** Pooled 2015–2023,
  Braat-inspired exclusions (own pre-stated set, MCV≥80 proxy), mmc1
  codings unverified, duration-pooled with the
  2021–23 phlebotomy weight (primary scheme), full-design variance
  (54 strata, 109 PSUs; Woodruff + paired Rao–Wu bootstrap B = 2000):
  men p5 129.2 (66–70) → 123.7 (71–75) → 116.5 g/L (76–80, Rao–Wu 90% CI
  116.0–120.1, 15.3% of healthy men below 130); women 124.0 → 124.0 →
  118.4 g/L (76–80 Rao–Wu 90% CI 115.0–122.0, which does **not** exclude
  120). The 76–80 minus 66–70 decline is men −12.7 (Rao–Wu 90% CI
  −19.0 to −7.6) and women −5.6 g/L (−9.3 to −1.5); the 71–75 step is
  inconclusive in men (−5.4, −17.5 to +3.1). At 66–70 the two CI methods
  disagree materially in men (Rao–Wu 126.6–136.0 vs Woodruff
  114.5–136.0), so "roughly consistent with 130 at 66–70" is a
  point-estimate statement, not a precise one. Duration-pooled MEC
  sensitivity points are near-identical (men 128.9 → 123.6 → 116.5; women
  124.0 → 124.0 → 118.3); raw pooled MEC moves 66–70 men to 131.8, itself
  a reason for caution (see caveats). The decline after ~70 appears in
  both sexes and, for men, in every cycle separately.
  ([results/table8_age_bands_design_cis.csv](results/table8_age_bands_design_cis.csv),
  [results/table9_age_band_contrasts_rao_wu.csv](results/table9_age_band_contrasts_rao_wu.csv))
- **Pooled 66–80 headline: withdrawn, do not headline.** The pooled
  estimate is unchanged by CDC-correct duration pooling (men 124.0,
  women 122.0 g/L, gap 2.0), but (i) men's pooled p5 is
  exclusion-definition-dependent: 124.0 (Braat-inspired primary set) → 127.2 raw / 127.0
  duration-weighted (+diabetes exclusion) → 129.0 (Braat-closest-expanded,
  pre-Tukey; 131.5 with Braat's Tukey outlier step, which mechanically
  truncates the tail being estimated); (ii) the pooled sex gap (~2 g/L) is
  an average over heterogeneous cycles (per-cycle gaps +2.8 / −3.2 /
  +10.6 g/L) and leave-one-cycle-out deletions flip the pre-stated
  verdicts; (iii) proper design variance widens the men's 90% CI to
  117–127 g/L. "130 too high above 65 / sex gap gone" is therefore **not**
  defensible as a pooled statement. ([results/table1_pooled_mcv_variant.csv](results/table1_pooled_mcv_variant.csv),
  [results/table2_sex_gap_mcv_variant.csv](results/table2_sex_gap_mcv_variant.csv),
  [results/table7_exclusion_sensitivity_66_80.csv](results/table7_exclusion_sensitivity_66_80.csv))
- **Calibration.** At 18–65 the same MCV-proxy variant gives men 136.0 /
  women 119.0 g/L (CDC duration-weighted; raw-pooled men 135.0), close to
  Braat et al.'s pooled 134.9 / 119.7 g/L. Calibration at 18–65 does not
  prove the MCV proxy is unbiased at 66–80 (caveat 4).
- **Ferritin variant.** Ferritin was measured in older adults only in
  2017–Mar 2020. That single cycle gives 66–80 p5 men 124.9 g/L
  (Woodruff 90% CI 115.3–127.0, n_healthy = 152, 13.0% below 130) and
  women 124.0 (122.3–125.3, n_healthy = 163). The men's CI width
  (11.7 g/L) exceeds the pre-stated 10 g/L limit, so the ferritin men's
  estimate is **inconclusive on precision**, not confirmatory.
  ([results/table3_ferritin_single_cycle_2017_2020.csv](results/table3_ferritin_single_cycle_2017_2020.csv))

**Novelty, stated narrowly.** The broad phenomenon is not new: Looker et
al. (1997, NHANES III) reported a healthy-reference cutoff of <124 g/L for
men ≥70; SENIORLAB and Beutler & Waalen (2006) published related older-age
limits; geriatrics reviews have questioned the postmenopausal sex gap for
years. A literature search on 2026-12-29 found no Braat-inspired (own pre-stated
exclusions, MCV≥80 proxy; mmc1 codings unverified) healthy-reference
5th-centile estimate for the age range WHO 2024 left
blank in modern NHANES with an 18–65 calibration against Braat — that
narrow increment, if it survives human verification of the search and the
exclusion definitions, is the contribution. No "first to show" language is
warranted beyond that.

<a id="caveats-read-first"></a>

## ⚠️ Caveats — read first

1. **Exclusion definition drives men's pooled estimate.** Adding a diabetes
   exclusion alone (a chronic illness Braat would exclude; our
   Braat-inspired primary set omitted it) moves pooled 66–80 men 124.0 → 127.2 g/L
   (raw) / 127.0 (duration-weighted); Braat-closest-expanded exclusions
   give 129.0, inside the "supported" band around 130. Women are stable
   (120.9–122.8 across healthy sets). Any threshold statement must name its
   "healthy" definition. The expanded set still misses medications,
   alcohol, recent illness/hospitalisation, and altitude, so it is not
   Braat-identical; human checking against the Braat supplement is pending
   (mmc1 codings unverified).
   ([results/table7_exclusion_sensitivity_66_80.csv](results/table7_exclusion_sensitivity_66_80.csv))
2. **Per-cycle heterogeneity.** MCV-variant 66–80 p5 by cycle: men
   126.0 / 120.8 / 128.0 and women 123.2 / 124.0 / 117.4 g/L
   (2015–16 / 2017–Mar 2020 / 2021–23); per-cycle sex gaps
   +2.8 / −3.2 / +10.6 g/L. Men's spread is within bootstrap noise;
   women's 2021–23 drop (−5.5 g/L vs earlier-cycle average, 95% CI
   −8.4 to −2.0) exceeds it. Assay drift is ruled out (Beckman Coulter
   DxH 800 in all cycles); composition/standardisation does not explain
   it; 2021–23 exam response was 25.7% vs 46.9% in 2017–Mar 2020 with
   lower Hb capture, making nonresponse selection the plausible driver —
   unproven. CDC also cautions against combining 2021–23 with earlier
   cycles (unobserved Apr 2020–Jul 2021 gap). Pooled numbers average over
   this; report per-cycle values alongside any pooled number.
   ([results/table4_per_cycle_heterogeneity.csv](results/table4_per_cycle_heterogeneity.csv))
3. **Age-band precision is now quantified — and it is wide where it
   matters.** Full-design age-band CIs are in table 8 (Woodruff and
   Rao–Wu, primary phlebotomy scheme plus MEC sensitivity; table 6's
   raw-scheme intervals are retained only as a superseded sensitivity).
   What survives design variance: men 76–80 p5 116.5 excludes 130 under
   both methods (Woodruff 90% 115.0–120.2; Rao–Wu 116.0–120.1), and the
   76–80 vs 66–70 decline excludes 0 in both sexes (table 9). What does
   not: women 76–80 (118.4, CI 115.0–122.0) does not exclude 120; the
   men's 71–75 step is inconclusive; and at 66–70 men the Woodruff
   interval (114.5–136.0) is far wider than Rao–Wu (126.6–136.0) —
   discrete-quantile inference is method-sensitive at these cell sizes
   (Kish effective n 68–131 per band/sex cell). The 66–70 men's point
   also moves with weighting scheme (129.2 phlebotomy / 128.9 MEC
   duration-pooled / 131.8 raw-pooled).
4. **The headline variant uses an MCV proxy, not ferritin.** Ferritin
   exists for older adults in only one cycle (2015–16 and 2021–23 measured
   ferritin only at ages 12–49; verified 0 values above 49), so ferritin
   pooling is impossible and the ferritin variant caps at
   n_healthy = 152 men / 163 women aged 66–80. MCV ≥80 has 5–6%
   specificity against ferritin-defined repletion in older adults (most
   non-replete older adults have ferritin *above* the upper bound with
   normal MCV) and biases men's same-sample p5 by −4.4 g/L vs the ferritin
   variant (120.5 vs 124.9, 2017–Mar 2020); women's bias is 0.0. Without
   any iron proxy, 18–65 calibration fails for women (113.9 vs Braat
   119.7). ([results/table5_sensitivities.csv](results/table5_sensitivities.csv))
5. **Weights and variance.** Pooled estimates now use CDC duration-scaled
   MEC weights (2/7.2, 3.2/7.2, 2/7.2 for 2015–16, 2017–Mar 2020,
   2021–23); point estimates at 66–80 are unchanged vs raw pooling
   (124.0/122.0; % below cutoff moves men 8.2→8.8%, women 3.6→3.3%;
   18–65 men 135.0→136.0). Proper full-design variance (Woodruff CIs,
   influence-function/Rao–Wu gap CIs) widens intervals materially vs the
   original naive bootstrap: pooled men 90% CI 117–127 (was 121–127),
   women 120–123 (was 121–122); gap 95% CIs exclude 10 g/L but the gap is
   heterogeneous across cycles (caveat 2). The 2021–23 phlebotomy weight
   (WTPH2YR), which NCHS recommends for blood analytes that cycle, was
   used only as a sensitivity for the pooled estimates (men pooled p5
   123.6, gap 1.6; per-cycle effect ≤0.2 g/L) — the original analysis
   used MEC weights for 2021–23. For the age-band analysis (script 13,
   table 8) the phlebotomy scheme is primary, per that NCHS guidance,
   with MEC alongside; points differ by ≤0.3 g/L per cell.
   Hb is recorded in 1 g/L steps, so p5 intervals are lumpy by
   construction.
6. **Age is top-coded at 80.** "66–80" and "76–80" include everyone 80+
   in the 80 category; nothing here separates ages above 80, where prior
   cohorts suggest further decline.
7. **Race/ethnicity: no subgroup claims.** Only the non-Hispanic White
   cells are adequately sized (men p5 127.4, 90% CI 125.8–130.4,
   n_healthy = 270 — not refuted-too-high; women 122.7, n_healthy = 311).
   All other race/ethnicity cells are underpowered (n_healthy < 100) and
   exploratory only; a single pooled cutoff may fit groups unequally, but
   these data cannot support subgroup cutoffs.
8. **Statistical definition ≠ clinical threshold — the strongest
   counterargument to reading anything clinical into this record.** A
   healthy-reference 5th centile describes a distribution; by
   construction 5% of healthy people fall below it, and it does not
   establish where investigation/treatment thresholds should sit.
   Outcomes studies find risk rising at Hb levels **above** 130 g/L in
   older men (Zakai 2005; Culleton 2006), so a lower healthy-reference
   centile must not be read as "117–129 is safe", as a proposed cutoff,
   or as evidence that anaemia in this range needs no workup — lowering
   a label on centile grounds alone could normalise occult disease,
   especially here, where our Braat-inspired exclusions are looser than
   Braat's general rules and some retained illness may itself pull the
   p5 down (in which case the low centile partly measures our
   exclusions, not physiology). Note also that WHO retained 130 g/L for
   men at 15–65 despite Braat's 134.9 g/L centile — the published cutoff
   is not mechanically the p5, in either direction. Nothing here should
   change clinical practice. What the record does support, preliminarily,
   is narrower: under this stated exclusion definition, the healthy
   distribution's low end at 76–80 sits well below the extrapolated
   130 g/L in men (and is unresolved against 120 in women), so a single
   age-invariant number does not describe the distribution it is applied
   to. Whether any cutoff should move, and to where, is an outcomes
   question this record does not answer.
9. **Exclusions are Braat-inspired (own pre-stated set, MCV≥80 proxy),
   not Braat-exact and not a Braat replication; mmc1 codings
   unverified.** Braat's general rules excluded medications, excess
   alcohol, recent illness/hospitalisation, and chronic systemic
   illness including diabetes; our primary set retains all of these,
   and available NHANES variables forced further substitutions
   (cotinine for smoking; self-reported cancer/heart failure/kidney
   disease; MCV≥80 for ferritin-based iron status — Braat's own MCV
   restriction was a children/adolescents-only sensitivity analysis).
   Stricter sets move pooled men materially (124.0 → 127.0 with diabetes
   excluded → 129.0 expanded → 131.5 with Tukey; caveat 1) and their
   age-band cells collapse, so the age-graded numbers are conditional
   on this definition. US NHANES only, non-institutionalised, single Hb
   measurement; generalisability beyond the US older-adult population is
   untested.
10. **Single-day, AI-assisted analysis** (see disclosure), not peer
    reviewed and not independently replicated by a human. Pre-stated
    criteria reduce but do not eliminate researcher degrees of freedom;
    the age-graded reframe itself is post-hoc relative to the original
    pooled criteria (it was forced by the replication check, but it was not the
    pre-stated headline).

**Pending before any stronger claim:** human check of exclusion definitions
vs the Braat supplement (its appendix could not be text-fetched in this
analysis, so NHANES codings against it are unverified; note also that a
Braat-exact pooled estimate is infeasible — ferritin above 65 exists only
in 2017–Mar 2020, and expanded-definition age cells collapse to tiny n);
Closed since the previous version: age-band CIs under full
design variance (tables 8–9) and packaging of the replication scripts
(`code/` 04–13, rerunnable from the downloaded NHANES files).

## Results

![Figure 1 repeated from the summary preview. Three panels: preliminary healthy-reference haemoglobin 5th centile by age and sex (pooled 2015-2023), per cycle, and by exclusion definition, against WHO cutoffs 130 g/L (men) and 120 g/L (women). The centile is not a clinical cutoff. Full numbers below.](results/figure1_p5_by_age_sex.png)

**Figure in words and numbers:** Figure 1 repeated from the summary preview, preliminary three-panel healthy-reference haemoglobin 5th centile. Panel A, pooled 2015–2023 by age with Rao–Wu 90% CIs: men 129.2 (126.6–136.0) g/L at 66–70, 123.7 (113.9–131.3) at 71–75, and 116.5 (116.0–120.1) at 76–80 including 80+; women 124.0 (121.9–126.0), 124.0 (121.5–124.2), and 118.4 (115.0–122.0); dashed carried-over WHO cutoffs are 130 for men and 120 for women. Panel B, per-cycle ages 66–80: men 126.0 in 2015–16, 120.8 in 2017–March 2020, and 128.0 in 2021–23; women 123.2, 124.0, and 117.4, so the men-minus-women gap swings from +2.8 to −3.2 to +10.6 g/L. Panel C, pooled 66–80 by exclusion definition: men range from 124.0 under the Braat-inspired primary set to 131.5 with expanded exclusions plus the Tukey step, while women stay within 120.9–122.8 across the definitions shown.

*Figure 1 (PRELIMINARY, replication reframe; repeated from the summary
preview): A — age-graded healthy-reference Hb
5th centile by age band and sex, pooled 2015–2023 MCV-proxy variant,
duration-pooled + 2021–23 phlebotomy weight with Rao–Wu 90% CIs
(× = raw-pooled sensitivity; Woodruff CIs in table 8 are wider at
66–70 men). B — per-cycle 66–80
centiles with bootstrap 90% CIs (the heterogeneity the pooled gap averages
over). C — pooled 66–80 centile by exclusion definition (raw pooled MEC,
bootstrap 90% CI). Dashed lines: extrapolated WHO cutoffs (130 men /
120 women g/L), defined by WHO only for ages 15–65. 76–80 includes
everyone top-coded at 80.*

### Age bands — pooled 2015–2023, Braat-inspired (own pre-stated exclusions, MCV≥80 proxy), mmc1 codings unverified, full-design CIs (reframed headline)

Primary scheme: duration-pooled (2/7.2, 3.2/7.2, 2/7.2) with the 2021–23
phlebotomy weight; full design (54 strata, 109 PSUs), domain estimation.

Read each row in full, with its labels and qualifiers, before quoting a number. Each row gives, in order: n_healthy; p5 (g/L); Rao–Wu 90% CI; Woodruff 90% CI; % healthy below cutoff [Taylor-logit 90% CI].

- **66–70 men:** n_healthy 214; centile (g/L) 129.2; Rao–Wu CI 126.6–136.0; Woodruff CI 114.5–136.0; below cutoff 5.0% (below 130) [2.0–12.3].
- **66–70 women:** n_healthy 213; centile (g/L) 124.0; Rao–Wu CI 121.9–126.0; Woodruff CI 117.4–126.0; below cutoff 2.5% (below 120) [1.5–4.1].
- **71–75 men:** n_healthy 143; centile (g/L) 123.7; Rao–Wu CI 113.9–131.3; Woodruff CI 112.8–129.1; below cutoff 8.4% [4.4–15.2].
- **71–75 women:** n_healthy 150; centile (g/L) 124.0; Rao–Wu CI 121.5–124.2; Woodruff CI 120.0–124.5; below cutoff 1.8% [0.9–3.9].
- **76–80* men:** n_healthy 174; centile (g/L) 116.5; Rao–Wu CI 116.0–120.1; Woodruff CI 115.0–120.2; below cutoff 15.3% [10.2–22.2].
- **76–80* women:** n_healthy 194; centile (g/L) 118.4; Rao–Wu CI 115.0–122.0; Woodruff CI 115.0–122.0; below cutoff 5.5% [3.4–8.5].

\*Includes everyone top-coded at 80 (80+). Contrasts (paired Rao–Wu,
B = 2000): decline 76–80 minus 66–70 men −12.7 [−19.0, −7.6], women
−5.6 [−9.3, −1.5] g/L; 71–75 minus 66–70 men −5.4 [−17.5, +3.1]
(inconclusive), women 0.0 [−3.1, +2.0]; sex gap by band +5.2
[+1.2, +12.0] (66–70), −0.3 [−10.1, +8.5] (71–75), −1.8 [−6.0, +3.6]
g/L (76–80). Men 76–80 exclude 130 under both CI methods; women 76–80
do not exclude 120; 66–70 men are imprecise (Woodruff lower bound
114.5). Duration-pooled MEC sensitivity (table 8): men 128.9 / 123.6 /
116.5, women 124.0 / 124.0 / 118.3 g/L. The earlier raw-scheme table is
retained as a superseded sensitivity.
([results/table8_age_bands_design_cis.csv](results/table8_age_bands_design_cis.csv),
[results/table9_age_band_contrasts_rao_wu.csv](results/table9_age_band_contrasts_rao_wu.csv),
[results/table6_age_bands_mcv_variant.csv](results/table6_age_bands_mcv_variant.csv))

### Pooled 66–80 and calibration — headline withdrawn, reported for completeness

On a phone, this table may scroll sideways; read each column in full, with its labels and qualifiers, before quoting a number.

| Measure | 18–65 men | 18–65 women | 66–80 men | 66–80 women |
|---|---|---|---|---|
| n_healthy | 2,128 | 2,389 | 531 | 557 |
| Hb 5th centile (g/L) | 136.0 | 119.0 | 124.0 | 122.0 |
| 90% CI (Woodruff, full design) | 134–137 | 117–120 | 117–127 | 120–123 |
| Median (g/L) | 152 | 134 | 147 | 135 |
| % healthy below extrapolated WHO cutoff | 1.4% (below 130) | 5.6% (below 120) | 8.8% (below 130) | 3.3% (below 120) |

CDC duration-scaled MEC weights. Sex gap: 17.0 g/L at 18–65 (90% CI
15.4–18.7); 2.0 g/L pooled at 66–80 (90% CI −1.8 to 5.8 influence-function;
−4.0 to 7.0 Rao–Wu bootstrap) — **withdrawn as a headline**: per-cycle gaps are
+2.8 / −3.2 / +10.6 g/L. Calibration vs Braat 18–65: men 136.0 vs 134.9,
women 119.0 vs 119.7 g/L.
([results/table1_pooled_mcv_variant.csv](results/table1_pooled_mcv_variant.csv),
[results/table2_sex_gap_mcv_variant.csv](results/table2_sex_gap_mcv_variant.csv))

Against the pre-stated verdict rules, the pooled men's point estimate
(124.0) meets "refuted–too high" (≤125) and the pooled gap (<5) meets the
sex-gap criterion, but replication showed both verdicts flip under
leave-one-cycle-out deletion and stricter "healthy" definitions, so
neither pooled verdict is retained as a headline. The age-graded reading —
roughly consistent with 130/120 at 66–70; men 76–80 clearly below 130,
women 76–80 not excluding 120 — is the reframed, still-preliminary claim.

### Exclusion sensitivity — pooled 66–80 (raw pooled MEC)

On a phone, this table may scroll sideways; read each row in full, with
its labels and qualifiers, before quoting a number. A CSV version is
linked below this table.

| Exclusion set | Men n | Men p5 (g/L) [90% CI] |
|---|---|---|
| Braat-inspired primary (original) | 531 | 124.0 [121.0, 127.0] |
| + diabetes | 425 | 127.2 [126.2, 130.3] |
| Core chronic (+diabetes/CVD/liver/respiratory) | 316 | 125.7 [120.0, 129.3] |
| Braat-closest-expanded (pre-Tukey) | 187 | 129.0 [123.7, 130.9] |
| Braat-closest-expanded + Tukey | 182 | 131.5 [130.4, 133.0] |

Same rows, remaining columns:

| Exclusion set | Women n | Women p5 (g/L) [90% CI] |
|---|---|---|
| Braat-inspired primary (original) | 557 | 122.0 [120.9, 122.0] |
| + diabetes | 473 | 122.0 [122.0, 123.0] |
| Core chronic (+diabetes/CVD/liver/respiratory) | 378 | 122.8 [122.0, 124.0] |
| Braat-closest-expanded (pre-Tukey) | 137 | 120.9 [120.0, 122.0] |
| Braat-closest-expanded + Tukey | 136 | 121.5 [120.0, 123.2] |

CIs are domain-subset PSU bootstrap (understate variance). Duration-weighted
points where computed: Braat-inspired primary 124.0/122.0, +diabetes
127.0/122.0. (Table 7 retains the original row label for this set; the
numbers are unchanged.) Tukey row is method-sensitivity only. Expanded-set age cells are too small
to quote. ([results/table7_exclusion_sensitivity_66_80.csv](results/table7_exclusion_sensitivity_66_80.csv))

### Heterogeneity — per-cycle 66–80, MCV variant

On a phone, read each column in full, with its labels and qualifiers, before quoting a number.

| Measure | 2015–16 | 2017–Mar 2020 | 2021–23 |
|---|---|---|---|
| Men n | 115 | 219 | 197 |
| Men p5 (g/L) [90% CI] | 126.0 [121.2, 130.2] | 120.8 [116.0, 127.0] | 128.0 [121.8, 129.7] |
| Women n | 121 | 223 | 213 |
| Women p5 (g/L) [90% CI] | 123.2 [120.0, 124.0] | 124.0 [123.0, 124.9] | 117.4 [115.9, 120.4] |
| Sex gap | +2.8 | −3.2 | +10.6 |

Leave-one-cycle-out: dropping 2017–Mar 2020 gives men 127.4, gap +7.4
(both pre-stated pooled verdicts fail); dropping 2021–23 gives men 123.1,
gap −0.9. The no-iron-proxy variant's per-cycle values are retained in
table 4 for comparison.
([results/table4_per_cycle_heterogeneity.csv](results/table4_per_cycle_heterogeneity.csv))

### Ferritin variant — 2017–Mar 2020 only

Read each row in full, with its labels and qualifiers, before quoting a number. Each row gives, in order: n_all (with Hb); n_healthy; Hb 5th centile (g/L); 90% CI; % healthy below extrapolated cutoff.

- **18–65 men:** n_all (with Hb) 3,131; n_healthy 574; centile (g/L) 136.0; CI 134.1–138.0; below cutoff 0.7%.
- **18–65 women:** n_all (with Hb) 3,434; n_healthy 778; centile (g/L) 122.0; CI 120.0–123.0; below cutoff 3.4%.
- **66–80 men:** n_all (with Hb) 997; n_healthy 152; centile (g/L) 124.9; CI 115.3–127.0; below cutoff 13.0%.
- **66–80 women:** n_all (with Hb) 948; n_healthy 163; centile (g/L) 124.0; CI 122.3–125.3; below cutoff 1.9%.
- **66–74 men:** n_all (with Hb) 543; n_healthy 89; centile (g/L) 127.0; CI 120.8–127.0†; below cutoff 13.4%.
- **66–74 women:** n_all (with Hb) 510; n_healthy 86; centile (g/L) 126.0; CI 124.7–127.0†; below cutoff 2.5%.
- **75–80 men:** n_all (with Hb) 454; n_healthy 63; centile (g/L) 118.7; CI 117.3–126.9†; below cutoff 12.2%.
- **75–80 women:** n_all (with Hb) 438; n_healthy 77; centile (g/L) 123.0; CI 122.8–124.1†; below cutoff 0.9%.

18–65 and 66–80 CIs are Woodruff full-design; †subgroup CIs are the
original domain bootstrap (B = 1000) and understate variance. Men's 66–80
CI width 11.7 g/L → inconclusive on precision by the pre-stated rule.
([results/table3_ferritin_single_cycle_2017_2020.csv](results/table3_ferritin_single_cycle_2017_2020.csv))

Other sensitivities (no iron proxy, within-cycle ferritin bias check,
dropping BMI, adding diabetes in the ferritin cycle) are in
[results/table5_sensitivities.csv](results/table5_sensitivities.csv).
Verbatim original run outputs are preserved in [outputs/](outputs/).

## Methods (summary)

- **Data:** NHANES public-use XPT files, cycles 2015–16, 2017–Mar 2020
  (pre-pandemic), 2021–23. Components: DEMO, CBC, FERTIN, HSCRP, BIOPRO,
  BMX, COT, MCQ, KIQ_U, DIQ (30 files; see provenance below).
- **Healthy-reference exclusions (pre-stated, Braat-inspired — own set,
  MCV≥80 proxy, not a Braat replication; mmc1 codings unverified):** hsCRP ≤5 mg/L;
  eGFR ≥60 (2021 CKD-EPI creatinine, race-free); BMI 18.5–29.999; serum
  cotinine <3 ng/mL; no self-reported cancer, heart failure, or kidney
  disease; Hb and hsCRP non-missing. Ferritin variant additionally:
  ferritin 15–200 µg/L (men) / 15–150 µg/L (women), non-missing.
  MCV variant additionally: MCV ≥80 (LBXMCVSI), no ferritin condition.
  Replication sensitivity sets add diabetes and further chronic-illness exclusions
  (table 7).
- **Estimand:** survey-weighted 5th centile of Hb (LBXHGB × 10 → g/L) by
  sex and age band (18–65 calibration; 66–80 pooled; 66–70/71–75/76–80
  age bands). Weighted quantile via midpoint-cumulative-weight
  interpolation.
- **Weights/variance (replication):** pooled MEC weights duration-scaled per CDC
  guidance (2/7.2, 3.2/7.2, 2/7.2); full-design domain estimation
  (54 strata, 109 PSUs) with Woodruff CIs for centiles,
  influence-function and paired Rao–Wu bootstrap CIs for the sex gap.
  Raw-pooled MEC results are retained where they are the only scheme
  computed (exclusion sensitivity, per-cycle CIs) and are labelled as
  such in every table. Age bands (script 13): duration-pooled with the
  2021–23 phlebotomy weight (WTPH2YR) primary and MEC alongside;
  Woodruff CIs plus paired Rao–Wu bootstrap (B = 2000, same multipliers
  across cells so gaps/declines keep covariance); % below cutoff by
  Taylor-linearised logit CI.
- **Internal calibration:** the 18–65 estimate must land near Braat et
  al.'s 134.9 (men) / 119.7 (women) g/L; pre-stated tolerance ±5 g/L.
  It does under both weighting schemes.

## Reproduce (one command)

```bash
bash reproduce.sh
```

That makes sure the pinned packages in `requirements.txt` are available
— using your `python3` as-is if it already has the exact pinned
versions, otherwise installing them into a `.venv` in scratch (never a
bare/system `pip install`, which PEP 668 externally-managed Pythons
such as Debian/Ubuntu system `python3` refuse; a fresh install needs
Python 3.9–3.12 for wheel availability, clean install verified on
Python 3.12.3 only) — downloads the public NHANES files
with `code/download_nhanes.py` (CDC/NCHS public URLs, no account), and
re-runs scripts 01–13 plus the figure. No raw participant-level data
are included in this record.

Raw downloads and trial/participant-level intermediates go to a scratch
directory **outside this package** — by default a fresh temporary
directory that `reproduce.sh` deletes when it finishes. Nothing raw is
written into the package folder. The verbatim preserved run outputs
in `outputs/` are not overwritten: `reproduce.sh` points
`OUTPUTS_DIR` at scratch by default (a location you set yourself must
still be outside this package), so reruns of scripts 05, 06, 07 and 13
write their aggregate output files there instead (with the default
temporary scratch they are deleted on exit; set the scratch location
yourself, below, or set `OUTPUTS_DIR`, to keep and compare them).
There is no `figures/` directory; the figure is
`results/figure1_p5_by_age_sex.png`, and the only files
a rerun writes in-package are aggregate files under `results/`
(scripts 01–02 and the figure). If your temp directory is small or full,
choose the scratch location yourself (a directory you set is kept after
the run, so downloads can be reused):

```bash
OPENBIOLOGY_SCRATCH=/path/with/room bash reproduce.sh
```

## How to cite

Cite as a preliminary, unreviewed research record, age-graded only —
for example: Patil T. *Anaemia haemoglobin cutoffs above age 65 —
NHANES healthy-reference check.* Preliminary research record (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil),
2026-12-29. NHANES 2015–2023 public-use data (CDC/NCHS). Quote men
76–80 p5 116.5 [116.0–120.1], 15.3% below 130, and women 118.4
[115.0–122.0] with "CI includes 120", labelled Braat-inspired (own pre-stated
exclusions, MCV≥80 proxy; not a Braat replication), mmc1 unverified. Do not quote the withdrawn pooled headline.

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

## Reproduce details

```bash
python3 code/download_nhanes.py                 # fetch NHANES XPTs into scratch outside the package
python3 code/01_ferritin_single_cycle_2017_2020.py
python3 code/02_pooled_ferritin_check.py        # verifies ferritin pooling constraint
python3 code/03_pooled_mcv_variant.py           # original pooled MCV variant (raw weights)
```

<a id="replication-adversarial-checks"></a>

## Replication / adversarial checks (2026-12-29):

```bash
python3 code/04_heterogeneity_per_cycle.py      # per-cycle heterogeneity, leave-one-out
python3 code/05_proper_weights_design_variance.py  # CDC duration pooling, design variance
python3 code/06_quantile_variance_woodruff_raowu.py # Woodruff / IF / Rao-Wu quantile CIs
python3 code/07_strata_exclusion_sensitivity.py # race/age strata, exclusion sets, MCV proxy
python3 code/08_exclusion_decomposition.py      # expanded-exclusion decomposition (uses 07)
python3 code/09_exclusion_variants.py           # core-chronic variants (uses 07)
python3 code/10_attacker_spot_checks.py         # adversarial spot recomputations
python3 code/11_attacker_followups.py           # adversarial follow-ups (uses 10)
python3 code/12_independent_recompute.py        # independent code-path recomputation
python3 code/13_ageband_design_cis.py           # age-band design CIs (tables 8-9); Braat-feasibility audit
python3 code/make_figure.py                     # figure from results/ tables only
```

Requires Python 3 (clean install verified on Python 3.12.3 only;
other Python versions are untested for this record) with `numpy`
and `pandas` (scripts 05, 06, 10, 13 also
`scipy`; figure also `matplotlib`). Scripts honour `OPENBIOLOGY_SCRATCH` (else `RECORD_SCRATCH`, else the
legacy `NHANES_DATA_DIR`; input XPT scratch directory outside the
package, default a temp-dir folder) and, for replication file outputs,
`OUTPUTS_DIR` (default `outputs/` when a script is run directly;
`reproduce.sh` points it at scratch by default, as above); scripts
01–02 honour `RESULTS_DIR`.
No raw NHANES data are redistributed: `download_nhanes.py` fetches the
30 public-use XPTs from CDC/NCHS (provenance below), and every script
above reads only those files. Replication numbers in `results/` trace
to these scripts via per-row source labels.

## Data provenance and redistribution

Source: National Health and Nutrition Examination Survey (NHANES),
National Center for Health Statistics (NCHS), CDC — public-use files, no
account required:

On a phone, this table may scroll sideways.

| Cycle | Files | MEC weight | URL pattern |
|---|---|---|---|
| 2015–16 | `DEMO_I.xpt` … `DIQ_I.xpt` (10) | WTMEC2YR | `https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2015/DataFiles/<COMP>_I.xpt` |
| 2017–Mar 2020 | `P_DEMO.xpt` … `P_DIQ.xpt` (10) | WTMECPRP | `https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_<COMP>.xpt` |
| 2021–23 | `DEMO_L.xpt` … `DIQ_L.xpt` (10) | WTMEC2YR (WTPH2YR for blood analytes) | `https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/<COMP>_L.xpt` |

**No raw NHANES data are redistributed in this package.** Downloads go
to scratch outside the package (see Reproduce above); `data/` holds
only a placeholder note; use
[code/download_nhanes.py](code/download_nhanes.py) to fetch the files from
NCHS, and follow NCHS citation/acknowledgement guidance for NHANES
public-use data in any derivative work. Only aggregate results
(centiles, counts, percentages) are included here.

## AI-use disclosure

This analysis was produced on December 29, 2026 with substantial AI assistance
(Muse agents directed by Tanmay Patil): the agents proposed the candidate
question, wrote the pre-stated criteria, wrote and ran the analysis code, ran
replication and try-to-break checks that withdrew the original pooled headline
and reframed the claim as age-graded, and drafted this package. Original numbers
were taken from the preserved run outputs in [outputs/](outputs/); replication
numbers trace via the source labels in `results/` to the packaged scripts in
`code/` (04–13, including the age-band design-CI script 13). This record is
Preliminary and has not been peer-reviewed and requires independent human review
— including the pending exclusion-definition check (Braat supplement
mmc1 codings unverified; exclusions Braat-inspired, not a Braat
replication) — before it is relied on. An independent rerun (2026-12-29, audit by a separate internal team; headline and figure exact, byte-identity scope as stated there) is recorded in [`CHANGELOG.md`](CHANGELOG.md); no claims audit is recorded yet, and the label remains Preliminary. Responsibility for the work is
Tanmay Patil's.

## References

- World Health Organization. *Guideline on haemoglobin cutoffs to define
  anaemia in individuals and populations.* Geneva: WHO; 2024.
  ISBN 978-92-4-008854-2. https://www.who.int/publications/i/item/9789240088542
  (Adult cutoffs evidenced for ages 15–65; older adults a research gap.
  Note some WHO summary tables label the adult rows "15 and above" — the
  evidence base behind them stops at 65.)
- Braat S, Fielding KL, Han J, et al. Haemoglobin thresholds to define
  anaemia from age 6 months to 65 years: estimates from international data
  sources. *Lancet Haematol* 2024;11(4):e253–e264.
  [doi:10.1016/S2352-3026(24)00030-9](https://doi.org/10.1016/S2352-3026%2824%2900030-9) (WHO-commissioned healthy-reference
  analysis). Healthy-reference 5th centile ages 18–65: men
  134.9 g/L (90% CI 134.2–135.6, n = 2,377), women 119.7 g/L
  (119.1–120.3, n = 3,640); "insufficient data for adults older than
  65 years."
  https://www.thelancet.com/journals/lanhae/article/PIIS2352-3026(24)00030-9/fulltext
- Williams AM, Ansai N, Ahluwalia N, Nguyen DT. Anemia Prevalence: United
  States, August 2021–August 2023. NCHS Data Brief No. 519, December 2024.
  doi:10.15620/cdc/168890. Anaemia defined as Hb <13.0 g/dL (males) /
  <12.0 g/dL (nonpregnant females) at ages "15 and older" — extrapolation
  of the 15–65 cutoffs in US surveillance.
  https://www.cdc.gov/nchs/products/databriefs/db519.htm
- Looker AC, Dallman PR, Carroll MD, Gunter EW, Johnson CL. Prevalence of
  iron deficiency in the United States. *JAMA* 1997;277(12):973–976.
  doi:10.1001/jama.1997.03540360041028 (NHANES III healthy-reference
  cutoffs; men ≥70 <124 g/L, women ≥70 <118 g/L) — prior art for the broad
  phenomenon. https://pubmed.ncbi.nlm.nih.gov/9091669/
- Beutler E, Waalen J. The definition of anemia: what is the lower limit of
  normal of the blood hemoglobin concentration? *Blood* 2006;107(5):
  1747–1750. doi:10.1182/blood-2005-07-3046 (age/sex/race-specific 5th
  percentiles, incl. 60+ white men 132, white women 50+ 122 g/L).
  https://pmc.ncbi.nlm.nih.gov/articles/PMC1895695/
- Medina-Escobar P, Nydegger UE, Risch C, Risch M, Risch L. Reference
  intervals for hemoglobin in subjectively healthy elderly individuals —
  how valid are the WHO cut-offs? SENIORLAB (Swiss subjectively healthy
  >60), Swissmedlab abstract, 2012 (not a journal article): reference-interval lower limits men 125 (70–79),
  118 (>80); women 116 (70–79), 115 (>80) g/L.
  https://www.seniorlabor.ch/studie-seniorlab/dokumente/abstracts/reference-intervals-for-hemoglobin-in-subjectively-healthy-elderly-individuals---how-valid-are-the-who-cut-offs.docx.pdf
  Cohort: Risch M, Nydegger U, Risch L. SENIORLAB: a prospective
  observational study… *Medicine (Baltimore)* 2017;96(2):e5726.
  https://pubmed.ncbi.nlm.nih.gov/28072712/
- NCHS NHANES weighting tutorial (duration-scaled pooling) and 2021–23
  overview brief (combining caution; phlebotomy weight WTPH2YR; response
  rates): https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx ;
  https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/overviewbrief.aspx?Cycle=2021-2023

## License

Code in this package is licensed under the MIT License (see
[`LICENSE-MIT`](LICENSE-MIT)). Written notes, figures, and derived
aggregate results/data authored for this package are licensed under
[CC BY 4.0](LICENSE-CC-BY-4.0). Third-party source data (NHANES) are
not covered by either license, remain under NCHS terms, and are not
relicensed here; no raw data are included.

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#plain-language-summary)
