# When a national percentage and a national count use different denominators

**31 December 2026 · Report reconstruction · Exploratory · AI-assisted**

[America’s Health Rankings, 2023 Annual Report, PDF page 24](https://assets.americashealthrankings.org/ahr_2023annual_comprehensivereport_final2-web.pdf#page=24) reports that 10.1% of adults avoided needed care because of cost in 2022. It also reports nearly 29.3 million adults. **The two values can be reproduced separately. They cannot be converted into one another on any tested survey denominator.**

The state and DC median is 10.1%. Summing survey weights for people who reported avoiding care gives 29.284 million across all reporting jurisdictions. Dividing this sum by the 263.542 million valid-response weight gives **11.112%**. Applying 10.1% to the same weight gives **26.618 million**, 2.682 million below the printed count. This gap describes what happens if a reader multiplies two incompatible quantities. It is not a count of overlooked people.

## All six pairs found in scope

The original [nine single-item measures](../brfss_holdout/PLAN.md) plus obesity were eligible. We checked all explicit national percentage-and-adult-count pairs we located in the [2022 and 2023 Annual reports](reports.csv), including approximations. All six were in the latter report and referred to 2022. Here the survey pool uses the 50 states, DC, Guam, Puerto Rico and the U.S. Virgin Islands.

| Measure and PDF page | Printed rate | Printed millions | Pooled rate | Weighted positive responses, millions | Printed rate × valid weight, millions |
|---|---:|---:|---:|---:|---:|
| [Arthritis, 8–9](https://assets.americashealthrankings.org/ahr_2023annual_comprehensivereport_final2-web.pdf#page=8) | 27.7% | 70.0 | 26.64% | 70.028 | 72.823 |
| Chronic kidney disease, 9 | 3.5% | 9.7 | 3.70% | 9.753 | 9.226 |
| Chronic obstructive pulmonary disease, 9 | 6.8% | 17.8 | 6.76% | 17.808 | 17.903 |
| Depression, 9 | 21.7% | 54.2 | 20.64% | 54.209 | 57.005 |
| [Frequent mental distress, 16](https://assets.americashealthrankings.org/ahr_2023annual_comprehensivereport_final2-web.pdf#page=16) | 15.9% | 40.7 | 15.75% | 40.700 | 41.087 |
| [Avoided care due to cost, 24](https://assets.americashealthrankings.org/ahr_2023annual_comprehensivereport_final2-web.pdf#page=24) | 10.1% | 29.3 | 11.11% | 29.284 | 26.618 |

The six percentages match the [median of printed state and DC rates](../brfss_earlier/outcomes.csv). Five weighted counts round to the published count. The kidney disease estimate rounds to 9.8 million. Removing Guam brings that count to 9.748 million and all six into agreement. Other geographic rules fit fewer counts. This sensitivity is a diagnostic. It cannot establish which jurisdiction set was used.

## Could rounding explain the difference?

A rate *p* to one decimal percent and a count *c* to one decimal million can share a denominator within the conservative interval

~~~text
100 × (c − 0.05) / (p + 0.05)  through  100 × (c + 0.05) / (p − 0.05)
~~~

For avoided care the interval is **288.18–292.04 million**. Even allowing ±0.5 million on the count, it starts at **283.74 million**. All respondents in the survey have total weight 264.79 million. The [July 2022 Census reference](../brfss_fixed/METHODS.md) contains 260.61 million adult residents in the states and DC. The Census population and the survey population differ. Including survey nonrespondents to the item or changing the tested geography cannot account for this gap.

Under the display convention, the valid-response weight in the full survey pool fits the COPD pair. Under the wider convention, mental distress and kidney disease also fit. **Arthritis, depression and avoided care remain incompatible across all seven tested frames**, even with the wider allowance. These are arithmetic sensitivity intervals. They have no sampling-probability interpretation, and the word “nearly” has no fixed mathematical tolerance.

## Interpretation and checks

Show the median if the question is about a typical jurisdiction. For a national count, publish the geography, valid denominator and a weighted rate that readers can multiply by it. A median can appear alongside a count if both are labeled. We cannot infer data errors, use of any particular formula or actual harm. The [2021 example](../brfss_denominator/README.md) has its own scope. A [search of later materials](../brfss_counts/README.md) found no comparable in-scope pair.

See the [post hoc scope](PLAN.md), [printed anchors](figures.csv), [candidate pages](locator.csv), [survey aggregates](frames.csv), [42 comparisons](comparison.csv), [controls](summary.csv) and [checks](checks.txt). The locator is a broad text search for million or thousand markers. We reviewed the context on its 15 pages. It can miss image-only text. Page anchors are PDF pages. In two-column text, adjacent words in the plain-text extraction can be misleading.

Run the [combined replay](../brfss_benchmarks/README.md) or use the commands below. RAW contains 2022.zip and sc-est2024-alldata6.csv. REPORTS contains r2022.pdf and r2023.pdf. The verification reads stored values. For a new source run, compare the fresh frames before rebuilding the other tables from the verified saved frames.

~~~sh
python -B verify.py
python -B read.py "$RAW" "$REPORTS" "$OUT"
cmp frames.csv "$OUT/frames.csv"
cmp locator.csv "$OUT/locator.csv"
python -B audit.py "$OUT"
cmp comparison.csv "$OUT/comparison.csv"
cmp summary.csv "$OUT/summary.csv"
~~~
