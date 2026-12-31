# Two 2020 BRFSS measures in the 2021 Annual Report

## Source review

This is a retrospective, AI-assisted consistency check. The two examples were known in advance. We transcribed [the reported pairs](pairs.csv) from [printed pp. 18 and 30](https://assets.americashealthrankings.org/americashealthrankings-2021annualreport.pdf#page=20), PDF pages 20 and 32. The online [clinical care](https://www.americashealthrankings.org/publications/reports/2021-annual-report/key-findings-clinical-care) and [health outcomes](https://www.americashealthrankings.org/publications/reports/2021-annual-report/key-findings-health-outcomes) findings repeat the same figures. The measure definitions appear on PDF pages 99 and 102. The [methodology on printed p. 103](https://assets.americashealthrankings.org/americashealthrankings-2021annualreport.pdf#page=105) specifies the median of state and DC values for BRFSS.

The report and [data source appendix](https://www.americashealthrankings.org/publications/reports/2021-annual-report/appendix-data-source-descriptions) identify the survey. The [current FAQ](https://www.americashealthrankings.org/faq) mentions Stata and complex survey design. None of the reviewed passages specifies how these counts were estimated, which areas contributed or how item nonresponse was treated for counts. Today's FAQ cannot document a 2021 workflow. Source URLs, byte lengths and hashes are in [sources.csv](sources.csv).

## Reconstructing the summaries

The [CDC survey overview](https://www.cdc.gov/brfss/annual_data/2020/pdf/overview-2020-508.pdf) describes noninstitutionalized adults aged 18+ and lists the 50 states, DC, Guam and Puerto Rico. The [2020 codebook](https://www.cdc.gov/brfss/annual_data/2020/pdf/codebook20_llcp-v2-508.pdf), pages 20, 22 and 126, supplies the coding and aggregate cross-checks.

- **Cost** uses `MEDCOST=1` among codes 1 and 2. The question concerns needing to see a doctor in the past 12 months but being unable because of cost. All areas combined yield 34,568 events among 400,820 valid responses.
- **Distress** uses 14–30 days among `MENTHLTH` 1–30 or 88 (zero days). All areas yield 48,343 events among 394,029 valid responses. The raw classification matches `_MENT14D` across all 401,958 responses including its missing category. Both item frequencies match CDC.

Sum the [final weight](https://www.cdc.gov/brfss/annual_data/2020/pdf/weighting-2020-508.pdf), `_LLCPWT`, across events **E**, valid responses **V** and everyone **W**. The [jurisdiction totals](jurisdictions.csv) preserve exact sums of the decoded binary64 weights. Long decimals reflect arithmetic precision only. The primary median uses 51 unrounded jurisdiction percentages 100E/V. Pooling instead gives 100ΣE/ΣV. The 100ΣE/ΣW sensitivity counts missing answers in the denominator with zero events. It tests an alternative convention and cannot recover their true status.

[Eight frames per item](frames.csv) retain all states and toggle DC, Guam and Puerto Rico. In each frame we recompute the median, pooled percentages and event sums. Both event sums round to the reported counts with DC included and Puerto Rico omitted, regardless of Guam. Only states plus DC match all four displays if the same frame supplies both medians and event sums. These are descriptive checks of specified rules, without inference about the actual geography used.

## Denominator test

For displayed percentage *p* and count in millions *c*, ordinary nearest-tenth rounding permits any percentage in [*p* − 0.05, *p* + 0.05) and a corresponding count in [*c* − 0.05, *c* + 0.05). For count band [*L*, *U*), the compatible denominator in millions lies strictly between `100L/(p + 0.05)` and `100U/(p − 0.05)`. The [bounds](bounds.csv) allow both underlying quantities to vary. A compatible denominator alone does not determine a count formula.

Because the report says “nearly” and “approximately,” we also tested [27.3, 27.4) and [34.0, 34.2) million, then a deliberately wide ±0.5 million around each figure. These are illustrative language sensitivities. None of these intervals is a statistical confidence interval. The main frame comprises the 50 states and DC. The full frame also includes both reporting territories.

## Population comparison

From the [Census Bureau vintage 2024 file](https://www2.census.gov/programs-surveys/popest/datasets/2020-2024/state/asrh/sc-est2024-alldata6.csv) and [layout](https://www2.census.gov/programs-surveys/popest/technical-documentation/file-layouts/2020-2024/SC-EST2024-ALLDATA6.pdf), sum `POPESTIMATE2020` for July 1 across the states and DC, summary level 040, sex and origin 0, six mutually exclusive race categories, ages 18 to 85+. This later resident estimate covers a different population from the survey. It serves as a scale check only.

[Alternative projections](alternatives.csv) multiply unrounded rates by survey or Census totals. For distress the median times the full states-plus-DC survey weight yields 34.083M, also rounding to 34.1M. For cost the median times that same weight yields 25.266M. Applying each jurisdiction's own valid rate to its Census adult count and summing yields 27.376M for cost and 34.735M for distress.

## Replay

Use Python 3.11+ and pandas for raw input. We used Python 3.12, pandas 2.2.3 and NumPy 2.3.5. Place the two numeric inputs named in the [source list](sources.csv) in `raw/`, keeping the 2020 CDC archive zipped. The scripts perform no downloads or participant-level writes. Start with a fresh destination.

```sh
python verify.py
mkdir rerun
python aggregate.py raw rerun/jurisdictions.csv
python summarize.py rerun/jurisdictions.csv rerun
for f in jurisdictions frames alternatives bounds
do
  diff "$f.csv" "rerun/$f.csv"
done
```

The offline verifier uses the standard library. It checks file integrity, recomputes tables from aggregates and independently tests each candidate denominator by intersecting the implied count bands. It cannot authenticate the source documents or the manual transcription without the original materials.
