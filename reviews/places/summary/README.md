# When a median has no location

**A reproducible software check of GSA-TTS’s CDC PLACES prototype**  
31 December 2026 · Preliminary · AI-assisted · No upstream submission or maintainer review

A county can have two tracts and a median that belongs to neither. In the [prototype](https://github.com/GSA-TTS/cdc-places-mcp-server/tree/047efc1c7b2514b56045a6e056d69cc5d55d14b8), a live local call for Stewart County, Georgia, reported **14.9%** as the median of **14.9% and 33.1%**. The midpoint is **24.0%**. The proposed patch returns 24.0%, leaves the location empty and shows the two middle observations.

The measure is the modeled percentage of adults aged 18–64 without current health insurance (ACCESS2, crude). This summary weights each tract equally. It describes the distribution of tract estimates. Estimating county prevalence requires a different calculation.

## How to see the issue

Call `area_summary_stats` with this input. The survey year 2023 selects the 2025 release.

```json
{"geo_scope":"tracts_in_county","state_code":"GA","county":"Stewart","year":"2023","measureid":"ACCESS2","datavaluetypeid":"CrdPrv"}
```

Compare [five actual local FastMCP calls](results/direct_before.json) with [the same calls after the patch](results/direct_after.json). The server fetched public CDC data. Examples were chosen after seeing the national results to exercise specific behaviors. They are illustrative.

| Area | Release | Tracts | Original median field | Patched |
|---|---:|---:|---:|---:|
| Stewart, GA | 2025 | 2 | 14.9% | 24.0% |
| Live Oak, TX | 2025 | 4 | 29.8% | 23.95% |
| Presidio, TX | 2023 | 2 | 54.5% | 42.1% |
| Howard, MD | 2025 | 59 | 5.1% | 5.1% |
| Aleutians East, AK | 2025 | 1 | Python 3.12 error | 15.9% |

[compute_summary_stats](https://github.com/GSA-TTS/cdc-places-mcp-server/blob/047efc1c7b2514b56045a6e056d69cc5d55d14b8/src/places/utils.py#L125-L159) calculates the usual median, finds the observation nearest to it and returns that observation's value and location. That is a defensible way to choose a **representative observation** if explicitly labeled. It changes the [documented median](https://github.com/GSA-TTS/cdc-places-mcp-server/blob/047efc1c7b2514b56045a6e056d69cc5d55d14b8/README.md#L33-L43) whenever the two central values differ. The gap equals half their distance and is independent of tie breaking. An odd sample or an equal middle pair preserves the conventional median.

## How often does it matter?

We passed all available tract groups for one measure through the pinned Python function. A group is one state, county short name and release. Python 3.12.14 matches the project's selected minor version. The denominator for differences is the number of summaries returned. Singleton errors are separate. These are offline function evaluations using downloaded public rows. The five integration examples above tested the full tool.

| Release | Groups | Singleton errors | Returned | Different median | Gap ≥0.5 pp | Gap ≥1 pp | Largest gap |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2020 | 3,142 | 239 | 2,903 | 1,335 | 476 | 228 | 9.75 pp |
| 2021 | 3,121 | 239 | 2,882 | 1,327 | 496 | 250 | 10.70 pp |
| 2022 | 3,142 | 239 | 2,903 | 1,349 | 464 | 226 | 10.15 pp |
| 2023 | 3,075 | 239 | 2,836 | 1,295 | 441 | 213 | 12.40 pp |
| 2024 | 3,137 | 227 | 2,910 | 1,325 | 401 | 186 | 10.65 pp |
| 2025 | 2,950 | 225 | 2,725 | 1,229 | 392 | 192 | 9.10 pp |
| **All releases** | **18,567** | **1,408** | **17,159** | **7,860** | **2,670** | **1,295** | **12.40 pp** |

A percentage point is abbreviated pp. Each release can repeat earlier areas. No independence is assumed. In 2025, 983 of the 1,229 differing medians had more than two tracts. Of 1,230 groups with at least ten tracts, 54 differed by at least half a point. These cutoffs describe magnitude and have no clinical interpretation. See the [2025 area table](results/by_name_2025.csv) and [all-release frequency table](results/gaps.csv).

A separate SQL window calculation agreed with all 18,567 patched midpoints. The test also covered county-code groups, county summaries within each state and place summaries within each state. These overlap and should never be added to the main denominator. See [original](results/overall_before.csv), [patched](results/overall_after.csv) and [SQL](results/sql.csv) tables.

## Two corrections that can be reviewed separately

1. [Median and small samples](median.patch). Return the midpoint and both middle observations when necessary. Preserve the original location for an observed median. [Python's quantiles](https://docs.python.org/3/library/statistics.html#statistics.quantiles) raises on a single value before 3.13. With two distinct values the default exclusive quartiles can fall outside the sample. The patch explicitly uses the sample endpoints for Q1 and Q3 when n is one or two. This quartile convention is a design choice. For larger groups the convention is unchanged. Callers formatting a location must tolerate null for an interpolated median.
2. [Geographic identification](county_fips.patch). In both 2024 and 2025, six state and county names each cover two county codes. Baltimore, St. Louis, Fairfax, Franklin, Richmond and Roanoke account for 1,173 tracts per release. For example, the 2025 [pooled Baltimore](results/pooled.csv) mean is 9.52% over 415 tracts. The [separate means](results/disambiguated.csv) are 8.22% over 217 county tracts and 10.96% over 198 independent-city tracts. The patch requests a code for ambiguous names, validates the selected code, and preserves identifiers in raw responses where supported. With all tracts grouped by county code, 1,234 of 2,731 returned 2025 medians still differed. The two issues are separable. Retaining identifiers in raw responses does not make every point attribution in a state summary unique, particularly when multiple places share a name.

The [upstream project](https://github.com/GSA-TTS/cdc-places-mcp-server) describes itself as a proof of concept. We found no overlapping fix in the 42 public issue and pull request entries checked on 31 December 2026. The branch named loc-param-fix was behind main with no unmerged commits. This search cannot establish priority. There is no evidence here of a production decision, patient impact, or an error in CDC’s underlying model. The patch is a local proposal. The repository’s [original analysis](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/places-access2-county-crude) motivated this separate software check.

[Methods and replay](REPRODUCE.md) · [Analysis plan](protocol.md) · [Source receipts](sources.csv) · [Upstream license](LICENSE.upstream)
