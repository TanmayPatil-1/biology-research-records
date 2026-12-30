# Pre-stated criteria (written BEFORE downloading/running the data)
Date: 2026-12-29 (America/New_York).

## #1 claim under test
WHO 2024 haemoglobin cutoffs define anaemia as Hb <130 g/L (men) / <120 g/L
(non-pregnant women) for ages 15–65 only; no WHO cutoff exists above 65
(Braat et al., Lancet Haematol 2024: "insufficient data for adults older
than 65 years"). In practice 130/120 is extrapolated to older adults.
Question: in a modern open healthy-reference sample aged >65, is the 5th
centile of Hb (the WHO statistical definition) materially different from
130/120 g/L, and does the sex gap persist?

## Exact first-pass test (NHANES 2017–Mar 2020 pre-pandemic, public XPT)
- Files: P_DEMO, P_CBC, P_FERTIN, P_HSCRP, P_BIOPRO, P_BMX, P_COT, P_MCQ,
  P_KIQ_U, P_DIQ from CDC NHANES datapage (no account).
- Healthy-reference exclusions (Braat-like, pre-stated):
  ferritin <15 µg/L or >200 (men) / >150 (women) µg/L; hsCRP >5 mg/L;
  eGFR (2021 CKD-EPI creatinine, race-free) <60; BMI <18.5 or >=30;
  serum cotinine >=3 ng/mL (current smoking); self-reported cancer,
  heart failure, or kidney disease. Missing ferritin/hsCRP/Hb excluded.
- Estimand: survey-weighted 5th centile of Hb (g/L), by sex, ages 66–80
  (NHANES top-codes age at 80), with bootstrap 90% CI (resampling PSUs
  within strata if feasible; else simple bootstrap, labelled as such).
- Internal calibration: same method ages 18–65 must land near Braat pooled
  134.9 g/L (men) / 119.7 g/L (women); if it is off by >5 g/L, the >65
  estimate is not interpretable as a WHO-style threshold (kill/pause).
- Also report: unweighted n healthy by sex/age; % of ALL >65 participants
  below 130/120; % of HEALTHY >65 below 130/120 (by construction ~5% if
  extrapolated cutoff equals healthy 5th centile).

## Success / failure criteria for the extrapolated guideline claim (pre-stated)
- SUPPORTED (extrapolation fine): healthy >65 5th centile within ±3 g/L of
  130 (men) / 120 (women), i.e. healthy false-positive rate ~3–8%.
- REFUTED–TOO HIGH (over-diagnoses anaemia in healthy older adults):
  5th centile >=5 g/L BELOW 130/120 (i.e. <=125 men / <=115 women), or
  >10% of healthy >65 fall below the extrapolated cutoff.
- REFUTED–TOO LOW (misses anaemia by WHO's own statistical definition):
  5th centile >=5 g/L ABOVE 130/120 (i.e. >=135 men / >=125 women) —
  note Braat 18–65 men already sit at 134.9 vs WHO 130.
- Sex-gap claim: gap (men minus women 5th centile) at >65 vs 18–65;
  gap <5 g/L at >65 would challenge retaining a 10 g/L sex difference.
- INCONCLUSIVE: healthy n <150 per sex at >65, or 90% CI width >10 g/L,
  or internal calibration fails (>5 g/L off Braat at 18–65).

## Kill criteria (whole candidate)
- Healthy >65 sample too small even after pooling NHANES cycles with
  ferritin+hsCRP (2015–16, 2017–20, 2021–23) to estimate a 5th centile
  (n<150/sex) → kill the candidate, report feasibility only.
- A post-2024 paper already estimates healthy-reference Hb 5th centiles
  >65 with iron/inflammation exclusions → novelty dead, kill.
- Results identical under all sensitivity exclusions and equal to 130/120
  → no finding (null confirmation only), deprioritise.
