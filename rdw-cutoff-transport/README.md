# RDW >12.7% for early kidney injury — the claimed cutoff does not replicate in its own cycle and flags ~86% of modern adults

[Back to Biology Research Records — index of all records and their status labels](../README.md)

New here? Start with the [plain-language summary](#plain-language-summary), then read the
preliminary warnings and caveats in full before quoting any number.

**Status: Preliminary** — research record / working analysis, December 30, 2026. Not
peer-reviewed. Not clinical guidance. Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil). This record makes no first, discovery, or priority claim.

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Key numbers](#key-numbers) · [Caveats — read first](#caveats--read-first) ·
[What was claimed](#what-was-claimed) · [Results](#results) ·
[NLR/UHR null bundle](#nlruhr-null-bundle) · [Methods](#methods) ·
[Reproduce](#reproduce-one-command) · [AI-use disclosure](#ai-use-disclosure) ·
[References](#references) · [License](#license)

## Plain-language summary

RDW (red cell distribution width) is a routine blood-count number. A 2025 paper
(Chu, Liu & Kuang, *Open Medicine*) said that in NHANES 2003–04, RDW above 12.7%
detected "early kidney injury" very well — AUC 0.86, catching 87.5% of cases
while correctly clearing 71.4% of non-cases — and proposed it as a cheap
screening threshold.

We re-ran the test on the public NHANES data, first in the paper's own
2003–04 cycle and then in modern cycles (2015–23). Two things fail:

1. **It does not replicate even in its own cycle.** In 2003–04, RDW alone
   gives AUC 0.63 (not 0.86), sensitivity 56% (not 87.5%), specificity 65%
   (71% survey-weighted). Even a model with RDW plus all the paper's
   covariates (age, sex, race, education, income, hypertension, diabetes)
   reaches only AUC 0.78, and RDW adds just +0.005 of AUC on top of the
   covariates. Age alone discriminates better than RDW.
2. **The cutoff does not transport to modern data.** Typical RDW values in
   NHANES shifted up by about one percentage point between 2003–04
   (median 12.6%) and 2015–23 (median 13.5–13.6%), consistent with a
   documented analyzer change in the intervening years. So the old 12.7%
   line now sits *below* the typical modern value: applied today it flags
   about 86% of U.S. adults (survey-weighted), with specificity of only
   about 13–15%. A screening flag that fires on six of seven adults is not
   screening.

RDW is still statistically *associated* with early kidney injury (adjusted
odds ratio ≈1.1–1.2 per percentage point). Association is not screening
performance: the claimed AUC, sensitivity, and specificity are not
reproducible from the public data under the paper's own definitions, and
the cutoff is unusable in modern NHANES cycles. An appendix bundle shows the
same pattern for two related ratio cutoffs (NLR and UHR for diabetic kidney
disease): AUCs ≈0.59–0.60, and the published UHR cutoff is impossible on
either scale it could be read on.

**Words used below:** *AUC* = area under the ROC curve; 0.5 is chance, 1.0 is
perfect separation. *Sensitivity* = share of true cases flagged.
*Specificity* = share of non-cases correctly not flagged. *eGFR* = estimated
glomerular filtration rate (kidney filtration). *UACR* = urine
albumin-to-creatinine ratio (kidney leakage). *CI* = confidence interval.

## Key numbers

Early kidney injury = (eGFR ≥60 and UACR 30–300 mg/g) or (eGFR 45–<60 and
UACR <30), the paper's definition. "Case-vs-control" excludes people who are
neither cases nor clean controls (eGFR ≥60, UACR <30), as the paper did;
"screening" compares cases against everyone else with data. Adults ≥20,
non-pregnant. Full tables in [`results/`](results/).

| Test | Claimed (Chu et al. 2025) | Recomputed |
|---|---|---|
| AUC, origin cycle 2003–04, case-vs-control (n=3,935; 555 cases) | 0.86 | **0.633** (95% CI 0.617–0.651; weighted 0.637) |
| Sensitivity at RDW >12.7%, origin | 87.5% | **56.4%** (weighted 51.9%) |
| Specificity at RDW >12.7%, origin | 71.42% | **64.7%** (weighted 71.0%) |
| AUC, RDW + all paper covariates, origin (in-sample) | — (figure caption says ROC was covariate-adjusted) | **0.784**; covariates alone 0.779; RDW adds +0.005 |
| AUC, modern pooled 2015–23, screening (n=15,052; 1,872 cases) | — | **0.600** (0.588–0.610; weighted 0.605) |
| Sensitivity / specificity at >12.7%, modern | — | **91.8% / 12.8%** (weighted 89.7% / 14.8%) |
| Share of modern adults flagged by >12.7% | — | **87.8%** unweighted, **85.7%** weighted (SE 0.5 pp) |
| RDW median, 2003–04 → 2015–16 / 2017–18 / 2021–23 | — | 12.6% → 13.5% / 13.6% / 13.6% |
| Age alone, modern screening AUC | — | 0.693 (vs RDW 0.600) |

![Figure 1. Panel A: weighted share of adults with RDW above 12.7% by NHANES cycle — about 33% in 2003-04, rising to about 84-87% in 2015-23, with cycle RDW medians labeled (12.6% in 2003-04; 13.5-13.6% modern). Panel B: AUC for early kidney injury — claimed 0.86, recomputed 0.63 in the origin cycle (case-vs-control) and 0.60 in modern pooled screening data, with 95% CIs and a dashed chance line at 0.5.](results/figure1_rdw_transport.png)

*Figure 1 alt text:* Panel A: weighted share of adults with RDW above 12.7%
by NHANES cycle — about 33% in 2003–04, rising to about 84–87% in 2015–23,
with cycle RDW medians labeled (12.6% in 2003–04; 13.5–13.6% modern).
Panel B: AUC for early kidney injury — claimed 0.86, recomputed 0.63 in the
origin cycle (case-vs-control) and 0.60 in modern pooled screening data,
with 95% CIs and a dashed chance line at 0.5.

## Caveats — read first

- **Preliminary, not peer-reviewed, not clinical guidance.** Nothing here
  says RDW should or should not be used in any individual's care.
- **We could not reproduce the paper's exact sample** (n=3,633, 490 cases).
  With the paper's stated case/control definitions we get n=3,935 / 555
  cases; requiring complete paper covariates, n=3,710 / 516. The paper also
  measured cystatin C and β2-microglobulin (only available that cycle) and
  may have excluded on those or other unstated criteria. No plausible
  exclusion we tried (complete covariates; CKD-EPI 2009 eGFR instead of
  2021; RDW ≥12.7 instead of >12.7) moves AUC anywhere near 0.86 — all land
  at 0.62–0.63. The paper's own Table 1 RDW means (control 12.58±0.92,
  case 13.06±1.34) imply heavily overlapping distributions, consistent with
  AUC ≈0.63 and inconsistent with 0.86; our recomputed means are
  12.71±1.05 vs 13.15±1.29.
- **Cross-sectional, single-visit labs.** eGFR/UACR from one visit do not
  establish chronic kidney disease (no 3-month chronicity, no repeat
  UACR). This matches the paper's design; it limits both.
- **The modern RDW shift is not our discovery** and we do not attribute it
  causally here: NHANES CBC analyzers changed over the intervening years
  (Beckman Coulter MAXM in 2003–04 per the paper; later cycles used other
  platforms), and population composition also changed. Either way, a fixed
  12.7% line cannot be carried across that shift without recalibration —
  that transport failure is the point, not the shift itself.
- **Strict > vs ≥ matters** because RDW is recorded to 0.1%: the claim is
  ">12.7%", so headline numbers use strict >. The ≥12.7% variant (modern
  sensitivity 94.5%, specificity 9.5%, 91.0% flagged) is in Table 1 for
  reconciliation; the conclusion is identical either way.
- **Survey design:** weighted proportions use WTMEC2YR with Taylor
  (strata/PSU) standard errors; AUC CIs are PSU-cluster bootstrap within
  strata (cycle-specific strata when pooling 2015–23, weights unrescaled —
  each cycle's weights sum to roughly the U.S. adult population, so pooling
  weights cycles about equally). Adjusted-model AUCs are in-sample
  (optimistic), unweighted logistic regression.
- **Diabetes/hypertension definitions** for covariates and the appendix
  bundle are documented in Methods and differ in detail from each source
  paper; the RDW headline does not depend on them.

## What was claimed

Chu Z, Liu Z, Kuang Z. Red cell distribution width predicts early kidney
injury: a NHANES cross-sectional study. *Open Medicine* 2025;20:20251295.
doi:10.1515/med-2025-1295 (PMC12514771). NHANES 2003–04, n=3,633 adults.
Early kidney injury per KDIGO 2024 as above; control = eGFR ≥60 and
UACR <30. Reported: adjusted OR 1.26–1.32 per RDW point; "The area under
the curve for RDW predicting early kidney injury was 0.86. At the optimal
cutoff value of 12.7%, sensitivity was 87.5% and specificity was 71.42%";
conclusion that "RDW >12.7% can serve as an economical and convenient
screening threshold." The ROC figure caption states the model was adjusted
for sex, age, race, education, PIR, hypertension, and diabetes — so we
tested both readings: RDW alone, and RDW-plus-covariates. Neither reaches
0.86 (0.633 and 0.784 respectively), and no cutoff on RDW alone in the
origin cycle achieves 87.5%/71.4% jointly (Youden-optimal cut there is
≈12.6%, sensitivity ≈56–61%, specificity ≈58–65% depending on > vs ≥).

## Results

- **Origin cycle (2003–04), paper case-vs-control:** n=3,935, 555 cases
  (14.1%). AUC 0.633 (0.617–0.651), weighted AUC 0.637. At >12.7%:
  sensitivity 56.4% (weighted 51.9%, design SE 3.0 pp), specificity 64.7%
  (weighted 71.0%, SE 1.1 pp — the one claimed number that roughly
  reproduces, and only weighted), 38.3% flagged unweighted / 31.3% weighted.
  Screening denominator (n=4,167): AUC 0.618. CKD-EPI 2009 eGFR: AUC 0.627.
- **Adjusted models, origin:** covariates only AUC 0.779; +RDW 0.784
  (Δ+0.005); adjusted OR per RDW point 1.19 (1.09–1.29), vs claimed
  1.26–1.32 — same direction, smaller. Age/sex/BMI base: 0.756 → 0.764.
- **Modern pooled (2015–16, 2017–18, 2021–23), screening:** n=15,052,
  1,872 cases (12.4%). AUC 0.600 (0.588–0.610), weighted 0.605. At >12.7%:
  sensitivity 91.8%, specificity 12.8%, PPV 13.0% (prevalence 12.4% — a
  positive flag barely changes the probability), 87.8% flagged (85.7%
  weighted). Case-vs-control denominator: AUC 0.613, specificity 13.3%.
  By cycle, AUC 0.584–0.622 and weighted flag rate 84–87% throughout.
  Youden-optimal modern cut ≈13.7%, i.e. a full point above the claimed
  threshold. Net benefit of the >12.7% flag is ≈ flag-everyone at a 10%
  threshold probability (0.029 vs 0.027) and negative at 20%.
- **Subgroups (modern, screening):** AUC 0.57–0.63 in every subgroup
  (non-anemic 0.604; WBC≤11 0.599; age<50 0.593; age≥50 0.570; women 0.578;
  men 0.626; by race/ethnicity 0.565–0.617). Specificity is worst where
  RDW runs highest: non-Hispanic Black adults 6.6% specificity, 94.0%
  flagged. Any-CKD outcome: AUC 0.638, specificity still 13.3%.

## NLR/UHR null bundle

Same failure pattern for two published ratio cutoffs, tested in modern
pooled NHANES (diabetes = HbA1c ≥6.5% or diagnosis/medication; DKD = CKD —
eGFR <60 or UACR ≥30 — among diabetics):

- **NLR** (neutrophil/lymphocyte ratio): a selected-cohort study reports
  AUC 0.760 at a ≥2.239 cut for type 2 diabetic kidney disease
  (https://pmc.ncbi.nlm.nih.gov/articles/PMC10853504/table/Tab4/). Here: eGFR<60 all adults AUC 0.599 (sens 33.8%/spec 82.0% at
  ≥2.8); eGFR<60 in diabetics AUC 0.601; DKD in diabetics AUC 0.600
  (sens 51.4%/spec 63.0% at that ≥2.239 cut; ≥2.8 is an exploratory sensitivity cut). Age alone: AUC 0.847
  for eGFR<60.
- **UHR** (uric acid/HDL-C ×100): claimed AUC 0.770, "optimal cutoff 0.383",
  sens 72.3%/spec 70.4% (NHANES 2001–18 diabetics; *Sci Rep* 2025,
  doi:10.1038/s41598-025-09999-5, where UHR is defined ×100% and quartiles
  run <9.27 to ≥16.11). Here: DKD AUC 0.589 (weighted 0.571); uric acid
  alone AUC 0.604 — the ratio is worse than its numerator. The printed
  cutoff is impossible on either scale: ≥38.3 (0.383 read as a ratio)
  flags 0.07% of diabetics (sens 0.1%); ≥0.383 read literally on the
  percent scale flags 100% (spec 0%). Diabetic UHR median here is 11.7,
  99th percentile 29.1. At the paper's Q4 ≥16.11: sens 27.3%/spec 82.6%.

These are appendix nulls, not separate claims: selected-cohort or
model-attributed AUCs do not transport to population screening cutoffs.

## Methods

Public NHANES XPT files (CDC/NCHS), cycles 2003–04, 2015–16, 2017–18,
2021–23; components listed in `code/download_nhanes.py`. Adults ≥20,
non-pregnant where recorded. eGFR CKD-EPI 2021 (race-free) primary,
CKD-EPI 2009 sensitivity; UACR = 100·URXUMA/URXUCR mg/g. RDW = LBXRDW;
NLR = LBDNENO/LBDLYMNO; UHR = LBXSUA/LBDHDD×100. Hypertension (origin
covariate) = self-report, BP medication, or measured ≥140/90 (mean of
readings 2–3); diabetes as above (2003–04: self-report/medication, no
HbA1c file used). AUC = Mann–Whitney; weighted AUC with tie handling;
sens/spec Wilson CIs unweighted and Taylor-linearized design SEs weighted
(WTMEC2YR, SDMVSTRA/SDMVPSU, cycle-specific strata when pooled); AUC CIs
PSU-cluster bootstrap within strata (B=500 headline, 300 elsewhere, seed
20261230). Logistic models unweighted, in-sample AUC. Only aggregate
tables are written to `results/`; no participant-level data are included
or redistributed.

## Reproduce (one command)

```bash
bash reproduce.sh
```

Downloads the NHANES files into scratch outside this package (set
`OPENBIOLOGY_SCRATCH=/path/with/room` to keep/reuse them), re-runs
`code/analysis.py`, `code/make_figure.py`, and `code/check_results.py`
(headline-number asserts; prints `ALL CHECKS PASS`). Python 3.12.3
verified; pinned dependencies in `requirements.txt` (installed into a
scratch venv if not already present). Runtime ≈2 minutes plus download.

## AI-use disclosure

This record was produced with substantial AI assistance: Muse agents
(directed by Tanmay Patil) generated and screened candidate claims, wrote
and ran the analysis code, independently re-ran the headline tests from
fresh downloads, and drafted this text. Numbers were verified against the
committed aggregate tables and the assert script. No external peer review
has occurred; "independently rerun" means a separate internal team/agent
pass within the same programme, not independent scientific replication.

## References

- Chu Z, Liu Z, Kuang Z. Red cell distribution width predicts early kidney
  injury: a NHANES cross-sectional study. *Open Med* 2025;20:20251295.
  doi:10.1515/med-2025-1295. https://pmc.ncbi.nlm.nih.gov/articles/PMC12514771/
- Association between uric acid to high-density lipoprotein cholesterol
  ratio and diabetic kidney disease in US adults. *Sci Rep* 2025.
  doi:10.1038/s41598-025-09999-5. https://www.nature.com/articles/s41598-025-09999-5
- Inker LA et al. New creatinine- and cystatin C–based equations to estimate
  GFR without race. *N Engl J Med* 2021;385:1737–1749 (CKD-EPI 2021).
- Levey AS et al. A new equation to estimate glomerular filtration rate.
  *Ann Intern Med* 2009;150:604–612 (CKD-EPI 2009).
- CDC/NCHS NHANES public-use data files and weighting/design guidance.
  https://wwwn.cdc.gov/nchs/nhanes/

## License

Code in this package is licensed under the MIT License (see
[`LICENSE-MIT`](LICENSE-MIT)). Written notes, figures, and derived
aggregate results authored for this package are licensed under
[CC BY 4.0](LICENSE-CC-BY-4.0). Third-party source data (NHANES) are not
covered by either license, remain under NCHS terms, and are not
relicensed here; no raw data are included.

[Back to Biology Research Records — index of all records and their status labels](../README.md)
