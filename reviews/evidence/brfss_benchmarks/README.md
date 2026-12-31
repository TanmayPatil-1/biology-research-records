# Which national benchmark belongs beside a subgroup?

**Methods note · 31 December 2026 · Exploratory · AI-assisted · Independent human review pending**

The 2026 Annual report file from [America’s Health Rankings](https://www.americashealthrankings.org/publications/reports/2026-annual-report) gives 4.0% for chronic kidney disease among adults in the Male category and a national headline of 3.8%. Recalculate the overall percentage by pooling the same survey responses used to reconstruct the subgroups. The benchmark becomes **4.2%**. The same subgroup is on opposite sides of these two benchmarks.

A state median answers a question about a typical jurisdiction. A survey-weighted pool describes respondents in the covered population. Both are useful. A reader needs to know which one is being used before comparing a subgroup to an overall value.

## Five Annual editions

We compared the 2022–26 Annual files with their corresponding 2021–25 [Behavioral Risk Factor Surveillance System](https://www.cdc.gov/brfss/annual_data/annual_data.htm) surveys. We used nine single-item adult measures in every edition. The comparisons cover 45 national headlines, 90 national Female and Male percentages, 180 confidence-limit values and 4,463 published local subgroup percentages. These are repeated observations on related surveys, not independent experiments.

| Reconstructed summary | Overall matches / 45 | Subgroup matches / 90 | Subgroup confidence limits / 180 |
|---|---:|---:|---:|
| Median of printed state and DC values | **45** | 7 | — |
| Survey pool of available states and DC | 6 | 54 | 107 |
| Survey pool including all reporting territories | 2 | **90** | **179** |
| Same pool without U.S. Virgin Islands | 2 | 90 | 180 |
| Same pool without Guam | 2 | 90 | 179 |
| Same pool without Puerto Rico | 6 | 54 | 109 |

[Headline table](headlines.csv) · [All scores](fit.csv) · [All subgroup comparisons](benchmarks.csv)

**The data distinguish two summaries much better than they distinguish the precise geography.** All 4,463 available state/DC subgroup points matched. The full reporting pool missed one confidence limit by one displayed tenth. The estimate was within 0.0004 point of a rounding boundary. The no-Virgin-Islands alternative matches all limits, but this does not identify the publisher’s procedure. A jurisdiction missing from a survey cannot distinguish those constructions that year.

## What changes for an analyst?

Hold each published national subgroup value fixed and ask whether it exceeds the published headline. Repeat against the pooled overall estimate rounded to the same precision. **Eight of 90 comparisons changed**. One was tied on the headline. Five were more than 0.1 point from both thresholds. All eight involved the Male category, across high self-rated health, avoided care due to cost and chronic kidney disease. The same eight changed when we excluded territories from the pooled calculation, recalculated both group and total on the states-plus-DC frame, or used unrounded pooled comparisons. These are descriptive checks against a hypothetical rule. There is no evidence of changed rankings, program decisions or statistically significant disparities from this exercise.

The [published count example](../brfss_pairs/README.md) makes the distinction concrete. An analyst multiplying the reported 10.1% by the full valid survey weight for avoided care in 2022 gets **26.62 million**. The report gives nearly **29.3 million**. The sum of event weights is 29.28 million. There is no need to infer that either published number is wrong. The two quantities answer different questions.

**Recommended reporting.** Label the state median, reporting jurisdictions, respondent-weighted overall value and count denominator explicitly. Match the subgroup and overall frame for population comparisons. For changes over time, also show the [same-jurisdiction sensitivity](../brfss_mask/README.md).

## What was known and what we tested

The [2021 Annual methodology, p. 103](https://assets.americashealthrankings.org/americashealthrankings-2021annualreport.pdf#page=105) already describes the median of state and DC values for BRFSS measures in its scoring discussion. An [earlier study of national weighting](https://doi.org/10.1186/s12874-016-0255-7) compares multiple approaches. The [source review](../brfss_prior/README.md) distinguishes scoring, displayed estimates and comparison rules. The contribution here is testing separate summary rules on the same national rows and quantifying the consequences for benchmark and count interpretation. No priority or misreporting claim is made.

* [Nine-measure test](../brfss_holdout/README.md). The printed files and an initial obesity reconstruction had been reviewed before the nine survey measures were calculated. This was an internal test of generalization across items. A [separately coded replay](../brfss_qa/README.md) checks the later three years on the same source data.
* [Earlier reports](../brfss_earlier/README.md). Predictions were saved before inspecting the earlier reports. The 2021 report lacked a comparable file. Only two of six available subgroup points from the narrative matched full pooling. All six matched states and DC. It stays outside the five-edition CSV comparison.
* [Obesity](../brfss_sex/README.md) motivated the reconstruction and remains outside the nine-measure sample. A benchmark change affected 25 of 294 local comparisons across 16 jurisdictions. [Missing states](../brfss/README.md) are a separate source of differences.
* [Counts](../brfss_denominator/README.md). Two older examples show how rounding can sometimes make competing denominators compatible. The [later report screen](../brfss_counts/README.md) yielded no comparable pair for the selected measures in the materials checked.

## Reproduce

The [offline check](verify.py) requires Python 3.11+ and the sibling folders in this review. It recalculates each row in the combined files. Running combine.py with an optional output directory saves regenerated copies.

~~~sh
python -B verify.py
~~~

The [source replay](replay.py) needs Poppler pdftotext, pandas and NumPy, plus a fresh directory outside the checkout. It uses 15 hash-pinned public inputs totaling 565 MB. Use ordinary unoptimized Python. Tested on Python 3.12.14, pandas 2.2.3 and NumPy 2.3.5. Allow about 2 GB of working memory. The optional fetch reads public files only. Remove --fetch to require a complete local cache. Keep all downloaded sources out of version control.

~~~sh
D="$(mktemp -d)"
python -B replay.py "$D/inputs" "$D/results" --fetch
~~~

It compares 21 data and summary tables, runs six offline suites and stops on changed bytes. The code verifies numerical anchors. Interpreting the scope, wording and completeness of a report still requires reading it. The later three-year [confidence-limit cross-check](../brfss_qa/README.md) has its own optional source commands. See [checks](checks.txt) and the other folders for source manifests. Third-party material retains its original terms.

[Source replay transcript](source_check.txt)
