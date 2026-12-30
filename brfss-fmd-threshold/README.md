# Frequent mental distress is mostly three answers — 15, 20, or 30 days — and the cutoff can double, shrink, or barely move a disparity ratio

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 30, 2026.
Not peer-reviewed. Not clinical guidance. Preliminary is this repository's internal status label; a future “Settled” label would likewise be an internal reproducibility/status designation, not peer review.

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil); responsibility for the work is Tanmay Patil's. This record makes no
first, discovery, or priority claim: heaping at round day counts and the
≥6-day alternative cutoff are prior art, credited below. Status does not
transfer or inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) · [Claim](#claim) ·
[Limits — read before citing](#limits--read-before-citing) ·
[Methods](#methods) · [Prior art](#prior-art--what-was-already-known) ·
[Reproduce](#reproduce) · [Repository layout](#repository-layout) · [AI-use disclosure](#ai-use-disclosure) ·
[License](#license) · [How to cite](#how-to-cite)

## In plain language

**The question.** Every year, the CDC's Behavioral Risk Factor Surveillance
System (BRFSS) asks US adults: *"Now thinking about your mental health,
which includes stress, depression, and problems with emotions, for how many
days during the past 30 days was your mental health not good?"* The headline
indicator built from this question is **frequent mental distress (FMD)**:
14 or more such days out of 30. Some public dashboards instead use 6 or more
days. We asked a reporting question, not a clinical one: how much do the
answers change when the cutoff moves — and what does the FMD group actually
consist of?

**What we found.** People mostly answer with round numbers, and above the
14-day line three answers dominate. Pooling BRFSS 2022–2024
(1,286,331 respondents with a valid answer, 50 states + DC, survey-weighted
with design-based standard errors):

- **83.10% of the survey-weighted FMD prevalence sits on exactly 15, 20, or
  30 days** (SE 0.19 percentage points), and **43.26% on exactly 30 days** —
  "every day" (SE 0.25) — shares of FMD (≥14 days), pooled BRFSS 2022–2024,
  design-weighted. Only 5.16% sits on exactly 14, the cutoff value itself.
- The 14-day line sits in a **valley**: 0.81% of adults answered exactly 14
  days, versus 3.78% answering 15 and 0.06% answering 13 (14 is itself a
  small heap, at two weeks). Moving the cutoff from ≥14 to ≥15 removes only
  the 0.81% of adults (5.16% of FMD) answering exactly 14 — a 5.2% relative
  prevalence change — so 14-vs-15 stability is largely mechanical and is
  weak evidence of robustness across the heap structure.
- **Disparity headlines depend heavily on the cutoff, and the direction
  flips by grouping** (crude prevalence ratios; age-standardised ratios are
  similar — see table). Education (<high school vs college graduate, near-
  complete data) rises **1.37 at ≥6 days → 1.75 at ≥14 → 2.48 at exactly
  30**, a 1.80× swing (95% CI 1.73–1.89). Income (<$15k vs $200k+) rises
  2.50 → 3.54 → 5.53, a 2.21× swing (95% CI 2.03–2.40) — conditional on
  reporting income; about one in five respondents has no valid income
  group (unweighted, pooled 2022–2024), so the income swing ranks below
  education as evidence. For age (18–24 vs 65+) it goes the *other way*:
  2.91 → 2.63 → 1.77, a 0.61× swing. Sex is near-flat (0.95×, 95% CI
  0.92–0.97), consistent with the swing being grouping-dependent rather
  than a generic consequence of moving any cutoff.
- This pattern **replicates every year from 2011 to 2024**
  (6,127,447 respondents): the {15, 20, 30} share of FMD stays between
  83.0% and 85.0%, and exactly-30 stays between 42.6% and 48.9% of FMD.
  As FMD prevalence rose (11.95% in 2011 → 15.56% in 2024), the exactly-30
  share of FMD *fell* by 4.6 percentage points while =15 and =20 prevalences
  rose (2.70→3.81% and 1.70→2.48% of adults). "FMD (≥14 days) up ~30%
  since 2011" and "exactly-30-days prevalence up ~18%" are both correct
  statements about the same data at different thresholds (2011→2024;
  state participation varies by year).
- State rankings also move: pooling 2022–2024 and age-standardising
  (51-area union pooled 2022–2024; Kentucky/Pennsylvania absent 2023 and
  Tennessee absent 2024 in this extract, so those states' pooled estimates
  use fewer years), ranking states by ≥14 vs ≥6 days changes about 2 of
  the top-10 and 2 of the bottom-10 states (Spearman 0.964, largest shift
  10 places; descriptive, no rank SEs) — the two standards actually in use
  on public dashboards do not name the same worst-off states.

**What this does not show.** Heaping at round numbers is well known and is
*not* our discovery (see Prior art). Answering "30" may mean genuinely
feeling bad every day — a real ceiling state, not a rounding error — and
the same heap pattern appears for physically unhealthy days, so this is a
property of the Healthy Days question format, not something specific to
mental health or evidence that respondents are "wrong." No cutoff is the
true one: ≥6 days discriminates depression/anxiety screeners better in
validation work, ≥14 tracks persistence. The point is narrower and
practical: **a disparity, trend, or state-ranking headline quoted at a
single threshold is an estimand choice with large, grouping-dependent
leverage, and should be reported at ≥6 / ≥14 / =30 days (or as mean days)
side by side.** FMD is a survey indicator, not a diagnosis. The full limits
are under [Limits](#limits--read-before-citing), and they are part of the
claim — please do not cite the numbers without them.

**Words used below:** *prevalence* — the share of adults in a group who give an answer at or above a cutoff; *prevalence ratio* — one group's prevalence divided by another's (2.50 means 2.5 times as high); *heaping* — answers piling up on round numbers (15, 20, 30) instead of spreading evenly; *estimand* — the exact quantity being estimated, including the cutoff choice; *SE* — standard error, the typical sampling uncertainty of an estimate; *pp* — percentage points; *design-based / Taylor-linearized SEs* — uncertainty calculated in a way that respects how BRFSS sampled people (strata = sampling groups, PSU = primary sampling unit, the first-stage sampled cluster); *age-standardised* — adjusted so groups are compared as if they had the same age mix; *Spearman* — a rank correlation (1 = identical state ranking, 0 = unrelated); *FIPS code* — the standard numeric code for a US state, used in the state results file; *LLCP* — BRFSS's annual Landline/Cellular public-use data file; *MENTHLTH / PHYSHLTH* — the BRFSS variable names for mentally / physically unhealthy days.

## Key numbers

BRFSS, 50 states + DC, valid MENTHLTH answers only, weighted (`_LLCPWT`),
Taylor-linearized design SEs (strata `_STSTR`, PSU `_PSU`). "pp" =
percentage points. Full tables: `results/summary.json`,
`results/per_year_headline.csv`, `results/disparity_ratios.csv`,
`results/state_agestd_pooled2022_2024.csv`,
`results/day_distribution_2022_2024.csv`.

### Composition of frequent mental distress (pooled 2022–2024, n = 1,286,331)

On a phone, these tables may scroll sideways; read each row in full, with its labels and qualifiers, before quoting a number.

| Quantity | Estimate | SE |
|---|---:|---:|
| FMD prevalence, ≥14 days | 15.63% | 0.07 pp |
| Prevalence, ≥6 days | 23.50% | 0.08 pp |
| Prevalence, exactly 30 days | 6.76% | 0.05 pp |
| Prevalence, exactly 14 / 15 / 20 days | 0.81% / 3.78% / 2.44% | 0.02 / 0.04 / 0.03 pp |
| Exactly 30 as share of FMD | **43.26%** (95% CI 42.77–43.74) | 0.25 pp |
| {15, 20, 30} as share of FMD | **83.10%** (95% CI 82.73–83.46) | 0.19 pp |
| {14, 15, 20, 25, 28, 30} as share of FMD | 95.05% | 0.11 pp |
| Exactly 14 as share of FMD | 5.16% | 0.11 pp |
| 14-day valley: p(14) − mean(p(13), p(15)) | −1.11 pp (p13 = 0.06%, p14 = 0.81%, p15 = 3.78%) | 0.03 pp |
| Mean mentally unhealthy days | 4.93 days | 0.02 |
| Control — physically unhealthy days (PHYSHLTH): exactly-30 / {15,20,30} share of ≥14 | 54.42% / 80.81% | 0.27 / 0.22 pp |

Pooled 2011–2024 (n = 6,127,447): FMD 13.15% (SE 0.03 pp); exactly-30 =
46.14% of FMD (SE 0.12); {15, 20, 30} = 83.78% (SE 0.09); heap set =
95.40% (SE 0.05); 14-day valley −0.85 pp (SE 0.01).

### Disparity ratios by threshold (pooled 2022–2024)

Prevalence ratio, first group vs second. "Swing" = ratio at =30 divided by
ratio at ≥6, with a joint-linearization 95% CI. Age-standardised ratios use
direct standardisation to the pooled 2022–2024 age distribution.

| Grouping | ≥6 days | ≥14 days (FMD) | =30 days | Swing (95% CI) |
|---|---:|---:|---:|---:|
| Income <$15k vs $200k+, crude | 2.50 | 3.54 | 5.53 | **2.21 (2.03–2.40)** |
| Income <$15k vs $200k+, age-std | 2.41 | 3.40 | 5.22 | — |
| Education <high school vs college grad, crude | 1.37 | 1.75 | 2.48 | **1.80 (1.73–1.89)** |
| Education, age-std | 1.30 | 1.68 | 2.45 | — |
| Age 18–24 vs 65+, crude | 2.91 | 2.63 | 1.77 | **0.61 (0.58–0.64)** |
| Female vs male, crude (negative control) | 1.37 | 1.39 | 1.30 | 0.95 (0.92–0.97) |
| Female vs male, age-std | 1.41 | 1.42 | 1.32 | — |

Income-group prevalences behind the crude ratios: ≥6 days 37.70% vs
15.06%; ≥14 days 28.88% vs 8.15%; =30 days 15.18% vs 2.75%. Unweighted
group sizes (valid MENTHLTH, pooled 2022–2024): income <$15k n=55,489 vs
$200k+ n=79,009; education <high school n=72,224 vs college graduate
n=548,647; age 18–24 n=79,827 vs 65+ n=480,924; female n=677,875 vs male
n=608,456. PHYSHLTH control denominator: valid both MENTHLTH and PHYSHLTH,
n=1,261,572. Age
standardisation does not explain the swing. Long-run crude replication:
education 2011–2024 swing 1.76; age 2011–2024 swing 0.59; income under the
older coding (<$15k vs $50k+, 2011–2020 era) swing 1.64; female:male swing
0.94. The swing is not an artifact of the 2022–2024 window or of the newer
income coding. About one in five respondents has no valid income group
(unweighted, pooled 2022–2024), so income ratios describe respondents who
reported income.

### Every year, 2011–2024 (selected columns; full table in results/)

| Year | n | Areas | ≥14 % | ≥6 % | =30 % | =30 share of FMD % | {15,20,30} share % | Mean days |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2011 | 488,309 | 51 | 11.95 | 17.68 | 5.64 | 47.21 | 84.02 | 3.86 |
| 2012 | 459,444 | 51 | 12.03 | 17.80 | 5.80 | 48.21 | 84.59 | 3.88 |
| 2013 | 475,300 | 51 | 11.46 | 16.89 | 5.53 | 48.26 | 84.48 | 3.69 |
| 2014 | 448,268 | 51 | 11.42 | 16.69 | 5.59 | 48.93 | 84.20 | 3.67 |
| 2015 | 427,023 | 51 | 11.45 | 17.01 | 5.42 | 47.36 | 83.64 | 3.69 |
| 2016 | 469,861 | 51 | 11.66 | 17.30 | 5.69 | 48.76 | 84.38 | 3.76 |
| 2017 | 436,886 | 51 | 12.39 | 18.39 | 5.95 | 47.98 | 84.04 | 3.97 |
| 2018 | 424,080 | 51 | 12.70 | 18.74 | 6.17 | 48.62 | 84.97 | 4.05 |
| 2019 | 401,146 | 50 | 13.58 | 20.12 | 6.26 | 46.08 | 83.40 | 4.31 |
| 2020 | 386,992 | 51 | 13.50 | 20.26 | 5.98 | 44.28 | 83.53 | 4.27 |
| 2021 | 423,807 | 50 | 14.69 | 22.13 | 6.52 | 44.40 | 83.29 | 4.65 |
| 2022 | 426,923 | 51 | 15.77 | 23.43 | 6.97 | 44.21 | 83.20 | 4.94 |
| 2023 | 417,116 | 49 | 15.56 | 23.42 | 6.68 | 42.90 | 83.05 | 4.91 |
| 2024 | 442,292 | 50 | 15.56 | 23.66 | 6.63 | 42.62 | 83.04 | 4.93 |

Design SEs for every cell are in `results/per_year_headline.csv`
(share SEs ≈ 0.3–0.5 pp per year). Trend 2011 → 2024 (independent-year
SEs; state participation varies, see Limits): ≥14 +3.61 pp (SE 0.16),
≥6 +5.98 pp (SE 0.19), =30 +0.99 pp (SE 0.11), mean days +1.07 (SE 0.04),
exactly-30 share of FMD −4.59 pp (SE 0.61). The long-run direction agrees
at every threshold; the *magnitude* does not (relative growth ≈ +34% at
≥6, +30% at ≥14, +18% at =30).

**Demoted — do not headline:** the short-run 2022 → 2024 changes
(≥6 +0.23 pp, SE 0.20; ≥14 −0.21 pp, SE 0.17; =30 −0.34 pp, SE 0.12) have
opposite signs at different thresholds, but the ≥6/≥14 flip is only
~1.1–1.2 SE each and the participating-state mix changed (51 → 50 areas).
Restricting to the 48 states present in all three years gives nearly the
same point changes (+0.20 / −0.20 / −0.32 pp;
`results/common_state_sensitivity.csv`), so the pattern is not purely a
state-mix artifact — but it is still not established at design SEs. We
report it only so nobody headlines it from these tables.

### State rankings (pooled 2022–2024, age-standardised, 51-area union; Kentucky/Pennsylvania absent 2023, Tennessee absent 2024 in this extract, so those pooled estimates use fewer years; descriptive, no rank SEs)

| Comparison | Spearman | Largest rank shift | Mean \|shift\| | Top-10 overlap | Bottom-10 overlap |
|---|---:|---:|---:|---:|---:|
| ≥14 vs ≥6 | 0.964 | 10 | 2.9 | 8/10 | 8/10 |
| ≥14 vs =30 | 0.911 | 23 | 4.4 | 9/10 | 9/10 |

Per-state age-standardised prevalences are in
`results/state_agestd_pooled2022_2024.csv` (the `state` column holds numeric state FIPS codes, e.g. 6 = California, 36 = New York, 48 = Texas; prevalences are proportions, so 0.17 = 17%). Single-year
rankings are noisier than these pooled ones.

## Figure

![Preliminary two-panel figure. Panel A, bar chart of weighted percent of adults reporting 11 to 30 mentally unhealthy days, pooled BRFSS 2022-2024: almost all mass is at 15 days (3.78 percent), 20 days (2.44 percent) and 30 days (6.76 percent), with exactly 14 days at 0.81 percent in a valley between 13 days (0.06 percent) and 15 days, and small bars elsewhere including 25 days at 0.83 percent. Panel B, line chart on a log scale of prevalence ratios at 6-or-more, 14-or-more and exactly-30 days: income under 15k versus 200k-plus rises 2.50 to 3.54 to 5.53; education under high school versus college graduate rises 1.37 to 1.75 to 2.48; age 18-24 versus 65-plus falls 2.91 to 2.63 to 1.77; female versus male is near-flat 1.37 to 1.39 to 1.30. Preliminary, not peer-reviewed; heaping at round numbers is prior art and exactly 30 may be real daily distress.](figures/fig1-fmd-threshold.png)

**Figure in words and numbers:** Panel A — of adults pooled 2022–2024, 3.78% answered exactly 15 mentally unhealthy days, 2.44% exactly 20, and 6.76% exactly 30, while exactly 14 (0.81%) sits in a valley between 13 (0.06%) and 15. Panel B — prevalence ratios at ≥6 / ≥14 / =30 days: income 2.50 → 3.54 → 5.53; education 1.37 → 1.75 → 2.48; age 2.91 → 2.63 → 1.77; female vs male 1.37 → 1.39 → 1.30.

Figure 1. Source: `results/day_distribution_2022_2024.csv` and
`results/disparity_ratios.csv` (BRFSS 2022–2024 pooled, n = 1,286,331,
design-weighted). Preliminary; heaping is prior art; =30 may be a real
"every day" state, not rounding error. Regenerate with
`python3 code/02_make_figure.py`.

## Claim

> In BRFSS 2011–2024 (6,127,447 valid responses, 50 states + DC,
> design-weighted with Taylor-linearized SEs), frequent mental distress
> (≥14 mentally unhealthy days in the past 30) is dominated by three
> reported values: pooled 2022–2024, 83.10% of FMD (SE 0.19 pp) sits on
> exactly {15, 20, 30} days and 43.26% (SE 0.25 pp) on exactly 30, while
> the 14-day cutoff sits in a response valley (0.81% answer exactly 14 vs
> 3.78% at 15), so moving ≥14→≥15 removes only 5.16% of FMD (5.2% relative
> prevalence) and 14-vs-15 stability is largely mechanical, weak evidence
> of robustness. Threshold choice has large, opposite-signed leverage on
> disparity headlines (crude ratios; age-standardised similar): pooled
> 2022–2024, the education (<high school vs college graduate) prevalence
> ratio rises 1.37 (≥6 days) → 1.75 (≥14) → 2.48 (=30), a 1.80× swing
> (95% CI 1.73–1.89); income (<$15k vs $200k+, conditional on reporting
> income — about one in five respondents has no valid income group,
> unweighted) rises 2.50 → 3.54 → 5.53, a 2.21× swing (95% CI 2.03–2.40);
> while the age (18–24 vs 65+) ratio falls 2.91 → 2.63 → 1.77 (0.61×
> swing) and sex is near-flat (0.95×). The swing is partly algebra: it
> restates that exactly-30 is a larger fraction of ≥6-day distress in one
> group than the other (income: 40.3% of ≥6 at =30 for <$15k vs 18.3% for
> $200k+; 40.3/18.3 = 2.21), and ≥6 vs =30 are different severity
> estimands — what is not algebra is the sign flip by grouping.
> Age-standardised state rankings (51-area union pooled 2022–2024;
> Kentucky/Pennsylvania absent 2023, Tennessee absent 2024) change ~2 of
> 10 top/bottom states between the ≥14 and ≥6 standards (descriptive).
> Heaping at round day counts and the ≥6-day alternative are prior art,
> exactly-30 may be real daily distress, the same heap pattern holds for
> physically unhealthy days, and the disparity leverage is an estimand /
> reporting choice, not a bias correction — no threshold is "the true
> one." The 2022–2024 short-run trend sign flip across thresholds is not
> established at design SEs and is not claimed. Preliminary, not
> peer-reviewed; FMD is a survey indicator, not a diagnosis.

## Limits — read before citing

- **Heaping is known; this is a sensitivity audit, not a discovery.**
  Spikes at 0/30 and rounding to 5/7-day increments in Healthy Days-type
  items are documented in the literature (Prior art). Do not cite this
  record for "heaping discovered" or "FMD is invalid" — it claims neither.
- **=30 may be real.** "Every day" is a plausible true state at the
  ceiling of the scale. Nothing here separates genuine daily distress from
  round-number reporting, and the PHYSHLTH control (54.42% of frequent
  physical distress at exactly 30) shows the pattern is an instrument
  property, not mental-health-specific.
- **The disparity swing is partly mathematical.** Groups with a heavier
  right tail mechanically show larger ratios at more extreme cutoffs. The
  contribution is quantifying the leverage with design SEs and showing its
  sign flips by grouping — framing is estimand transparency. Both ≥6
  (better screener discrimination in validation work) and ≥14 (persistence
  / severity) are defensible; they answer different questions.
- **Short-run trend flip is demoted.** 2022 → 2024 sign differences across
  thresholds do not clear design SEs (see Key numbers). Only the long-run
  (2011 → 2024) direction, which agrees at all thresholds, and the
  threshold-dependence of its magnitude are claimed.
- **State participation varies by year** (49–51 areas; e.g. 2023 lacks
  Kentucky and Pennsylvania, 2024 lacks Tennessee in this extract).
  Pooled and trend numbers inherit that mix. A 48-common-state sensitivity
  for 2022–2024 is included; a common-state 2011–2024 trend is still owed
  before any Settled version.
- **Income nonresponse is large** (valid income share 80.15% unweighted,
  pooled 2022–2024; no missing-income sensitivity is bundled, which is why
  the education swing — near-complete data — ranks above income as
  evidence) and the current income grouping
  (`_INCOMG1`, up to $200k+) starts in 2021; long-run income uses the older
  grouping (top $50k+). Income ratios are conditional on reporting income.
- **Sex coding eras differ** (`_SEX` vs earlier `SEXVAR`); `_SEX` is
  present 2019–2024 (confirmed in the independent rerun), and the long-run
  female:male swing is labelled 2019–2024.
- **Survey limits apply throughout:** BRFSS is a telephone survey of
  non-institutionalised adults; response rates, weighting, and question
  context are CDC's. FMD is not a clinical diagnosis, and nothing here is
  causal.
- **Data route:** analysis used a public parquet mirror of BRFSS validated
  exactly against CDC LLCP extracts for 2021–2024 (see
  `DATA_PROVENANCE.md`); 2011–2020 rests on that validation. A CDC-direct
  re-download with checksums for all years is owed before Settled. No
  respondent-level data are included in this package — aggregates only.
- **Preliminary.** An independent rerun (own Taylor-linearization code,
  fresh mirror download all years 2011–2024, CDC 2023 zip SHA-anchored)
  on 2026-12-30 reproduced every headline, SE, and CI at claimed rounding;
  CDC-direct download for all years and a blinded holdout are still owed
  before this record can be Settled.

## Methods

- **Data:** BRFSS annual LLCP files, 2011–2024 (see `DATA_PROVENANCE.md`
  for URLs, the mirror-validation result, and checksums on file).
- **Scope:** 50 states + DC (`_STATE` in the 51-area list; territories
  excluded). Valid MENTHLTH only: 88 ("none") recoded to 0, 1–30 kept,
  77 (don't know) / 99 (refused) / missing excluded; `_LLCPWT > 0`
  required. Valid n per year 386,992–488,309. Pooled 2022–2024 MENTHLTH
  exclusion: 24,954 of 1,311,285 frame respondents (50 states + DC,
  `_LLCPWT > 0`) excluded, 1.90% unweighted.
- **Estimands:** weighted prevalences at ≥6 / ≥14 / =30 days and at exact
  values; shares of FMD at exact values; mean days; disparity prevalence
  ratios and their swing (log ratio at =30 minus log ratio at ≥6);
  direct age-standardised ratios and state prevalences (standard = pooled
  2022–2024 `_AGE_G` distribution); state rank agreement (Spearman,
  shifts, top/bottom-10 overlap); PHYSHLTH control shares.
- **Uncertainty:** Taylor linearization, ultimate-cluster (with-replacement)
  variance, strata `_STSTR` (year-nested when pooling years), PSU `_PSU`,
  weights `_LLCPWT`; singleton strata centred at the grand PSU mean.
  Ratio, log-ratio, swing, and age-standardised estimands via linearized
  values, so the swing CI accounts for the correlation between thresholds
  within the same respondents. Trend contrasts treat years as independent.
- **Groupings:** income `_INCOMG1` 1 (<$15k) vs 7 ($200k+) for 2022–2024,
  older `_INCOMG` 1 vs 5 (<$15k vs $50k+) for the long-run check;
  education `_EDUCAG` 1 (<high school) vs 4 (college graduate); age
  `_AGE_G` 1 (18–24) vs 6 (65+); sex `_SEX` 2 (female) vs 1 (male).
- **Verification inside this package:** pooled 2022–2024 headlines,
  disparity ratios and swings, age-standardised ratios, state ranks, and
  the PHYSHLTH control were independently recomputed from CDC LLCP
  extracts during packaging and matched the analysis values; per-year
  totals and trend arithmetic were checked from the aggregate table.
  `code/01_reproduce.py` re-checks the aggregates and can re-derive the
  pooled headlines from public CDC downloads.

## Prior art — what was already known

Credited, not claimed:

- CDC's FMD definition (≥14 of 30 days) and its rationale as a marker of
  persistent distress: [CDC indicator definition](https://www.cdc.gov/cdi/indicator-definitions/mental-health.html)
  and CDC MMWR reports [00052469](https://www.cdc.gov/mmwR/preview/mmwrhtml/00052469.htm),
  [mm6936a2](https://www.cdc.gov/mmwr/volumes/69/wr/mm6936a2.htm)
- The ≥6-day alternative, validated against PHQ-8/K6 screeners
  (Bossarte et al. 2011; AUC — area under the curve, a 0.5–1.0 discrimination score — 0.84–0.87 against the PHQ-8 depression and K6 distress screeners): [PubMed 20401465](https://pubmed.ncbi.nlm.nih.gov/20401465/)
  — still used as a secondary definition in recent work:
  [PMC13754131](https://pmc.ncbi.nlm.nih.gov/articles/PMC13754131/)
- Heaping in 5/7-day increments with spikes at 0 and 30 in Healthy
  Days-type items (NHANES, *Biometrics* 2023):
  [Biometrics article](https://academic.oup.com/biometrics/article/79/2/1520/7513920);
  rounding-to-5 in headache-day recall:
  [PMC4546843](https://pmc.ncbi.nlm.nih.gov/articles/PMC4546843/)
- Both standards are live on public dashboards: New Mexico headlines ≥6
  days ([New Mexico IBIS indicator](https://ibis.doh.nm.gov/indicator/summary/MentHlthAdult.html)),
  while New Jersey's current indicator defines distress as ≥14 days
  ([NJ SHAD indicator](https://www-doh.nj.gov/doh-shad/indicator/summary/MentalDistress.html)).
- `_INCOMG1` group labels (<$15k … $200k+):
  [PMC12052100](https://pmc.ncbi.nlm.nih.gov/articles/PMC12052100/)

The heaped day-count distribution itself was tabulated for BRFSS in
"Models for Count Data With an Application to Healthy Days Measures"
(Prev Chronic Dis 2014, https://www.cdc.gov/pcd/issues/2014/13_0252a.htm;
2009 BRFSS, 12 states: 15 days 2.75%, 20 days 1.57%, 30 days 5.02%), and
≥14-vs-≥6 threshold comparisons with sociodemographic disparities are in
current use (e.g. Zand et al., PLoS One 2026,
https://pmc.ncbi.nlm.nih.gov/articles/PMC13754131/).

What we did not find in our December 30, 2026 searches (search-bounded, no
priority claim): the joint bundle — FMD composition (83% on {15, 20, 30})
with design SEs over 2011–2024, the 14-in-a-valley explanation for
14↔15 stability, pooled age-standardised state rank/decile instability
between the ≥14 and ≥6 standards, and opposite-signed ≥2× disparity-ratio
leverage with a joint SE on the swing — presented as a reporting-
sensitivity audit. The claim is the bundle and its quantification.

## Reproduce

```bash
./reproduce.sh            # aggregates-only check, standard library only
python3 code/01_reproduce.py --download            # re-derive pooled 2022-2024 from CDC
python3 code/01_reproduce.py --zip-dir DIR         # same, from pre-downloaded LLCP zips
python3 code/02_make_figure.py                     # regenerate Figure 1 (matplotlib)
```

`reproduce.sh` verifies that the aggregate tables are internally
consistent and match the headline numbers above (no download, no
respondent-level data). The `--download` mode fetches the public CDC LLCP
zips listed in `DATA_PROVENANCE.md`, recomputes the pooled 2022–2024
headlines and income swing, and asserts agreement; CDC blocked direct
download from the network used for packaging (HTTP 403, December 30, 2026), so that mode is
provided but was verified via local CDC extracts instead — see
`DATA_PROVENANCE.md`. Full-mode dependencies: `requirements.txt`
(pandas/numpy; matplotlib only for the figure) — `pip install -r requirements.txt`. The aggregates-only check needs no install.

## Repository layout

- `README.md` — this record. `DATA_PROVENANCE.md` — sources, route actually used, validation, checksums. `CHANGELOG.md` — dated changes.
- `code/01_reproduce.py` — aggregates check / full re-derivation (point estimates). `code/02_make_figure.py` — Figure 1 from aggregates. `code/03_taylor_se_rerun.py` — independent Taylor-linearization SE code (2026-12-30 rerun). `reproduce.sh` — one command. `requirements.txt`.
- `results/` — aggregate tables only (summary JSON, per-year, disparity ratios, day distribution, state age-standardised, common-state sensitivity, mirror validation). `figures/fig1-fmd-threshold.png` (alt text and words-and-numbers above). `data/README.txt` — why no respondent-level data are redistributed.

Owed before any Settled status: CDC-direct re-download with checksums for all years, common-state 2011–2024 trend, blinded holdout (independent rerun done 2026-12-30; `_SEX` start 2019 confirmed; see Limits and `CHANGELOG.md`). Design-SE code from that independent rerun is bundled as `code/03_taylor_se_rerun.py`.

## AI-use disclosure

This record was produced with substantial AI assistance: Muse agents
directed by Tanmay Patil designed the threshold-sensitivity analysis, wrote
and ran the analysis and packaging code, independently recomputed the
pooled headlines from CDC extracts during packaging, and drafted this
text. Tanmay Patil is responsible for the work. Numbers should be checked
against `results/` and the CDC source files before reuse; the record is
Preliminary and not peer-reviewed.

## License

Code (`code/`, `reproduce.sh`): MIT, see `LICENSE-MIT`. Written notes,
figure, and derived aggregate results authored for this package: CC BY 4.0,
see `LICENSE-CC-BY-4.0`. BRFSS source data are CDC public-use data and are
not redistributed here (aggregates only); they remain under CDC's terms.

## How to cite

Patil, T. (2026). *Frequent mental distress is mostly three answers — 15,
20, or 30 days — and the cutoff can double, shrink, or barely move a
disparity ratio* (Preliminary research record, Biology Research Records,
December 30, 2026). Biology Research Records,
https://github.com/TanmayPatil-1/biology-research-records/tree/main/brfss-fmd-threshold
— cite the version/commit you read; no DOI is assigned. Not
peer-reviewed. Cite with the Limits section; heaping and the ≥6-day
standard are prior art credited therein. Corrections are welcome via
the repository issue tracker; please cite the commit and the exact
number/table cell.

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain language](#in-plain-language)
