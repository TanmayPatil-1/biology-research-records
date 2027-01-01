# PLACES software and benchmark review

**31 December 2026 · Preliminary · AI-assisted**

These checks grew out of the [county uninsured-rate analysis](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/places-access2-county-crude). They answer different questions. Both use public, aggregate estimates.

## For software maintainers

[Eight evaluation cases for choosing a rate](evaluation/README.md) show why a correct number can come from the wrong source. One county’s age-adjusted rate and one village’s crude rate both equal 5.8%. The cases include two CSV formats, the expected source fields and offline tests.

[Reproduce the median and county identification checks](summary/README.md). A public prototype returns an observed tract in place of a midpoint. Two tracts with uninsured rates of 14.9% and 33.1% yielded a median of 14.9%. In a local test the fix returned 24.0% and preserved both middle observations.

In 2025, the median field differed from the midpoint in **1,229 of 2,725** returned county-name summaries. A separate geographic issue pooled 217 Baltimore County tracts with 198 Baltimore city tracts. The two proposed changes are independent. Both together passed 68 tests. [Replay the combined tool](qa/README.md) with archived public rows.

[Median patch](summary/median.patch) · [Geography patch](summary/county_fips.patch) · [Test instructions](summary/REPRODUCE.md)

## For public health analysts

[Read the geographic extension](replication/README.md). When county and place represent the same area, using one or the other as a benchmark can change a neighborhood comparison. The two benchmarks yielded different flags for 179 of 1,087 matched tracts in 2024 and 44 in 2025. The proposed software changes do not resolve these underlying product differences.

## Scope

The GSA-TTS project describes itself as a proof of concept. No agency endorsement, upstream adoption, clinical use or harm is established. No patient records are included. Both the analysis and its computational checks used AI assistance. Independent human review is pending. Original code and notes follow the repository licenses. Patch context from GSA-TTS is covered by the [upstream MIT license](summary/LICENSE.upstream). Public data and third-party sources retain their own terms.
