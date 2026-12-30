# At age 11 NHANES doubles the minimum exhalation time — FEV1/FVC is lower just after the birthday in most windows, but near zero in quality-A/B tests at ±24 months

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Settled** — research record / working analysis, December 29, 2026. Not peer-reviewed.
Not clinical guidance. No asthma-control claim is made — that claim is
prohibited for this record (see Limitations).


Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.

<a id="contents"></a>

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Claim](#claim) · [Headline results](#headline-results) ·
[Mechanism and placebos](#mechanism-and-placebos) ·
[Quality-A/B caveat](#the-quality-ab-caveat-and-why-it-does-not-overturn-the-result) ·
[Asthma subgroups (no claim)](#asthma-and-sex-subgroups-no-claim) ·
[Methods](#methods) · [Limitations](#limitations) ·
[Prior work](#prior-work) · [Reproduce](#reproduce-one-command) ·
[How to cite](#how-to-cite) ·
[Data provenance](#data-provenance-and-redistribution) ·
[AI-use disclosure](#ai-use-disclosure) ·
[License](#license) · [Repository layout](#repository-layout) · [Reproduction details](#reproduction-details)

## Plain-language summary

Spirometry is a breathing test: blow out as hard and as long as you can.
FEV1 is how much air comes out in the first second; FVC is the total.
Their ratio (FEV1/FVC) helps judge whether airways are narrowed — a
lower ratio looks worse.

In NHANES 2007–2010, children aged 6–10 were asked to blow for at least
3 seconds, but from age 11 the minimum doubled to 6 seconds. Blowing
longer captures more total air (higher FVC) while the first second
(FEV1) barely changes, so the ratio falls — not because lungs changed
on the 11th birthday, but because the instructions did. At that
birthday, exhalation time jumps +1.37 seconds and the share of children
at or below the 0.80 ratio line rises +6.2 percentage points
(p = 0.097, so that one number is uncertain; narrower age windows give
larger rises). The ratio estimate is sensitive to the age window and to
test quality: in quality-A/B tests only, the ±24-month estimate is near
zero (−0.0005, p = 0.95), even though the ±12- and ±36-month quality-A/B
estimates are negative — so read this as a bandwidth-sensitive
measurement discontinuity, not a precise drop. FEV1 itself does not
jump, which is the tell that this is measurement, not biology.

**Words used below:** *NHANES* — the National Health and Nutrition
Examination Survey. *FET* = forced expiratory time (how long the blow
lasted); *pp* = percentage points; *z-score* = distance from the
expected value for a child of that age/height/sex, in standard
deviations; *LLN* = lower limit of normal; *regression discontinuity* =
comparing children just below and just above a cutoff (here, the 11th
birthday) who should otherwise be alike.

Key numbers (±36 months around age 11 unless stated, n = 2,015;
uniform kernel; machine-readable: [`results/headline_jumps.csv`](results/headline_jumps.csv)):

| What changes at the 132-month protocol threshold | Estimate | 95% CI | p |
|---|---|---|---|
| Exhalation time (minimum 3 s → 6 s) | **+1.37 s** | +0.93 to +1.81 | <0.001 |
| FEV1/FVC ratio | **−0.0108** | −0.0210 to −0.0005 | 0.048 |
| Share classified FEV1/FVC ≤ 0.80 | **+6.2 pp** | −0.9 to +13.3 pp | 0.097 (CI includes 0; triangular kernel +9.4 pp, p = 0.027 — always quote the kernel) |
| GLI-Global ratio z-score | −0.185 | −0.353 to −0.018 | 0.038 |
| FEV1 z-score (placebo — should not move) | +0.027 | −0.153 to +0.206 | 0.77 |
| Placebo birthdays 96–168 mo (excl. 132) | all non-significant | — | — |
| Quality-A/B tests only, ±24 mo (main caveat) | −0.0005 | −0.015 to +0.014 | 0.95 (but −0.0112 at ±36 mo, p = 0.023; see Figure 2) |
| Current asthma, n = 221 | +0.005 | −0.031 to +0.042 | 0.78 — inconclusive, no asthma claim |

> **Prohibited claim:** do not cite this record as showing
> asthma-control reclassification in children with asthma. That
> subgroup (n = 221) is inconclusive.

## Claim

> In NHANES 2007–2010, the spirometry protocol doubles the minimum
> exhalation time at the 11th birthday (3 s at ages 6–10 → 6 s at ages
> 11–79). At that birthday (132 exam-age months), forced expiratory time
> jumps +1.37 s, FEV1/FVC is lower by ~0.01–0.02 in most windows (−0.0108 at ±36 months,
> p = 0.048; −0.185 GLI-Global z, p = 0.038), and the share of children
> at or below the 0.80 ratio threshold rises ~6–9 percentage points
> (+6.2 pp at ±36 months, p = 0.097 under the primary uniform kernel;
> +9.4 pp, p = 0.027 triangular) — with no detectable jump in FEV1
> z-score (+0.027, 95% CI −0.153 to +0.206, p = 0.77). This is
> consistent with the birthday protocol, not biology, moving children
> across the 0.80 ratio criterion — but the ratio estimate is
> bandwidth- and quality-sensitive (quality-A/B ±24 months: −0.0005,
> p = 0.95), so the size of any such movement is uncertain.

Three qualifiers are load-bearing and should never be dropped when citing
this work:

1. **Magnitude is bandwidth-sensitive.** Quote FEV1/FVC −0.01 to −0.02,
   not a precise −0.024 (that is the ±12-month cell). The ±36-month
   ≤0.80 jump (+6.2 pp) is not significant under the uniform kernel
   (p = 0.097; triangular kernel +9.4 pp, p = 0.027). The discontinuity
   is local: binned means recover above the cutoff and the ±48-month
   ratio jump is −0.0036 (p = 0.38), so no persistence claim is made.
   In quality-A/B tests only, the ±24-month ratio jump is −0.0005
   (95% CI −0.015 to +0.014, p = 0.95) — that near-zero cell is part of
   the headline, not a footnote (see Quality-A/B caveat).
2. **No asthma claim.** In children with current asthma (n = 221 at
   ±36 months) the ratio jump is +0.005 (95% CI −0.031 to +0.042,
   p = 0.78) — inconclusive and underpowered. This package does **not**
   claim asthma-control reclassification in children with asthma. The
   0.80 threshold is discussed only as a classification line crossed in
   the general population.
3. **Measurement discontinuity, known mechanism.** Short exhalation
   inflating FEV1/FVC is known physiology/guideline material, and the
   3 s/6 s protocol is documented in NHANES methods sections. The
   contribution claimed is only the age-11 discontinuity estimate. No
   prior paper exploiting the NHANES age-11 protocol discontinuity was
   found in targeted searches dated 2026-12-29 (see
   [Prior work](#prior-work)) — a statement about those searches, not a
   claim of priority, and a full literature sweep remains a
   remaining task before relying on this record.

## Headline results

Survey-weighted local-linear regression discontinuity at 132 exam-age
months (RIDAGEEX), separate slopes, Taylor-linearized SEs
(strata×cycle / PSU), MEC weights ÷ 2, NHANES 2007–2010. Primary
bandwidth ±36 months (n = 2,015 with FEV1/FVC; 1,051 below / 964 above).

On a phone, this table may scroll sideways; read each row in full, with its labels and qualifiers, before quoting a number.

| Outcome (±36 mo) | n | Jump | SE | 95% CI | p |
|---|---|---|---|---|---|
| Forced expiratory time (s) | 2,015 | +1.37 | 0.22 | +0.93 to +1.81 | <0.001 |
| FEV1/FVC | 2,015 | −0.0108 | 0.0052 | −0.0210 to −0.0005 | 0.048 |
| Share FEV1/FVC ≤ 0.80 | 2,015 | +6.2 pp | 3.6 pp | −0.9 to +13.3 pp | 0.097 |
| GLI-Global FEV1/FVC z | 2,011 | −0.185 | 0.085 | −0.353 to −0.018 | 0.038 |
| GLI-Global FEV1 z (placebo) | 2,011 | +0.027 | 0.092 | −0.153 to +0.206 | 0.77 |
| GLI-Global FVC z | 2,011 | +0.129 | 0.098 | −0.063 to +0.320 | 0.20 |
| Share below LLN (ratio z < −1.645) | 2,011 | +3.6 pp | 3.2 pp | −2.7 to +9.8 pp | 0.28 |

*Table guard: these are general-population estimates. The current-asthma
subgroup is inconclusive (n = 221; ratio jump +0.005, 95% CI −0.031 to
+0.042, p = 0.78) — do not quote any number in this table, or the asthma
subgroup numbers below, as an asthma finding.*

Covariate-adjusted (±36 mo): ratio −0.0107 (p = 0.037), ratio z −0.186
(p = 0.031). Narrower windows are larger: ratio −0.0241 (±12 mo,
p = 0.006), −0.0179 (±18 mo, p = 0.053), −0.0097 (±24 mo, p = 0.23);
≤0.80 share +22.2 pp (±12 mo, p < 0.001), +14.9 pp (±18 mo, p = 0.009),
+8.3 pp (±24 mo, p = 0.14); below-LLN share +14.2 pp (±12 mo, p = 0.005),
+8.7 pp (±18 mo, p = 0.071). Triangular kernel (±18/24/36 mo): ratio
−0.022/−0.016/−0.012, all p ≤ 0.049; ≤0.80 +20.1/+14.0/+9.4 pp, all
p ≤ 0.027. Donut (dropping 1–3 months around the cutoff, ±36 mo): ratio
−0.010/−0.011/−0.009 (NS, wider SEs), FET +1.41/+1.47/+1.52 s
(p < 0.001) — not a birthday-month artifact. By cycle (±36 mo): ratio
−0.0110 (2007–08) and −0.0105 (2009–10). Full estimates:
[`results/`](results/) (`table1_primary_rd.csv`, `results_full_rd.csv`,
`summary.json`, `supplement_output.txt`, plus fit-line rerun tables
`headline_jumps.csv`, `fit_coefficients.csv`, `fit_lines.csv`,
`binned_3mo_rerun.csv`).

![Three-panel regression-discontinuity; x-axis months from 11th birthday (−36 to +36). A: mean forced expiratory time jumps about 5.8 s below age 11 to about 7.1 s above (+1.37 s). B: FEV1/FVC drops about 0.861 to 0.850 (−0.0108), noisy 3-month bin means. C: share with FEV1/FVC at or below 0.80 rises about 16% to 22% (+6.2 percentage points, not significant (ns), 95% CI includes zero), then declines above it. Orange local-linear fits (95% confidence bands); blue dots 3-month bin means (95% CIs).](figures/fig1_rd_fitlines.png)

*Figure 1: 3-month bin means (95% CIs, size ∝ √n) with local-linear
fit lines and 95% CI bands, ±36 months, uniform kernel
([PDF of the fit-lines figure](figures/fig1_rd_fitlines.pdf); data:
[`results/binned_3mo_rerun.csv`](results/binned_3mo_rerun.csv),
[`results/fit_lines.csv`](results/fit_lines.csv),
[`results/fit_coefficients.csv`](results/fit_coefficients.csv)). The
exhalation-time cliff is stark; the ratio and ≤0.80 panels are noisy
with a post-cutoff recovery slope and are shown as-is. General-population
estimates only: the asthma subgroup is inconclusive (n = 221) — do not
quote this figure as an asthma finding.*

### Mechanism and placebos

NHANES documentation states verbatim: "Participants ages 6-10 years were
asked to blow out the air for a minimum of 3 seconds of exhalation,
whereas those ages 11-79 years were asked to blow out the air for a
minimum of 6 seconds of exhalation"
(https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/SPX_E.htm).
In the data (ages 120–143 months, weighted): median FET 6.0 s below vs
7.7 s above; FET < 6 s share 52% below vs 18% above (RD jump −28 pp at
±12 mo, p = 0.005; −29 pp at ±24 mo, p = 0.001). Post-6-second volume
(FVC − FEV6) jumps +20 mL (±12 mo, p = 0.021) / +12 mL (±24 mo,
p = 0.008); FEV1/FEV6 jumps only −0.0072 (±36 mo, p = 0.16), smaller
than FEV1/FVC as predicted since FEV6 is less duration-sensitive.
Adjusted log FVC +1.8% (±36 mo, p = 0.15) vs log FEV1 +0.5% (p = 0.65).
Longer mandated exhalation → more captured FVC → lower ratio, FEV1
untouched.

Placebo cutoffs at 96/108/120/144/156/168 months (±11 mo): FET jumps
−0.18/−0.33/+0.12/−0.39/−0.09/+0.53 s, all NS, vs +1.37 s at 132 months.
Ratio placebo jumps are NS but not tiny
(+0.016/+0.022/−0.002/+0.015/−0.014/−0.008, SEs ~0.015); three of the
four nearest are wrong-signed for the hypothesis. Placebo outcomes at
±36 mo: height +0.37 cm (p = 0.65), current-asthma share +0.3 pp
(p = 0.93), FEV1 %predicted +0.3 pp (p = 0.78). No month-count heaping
at 132 (23–45 children per exam-month across 120–143 months;
132 months itself: 33).

### The quality-A/B caveat, and why it does not overturn the result

Restricting to quality grades A/B for both FVC and FEV1 (85–86% of the
ratio sample), the ratio jump is −0.0146 (±12 mo, p = 0.043), −0.0093
(±18 mo, p = 0.21), **−0.0005 (±24 mo, p = 0.95)**, −0.0075 (±30 mo,
p = 0.18), −0.0112 (±36 mo, p = 0.023), −0.0033 (±48 mo, p = 0.42).
The ±24-month null is the single most challenging cell and is disclosed,
not hidden:

![Forest plot of the FEV1/FVC jump at 132 months by age window (±12, ±18, ±24, ±30, ±36, ±48 months), for all tests and for quality-A/B tests only, with 95% confidence intervals. Estimates are negative in most windows, largest at ±12 months (−0.024, all tests), but the quality-A/B estimate at ±24 months is near zero (−0.001, 95% CI −0.015 to +0.014), while at ±36 months it is −0.011 (95% CI −0.020 to −0.002).](figures/fig2_bandwidth_forest.png)

*Figure 2: FEV1/FVC jump by bandwidth and test quality
([PDF of the bandwidth figure](figures/fig2_bandwidth_forest.pdf)). The quality-A/B ±24-month
cell sits on zero — that null is the main caveat — while the ±12- and
±36-month quality-A/B cells are negative. Bandwidth-sensitive, not a
precise null everywhere; quote the range, not one cell. No asthma
subgroup is plotted; that subgroup is inconclusive (n = 221) and this
figure must not be quoted as an asthma finding.*

It is not a precise absence in good tests:

- **Not power in the usual direction, but uninformative:** the qAB SE is
  *smaller* than the full-sample SE (±24 mo: 0.0075 vs 0.0079; ±36 mo:
  0.0047 vs 0.0052), yet the ±24 qAB 95% CI [−0.015, +0.014] includes
  the full-sample jump; minimum detectable effect (80% power) at ±24 mo
  is 0.021, so a true −0.011 effect had only ~31% power there (~65% at
  ±36 mo).
- **Not true absence:** at ±12 and ±36 months the qAB jump is
  significant and ≈ the full-sample jump; the quality×cutoff interaction
  at ±36 months is −0.006 (p = 0.76). Grade-A-only ±36 mo: −0.0087
  (p = 0.11); qAB-FVC-only ±36 mo: −0.0124 (p = 0.024); qAB ratio z
  ±36 mo: −0.181 (p = 0.021). The FET jump inside qAB is intact:
  +1.17 s (±24 mo) / +1.34 s (±36 mo), both p < 0.001.
- **Slope extrapolation:** simple weighted mean differences at ±24 mo
  (no slope) are qAB −0.0081 and non-qAB +0.0203 — opposite of their
  local-linear jumps (−0.0005 / −0.0579). The large non-qAB jumps at
  ±18–24 mo are fitted-slope artifacts in a small (n = 144–196),
  high-variance stratum (ratio SD 0.079 vs 0.061) and vanish by
  ±30–36 mo. Triangular kernel moves qAB ±24 mo to −0.0068.
- **Post-treatment conditioning:** grade A/B requires acceptable,
  reproducible curves including end-of-test/plateau criteria, so grade
  is downstream of the very protocol that changes at 11; stratifying on
  it is not a clean robustness check. Empirically the qAB share does not
  jump at the cutoff (+2.2 pp, p = 0.53, ±36 mo), but *who* is non-qAB
  flips: above the cutoff non-qAB children are the short exhalers
  (median FET 4.7 s, 55% FET < 6 s, ratio 0.873) vs qAB (7.7 s, 12%
  < 6 s, ratio 0.854); below it, even qAB children are 53% FET < 6 s
  (median 5.9 s).

### Asthma and sex subgroups (no claim)

> **Guard — read before quoting anything in this section:** the asthma
> subgroup is **inconclusive and underpowered** (n = 221). **Do not quote
> the asthma ≤0.80 number below (+21.1 pp) as an asthma finding**; it is
> printed only so the subgroup is not hidden, with its uncertainty.

Current asthma (MCQ010 + MCQ035), ±36 mo, n = 221 (114 below / 107
above): ratio jump +0.005 (95% CI −0.031 to +0.042, p = 0.78),
interaction vs non-asthma p = 0.42, minimum detectable effect ~0.052 —
powered only for huge effects. Ever-asthma (n = 343): +0.001 (p = 0.96).
The ≤0.80 jump in current asthma is +21.1 pp (±36 mo, 95% CI −7.4 to
+49.5 pp, p = 0.16 — inconclusive, do not quote as an asthma finding;
simple
weighted means 34.7% below → 43.2% above) and the FET jump is smaller
(+0.69 s, p = 0.12) because children with asthma already exhale longer
below the cutoff (41% FET < 6 s vs 58% without asthma). Honest read:
the clinically relevant subgroup can neither confirm nor refute, so
**no asthma-control reclassification claim is made anywhere in this
package**. Sex strata (±36 mo): boys −0.0146 (p = 0.12), girls −0.0078
(p = 0.34), interaction p = 0.63 — no sex claim.

## Methods

- **Data.** NHANES 2007–08 and 2009–10 public-use files (DEMO, SPX, BMX,
  MCQ). 2011–12 spirometry exists but public age-in-months at exam does
  not, capping the design at 2007–2010. Raw data are **not**
  redistributed here; see [Reproduce](#reproduce-one-command).
- **Running variable / cutoff.** Exam age in months (RIDAGEEX), cutoff
  132 months (11th birthday). Screening age as running variable
  attenuates the ratio jump (−0.002/−0.006 at ±24/36 mo) while FET still
  jumps, consistent with exam age being the assignment variable.
- **Outcomes.** FET (SPXNFET), FEV1/FVC (SPXNFEV1/SPXNFVC; NHANES SPX
  volumes are mL), share ≤ 0.80, GLI-Global (race-neutral, Bowerman et
  al. 2023, doi:10.1164/rccm.202205-0963OC) z-scores for FEV1, FVC, and
  FEV1/FVC computed from the rspiro lookup workbook and LMS equations
  with splines linearly
  interpolated on 0.25-year knots; below-LLN share (z < −1.645).
  Sanity check, ages 8–15 without current asthma (n = 2,057): z means/SDs
  FEV1 +0.05/1.09, FVC +0.15/1.04, ratio −0.20/0.98.
- **Quality strata.** qAB = grade A/B for both FVC (SPXNQFVC) and FEV1
  (SPXNQFV1); children without a ratio have no quality stratum.
- **Statistics.** Survey-weighted local-linear RD, separate slopes,
  Taylor-linearized SEs (strata×cycle / PSU), MEC weights ÷ 2. Kill
  criteria were pre-stated in two rounds before the corresponding
  passes ([PRESTATED_CRITERIA.md](PRESTATED_CRITERIA.md)); none was
  triggered.
- **CI / p-value convention (read before comparing them).** Every
  95% CI in this package is estimate ± 1.96·SE (normal approximation),
  while p-values are two-sided from a t distribution with
  degrees of freedom = #PSUs − #strata (32 for the primary ±36-month
  estimates; see `dof` in `results/headline_jumps.csv`). The two
  conventions therefore differ slightly: t(32) 95% intervals
  (critical value ≈ 2.037) would be a little wider — e.g. FET
  +1.371 s [0.916, 1.826] instead of [0.933, 1.808], FEV1/FVC
  −0.0108 [−0.0214, −0.0001] instead of [−0.0210, −0.0005],
  share ≤ 0.80 +6.2 pp [−1.2, +13.6] instead of [−0.9, +13.3],
  GLI-Global ratio z −0.185 [−0.359, −0.011] instead of
  [−0.353, −0.018]. No headline conclusion flips under the
  t convention; the tabulated ±1.96 intervals are kept unchanged
  so the committed tables reproduce exactly.
- **Threshold context.** The 0.80 ratio line is the NAEPP child
  criterion discussed in prior NHANES work (ratio > 0.80 as the
  well-controlled bound at ages 5–11, with the ratio criterion dropping
  at 12+ — one year after the protocol change makes ratios
  systematically lower). Verified 2026-12-29 against the NAEPP
  Expert Panel Report 3 (EPR-3, 2007) asthma-control table for
  children 5–11 years (well controlled: FEV1/FVC > 80%; not well
  controlled: 75–80%; very poorly controlled: < 75%; the 12-and-older
  control table carries no FEV1/FVC criterion) and against Kit et al.,
  *Differences in Spirometry Values Between US Children 6–11 Years and
  Adolescents 12–19 Years With Current Asthma, 2007–2010*,
  Pediatr Pulmonol 2016;51(3):272–279, doi:10.1002/ppul.23238
  (https://pmc.ncbi.nlm.nih.gov/articles/PMC7428823/), which defines
  the NAEPP age-specific spirometry criterion for uncontrolled asthma
  as FEV1% ≤ 80 or FEV1/FVC ≤ 0.80 at ages 6–11 and FEV1% ≤ 80 only
  at ages 12–19. This package makes no clinical recommendation, and
  the asthma subgroup itself is inconclusive (no asthma claim; see
  Limitations).
- **`naepp_uncontrolled` rows (definition; not an asthma finding).**
  The four rows labelled `naepp_uncontrolled bw12/bw18/bw24/bw36` in
  the `gli` section of `results/results_full_rd.csv` are
  general-population RD jumps in the share of *all* children in the
  window — regardless of asthma status or side of the cutoff —
  meeting FEV1 %-predicted ≤ 80 **or** FEV1/FVC ≤ 0.80 (the
  NAEPP-style spirometry criterion above, applied as a
  classification line only). They are not an asthma-control
  classification, are not restricted to children with asthma, and
  support no asthma claim. For scale, the ±36-month row is
  +5.8 pp (p = 0.121, CI includes 0) and the ±12-month row is
  +23.5 pp (p < 0.001) — the same bandwidth sensitivity as the
  ≤0.80 share, in the general population.

## Limitations

- **Bandwidth sensitivity is real.** Ratio −0.024 (±12 mo) attenuating
  to −0.004 (±48 mo, NS) means the honest estimate is a range
  (−0.01 to −0.02), and the ±36-month ≤0.80 jump is p = 0.097 under the
  primary (uniform) kernel. Direction never flips across bandwidths
  ±9 to ±48 months, but precision does.
- **The ±24-month quality-A/B cell is null** (−0.0005, p = 0.95).
  Section above argues slope instability + post-treatment stratification
  rather than absence in good tests; a skeptical reader may weigh it
  more heavily. It is printed here, not buried.
- **Asthma subgroup underpowered** (n = 221); no asthma claim (above).
- **Sample cap.** No public exam-age-in-months for 2011–12, so
  n = 2,015 at ±36 months is the ceiling for this design in NHANES.
- **No optimal-bandwidth / bias-corrected RD inference** (e.g.
  rdrobust-style) yet; estimates are local-linear with Taylor SEs across
  a bandwidth grid. That, plus a full novelty sweep, is reviewer-
  proofing owed before relying on this record.
- **GLI implementation is hand-rolled** (linear interpolation of the
  rspiro/GLI spline knots); z-score sanity checks pass and the automated
  fetch reproduces the committed GLI jump exactly (−0.185), but a direct
  check against rspiro's own z-score function (which floors age to the
  0.25-year knot instead of interpolating) is still owed. The lookup
  tables are not redistributed here (GLI material under its own terms);
  `reproduce.sh` fetches them at runtime — see
  [Reproduce](#reproduce-one-command).
- **Novelty is search-bounded** (below); a full literature sweep is
  still owed. The NAEPP 0.80 criterion was verified 2026-12-29
  (EPR-3 2007 control table, ages 5–11; Kit et al. 2016,
  doi:10.1002/ppul.23238 — see Methods, Threshold context).

## Prior work

Targeted searches dated 2026-12-29 (NHANES age-11 discontinuity/RDD; FET
bias in children; NAEPP 0.80 criterion) found the 3 s/6 s protocol
documented in methods sections only — e.g. an NHANES asthma 6–11 vs
12–19 comparison (https://pmc.ncbi.nlm.nih.gov/articles/PMC7428823/)
that uses the ≤0.80 NAEPP criterion and notes the protocol but never
exploits the 132-month cliff, and
https://pmc.ncbi.nlm.nih.gov/articles/PMC10938208/ similarly. Mechanism
(short exhalation inflates FEV1/FVC) is known physiology/guideline
material. **No prior paper exploiting the age-11 protocol discontinuity
was found in those searches** — absence in a bounded search, not proof
of absence, and not a priority claim.

## Reproduce (one command)

```bash
bash reproduce.sh
```

Raw downloads (and any participant-level intermediates) go to a scratch
directory **outside this package** — by default a fresh temporary
directory that `reproduce.sh` deletes when it finishes. Nothing raw is
written into the package folder; only aggregate `results/` and
`figures/` are written here. As a backstop, the shipped `.gitignore`
ignores everything under `data/` except `data/README.txt`, plus
`*.xpt`, `*.xlsx` (the GLI workbook), and `*.pkl` (including
`analytic.pkl`) anywhere in the tree, so even a stray raw file placed
in the package cannot be staged by a routine `git add .`. If your temp directory is small or full,
choose the scratch location yourself (a directory you set is kept after
the run, so downloads can be reused):

```bash
OPENBIOLOGY_SCRATCH=/path/with/room bash reproduce.sh
```

That checks the Python dependencies (if `python3` does not already
have the exact pinned versions in `requirements.txt`, it installs them
into a `.venv` in scratch — PEP 668-safe, never a system-wide
`pip install`; a fresh install needs Python 3.9–3.12 for wheel
availability, clean install verified on Python 3.12.3 only; on
Debian/Ubuntu, `sudo apt install python3-venv` provides the venv
support if that step fails), fetches the GLI Global lookup tables with
`code/fetch_gli.py` (below), downloads the public NHANES files with
`code/download_nhanes.py` (CDC/NCHS public URLs, no account), and
re-runs scripts 01 → 02 → 03 in order. Script 03 regenerates the
fit-line assets (Figure 1, Figure 2, `results/headline_jumps.csv`,
`results/fit_lines.csv`, `results/fit_coefficients.csv`,
`results/binned_3mo_rerun.csv`); it reads
`results/results_full_rd.csv`, which script 01 has just rewritten, so
the order matters and `reproduce.sh` enforces it.

**GLI Global lookup tables are fetched automatically — no manual
step, and nothing is redistributed.** Only the GLI-Global z-score / LLN
/ %-predicted rows need `gli_global_lookuptables.xlsx` in scratch (sheets
`Male FEV1`, `Male FVC`, `Male FEV1 FVC`, `Female FEV1`, `Female FVC`,
`Female FEV1 FVC`). `code/fetch_gli.py` downloads the pinned rspiro 0.5
source tarball from CRAN
(https://cran.r-project.org/src/contrib/rspiro_0.5.tar.gz; canonical
package page https://CRAN.R-project.org/package=rspiro,
doi:10.32614/CRAN.package.rspiro; rspiro by
Theodore Lytras implements the Bowerman et al. 2023 GLI global
equations, doi:10.1164/rccm.202205-0963OC, from the GLI lookup
tables; license GPL ≥ 2), verifies its
SHA-256 (`7ceea791…e8b6f`, full hash in `code/fetch_gli.py`), extracts
the `GLIgl_lookup` spline knots (2 sexes × 3 parameters × 369 age
knots, ages 3–95 in 0.25-year steps; validated on extraction), and
writes the workbook into the scratch directory outside this package.
No R installation is needed. The tables therefore land only in your
own scratch directory,
obtained directly from CRAN under rspiro's GPL (≥ 2) / the GLI terms —
they are not vendored in, copied into, or relicensed by this package.
Script 01 then applies the published Bowerman et al. 2023 LMS
coefficients, linearly interpolating the knots; a cold run of this
route reproduces the committed GLI-Global ratio z jump exactly
(−0.185, p = 0.038), with FET +1.3707 s and FEV1/FVC −0.0108
(p = 0.048) unchanged.

Fallbacks, if you prefer your own copy or the fetch cannot run
(offline, checksum mismatch): obtain the workbook under the GLI terms
— ERS GLI Tools
(https://www.ersnet.org/science-and-research/ongoing-clinical-research-collaborations/the-global-lung-function-initiative/gli-tools/),
rspiro (https://github.com/thlytras/rspiro), Bowerman et al. 2023
(https://doi.org/10.1164/rccm.202205-0963OC) — then place it at
point `GLI_WORKBOOK` at it (`reproduce.sh` copies it into scratch;
fetch is skipped when a workbook is already in scratch):

```bash
GLI_WORKBOOK=/path/to/gli_global_lookuptables.xlsx bash reproduce.sh
```

If the fetch fails and no workbook is present, `reproduce.sh` warns
(with these links) and still runs the full core analysis — exhalation
time, FEV1/FVC, ≤0.80 share, quality-A/B strata, placebos, and both
figures — skipping just the GLI rows. A degraded run's
`results/results_full_rd.csv` therefore has no `gli` section and its
`results/binned_3mo.csv` z-score column is empty: **do not commit
degraded outputs over the committed ones.** To require the full GLI
reproduction (hard-fail if the tables cannot be obtained), run
`GLI_REQUIRED=1 bash reproduce.sh`.

**Exit-status contract:** `reproduce.sh` exits **0 only for a full
reproduction** (every claimed output regenerated in that run, GLI
rows included; final line `REPRODUCE_STATUS=FULL`). A degraded
no-GLI run still runs the whole core analysis, then prints a
`PARTIAL / DEGRADED` banner with `REPRODUCE_STATUS=PARTIAL` and
**exits 3** — the GLI key numbers were not regenerated and
`summary.json`/`supplement_output.txt` on disk are the stale
committed copies, so exit 0 would overclaim. Exit 1 is a hard
failure (including `GLI_REQUIRED=1` stopping early). Callers who
knowingly want the core-only run can set
`OPENBIOLOGY_ALLOW_PARTIAL=1` to keep the banner/status line but
exit 0.

## How to cite

Cite as a Settled, unreviewed research record, with its qualifiers
— for example: Patil T. *At age 11 NHANES doubles the minimum exhalation time —
FEV1/FVC is lower just after the birthday in most windows, but near
zero in quality-A/B tests at ±24 months.*
Settled research record (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil), 2026-12-29. NHANES 2007–2010 public-use
data (CDC/NCHS). Quote exhalation +1.37 s and classification +6.2 pp
(with p = 0.097) together, and never as an asthma-control claim.

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

## Reproduction details

Raw NHANES data are not included in this package. NHANES public-use
files are available from CDC/NCHS without an account; check the NHANES
site for current terms and cite NCHS in any reuse.

Prefer `bash reproduce.sh` (above), which handles the pinned
dependencies, scratch location, and GLI fetch for you. The manual
equivalent, run inside a virtual environment so PEP 668 systems
(Debian/Ubuntu) do not refuse the install, is:

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python3 code/fetch_gli.py                    # GLI knots from rspiro/CRAN into scratch
python3 code/download_nhanes.py               # 8 XPTs into scratch
python3 code/01_primary_and_robustness.py     # results_full_rd.csv, binned_3mo.csv, summary.json
python3 code/02_supplement_and_figure.py      # supplement specs -> supplement_output.txt
python3 code/03_fit_lines_and_figures.py      # headline jumps, fit lines, fig1+fig2
```

Scripts resolve aggregate-output paths relative to the package root and
write only aggregate tables to `results/` and the figures to
`figures/`. Raw downloads and the participant-level `analytic.pkl`
written by script 01 go to scratch outside the package
(`OPENBIOLOGY_SCRATCH`, else `NHANES_DATA_DIR`, else a named folder in
the system temp directory) and must never be committed. `RESULTS_DIR`
remains an override for the aggregate tables. Exactly what a full run
(GLI workbook present) regenerates, and nothing more: script 01 writes
`results/results_full_rd.csv`, `results/binned_3mo.csv`, and
`results/summary.json` (derived from the same rows as
`results_full_rd.csv`); script 02 writes `results/supplement_output.txt`
(a verbatim capture of its own stdout); script 03 writes
`results/headline_jumps.csv`, `results/fit_coefficients.csv`,
`results/fit_lines.csv`, `results/binned_3mo_rerun.csv`, and both
figures (PNG + PDF). Those committed files are the outputs of exactly
these scripts on the 2007–2010 public files with the GLI workbook
present (verified by re-running end-to-end, 2026-12-29; all 161
pre-existing RD rows reproduced exactly, plus 12 primary
FET/ratio/≤0.80 rows added so the headline reproduces from committed
code). The one committed results file no script regenerates is
`results/table1_primary_rd.csv`: it is the original first-pass
estimate table, kept for provenance only; its headline rows match
script 01's `primary` section, and a rerun leaves it untouched. A
no-workbook degraded run reproduces every non-GLI row and both
figures, omits the GLI rows, and leaves the committed `summary.json`
and `supplement_output.txt` untouched (console output only) — see
[Reproduce](#reproduce-one-command).

## Data provenance and redistribution

Source: National Center for Health Statistics (NCHS), National Health
and Nutrition Examination Survey (NHANES) 2007–2008 and 2009–2010
public-use data files (DEMO, SPX, BMX, MCQ), CDC. Protocol wording:
NHANES spirometry documentation (SPX_E/SPX_F) and procedures manual,
URLs in [Mechanism and placebos](#mechanism-and-placebos). GLI Global
reference equations: Bowerman et al. 2023 (race-neutral,
doi:10.1164/rccm.202205-0963OC), via the rspiro lookup
workbook/equations.

Public source links: NHANES spirometry documentation, 2007–08
(https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/SPX_E.htm);
public-use data files are fetched by `code/download_nhanes.py` from
CDC/NCHS (`https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/<year>/DataFiles/`,
no account required); prior-work articles are linked in
[Prior work](#prior-work). GLI Global reference: Bowerman C, Bhakta NR,
Brazzale D, et al. *A race-neutral approach to the interpretation of
lung function measurements.* Am J Respir Crit Care Med
2023;207(6):768–774. doi:10.1164/rccm.202205-0963OC
(https://doi.org/10.1164/rccm.202205-0963OC).

**No raw NHANES data are redistributed in this package** — no
participant-level rows, only aggregate results (RD jumps, SEs, binned
weighted means). Use `code/download_nhanes.py` to fetch the public files
from CDC under its terms. The GLI lookup workbook is likewise not
redistributed.

## AI-use disclosure

This analysis — hypothesis screening, pre-stated kill criteria, code,
statistical checks, figures, this write-up, and packaging this record — was
produced with substantial AI assistance (Muse agents directed by Tanmay Patil,
December 29, 2026), including adversarial self-review passes designed to kill
the finding before it was kept (the quality-A/B caveat investigation above is
one). All numbers above are outputs of the committed scripts on the cited public
data and can be reproduced end-to-end. This record is Settled (see CHANGELOG.md) and has not
been peer-reviewed; independent checking is welcomed and should precede any
citation or clinical use. An independent rerun (2026-12-29, audit by a separate internal team; all 9 `results/` files and both figure PNGs byte-identical, PDFs differing only in metadata) is recorded in [`CHANGELOG.md`](CHANGELOG.md), as are a claims-audit pass (audit by a separate internal team, with packaging fixes by a further internal team closed) and a later full `reproduce.sh` spot rerun (by another internal team; headlines exact, 26/28 files byte-identical, figure PDFs differing only in creation-date bytes); the label is Settled (promotion logged in [`CHANGELOG.md`](CHANGELOG.md)), and the record is not peer-reviewed. Responsibility for the work is Tanmay Patil's.

<a id="licence"></a>

## License

Code: MIT ([LICENSE-MIT](LICENSE-MIT)). Written notes, figures, and
derived aggregate results: CC BY 4.0
([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)). NHANES public-use data and the
GLI lookup material remain under their own terms and are not relicensed
here.

## Repository layout

```
README.md                  this file
.gitignore                 backstop: data/* (except its README), *.xpt,
                           *.xlsx, *.pkl never staged by git add .
PRESTATED_CRITERIA.md      kill criteria fixed before each analysis pass
requirements.txt
LICENSE-MIT / LICENSE-CC-BY-4.0
code/
  fetch_gli.py                     fetch GLI knots from rspiro (CRAN) into scratch
  download_nhanes.py               fetch NHANES 2007-2010 XPTs from CDC
  01_primary_and_robustness.py     primary RD, quality caveat, GLI, placebos
  02_supplement_and_figure.py      triangular/adjusted/cycle specs
  03_fit_lines_and_figures.py      headline jumps, fit lines, both figures
reproduce.sh               one-command reproduction: 01 -> 02 -> 03 (see above)
figures/                   fig1_rd_fitlines.png/.pdf, fig2_bandwidth_forest.png/.pdf
results/                   aggregate RD tables, headline_jumps.csv,
                           fit_lines.csv, fit_coefficients.csv,
                           binned_3mo_rerun.csv, summary.json,
                           supplement_output.txt (table1_primary_rd.csv
                           is provenance-only, not regenerated)
data/                      provenance note only; NHANES XPTs + GLI workbook
                           are downloaded to scratch outside the package
```

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#plain-language-summary)
