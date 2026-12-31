# Did the subgroup pattern hold in earlier years?

**31 December 2026 · AI-assisted backtest · Internal plan, independent review pending**

**The 2022 and 2023 Annual files support the same explanation. The 2021 report is an exception.** We saved survey predictions for nine single-item measures and obesity before downloading earlier Annual reports. The [plan](PLAN.md) and [hashes](before.sha256) are internal records of this sequence. They have no independent timestamp.

| Annual edition | BRFSS survey | Evidence for the nine items | All jurisdictions, subgroup matches | States + DC, subgroup matches | All jurisdictions, matching confidence limits |
|---|---:|---|---:|---:|---:|
| [2021](https://www.americashealthrankings.org/publications/reports/2021-annual-report) | 2020 | Three pairs in report text | 2/6 | 6/6 | Unavailable |
| [2022](https://www.americashealthrankings.org/publications/reports/2022-annual-report) | 2021 | Nine CSV triples | 18/18 | 9/18 | 35/36 |
| [2023](https://www.americashealthrankings.org/publications/reports/2023-annual-report) | 2022 | Nine CSV triples | 18/18 | 10/18 | 36/36 |

In the two CSV editions, all **1,818 available local subgroup estimates** matched. All 18 overall percentages matched the median of reported state and DC values. Pooling all jurisdictions matched just two overall percentages. The sole missed subgroup limit was 11.7% printed for Male frequent mental distress in the 2022 edition. The reconstructed lower limit was 11.649628%, about 0.00037 point below a rounding boundary. Omitting either Guam or the U.S. Virgin Islands changes its rounded value. Neither alternative uniquely identifies the publisher's method.

Obesity, scored separately, matched four of four national subgroup points and all eight limits in those CSVs with the same all-jurisdiction calculation. Both overall points matched the state and DC medians. No comparable 2021 obesity pair was located.

## Where the reconstruction fails

The [2021 report](https://assets.americashealthrankings.org/americashealthrankings-2021annualreport.pdf#page=105) discusses the median of states plus DC. We found paired estimates in the text for avoided care due to cost (PDF pages 20–21), frequent mental distress (32–33) and high health status (35–36). The median of the reconstructed state/DC rates rounds to each headline. The primary all-jurisdiction subgroup calculation fails the planned percentage threshold. Removing Puerto Rico also recovers all six subgroup percentages even with Guam included. No subgroup intervals or comprehensive matching CSV were located on the 2021 report page. These selected text observations are weaker evidence than complete tables. The result does not identify a change in policy or production methods.

## Reproduction and differences between years

The [2020–22 codebooks](codebooks.csv) document a change in wording for doctor care avoided due to cost and the COPD item. We use MEDCOST and CHCCOPD2 in 2020, then MEDCOST1 and CHCCOPD3. The arthritis field is HAVARTH5 in 2021 and HAVARTH4 in the other two years. See the [code definitions](../brfss_holdout/PLAN.md). The 2022 CSV calls its national row US and the next edition uses ALL. Exact question, edition, source and single-year labels are required. The national predictions use the [same weighted calculation](../brfss_holdout/METHODS.md) on the survey files. Each edition is judged separately. Missing subgroups stay missing.

Run the [combined replay](../brfss_benchmarks/README.md). The optional standalone commands assume RAW contains 2020.zip, 2021.zip and 2022.zip and REPORTS contains the [pinned report files](sources.csv) named r2021.pdf, data22.csv and data23.csv. The PDF check uses Poppler. A font-weight warning did not prevent text extraction. Page locators assist a manual check. They cannot validate the interpretation.

~~~sh
python -B verify.py
python -B predict.py "$RAW" "$OUT"
python -B gather.py "$REPORTS" "$OUT" --check-pdf
for f in estimates local outcomes discrepancies coverage
do
  cmp "$f.csv" "$OUT/$f.csv"
done
~~~

[All eligibility decisions](coverage.csv) · [Report comparisons](outcomes.csv) · [Survey predictions](estimates.csv) · [Controls](scores.csv) · [Checks](checks.txt) · [Earlier count example](../brfss_denominator/README.md)
