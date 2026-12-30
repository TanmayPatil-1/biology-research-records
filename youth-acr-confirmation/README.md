# Single random-spot albuminuria in youth rarely confirms on a morning second void (NHANES 2009-2010)

**Status: Preliminary** · AI-assisted analysis · Not peer reviewed · Not clinical guidance

[Back to all records](../README.md)

## Plain summary
Among NHANES 2009-2010 youth aged 6-19 **with both urine samples** (n=2,112; 87.1% second-void response), 13.33% had urine albumin/creatinine ratio (ACR) at least 30 mg/g on a random spot sample, but only 1.98% were positive on both the random and a morning second void. Among random-positives, 14.88% confirmed, versus 48.93% in the chosen age-50+ contrast. First-sample youth random-positive prevalence was 12.87% (n=2,469). A single random-spot label in youth is mostly non-confirming in this protocol.

## Headline (survey-weighted, Taylor SEs, WTMEC2YR, df=16)
Youth 6-19 both-sample: random-positive **13.33% (SE 1.11)**, morning-positive 4.45%, both-positive **1.98% (SE 0.39)**, confirmation **14.88% (95% CI 9.11-20.64)** vs age 50+ **48.93% (41.21-56.65)**; difference -34.05pp (SE 3.64). Confirmation at ages 20-49 was 32.84% and at 20+ 43.51%, so 50+ is a chosen maximum-contrast anchor, not "adults" generally. Random/both-positive ratio 6.72x youth vs 2.04x age 50+; versus morning-positive prevalence the youth ratio is 3.0x, and both-positive is not truth (morning-only 2.47%).
Sex: girls 12-19 random-positive 20.37% vs boys 8.55%; both-positive 4.08% vs 0.87% — absolute gap compresses, relative gap descriptively widens (2.38x to 4.67x, no CI on ratios); girls-vs-boys confirmation difference +9.83pp, p=0.106, not significant. Do not claim the girls' gap evaporates.
Nonresponse: IPW confirmation 14.98%; worst-case point bounds (without sampling uncertainty) youth [13.41,23.24%] vs age 50+ [43.43,54.67%] are disjoint.
Adult pipeline validation matches Saydah 2013 published values to rounding (7.72/4.72/43.51%).
Observed ages 12-18 both-positive was 2.61% (2009-10), compared with Saydah 2018 imputed persistent albuminuria 3.29% (2009-14, ages 12-18); age ranges and cycles differ.

## Methods
Domain estimation on the full MEC design (15 strata, 31 PSUs, df=16), WTMEC2YR because urine collection is an MEC component with no urine subsample weight. IPW uses a weighted logistic response model; IPW standard errors ignore propensity-estimation variance, so only the IPW point estimate is headlined. Worst-case bounds assign all or no nonrespondents to confirm. Taylor intervals in tables are normal approximations and can cross 0/100 in small cells; read them truncated to [0,100]. Measure names in CSVs are defined by their group/measure labels; `random_pos` is ACR>=30 on the random void, `both_pos` is ACR>=30 on both voids.

## Caveats
Single cycle (2009-10) only; NHANES 2011-12 also collected a second morning void and replication there is owed before Settled. Adult ACR>=30 cutoff applied at ages 6-11; paediatric validity is a limitation. Random-vs-morning bundles orthostatic/exercise/hydration/creatinine-denominator effects. Voids within 10 days; both-positive is not KDIGO persistence or CKD. Prior art: Saydah AJKD 2018 imputed youth persistence (91% imputed) and its editorial already stated second-void prevalence decreased significantly in adolescents and single-random testing overestimates CKD by about 80%. The defensible claim here is observed confirmation quantification, age gradient, sex compression/persistence, and nonresponse bounds in 2009-10 — not discovery. Independent rerun reproduced shipped tables byte-identically from fresh CDC downloads; Settled still requires the 2011-12 replication and remaining record gates.

## Reproduce
From this package root, download into `data/`: DEMO_F, ALB_CR_F, BMX_F from https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/ (append `.xpt`), install `requirements.txt`, then run `python3 code/analyze.py` from the package root. It writes `results/` including `flow.json`.

## Sources
- Saydah 2013: https://pubmed.ncbi.nlm.nih.gov/23315482/
- Saydah 2018: https://pubmed.ncbi.nlm.nih.gov/30017204/
- CDC ALB_CR_F: https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/ALB_CR_F.htm
- NHANES citation: Centers for Disease Control and Prevention, National Center for Health Statistics, National Health and Nutrition Examination Survey.

## License / disclosure
Code MIT (LICENSE); authored text/derived aggregates CC BY 4.0 (LICENSE-CC-BY-4.0). NHANES public-use CDC/NCHS data, not relicensed. AI-assisted generation and analysis; not peer reviewed.
