# Single-reading ABI inflates PAD flags, consistent with first-reading brachial elevation — Settled (core); exploratory appendix Preliminary

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Settled (core); exploratory appendix Preliminary** — not peer reviewed, not clinical guidance.
Prepared 2026-12-29.

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.

<a id="contents"></a>

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Scope partition](#scope-partition--core-vs-exploratory-appendix-read-before-quoting) — Settled (core); exploratory appendix Preliminary; unlisted = appendix ·
[Claim (exact wording)](#claim-exact-wording) — the precise, quotable claim (Settled (core); exploratory appendix Preliminary; mortality/transport parts are exploratory appendix) ·
[Key numbers](#key-numbers) — table plus detail ·
[Figures](#figures) — decomposition (core), mortality (exploratory appendix), and the fragile age-60 plot (appendix) ·
[Appendix: the age-60 discontinuity is fragile](#appendix-the-age-60-discontinuity-is-fragile--do-not-headline-it) ·
[Appendix: robustness run](#appendix-robustness-run-2026-12-29) ·
[Methods in brief](#methods-in-brief) ·
[Reproduce](#reproduce-one-command) ·
[Limits](#limits) · [Data provenance](#data-provenance--no-raw-data-in-this-record) · [AI-use disclosure](#ai-use-disclosure) · [License](#license) · [How to cite](#how-to-cite)

## Plain-language summary

The ankle-brachial index (ABI) compares blood pressure at the ankle with
blood pressure in the arm; a low value can flag peripheral artery disease
(PAD). In the US NHANES survey (1999–2004), people aged 40–59 had each
pressure measured **twice**, but people aged 60 and over — the group most
at risk — were measured only **once**. This record asks what that single
reading does to the results, using the 40–59 group (where both readings
exist) as a built-in experiment.

Three findings, in plain terms:

1. **(Core) One reading flags too many people.** Judging by the first reading
   alone instead of the average of two labels about 2.4% of 40–59-year-olds
   as having PAD, versus about 1.6% by the average. Of everyone the single
   reading flags as PAD or borderline, 42.9% change category under the
   average — and 32.2% turn out not to be PAD/borderline at all.
2. **(Core) The pattern points to the arm, not the ankle.** The first arm
   (brachial) reading runs about 1.9 mmHg higher than the second —
   consistent with a first-measurement "alerting" response, though this
   record cannot prove why it is higher — while ankle readings barely
   move. A too-high arm pressure makes the ABI ratio look too low. Averaging just the arm
   readings removes 81% of the extra PAD flags (weighted).
3. **(Exploratory appendix) The extra flags carry no detectable mortality signal.** People flagged
   only by the single reading died at about the same rate as unflagged
   people (hazard ratio 0.92 under base adjustment to 1.00 under fuller
   adjustment — always quote that labeled range), though the group is
   small (82 people, 12 deaths), so this is "no signal detected," not
   "proven harmless."

**(Exploratory appendix)** A jump in flags right at age 60, where the protocol switches to one
reading, points the same way but is too imprecise and fragile to rely on
(p = 0.064, confidence interval includes zero; see appendix). The evidence
above comes from the within-person two-reading experiment, not that cutoff.

**Words used below:** *NHANES* — the National Health and Nutrition
Examination Survey. *weighted* = adjusted so the sample represents the US
population; *borderline* = ABI between 0.90 and 1.00; *hazard ratio (HR)* =
relative death rate (1.00 = same rate; used here only for the
exploratory-appendix mortality results); *pp* = percentage points.

Also in this package: [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md) (source files and public links), `code/`, `results/`, `figures/`.

## Scope partition — core vs exploratory appendix (read before quoting)

**Label scope: Settled (core); exploratory appendix Preliminary.** This partition is the label's scope: only the
core below carries the core label. It records, in writing, which part is the **core** and which
part is **exploratory appendix** material, so the two are never quoted as
if they carried the same weight. The core is the within-person
duplicate-reading experiment at ages 40–59 (NHANES 1999–2004, both legs
complete, n = 2,721): single first reading vs mean of two. Everything
outside that experiment — the age-60 discontinuity, the transport of the
40–59 error structure to age ≥60, all mortality hazard ratios, subgroup
contrasts, and the robustness-run variants — is **exploratory appendix
material and remains Preliminary**, however it is placed in this document.
Appendix numbers must never be headlined or cited without the word
"exploratory" (or "appendix/scenario") attached. If a number is not listed
as core below, it is appendix by default.

> **Owner confirmation (Option A):** mortality is placed
> wholly in the exploratory appendix in this partition, following the
> earlier conditional wording ("transport/mortality appendix
> exploratory-demoted"). All mortality results below are appendix/exploratory; moving any
> of them to core needs an explicit owner override and a written
> scope amendment.

### Core (Settled (core); exploratory appendix Preliminary; quotable only with the labels shown)

All weighted (6-year MEC weights, Taylor linearization, df = 44) unless
labeled unweighted; ages 40–59, n = 2,721.

- Protocol fact: duplicate pressures at 40–59, single reading at ≥60
  (second brachial present 84.4% at 40–59 vs 0.0% at ≥60; second ankle
  ~78% vs 0.0%).
- Reclassification, single vs mean of two: 5.86% overall (95% CI
  4.99–6.73). Among those flagged PAD/borderline by the single reading,
  **42.9% (37.0–48.8) change any category** under the mean, of whom
  **32.2% (26.0–38.3) exit PAD/borderline entirely**; the remaining
  10.7 pp shuffle between PAD and borderline. 42.9% and 32.2% measure
  different things — always quote them together, never interchange them,
  and never describe 42.9% as "false positives" or "not PAD/borderline."
- PAD prevalence 2.42% (1.67–3.16) by single reading vs 1.59%
  (1.11–2.08) by mean of two; paired excess **+0.82 pp (0.22–1.43),
  p = .009**.
- First-minus-second brachial pressure **+1.89 mmHg (1.55–2.22)**,
  weighted — consistent with first-reading brachial elevation/alerting,
  not proof of its cause — vs ankle +0.08 mmHg left (ns) / +0.64 mmHg
  right, weighted.
- Decomposition: brachial-averaging alone (ankle still reading 1)
  removes **81% of the weighted PAD excess** (89% of the unweighted
  excess — never pair 89% with the weighted 2.42%→1.59% prevalence).
  Second-reading-only PAD prevalence 1.64% vs mean-of-two 1.59%
  weighted (2.21% vs 2.02% unweighted). Supporting unweighted detail
  (cross-tab, variant prevalences, debias/ankle-averaging shares,
  reading-2-vs-mean churn, min-leg amplification) is core only when
  its unweighted label travels with it.
- Figure 1 (decomposition, `figures/abi_fig2_decomposition_300dpi.*`)
  and its data (`results/fig2_decomposition_variants_with_ci.csv`,
  `results/headline_verification.csv`); the Key-numbers table rows for
  the quantities above; the first paragraph of "Claim (exact wording)"
  up to the second-reading sentence; Methods and Limits as they concern
  the 40–59 experiment.

### Exploratory appendix (Preliminary — never quote as core)

- **Age-60 discontinuity (fragile):** RD jump +9.07 pp (−0.55 to 18.69),
  p = 0.064, CI includes 0; donut exclusion collapses it to +2.25 pp
  (p = .74); placebo cutoff at 70 shows a comparable jump. Figure 3
  (`figures/abi_fig1_rd_age60_300dpi.*`, also embedded in the RD
  appendix) and `results/fig1_rd_bins_with_ci.csv`,
  `results/addendum_donut_RD.json`. Do not headline under any label.
- **Transport to age ≥60 (scenario arithmetic, not estimates):** at
  pooled 40–59 alerting, ~8.3% reclassification and ~+2.0 pp excess PAD
  prevalence (appendix precision: 8.27%, +2.01 pp); age-gradient
  alerting ~8.7% / +2.3 pp (8.73%, +2.25 pp); zero-alerting and other
  scenarios, exit shares (16.6% pooled — compare with the 32.2% exit
  share at 40–59, never the 42.9% any-change share), validation
  caveats, and the alerting age trend (+0.055 mmHg/yr) that feeds the
  scenarios. Canonical ≥60 denominator n = 3,406 both legs (observed
  PAD 10.89%, borderline 13.49%, PAD/borderline 24.38%, weighted);
  the 3,405 and 3,402 variants elsewhere must not be mixed with it.
  The deterministic systematic-only PAD/borderline excess of exactly
  0.00 pp in the appendix JSON must not be quoted at all.
- **All mortality results:** PAD/borderline HR 1.76 (single) vs 2.27
  (mean), base adjustment; concordance groups (both-flagged 2.26,
  mean-only 2.32); single-only flagged (n = 82, 12 deaths) HR **0.92
  (0.49–1.74) base to 1.00 (0.52–1.92) fuller — quote only as that
  labeled range, never a bare HR**, and only as exploratory: "no
  detectable signal," not "proven harmless" (CI reaches ~1.9; minimum
  detectable HR ~2.5). Fuller-adjustment, +brachial-SBP, bootstrap,
  leave-one-cycle-out, PAD-only (<30 deaths), continuous-ABI, and
  CVD-death results likewise. Figure 2
  (`figures/fig3_mortality_forest.png`) is an appendix figure.
- **Subgroups** (diabetes, sex, CKD) and the **robustness run**
  (`results/results_appendix.json`: definition variants, cycles/strata,
  mean-/max-leg and leg-level summaries). These corroborate the core;
  their individual numbers are not core estimates.
- **Superseded files** (`results/results_B2.*`,
  `results/transport_simulation.json`): never quote under any label —
  stale transport (9.94–11.33%, +2.60 to +3.67 pp) and HC0 SEs.

Mixed files split by section: `results/results_cycle2.json` §§1–2 core,
§§3–6 appendix; `results/results_variant_cis.json` headline core,
mortality appendix. If a number's section is not listed as core above,
it is appendix by default.

## Claim (exact wording)

Scope note: the first paragraph below is core only up to the
second-reading sentence; the mortality sentences that follow it and the
whole transport paragraph are **exploratory appendix** (see Scope
partition above). Status: Settled (core); exploratory appendix Preliminary.

> In NHANES 1999–2004, ankle-brachial index (ABI) pressures were measured in
> duplicate at ages 40–59 but only once at age ≥60 — the highest-risk group
> got the noisier protocol. Within the duplicate sample (ages 40–59, both
> legs complete, n = 2,721), classifying by the single first reading instead
> of the mean of two reclassifies 5.86% (weighted) of adults; among those
> flagged PAD/borderline by the single reading, 42.9% (weighted; 95% CI
> 37.0–48.8) change category under the mean — but only 32.2% (weighted)
> exit PAD/borderline entirely (95% CI 26.0–38.3), the rest (10.7 pp) shuffle between PAD and
> borderline. PAD prevalence is 2.42% by single reading vs 1.59% by mean of two
> (paired difference +0.82 pp, p = .009). The pattern is specific and
> consistent with first-reading brachial elevation: the first brachial
> reading is +1.89 mmHg above the second (weighted), versus +0.08 (left, ns) / +0.64 (right) mmHg for ankle
> pressure (weighted), so single-reading ABI is biased low; brachial-
> averaging alone (ankle still reading 1) removes 81% of the weighted PAD
> excess (89% of the unweighted excess — never pair 89% with the weighted
> 2.42%→1.59% prevalence), and second-reading-only prevalence ≈ mean-of-two
> weighted (1.64% vs 1.59%; looser unweighted, 2.21% vs 2.02%).
> (Exploratory appendix:) Against linked mortality
> (ages 40–59), PAD/borderline hazard ratio is 1.76 by single reading vs
> 2.27 by mean of two (base adjustment: age/sex/race/cycle), and people
> flagged only by the single reading (the 32.2% who exit, n = 82) have HR
> 0.92 (95% CI 0.49–1.74) under base adjustment to 1.00 (0.52–1.92) under
> fuller adjustment (+diabetes, eGFR, BMI, smoking, hypertension) — quote
> the labeled range 0.92 (base) to 1.00 (fuller), never a bare HR. The
> extra flags' point estimate is near null,
> though that interval is too wide to rule out a prognostic association.

**(Exploratory appendix — scenario, not an estimate.)** Transporting the 40–59 error structure to age ≥60 (an assumption, stated as
such; conditional second-reading simulation, appendix below) implies ~8.3%
reclassification and ~+2.0 pp excess PAD prevalence in the single-reading
≥60 data at pooled 40–59 alerting, ~8.7% and +2.3 pp if alerting keeps
growing with age. Alerting grows with age within 40–59 (+0.055 mmHg/yr)
while noise SD is flat, which supports rather than undermines the transport
on bias, but stiffness/calcification at older ages is untestable here.

## Key numbers

All weighted (6-year MEC weights, Taylor linearization, df = 44) unless
labeled unweighted. Ages 40–59, both legs complete, n = 2,721.

| Quantity | Estimate (95% CI) |
|---|---|
| Reclassified overall, single vs mean of two | 5.86% (4.99–6.73) |
| Single-reading PAD/borderline who change any category under mean | 42.9% (37.0–48.8) |
| …of whom actually exit PAD/borderline entirely | 32.2% (26.0–38.3) |
| PAD prevalence, single reading | 2.42% (1.67–3.16) |
| PAD prevalence, mean of two | 1.59% (1.11–2.08) |
| Paired PAD excess (single − mean) | +0.82 pp (0.22–1.43), p = .009 |
| First-minus-second brachial (arm) pressure | +1.89 mmHg (1.55–2.22) |
| First-minus-second ankle pressure | +0.08 left (ns) / +0.64 right mmHg |
| Share of weighted PAD excess removed by brachial-averaging alone | 81% (89% unweighted — never pair 89% with the weighted prevalence) |
| Mortality HR, PAD/borderline, single vs mean (base adj.) — appendix, exploratory | 1.76 (1.16–2.68) vs 2.27 (1.57–3.29) |
| Mortality HR, single-only flagged (n = 82, 12 deaths) — appendix, exploratory | 0.92 (0.49–1.74) base → 1.00 (0.52–1.92) fuller — quote the labeled range |
| Age-60 RD jump, PAD/borderline (±36 mo) — appendix only, fragile | +9.07 pp (−0.55 to 18.69), p = 0.064 — CI includes 0, do not headline |

Variant-level CIs (9 protocol variants × 5 outcomes, paired differences
vs mean-of-two and vs reading 1): `results/fig2_decomposition_variants_with_ci.csv`;
per-bin CIs behind the age-60 figure (exploratory appendix, fragile): `results/fig1_rd_bins_with_ci.csv`;
headline reproduction check (raw-XPT rerun, exact): `results/headline_verification.csv`
and `results/results_variant_cis.json`, produced by `code/rerun_abi_variant_cis.py`.
Quote paired differences for variant-vs-mean claims — they are far tighter
than the overlapping marginal CIs suggest. Brachial-averaged, debiased, and
reading-2 PAD prevalence are not significantly different from mean-of-two;
ankle-averaged/brachial-1 remains significantly above it (+0.50 pp
[0.10–0.90], p = .015).

- Protocol cliff is exact: second brachial reading present in 84.4% at
  40–59 vs 0.0% at ≥60 (second ankle ~78% vs 0.0%).
- Cross-tab (single → mean, unweighted): PAD 73 → 49 PAD / 19 borderline /
  5 normal; borderline 213 → 6 / 130 / 77; normal 2,388 → 30 borderline /
  2,356 normal / 2 high; high 47 → 19 normal / 28 high.
- Decomposition (unweighted PAD prevalence, 40–59): reading 1: 2.68%;
  reading 2: 2.21%; mean of two: 2.02%; ankle-1/mean-brachial: 2.09%;
  mean-ankle/brachial-1: 2.46%. Removing only the mean alerting bias
  (−1.83 mmHg unweighted) removes 67% of the excess; averaging ankle alone
  removes 33% (shares overlap, not additive). Reading-2 vs mean
  reclassification (5.77%) ≈ reading-1 vs mean (5.81%): symmetric noise
  churns categories equally; only the first reading systematically inflates
  prevalence. Min-leg selection amplifies churn (5.81% person-level vs
  3.84% leg-level).
- Mortality — appendix, exploratory (NCHS 2019 public-use linked mortality, follow-up through
  2019-12-31; duplicates eligible n = 2,715, 407 deaths): PAD/borderline
  all-cause HR, base adjustment (age/sex/race/cycle; fuller-adjustment single-only HR 1.00, appendix) — single 1.76 (1.16–2.68),
  mean 2.27 (1.57–3.29); concordance groups: both-flagged 2.26 (1.45–3.50),
  single-only 0.92 (0.49–1.74), mean-only 2.32 (1.30–4.15). PAD-only HRs
  (single 2.11 vs mean 2.86) rest on <30 deaths and are exploratory.
  Continuous min-ABI per −0.1: HR 1.23 single vs 1.28 mean. CVD-death
  results same direction, underpowered (104 deaths).
- Subgroups — appendix, exploratory (weighted): reclassification higher in diabetes (9.13% vs
  5.58%; diabetes = DIQ010 = 1 or HbA1c ≥6.5) and women (6.75% vs 5.02%
  men); CKD subgroup (eGFR <60) at 40–59 too small (n = 28), uninformative.
  (Unweighted equivalents, for cross-check only: diabetes 8.54% vs 5.49%,
  women 7.00% vs 4.74% — do not mix with weighted headline numbers.)

## Appendix: the age-60 discontinuity is fragile — do not headline it

A regression-discontinuity jump at age 60 is directionally consistent
but imprecise even before robustness checks — PAD/borderline jump
+9.07 pp at ±36-month bandwidth, 95% CI −0.55 to 18.69, p = 0.064
(CI includes 0; borderline +4 to +7 pp across windows) — and **not robust**: excluding the
anomalously low 714–719-month bin (donut) collapses the PAD/borderline jump
(+9.07 pp → +2.25 pp, p = .74, bandwidth 36 months), and a placebo cutoff at
age 70 shows a PAD jump as large as anything at 60. The protocol effect is
identified by the within-person duplicate experiment (core), not by
the cutoff; the mortality validation is exploratory appendix material. `figures/abi_fig1_rd_age60_300dpi.png` is included only
with this caveat attached.

![Age-60 discontinuity plot, fragile appendix result: two panels, weighted prevalence in age bins around cutoff (wide per-bin 95% confidence intervals) and spread of minimum index per bin. Prevalence appears higher above cutoff (one reading only), but jump imprecise: PAD/borderline +9.07 percentage points at 36-month bandwidth, 95% CI -0.55 to 18.69, p=0.064, includes 0; fragile appendix result, do not headline.](figures/abi_fig1_rd_age60_300dpi.png)

*Appendix figure only — fragile, do not headline (see above).*

## Appendix: robustness run (2026-12-29)

Output: `results/results_appendix.json`.

- **Definition variants (exploratory appendix):** headline is not a threshold artifact. PAD strict
  (<0.90), no high category, or high-precedence-over-PAD all leave the PAD
  excess at +0.82 pp (p ≈ .009) and reclassification among single-reading
  PAD/borderline at 42.8–42.9% (any category change; 32.2% exit). Mean-leg (reclassification 3.13%, excess
  +0.34 pp, p = .013) and max-leg (1.96%, +0.13 pp, p = .062) person
  summaries shrink it, as expected — min-leg selection is part of the
  mechanism. Leg-level pooled: 3.84% reclassified, 36.2% among flagged.
- **Cycles/strata (exploratory appendix):** reclassification 6.21% / 6.02% / 5.37% across the three
  cycles (heterogeneity p = .89 / .45 vs 1999–2000); PAD excess +1.21 /
  +0.75 / +0.58 pp. Excluding diabetes-or-CKD: 5.40% reclassified, 42.3%
  among flagged, excess +0.76 pp. Alerting by 5-year band 1.51 / 1.56 /
  2.57 / 2.01 mmHg (40–44 … 55–59, weighted; unweighted bands are
  1.51 / 1.48 / 2.36 / 2.08 — canonical is weighted), trend +0.055 mmHg/yr
  (95% CI
  0.003–0.107, p = .038); within-person ABI SD flat at ~0.050–0.052.
- **Transport to ≥60 (scenario arithmetic, not estimates):** conditional
  model r₂|r₁ fit in duplicates (preserves regression to the mean), applied
  to the ≥60 single-reading sample (n = 3,406 both legs, canonical
  denominator; observed PAD 10.89%, borderline 13.49%, PAD/borderline
  24.38%, all weighted. Denominator variants elsewhere: 3,405 protocol-ABI
  via provided mean vars in the first version, one person missing mean vars, borderline
  13.50% on that base; 3,402 mortality-eligible ≥60 in the second version — do not mix). At pooled 40–59 alerting
  (1.89 mmHg): reclassification 8.27% (sim interval 7.41–9.16), excess PAD
  +2.01 pp (1.61–2.42), excess PAD/borderline +2.72 pp; 16.6% of
  single-reading PAD/borderline flags exit PAD/borderline — compare with
  the 32.2% exit share at 40–59, not the 42.9% any-category-change share. Age-gradient
  alerting (mean 3.05 mmHg): 8.73%, +2.25 pp, +3.54 pp. Even with alerting
  set to zero, noise alone gives 7.85% reclassification and +1.63 pp excess
  PAD — most of the transported excess is variance/min-leg selection, not
  the alerting bias (deterministic bias-only excess is +0.58 pp pooled).
  A conditional-delta cross-check agrees (8.81%, +1.99 pp). Within-duplicate
  validation: simulated reclassification 5.63% vs actual 5.86%, mean-protocol
  PAD 1.64% vs 1.59% — but simulated PAD/borderline 8.69% vs actual 7.55%,
  so the model overstates borderline somewhat; treat PAD/borderline
  transport as an upper bound. The simulation also under-predicts flag exits
  (simulated 24.3% vs actual 32.2% weighted at 40–59), so transported exit
  shares (13–19% across scenarios) are likely understated. PAD-excess
  calibration is good (1.64% vs 1.59%). Note: the deterministic
  systematic-only PAD/borderline excess is an artifact-looking exact 0.00 pp
  at pooled/flat alerting in the appendix JSON — do not quote it; quote the
  PAD-only systematic component (+0.58 pp pooled) instead.
- **Mortality, fuller adjustment (exploratory appendix):** adding diabetes, eGFR, BMI, smoking,
  self-reported hypertension (n = 2,574, 372 deaths) attenuates but does not
  reverse the contrast: PAD/borderline HR single 1.53 (1.03–2.27) vs mean
  1.71 (1.17–2.51); both-flagged 1.78 (1.16–2.74), single-only 1.00
  (0.52–1.92), mean-only 1.40 (0.74–2.63). Adding mean brachial SBP:
  single 1.28 vs mean 1.44, single-only 0.87 (0.47–1.61). PSU-cluster
  bootstrap (base model, 200 reps): log-HR difference mean − single median
  0.25 (percentile CI 0.13–0.36), never ≤0. Leave-one-cycle-out single-only
  HRs 0.52–1.09 (base) / 0.64–1.18 (fuller); excluding first-24-month
  deaths or diabetes/CKD leaves single-only at 0.76–1.07. CVD death same
  direction, underpowered (single-only HR 0.48–0.50, wide CIs).
- **Fragility, stated plainly (exploratory appendix mortality):** single-only rests on 82 people and 12
  deaths; its CI (up to ~1.9) does not establish equivalence to no risk —
  approx. minimum detectable HR at 80% power is ~2.5. The claim is "no
  detectable prognostic signal in the extra flags, consistently across
  adjustments," not "proven harmless."

## Methods in brief

Pooled NHANES 1999–2004; ABI computed from pressures (brachial LEXBRP1/2;
ankle posterior-tibial LEXLPTS1/2, LEXRPTS1/2), not the provided truncated
ABI. Person categories: PAD = min-leg ABI ≤0.90; else high = max-leg ≥1.40;
else borderline = 0.90 < min-leg ABI < 1.00 (not "0.91–0.99": 0.905 is
borderline); else normal. PAD takes precedence over high, high over
borderline. Six-year MEC weights
(1999–2002: ⅔·WTMEC4YR; 2003–04: ⅓·WTMEC2YR); Taylor linearization,
domain estimation, design df = 44. Mortality (exploratory appendix):
survey-weighted Cox (Breslow),
Lin–Wei PSU-cluster robust SEs, adjusted age/sex/race/cycle. The first
version (`code/analysis_cycle1.py`) used HC0 SEs and is superseded by the
second version for
headline numbers. Its result files (`results/results_B2.json`,
`results/results_B2.txt`, `results/transport_simulation.json`) are
quarantined with a SUPERSEDED banner — stale transport numbers there
(reclassification 9.94–11.33%, excess PAD +2.60 to +3.67 pp) must not be
quoted; the corrected appendix transport is 8.27% / +2.01 pp at pooled
40–59 alerting.

## Figures

![Bar chart of weighted PAD and PAD/borderline prevalence under seven ABI protocol variants, ages 40-59, with 95% confidence intervals on every bar. Reading 1 only gives the highest PAD prevalence (2.42 percent); averaging the brachial readings or using reading 2 brings it close to the mean-of-two value (1.59 percent), while averaging only the ankle readings leaves it elevated.](figures/abi_fig2_decomposition_300dpi.png)

*Figure 1 — Decomposition, core (weighted, 300 dpi;
[PDF version of the decomposition figure](figures/abi_fig2_decomposition_300dpi.pdf)
alongside in `figures/`; its footer repeats the paired reclassification
shares — 42.9% of single-reading PAD/borderline change any category,
of whom 32.2% exit PAD/borderline entirely).
Every bar carries a Taylor 95% CI (df = 44) from the raw-XPT rerun
(`code/rerun_abi_variant_cis.py`); underlying numbers in
`results/fig2_decomposition_variants_with_ci.csv`. This replaces the earlier
unweighted decomposition figure — read it against the weighted headline
2.42% → 1.59% / +1.89 mmHg. (The "−1.83 mmHg" debias variant subtracts the
unweighted alerting mean; the weighted alerting estimate is +1.89 mmHg.)*

![Exploratory appendix figure. Forest plot of mortality hazard ratios for PAD/borderline by single reading versus mean of two, and for concordance groups, under base adjustment. Mean-of-two flags carry a higher hazard ratio (2.27) than single-reading flags (1.76); people flagged only by the single reading sit near 1 (0.92 base, 1.00 fuller adjustment) with a wide interval.](figures/fig3_mortality_forest.png)

*Figure 2 — Mortality, exploratory appendix (base adjustment M0: age/sex/race/cycle; 300 dpi).
The single-only HR shown is 0.92 [0.49, 1.74] (base); the
fuller-adjustment value, also labeled in the image, is 1.00 [0.52, 1.92] —
quote the labeled range 0.92 (base) to 1.00 (fuller), never either alone.*

![Figure 3 repeated from the RD appendix: exploratory, fragile — do not headline. Two-panel scatter of weighted PAD/borderline and borderline prevalence in six-month age bins around age 60, with wide 95 percent confidence intervals and minimum-ABI spread per bin; prevalence appears higher above 60 where only one reading was taken, but the jump is imprecise: +9.07 percentage points at 36-month bandwidth, 95 percent CI -0.55 to 18.69 (includes 0), p equals 0.064.](figures/abi_fig1_rd_age60_300dpi.png)

*Figure 3 — Appendix only, fragile (see RD appendix): prevalence near the
age-60 protocol change, per-bin Taylor 95% CIs (300 dpi;
[PDF version of the appendix discontinuity figure](figures/abi_fig1_rd_age60_300dpi.pdf)
alongside).
RD jump +9.07 pp, 95% CI −0.55 to 18.69, p = 0.064 — CI includes 0; do not
headline. Borderline here is 0.90 < min ABI < 1.00. Per-bin data:
`results/fig1_rd_bins_with_ci.csv` (supersedes `fig1_rd_bins.csv`; the SD
panel's weighted-SD CI is an approximation, labeled as such in the CSV).*

`code/analysis_appendix_robustness.py` was run end-to-end 2026-12-29
(exit 0; output `results/results_appendix.json`). The first packaged draft's
exploratory-appendix transport used unconditional delta resampling, which anchors the second
reading to the noisy first and understates the excess (~+0.0 pp); it was
replaced before any results were claimed with a conditional second-reading
model (below), and the numbers here are from that corrected run.

## Limits

- Mean of two same-visit readings is not a gold standard; regression to the
  mean and min-leg selection inflate apparent reclassification.
- Transport to ≥60 (exploratory appendix, scenario arithmetic — not an
  estimate) assumes the 40–59 error structure persists at older ages.
- Data are 1999–2004; devices/protocols elsewhere may differ. The finding is
  about the higher first brachial reading in this protocol (consistent with
  alerting, not proof of it), not about ABI in
  general or about max-ankle algorithms (which bias ABI the opposite way).
- PAD-only mortality at 40–59 (exploratory appendix) is below the
  pre-set 30-death floor.
- Novelty checked 2026-12-29 (not exhaustive): the duplicate/single protocol
  is documented in NHANES codebooks and prior ABI papers' methods, but no
  prior quantification of single-vs-mean reclassification, first-reading
  brachial decomposition, or mortality of the reclassified group (exploratory
  appendix here) was found.

## Data provenance — no raw data in this record

Participant-level data are **not** redistributed here (aggregate results and
figures only). `bash reproduce.sh` downloads the public-use files from
CDC/NCHS for you (NHANES XPTs and the linked-mortality `.dat` files,
public URLs, no account) — file list, source links, and data-use terms
in [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md)
(NHANES data files and codebooks via
<https://wwwn.cdc.gov/nchs/nhanes/>, ABI codebook
<https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/LEXAB_C.htm>,
NCHS public-use linked mortality file via
<https://www.cdc.gov/nchs/data-linkage/mortality-public.htm>) — and place
them in `data/`, `data_cycle2/`, and `data_extra/` subfolders of a
scratch directory outside this package, as listed there.


## Reproduce (one command)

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

The three raw-data folders (`data/`, `data_cycle2/`, `data_extra/`)
are subfolders of that scratch directory, not of this package.

That uses your system `python3` if numpy/pandas/scipy/matplotlib are
already importable, otherwise installs `requirements.txt` into a
`.venv/` in scratch; downloads the public NHANES XPT files **and** the three NCHS
2019 public-use linked-mortality `.dat` files with
`code/download_nhanes.py` (CDC/NCHS public URLs, no account; mortality
files from
<https://ftp.cdc.gov/pub/Health_Statistics/NCHS/datalinkage/linked_mortality/>,
fixed-width-validated on download, under the NCHS data-use terms in
`DATA_PROVENANCE.md`); and re-runs the second-version, appendix, donut,
figure, and variant-CI scripts in order (verified end-to-end
2026-12-29: all headline numbers and CSVs reproduced exactly, and
the other regenerated result files and figure PNGs were
byte-identical in that rerun except for three non-result
exceptions — `results/results_appendix.json` differs between runs
only in its `runtime_sec` timing field, which is never
byte-identical; `results/results_variant_cis.json` can differ in
its `provenance_sha256` hashes; and figure PDFs differ in embedded
creation date — so byte-identity is not claimed for those files). No manual download step
is normally needed. **If a mortality download ever fails, the run still
works — it just does less:** it prints a clear warning with the manual
fallback (fetch that `.dat` file from the URL above in a browser, place
it in `<scratch>/data_cycle2/`, re-run with `OPENBIOLOGY_SCRATCH`
set to that scratch folder), reproduces everything that does not need
the mortality files into `_no_mortality`-suffixed outputs (for example
`results/results_cycle2_no_mortality.json`), and leaves the committed
full results and the mortality figure untouched. The mortality numbers
are then *not* regenerated — the warning and the skipped status inside
each `_no_mortality` output say so plainly. No raw participant-level
data are included in this record.

**Exit-status contract:** `reproduce.sh` exits **0 only for a full
reproduction** (every claimed output regenerated in that run,
mortality included; final line `REPRODUCE_STATUS=FULL`). A
no-mortality run still runs everything that can run, then prints a
`PARTIAL` banner with `REPRODUCE_STATUS=PARTIAL` and **exits 3** —
the mortality numbers/figure were not regenerated and the committed
full results on disk are stale copies, so exit 0 would overclaim.
Exit 1 is a hard failure. Callers who knowingly want the
non-mortality run only can set `OPENBIOLOGY_ALLOW_PARTIAL=1` to
keep the banner/status line but exit 0.

## How to cite

Cite as a Settled (core); exploratory appendix Preliminary, unreviewed research record, with the caveats
above — for example: Patil T. *Single-reading ABI inflates PAD flags,
consistent with first-reading brachial elevation.* Settled (core); exploratory appendix Preliminary research record (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil),
2026-12-29. NHANES 1999–2004 public-use data (CDC/NCHS). Quote the
42.9% category-change and 32.2% exit figures together, the 81%
weighted (89% unweighted) brachial-averaging figure with its weighting
label, and the HR as the labelled range 0.92 (base) to 1.00 (fuller), with
mortality and transport quoted only as exploratory appendix material
(see Scope partition).

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

## AI-use disclosure

This analysis — code, figures, this write-up, and packaging this record — was
produced with substantial AI assistance (Muse agents directed by Tanmay Patil,
December 29, 2026), as part of an exploratory research process, including a
deliberate try-to-break check that demoted the age-60 discontinuity. This record
is Settled (core); exploratory appendix Preliminary and has not been peer-reviewed; independent checking is welcomed
and should precede any citation or clinical use. An independent rerun (2026-12-29, audit by a separate internal team; regenerated result files and figure PNGs byte-identical in that rerun except `results_appendix.json` (only its `runtime_sec` timing field, never byte-identical between runs), `results_variant_cis.json` (provenance hashes), and figure PDFs (embedded creation date)) is recorded in [`CHANGELOG.md`](CHANGELOG.md), as is a claims-audit pass (audit by a separate internal team, with presentation fixes by a further internal team closed; core-scoped to the ages 40–59 duplicate-measurement result, with the transport/mortality/age-60 appendix exploratory); the label is Settled (core); exploratory appendix Preliminary (promotion logged in [`CHANGELOG.md`](CHANGELOG.md)), and the record is not peer-reviewed. Responsibility for the work is
Tanmay Patil's.

## License

Code in this package is licensed under the MIT License (see
[`LICENSE-MIT`](LICENSE-MIT)). Written notes, figures, and derived
aggregate results/data authored for this package are licensed under
[CC BY 4.0](LICENSE-CC-BY-4.0). Third-party source data (e.g. NHANES
public-use data) are not covered by either license, remain under their own
terms, and are not relicensed here; no raw participant-level source data
are included in this package.

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#plain-language-summary)
