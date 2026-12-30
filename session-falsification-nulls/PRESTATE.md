# Falsification battery — pre-stated criteria (written before running)
Date 2026-12-29. Question: does attended MEC session (PHDSESN 0 morn/1 aft/2 eve)
predict trait-like analytes that cannot vary by clock? If yes, session claims
(TSH/SCH, WBC, HTN, K<3.5, pulse) inherit selection bias (attended != assigned).

Cohorts (adults >=20, nonpregnant, PHDSESN in 0/1/2):
- A: NHANES 2011-18 (G-J), MEC wt/4 — HbA1c (GHB LBXGH), sodium (BIOPRO LBXSNASI),
  cheap extras MCV (CBC LBXMCVSI), height (BMX BMXHT, positive control: expect small PM dip).
  Lp(a): not in the downloaded files -> skipped.
- B: NHANES 2007-12 (E-G, thyroid cycles), MEC wt/3 — anti-TPO (THYROD LBXTPO),
  positivity >9 IU/mL (cutoff specified in advance), log10 titer secondary.
Method matching the sibling session records: survey-weighted means/%; weighted LPM/OLS adj age+age^2, sex,
race (RIDRETH3 cohort A; RIDRETH1 cohort B if RIDRETH3 absent), survey-cycle fixed effects, BMI;
PSU-cluster sandwich (cluster=survey-cycle-stratum-PSU). Contrasts aft-morn, eve-morn, eve-aft.
Unadjusted weighted contrasts also reported (composition check); the decision
rule applies to adjusted contrasts (session claims are adjusted). Balance table cohort A (+B summary): age/sex/race/BMI/PIR.

EQUIVALENCE BOUNDS (materiality vs claim sizes: SCH 4.15% morning /
2.07% afternoon / 4.21% evening attended (not assigned), WBC +5.7pp eve,
HTN +6.67pp, K<3.5 +3.64pp, pulse>=90 +2.76pp): adjusted contrast 95% CI must lie
entirely within bound for PASS.
- HbA1c mean: +/-0.10 %-points; HbA1c>=6.5%: +/-1.0pp
- anti-TPO positivity: +/-2.0pp (prev ~10%, smaller n); log10 titer: +/-0.10 (secondary)
- Sodium mean: +/-0.5 mmol/L; Na<135: +/-1.0pp; Na>145: +/-0.5pp (rare)
- MCV (extra, secondary): +/-1.0 fL. Height (positive control, secondary): expect ~-0.2cm PM.
DECISION RULE: PASS = all primary controls (HbA1c mean+label, TPO pos, Na mean+both labels)
equivalent on all 3 contrasts. MATERIAL FAILURE = any |adj point est| > bound.
INCONCLUSIVE = est within bound but CI not contained (equivalence unproven) or significant
sub-bound shift; name which claims inherit it (eve contrasts -> evening claims
WBC/HTN/K/pulse; aft -> TSH afternoon dip; TPO specifically -> TSH).
