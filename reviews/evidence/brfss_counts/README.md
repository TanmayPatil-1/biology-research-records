# Did the Annual reports pair these percentages with national adult counts?

**No qualifying pair found in the materials screened.** On 31 December 2026 we checked the [nine BRFSS measures](../brfss_holdout/PLAN.md) plus obesity for survey years 2023–25. We required a U.S. adult count and prevalence explicitly linked to the same measure and survey year. Under the [plan](PLAN.md), the audit stopped before any denominator comparison. These materials yield no test of a population-count method.

| Annual edition | Material screened | Pages | Pages with possible counts | Also mentioning a target measure |
|---|---|---:|---:|---:|
| [2024](https://www.americashealthrankings.org/publications/reports/2024-annual-report) | U.S. summary and seven linked features | 27 | 3 | 2 |
| [2025](https://www.americashealthrankings.org/publications/reports/2025-annual-report) | Comprehensive report and executive brief | 73 | 13 | 4 |
| [2026](https://www.americashealthrankings.org/publications/reports/2026-annual-report) | Comprehensive report and executive brief | 67 | 6 | 1 |

## Examples checked in context

* **Avoided care due to cost.** The [2025 report](https://assets.americashealthrankings.org/ahr_2025annual_comprehensivereport_final-web.pdf#page=23) gives 10.6% in 2023 and 11.5% in 2024. The [2026 report](https://assets.americashealthrankings.org/ahr_2026annual_comprehensivereport_final2_web.pdf#page=23) gives 11.5% in 2024 and 11.8% in 2025. Both sections are PDF page 23, printed page 21. Neither gives the number of adults avoiding care. The nearly 27.5 million people on 2025 PDF page 25 were uninsured.
* **Obesity.** The 2024 edition links an [August 4, 2025 feature](https://assets.americashealthrankings.org/understanding-obesity-and-diabetes-trends-across-the-us.pdf#page=2) reporting 34.3% in 2023 on PDF page 2. The 38.1 million adults on page 3 refer to diabetes.
* **Mental health.** The [April 29, 2025 feature](https://assets.americashealthrankings.org/ahr-news-article-mental-health-challenges-reached-unprecedented-highs-even-as-more-help-becomes-available.pdf#page=1) reports 22.0% depression and 15.4% frequent mental distress for 2023. Its approximately 1.2 million on page 2 counts mental health providers in 2024.

The methods sections (2025 PDF pages 53–57 and 2026 pages 50–54) discuss ranking, reporting and demographic comparisons. We found no explicit conversion rule for these candidate counts. The 2024 landing page provided summaries and features, so coverage differs by edition. The screen excludes state profiles, other editions and unlinked material.

## Verification and limits

This AI-assisted screen combined raw and layout text searches with contextual review. We also checked rendered pages for ambiguous callouts and used supplemental OCR on 110 pages. Graphics, unusual phrasing or extraction problems could hide a count. This is a scoped negative finding.

[Source pins](sources.csv) · [Page index](pages.csv) · [22 page-level exclusions](exclusions.csv) · [Checks](checks.txt)

Run `python -B verify.py` offline. To repeat the PDF search, save the official files locally under their manifest names, then use `python -B scan.py --inputs "$INPUTS" --out "$OUT/pages.csv"` and compare against the saved index. The extraction used Poppler pdftotext 25.03.0. The marker counts can overlap and depend on text layout. The verifier checks the recorded dispositions. Assessing them requires reading the originals.
