# CKD screening eligibility frontier

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — not peer reviewed, not clinical guidance. AI-assisted record; status does not transfer from other records.

> **Read before citing.** Single-visit eGFR/UACR is not confirmed CKD (persistence over ≥3 months is unmeasured; transient albuminuria can inflate the missed group). E3 below is a single-measure EMPA-KIDNEY lab-criteria-like phenotype, not SGLT2 eligibility (no chronicity, RAS-inhibitor requirement, or trial exclusions applied). Exam-day diabetes/hypertension definitions can inflate capture versus a records-based rule, so diagnosed-only results are co-primary. Prevalent yield is not screening benefit, and this record makes no screening recommendation.

## Contents
- [Plain-language summary](#plain-language-summary)
- [Headline results](#headline-results)
- [Diagnosed-only co-primary](#diagnosed-only-co-primary)
- [Treatment-use layer](#treatment-use-layer)
- [What this does and does not show](#what-this-does-and-does-not-show)
- [Methods](#methods)
- [Prior work and novelty](#prior-work-and-novelty)
- [Pending gates](#pending-gates)
- [Reproduction](#reproduction)
- [AI-use disclosure](#ai-use-disclosure)
- [How to cite](#how-to-cite)
- [License](#license)

## Plain-language summary
Kidney testing uses a urine albumin-to-creatinine ratio (UACR) and an estimated glomerular filtration rate (eGFR). US quality measurement enforces that testing only in diabetes. Pooling NHANES 2011–Aug 2023 (n=28,326 adults with eGFR+UACR, known kidney disease excluded; period-average population 215.9M), a diabetes-only flag misses about half of high-risk single-measure kidney findings, while a broader risk-based flag captures most of them by flagging about two-fifths of adults. Adding everyone aged 55+ captures more, at 165 extra flags per extra high-risk case found. A flag based only on already-diagnosed conditions — what a clinic record can actually trigger — captures less: about 85% instead of 89%.

## Headline results
Endpoints: E2 = UACR≥300 mg/g or eGFR<45 (828 events; prevalence 2.05% [1.87, 2.25]); E3 = EMPA-KIDNEY lab-criteria-like phenotype (704 events; 1.62% [1.46, 1.81]). Design-based 95% CIs throughout.

| Rule (exam definitions) | Flagged | E2 captured | E3 captured |
|---|---:|---:|---:|
| Diabetes only | 12.5% [11.9, 13.0] | 48.3% (misses 51.7% [46.4, 57.0]) | 47.4% (misses 52.6% [47.6, 57.6]) |
| KDIGO-core subset (diabetes, hypertension ≥140/90, or cardiovascular disease) | 41.8% [40.6, 43.0] | 88.7% [85.7, 91.2] | 93.5% [90.6, 95.5] |
| Core or age ≥55 | 52.8% | 92.0% | 98.1% |
| Age ≥40 alone | 62.3% | 90.1% | 97.0% |

Core-or-age≥55 flags fewer adults than age≥40 alone and captures more of both endpoints pooled. The age-55 increment over core costs **165 [102, 268] incremental flags per extra E2 case** (29 unweighted extra cases) — not 458, which was the unstable 2015–18-only estimate (4 extra cases) and must not be quoted. Beyond core-or-age≥55, flagging all adults ≥18 costs 288 [208, 397] flags per extra E2 case.

Per-period E2 capture (diabetes / core): 2011–12 41.2%/87.2%, 2013–14 51.9%/90.7%, 2015–16 44.6%/91.3%, 2017–Mar 2020 49.6%/86.7%, 2021–23 54.1%/87.9%. The pooled estimate is a period average across a Mar 2020–Aug 2021 data gap, not a 2023 estimate. Missed E2 cases under core are concentrated in younger adults and women (pooled missed n=79: 71% age<55, 74% female; hypothesis-generating, small n).

## Diagnosed-only co-primary
Using self-reported diagnoses only (diabetes, hypertension, cardiovascular disease):
- Diagnosed diabetes only: flags 9.8% [9.3, 10.3], captures 39.7% [34.7, 44.9] of E2 and 40.6% [35.9, 45.4] of E3 — misses about 60%.
- Diagnosed core: flags 35.9% [34.8, 37.1], captures 84.5% [81.4, 87.1] of E2 and 89.5% [86.4, 92.0] of E3.
- Diagnosed core or age ≥55: flags 49.9%, captures 90.6%/97.5%; increment 111 [80, 155] flags per extra E2 case.

Ordering survives; absolute capture drops about 4–9 percentage points versus exam definitions. Exam rules measure biological risk present; diagnosed rules measure an implementable flag.

## Treatment-use layer
2011–Mar 2020 only (drug names were not collected Aug 2021–Aug 2023). Descriptive use, not eligibility gaps (contraindications, intolerance, indication unobserved):
- ACE inhibitor/ARB use: E2 50.5% [45.5, 55.5]; E2 captured by core but missed by diabetes-only 50.0% [41.6, 58.3] — detection is not the same as untreated.
- Statin use: E2 44.9% [39.6, 50.4].
- SGLT2 inhibitor use is era-bound and tiny-n (E3 1.1% [0.3, 4.4], 3/594, mostly pre-CKD-indication) and **cannot be quoted as a current treatment gap**.

## What this does and does not show
It shows, on one pooled population, how much single-measure high-risk kidney findings each eligibility rule captures and at what flagging cost. It does not show confirmed CKD, screening benefit, cost-effectiveness, or that any rule should be adopted. The KDIGO-core subset omits family history, prior acute kidney injury, and other KDIGO risk factors, so it is a floor, not the full guideline rule.

## Methods
NHANES 2011–12, 2013–14, 2015–16, 2017–Mar 2020 pre-pandemic file, and Aug 2021–Aug 2023; 2017–18 is inside the pre-pandemic file and never double-counted. MEC weights rescaled by years/11.2; Taylor-linearized variance with strata/PSU nested in period (df=87); logit CIs for percentages, log CIs for flags-per-case. eGFR by CKD-EPI 2021 race-free equation; spot UACR; blood pressure is the mean of available readings. Complete-case denominator: nonpregnant adults with eGFR+UACR, known kidney disease excluded — not all US adults unqualified. Full tables: [results/tables_pooled.csv](results/tables_pooled.csv); machine-readable: [results/results_pooled.json](results/results_pooled.json). Original 2015–18 analysis preserved in [results/results.json](results/results.json) and independently re-run byte-identical before pooling.

## Prior work and novelty
Underdetection itself is not new: Chu et al. 2023 and Tio et al. (JASN 2024, https://pmc.ncbi.nlm.nih.gov/articles/PMC11377802/) already showed diabetes-only testing misses much high-risk albuminuria in NHANES; HELIUS 2025 (https://pmc.ncbi.nlm.nih.gov/articles/PMC12033983/) evaluated KDIGO risk-factor performance. USPSTF CKD screening remains an update in progress from a 2012 I-statement; the NCQA kidney measure denominator is diagnosed diabetes. The defensible contribution here is narrow and search-bounded (searched 2026-12-30): the nested incremental-flags-per-extra-case frontier for E2/E3 tiers on one pooled NHANES population, with diagnosed-only co-primary and treatment-use layer. No priority claim.

## Pending gates
Transient-albuminuria bounds, pre-registered tier definitions, human/external review, and a current-era treatment source are owed before any Settled promotion. That is why this record is Preliminary.

## Reproduction
`./reproduce.sh` downloads public NHANES files from CDC/NCHS into scratch outside the package, reruns the pooled analysis, and writes outputs to scratch (shipped results are not overwritten). Raw participant-level data are not redistributed. See [data/README.txt](data/README.txt).

## AI-use disclosure
Produced with substantial AI assistance (Muse agents directed by Tanmay Patil), including independent re-run, claims/novelty audit, and adversarial audit before publication; responsibility for the work is Tanmay Patil's. Audits were internal to the programme, not external peer review.

## How to cite
Patil, T. (2026). CKD screening eligibility frontier [Preliminary, not peer-reviewed] (`ckd-screening-frontier/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Also cite NHANES/CDC-NCHS source data and the prior work above; quote the single-measure and diagnosed-only caveats with any number.

## License
Code MIT ([LICENSE-MIT](LICENSE-MIT)); written notes and derived aggregate results CC BY 4.0 ([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)). NHANES source data remain under CDC/NCHS terms and are not relicensed.
