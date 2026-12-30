# Few sampled NHANES albuminuria papers state the 2007 urine-creatinine correction; skipping it changes 2005-06 estimates

**Status: Preliminary** · AI-assisted analysis · Not peer reviewed · Not clinical guidance

[Back to all records](../README.md)

## Plain summary
CDC documents a correction for pre-2007 urine creatinine. In a bounded audit of 33 sampled NHANES albuminuria papers spanning 2005-06 across 2007, 1/33 stated applying it as the full primary analysis and 1/33 applied it partially (2/33, 6.1%, any primary use), while 12/33 (36.4%) stated serum-creatinine calibration. The serum denominator is not restricted to papers using serum creatinine/eGFR, so that contrast is not like-for-like. Stated is not done, and unstated is not proven uncorrected.

## Headline
NHANES age 20+ nonpregnant albuminuria ACR>=30, survey-weighted: 2005-06 **9.62% raw -> 10.08% corrected**; paired effect **+0.457pp (SE 0.126)**, n=4,305; 2007-08 10.25%, n=5,468. Apparent 2007-08 minus 2005-06 change was +0.63pp raw vs +0.18pp corrected, but neither trend is statistically significant (SE about 0.87pp), so this is arithmetic on an apparent rise, not proof a real rise was fabricated.
Differential paired effects: female +0.64 vs male +0.27pp; age 60+ +1.17 vs 20-39 +0.15; NH Black +0.82 vs NH White +0.33; diabetes +1.27 vs no diabetes +0.40. Most subgroup differences are not clearly separated (for example diabetes contrast SE about 0.72pp; NH Black-White about 0.39pp); age 60+ vs 20-39 is the clearest separation. Read subgroup values as point estimates with the SEs in `results/nhanes_estimates.csv`.
Literature audit n=33: urine correction full primary 1/33, partial primary 1/33, any primary 2/33=6.1% (Wilson 1.7-19.6); serum calibration stated 12/33=36.4%.

## Methods
CDC ALB_CR analytic notes document the pre-2007 Jaffe to Roche enzymatic urine-creatinine change and correction equation; the script applies that equation to 2005-06 urine creatinine before computing ACR. Estimates are survey-weighted domain estimates for nonpregnant adults age 20+; diabetes from DIQ010. Correction-equation uncertainty is not included in SEs. Literature frame: PMCID full-text papers with abstract year ranges spanning 2005-06 across 2007, bounded relevance sample, single coder with adjudication; the shipped CSV is the coded sample with snippets removed. Full literature sampling code/frame lists are not shipped, so the audit is a coded sample, not a fully reproducible census. One audited paper described minimal bias of -0.77%; CDC's -0.77% is residual bias after adjustment, not the uncorrected method bias.

## Caveats
Impact is material for 2005-06 prevalence and subgroup point estimates, small for pooled ACR associations. Novelty is the uptake audit only; the correction itself is CDC-documented. Independent rerun with a separate estimator reproduced every headline exactly. Settled requires reproducible literature-audit frame/code and remaining gates.

## Reproduce
From this package root, download CDC NHANES DEMO, ALB_CR, DIQ XPT files for 2005-06 (suffix D) and 2007-08 (suffix E) from https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/ and https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/ into `data/`, install `requirements.txt`, run `python3 code/nhanes_acr.py`. It writes aggregate `results/nhanes_estimates.csv` only; no participant-level extract is written.

## Sources
- CDC ALB_CR_E analytic notes: https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/ALB_CR_E.htm
- NHANES: Centers for Disease Control and Prevention, National Center for Health Statistics.

## License / disclosure
Code MIT (LICENSE); authored text/derived aggregates CC BY 4.0 (LICENSE-CC-BY-4.0). NHANES/PMC source material not relicensed. AI-assisted; not peer reviewed.
