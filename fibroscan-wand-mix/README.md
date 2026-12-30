# FibroScan wand mix in NHANES: CAP runs higher with the XL wand; LSM labels cross by threshold

[← All records](../README.md)

**Status: Preliminary.** AI-assisted analysis; not peer reviewed. Descriptive measurement audit only — no causal claim and no clinical guidance. Quote numbers only with their qualifiers (overlap band, cycle, threshold, Preliminary status). Status does not transfer through citation or linking.

## Plain-language summary

NHANES (National Health and Nutrition Examination Survey) measures liver fat and stiffness with a FibroScan device. It starts with a medium (M) wand — the probe pressed to the skin — and switches to an extra-large (XL) wand when body habitus (build, especially tissue depth over the liver; the device uses skin–capsule distance, which NHANES does not release) indicates it. About a quarter of valid adults were measured with XL (25.6% weighted in 2017–Mar 2020; 22.6% in Aug 2021–Aug 2023).

Because wand choice follows body habitus, XL and M users differ before any measurement. This record compares them only where both wands are commonly used — body mass index (BMI) 30 to under 40 — adjusting for BMI, waist, age, sex, race-ethnicity, and height. Three things hold there, and they must be quoted together:

1. **CAP (controlled attenuation parameter, the liver-fat signal) runs higher with XL**: +17.0 dB/m in 2017–Mar 2020 and +13.1 dB/m in 2021–23 (overlap-weighted), so more XL-measured adults cross common CAP cutoffs. The size varies by cutoff and cycle (table below); the 274 dB/m gap halves across cycles while the mean gap barely moves.
2. **LSM (liver stiffness) distributions cross.** Average log-LSM is slightly lower with XL (pooled −0.057, borderline; neither cycle alone excludes zero), yet the right tail is fatter: XL-measured adults are *less* often above 6 kPa (−9.0 and −11.6 percentage points by cycle), about equally often above 8 kPa (+2.3, +1.0 pp), and *more* often above 12 kPa (+4.2, +4.4 pp). There is no single "LSM label bias" sign — it depends on the threshold, and 8 kPa is near where the distributions cross. An earlier draft of this record headlined that crossing point as an asymmetry; adversarial checking killed that framing, and this version reports the full threshold ladder instead.
3. **CAP measurement quality differs by wand in a way NHANES validity criteria do not capture.** Mean CAP IQR (spread of the repeated CAP readings) was 29.8 dB/m on M vs 41.8 / 44.4 dB/m on XL; only ~27% of XL exams vs ~58% of M exams meet the CAP-IQR <30 dB/m quality criterion used in paired-probe literature. Do not subset on CAP-IQR to "fix" this — that conditioning is itself a selection artefact (see Caveats).

The device effect itself (XL reads CAP higher, LSM centre lower in paired same-patient studies) is prior art. The contribution here is population quantification of the wand-mix label consequences in NHANES plus an uptake census showing wand handling is rarely reported in NHANES FibroScan papers. Search-bounded novelty; no priority claim.

## Contents

- [Results](#results) · [Uptake census](#uptake-census) · [Methods in brief](#methods-in-brief) · [Caveats](#caveats) · [Reproduce](#reproduce) · [How to cite](#how-to-cite) · [License](#license)
- Files: `code/analyze.py`; `results/wand_contrasts.csv`, `results/xl_share_by_bmi.csv`, `results/summary.json`, `results/uptake_census.csv`, `results/search_log.md`; `figures/fig1_wand_mix.png`

## Words used

- **CAP** — controlled attenuation parameter (dB/m), FibroScan's liver-fat signal. Higher = more fat signal.
- **LSM** — liver stiffness measurement (kPa). Higher = stiffer.
- **Wand / probe** — M (medium) or XL (extra-large) FibroScan probe; XL is used when skin–capsule distance is large.
- **Overlap band** — BMI 30–<40, where both wands are common enough to compare without extrapolating.
- **Overlap weights** — a propensity method targeting the population where either wand was plausible.
- **pp** — percentage points.

## Results

Overlap-weighted XL minus M differences, BMI 30–<40, Taylor-linearized 95% confidence intervals (survey design: strata/PSU; propensity treated as fixed). Valid adults: n=8,034 (2017–Mar 2020; overlap band n=2,551, XL 45.0% weighted) and n=5,638 (2021–23; overlap n=1,709, XL 41.4%). (An earlier sample definition dropped 8/12 valid adults whose LSM IQR/median is a true stored 0, mostly XL at the LSM cap; corrected here.)

| Outcome | 2017–Mar 2020 | Aug 2021–Aug 2023 | Pooled (IVW) |
|---|---|---|---|
| CAP (dB/m) | +17.0 [10.2, 23.7] | +13.1 [4.4, 21.7] | +15.4 [10.5, 20.4] |
| CAP ≥248 dB/m | +5.5 pp [0.6, 10.4] | +1.5 pp [−4.0, 7.0] | +3.6 pp [0.2, 7.1] |
| CAP ≥274 dB/m | +13.4 pp [6.9, 19.8] | +5.9 pp [−0.7, 12.4] | +9.5 pp [5.2, 13.8] |
| CAP ≥285 dB/m | +14.5 pp [7.7, 21.4] | +8.8 pp [0.9, 16.8] | +12.0 pp [7.2, 16.9] |
| CAP ≥302 dB/m | +14.9 pp [8.3, 21.6] | +12.5 pp [3.8, 21.1] | +14.0 pp [9.0, 18.9] |
| log LSM | −0.058 [−0.133, +0.018] | −0.056 [−0.143, +0.030] | −0.057 [−0.110, −0.004] |
| LSM ≥6 kPa | −9.0 pp [−19.1, +1.0] | −11.6 pp [−18.5, −4.7] | −10.8 pp [−16.1, −5.6] |
| LSM ≥8 kPa | +2.3 pp [−3.0, +7.6] | +1.0 pp [−5.5, +7.6] | +1.8 pp [−2.1, +5.6] |
| LSM ≥9.7 kPa | +2.5 pp [−1.0, +5.9] | +2.1 pp [−2.6, +6.8] | +2.3 pp [−0.3, +4.9] |
| LSM ≥12 kPa | +4.2 pp [+1.3, +7.0] | +4.4 pp [+0.3, +8.6] | +4.3 pp [+2.0, +6.5] |

Cutoff provenance: 274 dB/m is a 90%-sensitivity CAP cutoff from Eddowes et al.; their Youden cutoff for steatosis ≥S1 is 302 dB/m, which is why ≥285/≥302 are co-primary here and the ≥274 gap's cycle instability (+13.4 → +5.9 pp) is shown rather than pooled away. Sex heterogeneity is also real: regression-adjusted CAP gap 2017–20 was +16.1 (men) / +18.6 (women) dB/m, but 2021–23 was +4.3 [−6.8, +15.5] (men) vs +20.3 [+9.1, +31.5] (women) — pooled estimates hide this; quote cycle (and ideally sex) specific numbers.

Regression adjustment gives near-identical answers to overlap weighting; adding ALT (a liver enzyme) and HbA1c (blood-sugar marker), restricting to complete exams (including ≥3 h fast), or to age ≥20 does not change the pattern (all rows in `results/wand_contrasts.csv`). Independent rerun from fresh CDC downloads reproduced the CAP headlines; the pooled log-LSM headline was corrected from −0.068 to −0.057 and is borderline (extreme-tail fragile), so it is not headlined alone.

XL share rises smoothly with BMI — 2.7% at BMI ≤25, 25.9% at 30–32.5, 50.3% at 32.5–35, 73.2% at 37.5–40, 95.6% above 45 (2017–20) — with no threshold jump, so no discontinuity design is available or claimed.

![Two panels. Top: XL wand share rises smoothly from about 3% at BMI 25 or below to about 96% above BMI 45 in both cycles, with no jump. Bottom: overlap-weighted XL-minus-M label differences in BMI 30 to under 40 — CAP at least 274 and at least 285 are higher with XL in both cycles and pooled, while LSM at least 8 and at least 9.7 kPa differences sit near or above zero. The full threshold ladder in the table shows LSM at least 6 is lower with XL and LSM at least 12 is higher; the distributions cross near 8 kPa.](figures/fig1_wand_mix.png)

Prevalence sensitivity (all valid adults, 2017–20; illustrative arithmetic, not a correction): shifting XL CAP down 15 dB/m moves CAP ≥274 prevalence 41.8% → 39.7%. Scaling XL LSM up ×1.20 moves LSM ≥8 prevalence 9.3% → 12.0%; the threshold ladder above shows why no single scaling is supported by these data.

## Uptake census

Bounded convenience sample, **non-representative**: 16 NHANES FibroScan CAP/LSM papers found by web search on 2026-12-30 (queries in `results/search_log.md`, per-paper coding in `results/uptake_census.csv`), coded from full text where open-access, otherwise search-result full-text snippets or a prior team scout, as marked per row. Stated practice is not verified practice: a protocol sentence ("M first unless the machine indicated XL") shows the wand was mentioned, not that it was adjusted for. Single coder; supplements not uniformly checked; second coding owed before any Settled claim.

- Adjusted for or stratified by wand in the main analysis: **0 of 16**
- Wand as a sensitivity covariate only: 1 of 16
- Wand share reported, no adjustment: 5 of 16
- Protocol-only mention: 7 of 16
- Limitation-only mention: 1 of 16
- No wand mention found: 2 of 16

This supports "wand handling is rarely reported in the papers a reader is likely to meet," not a field-wide rate.

## Methods in brief

Adults ≥18 with a valid exam (≥10 measures, LSM IQR/median <30% including true stored zeros, wand M/XL recorded; 0 pregnant in either cycle — pregnancy is an exam exclusion). MEC examination weights (`WTMECPRP` 2017–Mar 2020; `WTMEC2YR` 2021–23). Primary estimand: overlap weights (propensity from BMI, waist, age, sex, race-ethnicity, height; AUC 0.786 / 0.718; only 1.5% / 0.0% of overlap-band propensities outside [0.05, 0.95]) with Taylor SEs treating propensity as fixed. Outcome-regression estimates reported alongside. Cycles pooled by fixed-effect inverse-variance weighting of the two independent cycle estimates.

## Caveats

- **Confounding is inseparable from wand assignment.** The wand is chosen by body habitus; the true assignment variable, skin–capsule distance, is not released, and neither are fasting hours, initial wand, or operator. Within BMI bands XL users still have larger waist (+3.5…+6.6 cm) and, after weighting, higher HbA1c in 2017–20 (SMD +0.105). Adjusted differences are wand-*associated*, not the causal effect of the wand; residual confounding plausibly inflates the CAP gap and masks LSM centre lowering. Falsification checks (height, AST/ALT, platelets, FIB-4, haemoglobin) were null after weighting in the independent rerun.
- **Overlap restriction:** results describe BMI 30–<40 only. Outside it one wand dominates, so whole-population wand contrasts would be extrapolation.
- **Threshold dependence is the finding, not a nuisance.** Do not quote LSM ≥8 alone: ≥6 is depressed and ≥12 is inflated with XL in the same data. Do not apply a correction factor from this record.
- **CAP-IQR conditioning warning:** restricting to CAP-IQR <30 dB/m exams gives a much larger CAP gap (+31/+36 dB/m in attacker tests) — a selection/collider artefact, since CAP IQR correlates with CAP level and wand. Report the quality distribution; do not subset on it without a selection model.
- Prior art: paired same-patient studies already show XL CAP higher (optimal CAP threshold ~13 dB/m higher on XL in Caussy et al.) and reviews already advise considering probe in CAP interpretation. Neither sign nor rough magnitude is novel; the unit is NHANES population label quantification + uptake census, search-bounded, no priority claim.
- Valid-exam selection grades with BMI, so prevalence denominators are wand/BMI-selected first. No clinical guidance: nothing here changes how an individual result should be read.
- Related record: [fib4-prediabetes](../fib4-prediabetes/) (Preliminary) uses LSM-based outcomes where wand mix also applies. The two records' statuses do not transfer to each other.

## Status and gates owed

**Preliminary.** Done before publication: independent rerun from fresh downloads (CAP headlines exact; log-LSM corrected), claims/novelty check, adversarial threshold-ladder attack (asymmetry framing killed and rewritten), uptake census (single coder). Settled would require, at minimum: census second coding, CAP ≥274 cycle-heterogeneity decomposition, sex-specific label ladders, residual-confounding bounds, and a logged promotion. Settled would still not be peer review.

## Reproduce

`./reproduce.sh` downloads the public CDC NHANES files (P_LUX/P_DEMO/P_BMX/P_BIOPRO/P_GHB and LUX_L/DEMO_L/BMX_L/BIOPRO_L/GHB_L) to scratch outside the package (set `NHANES_SCRATCH` to choose/reuse), regenerates all results and the figure, and asserts the headlines (CAP +17.0, CAP ≥274 +13.4 pp, pooled log-LSM −0.057 borderline, LSM ≥6 depressed and ≥12 higher — the crossing — XL share 25.6%). No participant-level data are written to the package. Pinned versions in `requirements.txt`.

## How to cite

Patil, T. (2026). FibroScan wand mix in NHANES: CAP runs higher with the XL wand; LSM labels cross by threshold [Preliminary, not peer-reviewed; AI-assisted]. Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (`fibroscan-wand-mix/`), version and commit as read. No DOI assigned.

## AI disclosure

Generated and analysed with substantial AI assistance (multi-agent hunt and publish lanes, 2026-12-30; human-directed, no external contact, nothing submitted). Independent-worker rerun/attack is checking within the same AI-assisted programme, not peer review. Verify before citing.

## License

Code MIT ([LICENSE](LICENSE)); text/tables/figure CC BY 4.0 ([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)). NHANES data are public (CDC/NCHS) and not relicensed.

[← All records](../README.md)
