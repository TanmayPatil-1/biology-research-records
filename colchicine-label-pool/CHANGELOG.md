# CHANGELOG — colchicine-label-pool

- 2026-12-30 (staging build): house-standard staging copy built from
  the gated candidate package. Applied the single-estimand fix:
  headline is now the ≥3-of-5 stress test (53.1M, 58.5%
  primary-prevention label-only, 3.34× the 15.9M CAD pool,
  guideline-eligible upper bound); ≥2/101.0M/78.2% demoted to
  labelled maximum sensitivity everywhere including title, figure,
  alt text, citation, and index line; hsCRP demoted to a conditional
  sensitivity (ACC 2025 states no hsCRP gate for colchicine) and
  removed from Figure 1, which was redrawn single-panel with the
  headline highlighted and sensitivities grey-hatched and
  text-labelled. Replaced the 6-policy payer sample with the
  25-document census (11/25 secondary-only, 14/25 retain the
  multiple-risk-factor arm, 0/25 numeric count, 0/25 hsCRP
  requirement); the superseded sample is not shipped. Added 2025
  ACC/AHA ACS guideline row; bounded FDA provenance wording (full
  clinical review not yet read); quantified receipt with the absence
  of a primary-vs-secondary split stated. Status remains Preliminary,
  gated, not published. Builder rerun of reproduce.sh from the staging
  copy: MATCH (fresh NHANES download; results + figure regenerated).
  Correction notes live here, not only in commit messages.
- 2026-12-30 (candidate package): built from the initial lead.
  Independent recomputation from a fresh NHANES download matched all
  initial numbers exactly: CAD 15.87M n=725; label ≥2 101.04M n=4273;
  ≥3 53.08M n=2428; primary-prevention label-only ≥3 31.06M (58.5%);
  CAD hsCRP <2 mg/L 42.5% of CAD with hsCRP measured; LoDoCo2-like
  6.67M n=245; 2021–23 replication likewise. FDA label check: no
  risk-factor definition. EU label verified (secondary prevention
  only).
