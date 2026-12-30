# NHANES "2-hour" OGTT glucose is drawn at ~111 minutes — model-standardising to 120 minutes lowers ≥140/≥200 mg/dL prevalence (2007–2016)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary.** AI-assisted analysis; not peer reviewed; not clinical guidance.
Prepared 2026-12-30 by Tanmay Patil.
Produced with substantial AI assistance (Muse agents directed by Tanmay Patil);
responsibility for the work is Tanmay Patil's. This record makes no first,
discovery, or priority claim. Status does not transfer or inherit through
citation, grouping, or linking.

> **Inseparable caveat:** the −3.30 mg/dL per 10 min slope is observational
> (draw timing is set by exam-centre flow, not randomised), and the
> standardised prevalences are a model adjustment, not a re-measurement.
> Prevalences are for the OGTT-eligible subsample, not total diabetes
> prevalence. Any use of these numbers must carry this caveat.

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Words used below](#words-used-below) · [Results](#results) ·
[Methods](#methods) · [Interpretation and limits](#interpretation-and-limits) ·
[Novelty](#novelty-search-bounded-2026-12-30) · [Reproduce](#reproduce) ·
[How to cite](#how-to-cite) · [AI-use disclosure](#ai-use-disclosure) ·
[License](#license)

## Plain-language summary

NHANES documents its oral glucose tolerance test (OGTT) second blood draw as
"2 hours (plus or minus 15 minutes) after drinking" the glucose solution, and
analysts apply the standard 120-minute cutoffs (≥140 mg/dL, the
IGT-or-diabetes range — impaired glucose tolerance proper is 140–199 mg/dL —
and ≥200 mg/dL, the diabetes range) to the result. The released timing
variable (`GTDDR2MN`, minutes from glucose challenge to second draw) shows
the draw is **not centred on 120 minutes**: across NHANES 2007–2016 adults
≥20 with an OGTT result and timing (timing denominator **n=9,331**), the
survey-weighted mean is **111.38 min (SE 0.18)** and **88.49% (SE 0.67)** of
draws occur before 120 minutes — about 88 of 100 draws. The 2016 protocol
manual's 105-minute reassignment trigger (coordinators reassign participants
to phlebotomy after 105 minutes have elapsed) is consistent with clustering
just after 105 in later cycles; earlier cycles allowed earlier draws
(2007–08 used a −20/+15 minute window).

Later draws are associated with lower glucose. In the regression subset
(slope/standardisation denominator **n=9,265**; 66 dropped for missing
fasting glucose/BMI), each additional 10 minutes of delay is associated with
**−3.30 mg/dL (SE 0.59)** lower 2-hour glucose after adjustment for fasting
glucose, age, sex, BMI, and cycle. This correction is
**adjustment-dependent**: the unadjusted slope is −1.41 mg/dL per 10 min
(stepwise slopes below), because older participants — who have higher
glucose — tend to be drawn later.

Under the adjusted-slope model, standardising every result to exactly
120 minutes lowers estimated ≥140 mg/dL prevalence in the n=9,265 subset
from **20.57% to 18.96%** (about 21 in 100 as drawn vs about 19 in 100
standardised) and ≥200 mg/dL from **5.26% to 4.85%**. Across defensible
slope choices the standardised values are a **range, not exact points:
≥140 ≈ 18.8–19.7% and ≥200 ≈ 4.7–5.0%** (adjusted-family slopes give
≈18.8–19.0% / ≈4.7–4.9%; the unadjusted slope gives the 19.7% / 5.0%
bound). Timing also drifted by cycle (unweighted mean in the n=9,265 subset:
107.88 min in 2007–08 vs 114.17 min in 2011–12; 39.58% of 2007–08 draws
were <105 min, within that cycle's −20/+15 window), so cycle comparisons
mix timing drift with biology. These prevalences describe the
OGTT-eligible adult subsample under OGTT weights, not total diabetes
prevalence.

## Words used below

*OGTT* = oral glucose tolerance test. *IGT* = impaired glucose tolerance
(140–199 mg/dL at 2 hours; ≥140 mg/dL is the IGT-or-diabetes range).
*mg/dL* = milligrams per decilitre, the glucose unit. *SE* = standard
error, the sampling uncertainty around an estimate. *pp* = percentage
points. *WLS* = weighted least squares. *Falsification* = a check that
should come out null if the main association is not driven by participant
mix. *Strata/PSU* = the survey's sampling strata and primary sampling
units, used for design-based SEs; sampling strata are not exam sites.
*Standardised to 120 min* = each result shifted by the estimated timing
slope to what it would read at exactly 120 minutes — a model adjustment,
not a re-measurement. *MEC* = mobile examination centre. *Phlebotomy* =
blood drawing.

## Results

### Timing distribution (timing denominator n=9,331)

Adults ≥20, NHANES 2007–2016, OGTT weights (`WTSOG2YR`/5),
Taylor-linearised SEs (strata `SDMVSTRA` made cycle-unique, PSU `SDMVPSU`):

| Measure | Estimate | SE |
|---|---:|---:|
| Mean minutes, challenge → second draw | 111.38 | 0.18 |
| Draw <105 min | 12.82% | 1.00 |
| Draw 105–114 min | 61.26% | 1.08 |
| Draw 115–125 min | 22.25% | 0.74 |
| Draw >125 min | 3.67% | 0.36 |
| Draw <120 min | 88.49% | 0.67 |

### Association of delay with glucose (slope denominator n=9,265)

WLS, OGTT weights, design-based sandwich SEs. The headline slope adjusts
for fasting glucose, age, sex, BMI, and cycle fixed effects. Stepwise
slopes show how much of the headline magnitude comes from adjustment —
older participants are drawn later (+0.031 min per year of age) and men
earlier (−0.60 min), so demographic adjustment is doing real work and the
correction must be described as adjustment-dependent:

| Model (2-h glucose, mg/dL per +10 min) | Estimate | SE |
|---|---:|---:|
| Unadjusted | −1.41 | 0.74 |
| + cycle fixed effects only | −1.21 | — |
| + fasting glucose only | −1.78 | — |
| + age/sex/BMI | −3.66 | — |
| Base: fasting glucose, age, sex, BMI, cycle FE | −3.30 | 0.59 |

Other estimands under the base adjustment set (n=9,265):

| Estimand | Estimate | SE |
|---|---:|---:|
| log 2-h glucose, % per +10 min | −2.76 | 0.56 |
| P(≥140 mg/dL), pp per +10 min (linear prob.) | −2.17 | 0.57 |
| P(≥200 mg/dL), pp per +10 min | −0.89 | 0.34 |
| Falsification: fasting glucose (pre-challenge), mg/dL per +10 min | −0.06 | 0.30 |
| Slope, timing trimmed to 95–135 min (n=9,238) | −3.38 | 0.63 |
| Slope, strata fixed effects (within sampling strata) | −3.40 | 0.556 |

### Standardising to 120 minutes (n=9,265) — a model-dependent range

Standardising each person's glucose to 120 min using the base adjusted
slope (`glucose − slope×(minutes−120)/10`):

| Label | Observed | Standardised to 120 min (base slope) | Gross share flipping either direction | Net prevalence change |
|---|---:|---:|---:|---:|
| ≥140 mg/dL | 20.57% (SE 0.56) | 18.96% (SE 0.50) | 1.68% (SE 0.19) | −1.61 pp |
| ≥200 mg/dL | 5.26% (SE 0.30) | 4.85% (SE 0.28) | 0.47% (SE 0.08) | −0.41 pp |

Gross flips exceed the net change because a small share (~0.07% at ≥140)
flip upward — late draws standardised back to 120 read higher. For
denominator transparency: observed ≥140 prevalence is 20.69% on the full
timing denominator (n=9,331) vs 20.57% on the n=9,265 subset above.

The base-slope points sit inside a wider model-choice range and should not
be quoted as exact: across linear, log-scale, fasting-duration-adjusted,
and unadjusted slopes, standardised ≥140 is **≈18.8–19.7%** and ≥200 is
**≈4.7–5.0%** (adjusted-family slopes ≈18.8–19.0% / ≈4.7–4.9%, with the
log-slope standardisation at 18.75% / 4.70%; the unadjusted slope gives
19.71% / ≈5.0%, i.e. the correction roughly halves without adjustment).
Standardised-prevalence and flip SEs above are **conditional SEs**: they
treat the slope as fixed and do not propagate slope uncertainty (SE 0.59);
slope uncertainty alone adds SD ≈0.19 pp (≥140) / ≈0.04 pp (≥200), and
model-choice spread is larger still.

### By cycle (n=9,265 regression subset; pooled slope applied per cycle)

Mean minutes and %<105 are **unweighted, on the n=9,265 subset** (labelled
as such in the column heads); prevalences are weighted. Per-cycle slopes
range from −1.93 (2009–10) to −6.57 (2011–12) mg/dL per 10 min, so the
per-cycle standardised points — which apply the single pooled slope — are
fragile: own-cycle-slope standardised ≥140 shifts are 1.0–2.1 pp vs
1.4–2.1 pp under the pooled slope. Read the standardised columns as a
pooled-model illustration, not cycle-specific corrections. SEs for the
prevalence columns are in [`results/by_cycle.csv`](results/by_cycle.csv).

| Cycle | n | Mean min (unweighted) | % <105 (unweighted) | ≥140 observed | ≥140 std-120 | ≥200 observed | ≥200 std-120 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2007–08 | 1,829 | 107.88 | 39.58 | 23.57% | 21.48% | 5.06% | 4.46% |
| 2009–10 | 2,078 | 110.84 | 23.10 | 19.89% | 18.30% | 5.94% | 5.43% |
| 2011–12 | 1,815 | 114.17 | 0.28 | 19.25% | 17.86% | 5.42% | 4.88% |
| 2013–14 | 1,880 | 112.84 | 0.16 | 19.07% | 17.59% | 4.60% | 4.50% |
| 2015–16 | 1,663 | 112.01 | 0.12 | 21.20% | 19.64% | 5.29% | 5.00% |

The 2007–08 %<105 figure must be read with that cycle's −20/+15 minute
window: those draws were within the protocol window then in force.

### By timing bin (timing denominator n=9,331; weighted, unadjusted)

Bin contrasts are unadjusted, so they are attenuated by composition — see
the stepwise/adjusted slopes above. Unadjusted bin prevalences are
non-monotonic beyond 125 min (small n, wide SEs); the linear-slope
standardisation does not capture this. Mean-glucose SEs are in
[`results/by_timing_bin.csv`](results/by_timing_bin.csv).

| Minutes | n | ≥140 mg/dL | ≥200 mg/dL | Mean glucose |
|---|---:|---:|---:|---:|
| ≤110 | 4,912 | 21.29% (0.75) | 5.42% (0.39) | 116.26 |
| 111–115 | 2,244 | 20.77% (1.18) | 5.47% (0.55) | 116.66 |
| 116–120 | 1,184 | 19.55% (1.42) | 5.49% (0.82) | 114.91 |
| 121–125 | 590 | 17.81% (1.66) | 3.73% (0.76) | 110.32 |
| 126–130 | 282 | 19.98% (2.74) | 4.41% (1.33) | 115.01 |
| >130 | 119 | 19.90% (4.21) | 4.94% (1.97) | 112.09 |

![Left: prevalence of 2-hour glucose at or above 140 mg/dL by minutes from glucose challenge to second draw, declining from about 21% at 110 minutes or less to about 18% at 121-125 minutes. Right: by survey cycle, observed prevalence at or above 140 mg/dL versus prevalence standardised to a 120-minute draw; standardised values are 1.4-2.1 percentage points lower in every cycle.](figures/ogtt_timing.png)

*Figure 1. Left: ≥140 mg/dL prevalence by draw-timing bin (n=9,331,
unadjusted). Right: observed vs pooled-slope-standardised ≥140 mg/dL
prevalence by cycle (n=9,265). Whiskers are 95% confidence intervals
(1.96×SE); tables above report SEs. Y-axes are truncated (they do not
start at 0), which visually exaggerates the declines — read values from
the tables.*

## Methods

Public CDC NHANES XPT files, cycles 2007–08 through 2015–16: OGTT, DEMO,
GLU, and BMX per cycle, downloaded by [`reproduce.sh`](reproduce.sh) from
`https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/<year>/DataFiles/<FILE>.xpt`
(public, no account; codebooks at the same path with `.htm`, e.g.
[OGTT 2007–08](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/OGTT_E.htm),
[OGTT 2011–12](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/OGTT_G.htm),
[OGTT 2015–16](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2015/DataFiles/OGTT_I.htm)).
No participant-level data are stored in this package; only aggregates in
[`results/`](results/).

Timing denominator: adults ≥20 with a 2-hour glucose result (`LBXGLT`) and
released draw timing (`GTDDR2MN`, "time from glucose challenge & OGTT
(min)"), n=9,331. Slope/standardisation denominator: the subset also
having fasting glucose and BMI, n=9,265 (66 dropped). The OGTT subsample
excludes, by design, people on diabetes medication and those fasting <9 h,
among other codebook criteria; prevalences are for the OGTT-eligible adult
subsample under OGTT weights (`WTSOG2YR`/5 pooled), not total diabetes
prevalence. SEs are Taylor-linearised with cycle-unique strata
(`SDMVSTRA`) and PSU (`SDMVPSU`); slopes are WLS with design-based sandwich
SEs. The strata-fixed-effects slope identifies within sampling strata
(cycle effects are absorbed by the cycle-unique strata, so no separate
cycle dummies are included). The fasting-glucose falsification regresses a
pre-challenge measurement on draw timing under the same adjustment set
(minus fasting glucose itself).

Protocol sources: second draw documented as 2 hours ±15 minutes in the
codebooks above; 105-minute reassignment trigger in the
[2016 OGTT manual](https://wwwn.cdc.gov/nchs/data/nhanes/public/2015/manuals/2016_NHANES_OGTT_Manual.pdf);
drink-within-10-minutes and ±15-minute return window in the
[2011 OGTT manual](https://wwwn.cdc.gov/nchs/data/nhanes/public/2011/manuals/Oral_Glucose_Tolerance_Test_(OGTT)_Manual.pdf);
2007–08 −20/+15 minute window (timed after finishing the drink) in the
[PhenX protocol summary](https://www.phenxtoolkit.org/protocols/view/141001).

## Interpretation and limits

- This is a measurement-timing record, not a claim that NHANES "did the
  test wrong": the documented window is 105–135 min and most draws fall
  inside it (2007–08 used a −20/+15 window). The point is that the realised
  distribution sits at the early edge, so under the adjusted-slope model,
  standardising to 120 min lowers estimated ≥140 and ≥200 prevalence in
  this subsample, and cycle-to-cycle timing drift means cycle comparisons
  mix timing drift with biology (the 2007–08→2011–12 mean shift of
  +6.3 min, unweighted, implies ~2 mg/dL / ~1.4 pp at ≥140 under the
  pooled slope — a model-labelled quantification, not a measured trend
  correction).
- The slope is observational: draw timing is set by MEC queue flow, not
  randomised, and the correction is adjustment-dependent (unadjusted
  −1.41 → base −3.30 mg/dL per 10 min). The fasting-glucose falsification
  (slope ≈ 0 for a pre-challenge measurement), cycle and strata fixed
  effects, and trimming leave the adjusted estimate intact, but the
  falsification only tests participant-mix confounding insofar as mix
  shifts fasting glucose; it cannot rule out confounding via post-load
  physiology or session effects, and residual confounding (e.g. session
  throughput correlating with participant mix) cannot be excluded.
  Session/time-of-day is not released (morning fasting session by design);
  a fasting-duration adjustment possible only in 2007–14 attenuates the
  slope by ~8% (−3.25 → −2.99 in that subset).
- Heterogeneity: per-cycle slopes −1.93 to −6.57; slope using only draws
  ≤120 min is −2.28 (SE 0.94) vs −3.86 for ≥105 min only, so the pooled
  slope leans partly on the >120 tail that standardisation extrapolates
  back over the early mass. The slope is concentrated at high glucose
  (excluding ≥140 mg/dL: −1.69; excluding ≥200: −2.47), so the
  constant-linear-slope standardisation is a first-order correction, not
  a re-measurement — hence the standardised range (≈18.8–19.7% /
  ≈4.7–5.0%) rather than single points.
- Timing outliers: 12 draws are <95 min (minimum 40 min, mostly 2007–08)
  and are likely timestamp errors; trimming to 95–135 min leaves the slope
  at −3.38 (SE 0.63).
- Codebooks define `GTDDR2MN` only as "time from glucose challenge";
  manuals allow up to 10 minutes to drink and (2007–08) time the window
  from finishing. The 111.38-min mean is therefore relative to the
  released variable's origin; if that origin is drink-start, time since
  finishing is shorter still. No origin beyond the codebook's wording is
  asserted here.
- 2005–06 OGTT files do not release the timing variables, so the record
  starts 2007–08; OGTT was not fielded after 2015–16 in the cycles used
  here.

## Novelty (search-bounded, 2026-12-30)

CDC codebooks document the timing variables as analytic aids and the
manuals document the 105-minute reassignment trigger (links in Methods) —
documentation only, no distribution or slope. Bounded search log
(2026-12-30, web search): queries (v) NHANES OGTT GTDDR2MN timing,
(vi) "GTDDR2MN" covariate/study, (vii) NHANES two-hour glucose draw-time
adjustment, (viii) OGTT draw-timing deviation glucose study returned only
CDC documentation and NHANES OGTT papers applying 140/200 cutoffs with no
draw-timing adjustment or reporting (e.g.
https://pmc.ncbi.nlm.nih.gov/articles/PMC4072528/ ,
https://pmc.ncbi.nlm.nih.gov/articles/PMC8344283/) — consistent with, not
proof of, an uptake gap. Generic OGTT-timing sensitivity is known outside
NHANES (e.g. 1-h gestational screen timing,
https://pubmed.ncbi.nlm.nih.gov/2593009/), so any novelty is
NHANES-specific quantification only. This is a search-bounded statement,
not a priority claim. Owed before Settled: uptake audit (how many NHANES
OGTT papers adjust for or even report draw timing), independent rerun from
fresh download, claims audit.

## Reproduce

Install pinned dependencies first (`pip install -r requirements.txt`;
Python 3.12, see [`requirements.txt`](requirements.txt)), then
`bash reproduce.sh` — downloads public CDC XPT files (OGTT/DEMO/GLU/BMX,
2007–2016) to a temporary scratch directory (deleted on exit; no raw
participant data are stored in this package), writes aggregate tables to
[`results/`](results/), renders the figure, and asserts headline values
(mean minutes, %<120, base and strata-FE slopes, observed/standardised
prevalences; prints `HEADLINE_MATCH`, `REPRODUCE_STATUS=FULL`). Note:
rerunning overwrites `results/` and `figures/` **in place** over the
committed copies — check `git diff` afterwards. Code:
[`code/analyze.py`](code/analyze.py), [`code/figure.py`](code/figure.py)
(see [`code/README.md`](code/README.md)).

## How to cite

> Patil T. *NHANES "2-hour" OGTT glucose is drawn at ~111 minutes —
> model-standardising to 120 minutes lowers ≥140/≥200 mg/dL prevalence
> (2007–2016).* Preliminary research record (not peer-reviewed; produced
> with substantial AI assistance directed by Tanmay Patil), 2026-12-30.
> NHANES 2007–2016 public-use data (CDC/NCHS). Quote numbers only with
> the inseparable caveat above.

## AI-use disclosure

This record was produced with substantial AI assistance (candidate
generation, analysis code, and drafting by AI agents, Muse Spark, under
human direction); responsibility for the work is Tanmay Patil's. All
numbers above are reproduced by `bash reproduce.sh` from public CDC files;
verify independently before citing. Human review, an independent rerun,
and the uptake audit are owed before any Settled status.

## License

Code: MIT (see [`LICENSE-MIT`](LICENSE-MIT)). Text, tables, figure:
CC BY 4.0 (see [`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)). Source data:
public CDC/NCHS NHANES files, downloaded at reproduction time and not
redistributed here; neither license covers CDC data. See
[`CHANGELOG.md`](CHANGELOG.md) for provenance and gates owed.
