# Definitions, checks and source replay

## Study design

The [internal plan](PLAN.md) followed review of the original crude results. This extension includes 2018, 2019, 2020, 2024 and 2025. It forms three before-and-after contrasts, five outcome definitions and three standardization options. The older pair comparisons share one year. See [coverage](age_results/coverage.csv), [codebooks](codebooks.csv), [source manifest](extension_sources.csv) and [CDC reports](../brfss_context/cdc.csv).

Filter the combined landline and cellphone files to the 50 states and DC. For each outcome use the following responses. Exclude other or missing responses from that outcome only.

| Outcome | Codes | Positive |
|---|---|---|
| Obesity | _BMI5CAT 1–4 | 4 |
| COPD, emphysema or chronic bronchitis | CHCCOPD1 (2018), CHCCOPD2 (2019–20), CHCCOPD3 (2024–25), responses 1–2 | 1 |
| Fair or poor health | _RFHLTH 1–2 | 2 |
| Reported diabetes | DIABETE3 in 2018, DIABETE4 thereafter. Reproduce the earlier analyst's denominator of responses 1 or 3 | 1 |
| Diabetes denominator sensitivity | Same items, include responses 1–4 | 1 |

The COPD prompt uses different wording around its common list of diagnoses. The later diabetes prompt still distinguishes pregnancy-only and borderline or prediabetes. Self-report, BMI based on reported height and weight, differing survey implementation and nonresponse can affect these measures. Neither diabetes coding is assumed to be a particular program's national definition.

Use _LLCPWT for respondents within the available and common frames. Crude estimates are weighted ratios of positives to valid responses. For direct standardization take ratios separately within the imputed _AGE_G categories, using a fixed [2024 common-panel reference](age_results/reference.csv) over adults before response exclusions. Groups are 18–24, 25–34, 35–44, 45–54, 55–64 and 65+. The secondary three groups are 18–44, 45–64 and 65+. The exercise addresses sensitivity to age composition. These weights were chosen for this comparison. They are not an agency age standard.

In a given year, each respondent’s influence on a percentage is the binary residual times their survey weight times 100, divided by the age-specific valid weight total and multiplied by the reference share. Use zero for out-of-domain responses. Subtract the common influence from the available influence **before** estimating variance. Aggregate by stratum and PSU, using _STSTR and _PSU. Within each stratum multiply the sample variance of PSU totals by the PSU count. Sum across strata and independent survey years. Treat the age reference as fixed. The main calculation assigns zero to singleton strata, matching the original analysis. Including the squared influence around zero for each singleton changes the paired standard errors by less than 0.00003 point. The intervals use ±1.96 SE and have no multiplicity adjustment. This is a selected post hoc analysis of estimates drawn from overlapping frames.

## Offline checks

Run from this folder. REPO is an unmodified checkout of the [pinned commit](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559) or a review branch preserving that record. The second command additionally compares the four crude definitions and their error estimates with the published CSVs. Its shell cases use empty placeholders and stop at a stub before running any analysis.

~~~sh
python3 -B verify.py
python3 -B verify.py --repo "$REPO"
~~~

The 300 [aggregated age cells](age_results/cells.csv) suffice to rebuild the point estimates. The [annual variance components](age_results/annual.csv) suffice for the cross-year calculations. Independent design verification from individual observations requires the original public files.

## Full source replay

Use a disposable directory outside the repository and an ordinary Python 3.11+ environment on a POSIX system with Git and /bin/sh. Tested with Python 3.12.14. Use at least 8 GB of scratch storage. The original launcher reads and writes data in its working tree, so the wrapper uses a fresh copy of only the files listed in [record.sha256](record.sha256). It accepts a new scratch directory only. No old pickle cache is reused. The original record scripts retain their original licenses.

~~~sh
python3 -m pip install -r requirements.txt
D="$(mktemp -d)"
python3 replay.py "$REPO" "$D/main"
python3 age.py "$D/main" "$D/age" --refresh
diff -r age_results "$D/age"
~~~

The first command after setup fetches 2021–2025 from CDC, checks exact bytes and applies both local patches in the scratch copy. The age command reuses the 2024 and 2025 archives and adds 2018–2020. The original data stay in the scratch directory. Keep this directory out of version control. An optional diagnostic command below uses the shell patch alone. A nonzero exit is expected because the original algorithm recreates the earlier metadata discrepancy. Allow another 6 GB for this check.

~~~sh
python3 replay.py "$REPO" "$D/original" --original --archives "$D/main"
~~~

The direct replays compare file hashes first, then parse differing JSON or compare numeric tables at 1e-11 absolute and relative tolerance. Four changes to sign-only flags on undefined pairs are listed explicitly, with all other columns held fixed. Pixel differences are reported separately. When an input hash changes, inspect the new source before updating the receipt. An offline pass cannot prove that source data or published sampling designs remain unchanged.
