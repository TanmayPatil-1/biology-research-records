# What remains to test in the BRFSS obesity comparison?

**31 December 2026 · Targeted prior-work check · AI-assisted, preliminary**

**How much does the measured change in adult obesity from 2024 to 2025 depend on which jurisdictions contribute, and does the answer travel across national data products?** This screen found no paper answering that whole question. It cannot establish priority.

## What is already documented

- **Pooling.** [Iachan et al., 2016](https://doi.org/10.1186/s12874-016-0255-7) compared six national weighting strategies with stacked state weights, using 2013 data and an external survey benchmark. The original record cites this paper under its second author, Pierannunzi. [Lombard et al., 2022](https://doi.org/10.1016/j.amepre.2021.11.012) addressed merging states for a variable optional module.
- **Distinct summaries.** [Fallon et al., 2023](https://www.cdc.gov/mmwr/volumes/72/wr/mm7245a1.htm) used pooled BRFSS data from 2017–21 for arthritis among veterans and also reported medians of state estimates. The distinction between summaries is familiar.
- **Missing jurisdictions.** [Xu et al., 2026](https://www.cdc.gov/pcd/issues/2026/25_0214.htm) documented gaps in a 2019–23 cholesterol trend. Their stated sensitivity analysis varied the screening lookback period. [America’s Health Rankings](https://www.americashealthrankings.org/about/methodology/measures-selection-and-changes) expressly warns about effects on national estimates.
- **The 2024–25 episode.** [CDC 2024, p. 2](https://www.cdc.gov/brfss/annual_data/2024/pdf/Compare_2024-508.pdf#page=2) identifies too little data in Tennessee. [CDC 2025, pp. 2–3](https://www.cdc.gov/brfss/annual_data/2025/pdf/Compare_2025-508.pdf#page=2) distinguishes no collection in California and the U.S. Virgin Islands from insufficient data in Mississippi and Nevada. CDC also warns about differences in collection across years.

## The narrower contribution

The [original analysis](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/brfss-missing-state-pooled-trend-artifact) compares survey-weighted estimates over available jurisdictions (+0.38 percentage points) and common jurisdictions (−0.18). The **0.56-point difference between trends** has an approximate [95% interval of 0.37 to 0.74 points](../brfss/age_results/comparisons.csv). Each trend alone remains compatible with zero. This matters because the two estimates reuse many of the same survey observations. Neither comparison recovers the complete U.S. population.

The [CDC tables](../brfss_cdc/README.md) and [AHR checks](../brfss_ahr/README.md) show why naming the statistic matters. AHR's published decline persists when one recalculates medians over common jurisdictions. The useful reporting change is to publish the geographic frame, statistic, paired comparison and missing-state sensitivity alongside the headline. Verify precise publisher rules before attributing any formula. The evidence supports a short methods note on comparability.

[Scope, query receipts and replay](SEARCH.md)
