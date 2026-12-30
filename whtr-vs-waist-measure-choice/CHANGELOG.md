# Changelog — WHtR-vs-waist package

**Status: Preliminary** — research record / working analysis, not
peer-reviewed, not clinical guidance; nothing here has been submitted or
posted. No entry here changes the status label, and no promotion is logged.

## 2026-12-30 — Initial package

- Pooled NHANES 2017–Mar 2020 + Aug 2021–Aug 2023 (n = 13,672 adults
  ≥20, nonpregnant, measured BMI/waist/height), design-based
  Taylor-linearized 95% CIs (pooled df = 40), upgrading the single-cycle
  screening run (Aug 2021–Aug 2023, n = 5,709: BMI-obese 40.9% →
  ADA-2026-obese 71.6%; band WHtR+ 93.7% vs waist+ 55.0%; men 92.4 vs
  33.7%; women 95.3 vs 80.9%), which the pooled analysis replicates.
- Headline: deciding-band WHtR+ 94.2% (93.0–95.2) vs waist+ 55.5%
  (53.2–57.9); waist-only 0.1% (5/4,461, all Asian subgroup);
  WHtR-only (measure-choice flip) 58.4% (55.0–61.7) of band men vs
  15.1% (12.6–18.0) of band women.
- Prevalence jump (pooled 41.9% → 72.3%) reported as context only;
  already published by others, not claimed.
- `reproduce.sh` downloads fresh CDC/NCHS public files to scratch
  outside the package, regenerates results/figure, and asserts headline
  numbers (MATCH). No raw participant data in package.
- Licenses: code MIT; text/figures/aggregate results CC BY 4.0.
  AI-use disclosure in README. Status remains **Preliminary**.
