# Comparing two ways to summarize national survey data

The [BRFSS public files](../brfss/sources.csv) contain 433,323, 457,670 and 356,158 respondents in the 2023, 2024 and 2025 surveys. The [AHR Annual CSVs](../brfss_ahr/sources.csv) use the next year as their edition. Take Value, LowerCI and UpperCI for rows with State equal to ALL and exact year, source and label. Do the same for state and DC values. For the original naming screen, see [the AHR study](../brfss_ahr/METHODS.md). The [survey codebooks](../brfss_sex/sources.csv) and [AHR measure table](https://www.americashealthrankings.org/publications/reports/2026-annual-report/appendix-measures-table) inform the mappings in the [plan](PLAN.md).

The nine outcomes are arthritis, avoided care due to cost, chronic kidney disease, depression, chronic obstructive pulmonary disease, physical inactivity, high self-rated health and frequent mental and physical distress. Use valid responses separately for each outcome. “Female” and “Male” are report labels. They do not describe all dimensions of sex or gender. Use _SEX in the primary calculation, SEXVAR as a competing field.

The pooled percentage is 100 times weighted positives X divided by valid weight W. Weight respondents with _LLCPWT. Zero out-of-domain contributions while retaining strata and primary sampling units. For the proportion p = X/W, compute the variance of X − pW over primary sampling units within each _STSTR, using the variance of a total under sampling with replacement. A singleton stratum contributes zero by convention. Sum over strata and multiply by (100/W)². Compare symmetric Wald limits at 1.96 standard errors, using decimal half-up rounding to one decimal place. No annual estimates are combined before calculating a rate. The [second calculation](../brfss_qa/README.md) uses residuals directly and tests synthetic data.

The alternative estimators remove one territory at a time, restrict to states with or without DC, or use the median of printed values. A repeated value under a geography where a territory was already absent is no additional evidence. The available panel excludes Kentucky and Pennsylvania in 2023, Tennessee in 2024, and California, Mississippi and Nevada in 2025. Guam and Puerto Rico appear all three years, the U.S. Virgin Islands only in the first two. A weighted pool of responding jurisdictions does not identify outcomes for omitted populations.

For each printed subgroup value compare a strict greater-than indicator against (1) the printed overall value and (2) the overall respondent-weighted estimate at the same display precision. Ties count as false. The margin analysis retains changed comparisons with both distances strictly above 0.1 point. This diagnostic does not test subgroup differences or represent a publisher ranking formula.

## Commands

Use Python 3.11+ with NumPy and pandas for source replay. The [combined runner](../brfss_benchmarks/replay.py) checks pinned inputs. For a local replay in this directory, use a fresh output path. RAW holds 2023.zip through 2025.zip. REPORTS holds data24.csv, data25.csv and data26.csv.

~~~sh
python -B verify.py
python -B extract.py "$RAW" "$REPORTS" "$OUT"
python -B score.py "$OUT"
for f in predictions discrepancies benchmarks scores
do
  cmp "$f.csv" "$OUT/$f.csv"
done
~~~

The verifier checks stored results with Python’s standard library. It tests algebra, matching, interval and count identities against the linked publication screen. It does not reload any respondent data.
