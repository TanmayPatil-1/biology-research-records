# Scope and verification

The [plan](PLAN.md) followed an [AHR review](../brfss_ahr/README.md) and a [CDC review](../brfss_cdc/README.md) of the same indicator. The full geography grid, confidence-limit comparisons, two-step rounding, and direct AHR-versus-CDC local substitutions are exploratory diagnostics. All estimates draw from the same surveys. Agreement supports consistency within these shared sources.

## Inputs and definitions

* [AHR Annual inputs](../brfss_ahr/sources.csv) use the exact labels Obesity, Obesity - Female and Obesity - Male. Keep Value, LowerCI and UpperCI. Check edition, survey year, source and ALL explicitly. The [measure page](https://www.americashealthrankings.org/explore/measures/Obesity) describes adult BMI ≥30 from reported height and weight. AHR groups Female and Male under Gender. The [methods](https://www.americashealthrankings.org/publications/reports/2026-annual-report/appendix-methodology) and [coverage notes](https://www.americashealthrankings.org/about/methodology/measures-selection-and-changes) reviewed did not identify the exact geography of the ALL subgroup rows.
* [CDC DNPAO national and local rows](https://data.cdc.gov/d/hn4x-zwk7) use Q036, year start equal to year end, and the Total, Female or Male stratum. [Published rows](published.csv) preserve both products with ALL mapped to US. Blank cells denote unavailable entries. AHR supplies no sample sizes in these report CSVs.
* [BRFSS survey inputs](../brfss/sources.csv) use positive `_LLCPWT` and valid `_BMI5CAT` 1–4 with 4 as obesity. This agrees with `_BMI5` ≥3000 among valid records. No record with PREGNANT = 1 had valid BMI. [Codebooks](sources.csv) label `_SEX` calculated sex and `SEXVAR` sex of respondent. Each codes Male 1 and Female 2. Despite references to SEXVAR in the calculated field’s notes, [book totals](books.csv) and survey totals differ between fields in 2023–24. They disagree for 162, 121 and 0 valid records respectively. Both partition each [denominator](cells.csv). The codebook checks refer to all records, while the rates use valid BMI only. No cause of disagreement is assumed.
* [Available states plus DC](coverage.csv) exclude KY and PA in 2023, TN in 2024, CA, MS and NV in 2025. The common 2024–25 set comprises 46 states and DC. With calculated sex the available versus common changes were +0.296 versus −0.366 percentage points for Female, +0.451 versus −0.005 for Male and +0.378 versus −0.181 overall. These descriptive changes use different annual samples. The near-zero common Male change warrants particular caution.

## Estimation and controls

Each crude rate is 100 times weighted cases divided by valid weight. Compare directly at one decimal, half up. In [national.csv](national.csv), p is the available states/DC estimate, all_p adds reporting territories, fixed47 uses common jurisdictions, and median and mean use displayed AHR local values. Neither the equal-jurisdiction mean nor the unweighted respondent pool matches any of the six national subgroup points.

For confidence-limit diagnostics, center weighted numerator and denominator cluster totals within `_STSTR` using all `_PSU` values, including zero contributions outside the domain. Multiply centered cross-products by m/(m−1) within each stratum of m clusters. Single-cluster strata contribute zero by convention (98, 109 and 93 in the primary frame). Sum moments across disjoint jurisdictions. For proportion p and denominator W, the variance estimate is (vxx − 2p vwx + p² vww)/W². Compare two-sided 95% normal Wald limits and delta-method logit limits. Variance conventions may differ from those of either publisher.

[Local and national matches](agreement.csv) use the primary geography. Calculated sex matches 579/588 AHR local Wald endpoints versus 535 with SEXVAR. SEXVAR matches 272/294 AHR local points. CDC’s local subgroup counts match SEXVAR in 294/294 rows versus 262 for calculated sex. SEXVAR matches 282 CDC local points directly, 290 after rounding first to hundredths and 585/588 logit endpoints. All 12 direct [point residuals](mismatches.csv) are below 0.055 percentage point in absolute value. CDC national counts and points match SEXVAR in all six rows.

[All 32 rules](controls.csv) cross both codes with independent inclusion of DC, Guam, Puerto Rico and the Virgin Islands where reporting. The Virgin Islands are absent in 2025. For AHR, the primary pool matches 8/12 national subgroup Wald endpoints. Two rules match all six points and 12 Wald endpoints. With all areas, the 2024 Male estimate is 32.251398% using calculated sex and 32.249886% using SEXVAR. Rounding at 32.25% separates them. First rounding points to hundredths admits eight rules, but loses 15 calculated-sex local AHR matches. None of these pooled estimates reproduces an AHR headline at displayed precision. See [all candidates](candidates.csv).

The [benchmark](benchmark.csv) compares displayed local estimates to the displayed AHR overall or pooled overall. Using unrounded estimates on both sides of the pooled comparison gives 27 changes. For 21 changes the local value ±0.05 lies strictly above the exact pooled overall and strictly below the AHR headline ±0.05. This conservative check addresses display rounding only.

## Reproduction

Run `python -B verify.py` here for the standard-library offline replay. The verifier separately rebuilds ratios and Wald limits with decimal arithmetic, checks the published-only comparison and reruns all seven derived tables.

For full extraction use Python 3.12, pandas 2.2.3, NumPy 2.3.5 and lxml 6.1.1. Place the three pinned BRFSS XPT archives in an input directory as 2023.zip through 2025.zip, the AHR files as data24.csv through data26.csv, and the [extra inputs](sources.csv) under their file names. The scripts read local files and check hashes before extraction. Use a fresh output directory.

```sh
python -B extract.py --inputs "$INPUTS" --out "$OUT"
python -B public.py --inputs "$INPUTS" --out "$OUT"
python -B analyze.py --inputs "$OUT" --out "$OUT"
for f in "$OUT"/*.csv; do cmp "$(basename "$f")" "$f" || exit 1; done
```

Only aggregate results are distributed. A later revision or reordering of a live CDC table can change the download hash.
