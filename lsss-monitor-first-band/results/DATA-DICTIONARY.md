# Results data dictionary

## aggregates.csv (126 rows)
panel: denominator/stratum — combined130_creatinine_base (primary),
diag_med_creatinine_base, combined130 (complete-case exam+creatinine),
diag_med, exam_only_undiagnosed, diag_and_exam130, diag_exam_below130,
combined140, combined130_readings23, all_adults_exambp, receipt_*
(dietary-weight rows).
rung: denominator | L1_excl_kidney | L2_+hyperK |
L3_+ksparing_ksupp_narrow_eligible | monitor_band_ACEi_ARB_within_L3 |
residual_L3_no_ACEi_ARB | monitor_share_of_L3 (denominator = L3 pool) |
ACEi_only_within_L3 | ARB_only_within_L3 | both_ACEi_ARB_within_L3 |
sensitivity_L3_no_ACEi_ARB_no_diabetes | any_ACEi_ARB |
lite_or_substitute_use (receipt rows).
pct/se_pp: survey-weighted % of panel denominator (monitor_share_of_L3:
of the L3 pool), Taylor-linearized SE in percentage points.
millions/se_m: weighted population in millions + Taylor SE.
n_num/n_den: unweighted numerator/denominator counts.
Receipt rows use dietary weights (WTDRD1PP); all other rows WTMECPRP.

## substrata.csv
Monitoring-yield substrata within the combined-denominator monitor band
(and residual comparators). stratum/measure name the subpopulation and
condition; pct/se_pp are % of the stratum; millions/se_m the weighted
population; n_num/n_den unweighted counts. Includes the
potassium-citrate supplement sensitivity rows (stratum = combined).

## means.csv
Survey-weighted means (Taylor SE) of serum potassium, eGFR, and age in
the combined-denominator monitor band vs residual. n = unweighted
domain count with the variable observed.

## receipt_census.csv
Operational-source census (searched 2026-12-30): source, type,
acei_arb_treatment (EXCLUDE / MONITOR / INCLUDE / UNNAMED / NO GATE
FOUND), url, note. The payer row is a searched null, not a missing
value. Aggregates and source metadata only — no participant-level data
anywhere in results/.
