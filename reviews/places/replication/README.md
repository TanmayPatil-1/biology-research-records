# Same geography, different local benchmarks

**Exploratory geographic extension · 31 December 2026 · AI-assisted**

If a local report flags every tract above its own area's uninsured rate, does the choice of county or place table matter? In 19 additional areas represented by the same 1,087 published tract IDs, changing only that benchmark changed **179 tract classifications in the 2024 release and 44 in 2025**. The contrast persisted outside the original independent-city sample. It does not identify the better estimate. The comparison rule is hypothetical.

## Design

[CDC PLACES](https://www.cdc.gov/places/measure-definitions/prevention.html) reports current lack of health insurance for adults aged 18–64 as ACCESS2. Use crude prevalence throughout. The release year and survey year differ by two for this measure. The [original record](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/places-access2-county-crude) concerned county crude versus age-adjusted estimates. This analysis looks at two geographic products instead. A separate software review concerns [reported summary statistics](../summary/README.md).

The [extension plan](design.md) was recorded after the independent-city result was known and before extracting the additional paired outcomes. No public registration or blinding is claimed. Use one-to-one matches on state and exact land and water areas in three [Census gazetteers](https://www.census.gov/geographies/reference-files/time-series/geo/gazetteer-files.html), for 2020, 2022 and 2023. The same 63 county and place pairs passed each year. For all 63, sets of assigned [2020 Census blocks](https://www2.census.gov/geo/docs/maps-data/data/baf2020/) matched exactly, covering 135,137 blocks. These checks cannot guarantee constant boundaries, matching populations or identical statistical inputs.

Separate the 41 independent cities of class C7 from 22 additional matches. Cataño, Puerto Rico, had no matched estimates in either release. Fayette County, Kentucky, and Philadelphia County, Pennsylvania, were represented only in 2024. The 19 additional complete pairs cover eight states and DC. The [crosswalk](geography.csv), [missingness table](tables/missing.csv) and [area rates](areas.csv) preserve every candidate.

## What changes

Compare **tract estimate > county rate** with **tract estimate > place rate** on the same published tract, without population weighting. A tie is never an exceedance. The interval diagnostic compares the tract lower limit with each benchmark's upper limit. The margin diagnostic requires the tract estimate to be more than 0.1 percentage point from both thresholds. It excludes ties and borderline changes.

| Cohort | Release | Tracts | County only | Place only | Total changed | Interval changed | Margin changed |
|---|---:|---:|---:|---:|---:|---:|---:|
| Extension | 2024 | 1,087 | 172 | 7 | 179 (16.47%) | 180 | 151 |
| Extension | 2025 | 1,087 | 36 | 8 | 44 (4.05%) | 29 | 10 |
| Original | 2024 | 1,026 | 257 | 0 | 257 (25.05%) | 231 | 223 |
| Original | 2025 | 1,026 | 29 | 4 | 33 (3.22%) | 38 | 8 |

- In the extension the county rate was lower in 18 of 19 pairs in 2024 and 8 of 19 in 2025. The median county minus place gap moved from −2.5 to +0.2 percentage points. The median within-area change share was 33.3% versus 2.9%. Small areas can have a single tract.
- Thirteen of 19 areas had a higher change share in 2024. Three tied. Denver, Chattahoochee and Deer Lodge went the other way. Omitting San Francisco left 120 versus 35 changes in 846 tracts. Leaving out each state or DC in turn left a 10.05–14.83 point contrast. Including both 2024-only areas gives 286 changes among 1,558 tracts that year.
- In the extension, only five 2024 tracts and zero 2025 tracts changed under both the point and interval rules. The two rules flag different situations. The interval comparison is descriptive and cannot serve as a test of significance. Tract flags cannot be converted into patient counts.

[Complete results](tables/overall.csv) · [Individual areas](tables/by_area.csv) · [Paired results](tables/matched.csv) · [Leave-out checks](tables/leave_out.csv)

## Is either benchmark more credible?

Compare both to [Census SAHIE](https://www.census.gov/programs-surveys/sahie.html), all incomes, age 18–64, for the same county and source year. Give every area equal weight. In the 2024 extension the place rate was closer in 13 of 19 pairs, including 10 whose ordering held throughout the reported SAHIE margin of error. Mean absolute distances were 3.94 points for place and 5.32 for county. In 2025, county was closer in 11, place in seven and one tied. Mean absolute distances were both 2.99. See [all signed differences, margins and sensitivities](tables/external.csv), including the original 41. SAHIE is a separate model with different population, timing and estimation choices. No gold standard or independent sampling is assumed.

## Specificity checks

These [additional checks](controls_plan.md) followed the main result. ACCESS2 had the largest change count among 32 measures with complete coverage in 2024. It ranked 20th in 2025. The drop of 135 was second to COPD's 141. Measures vary in their target groups and survey years. The geographic sensitivity extends beyond insurance. Across earlier published tracts for the same 19 numeric county/place pairs, 59 of 938 changed in 2021, 23 in 2022 and 42 in 2023. The tract frame changed in 2024. This history cannot isolate a mechanism.

[Rankings](secondary/controls.csv) · [Changes](secondary/control_changes.csv) · [History](secondary/history.csv)

**Practical use.** Record the release, underlying year, geographic level, geographic identifier and benchmark definition when reporting neighborhood comparisons. [CDC methods](https://www.cdc.gov/places/methodology/index.html) describe different population inputs by level. The [CDC FAQ](https://www.cdc.gov/places/faqs/index.html) cautions against point comparisons alone. There is no evidence here of actual resource allocation, a coding error at CDC or a change in clinical outcomes.

## Recompute

Run from this directory with Python 3.11 or newer. The first command uses the included aggregates and reconstructs all six primary tables. The remaining commands are an optional public-data refresh. Use new output directories. The history check uses the sibling summary review's projections of the same CDC products.

```sh
python verify.py
set -eu
M="$(mktemp -d)"
python geos.py --cache "$M/cache" --out "$M/out"
python inputs.py --cache "$M/cache" --geography "$M/out/geography.csv" --out "$M/out"
python analyse.py --src "$M/out" --out "$M/out/tables"
python crosscheck.py --cache "$M/cache" --src "$M/out" --out "$M/out"
python ../summary/obtain.py --cache "$M/history" --out "$M/source"
python controls.py --cache "$M/cache" --historical "$M/history" --out "$M/out/secondary"
for tab in tables/*.csv secondary/*.csv; do diff "$tab" "$M/out/$tab"; done
```

The secondary script uses the included crosswalk and tract roster to hold the cohort fixed. Six separate [GIS files](gis_sources.csv) matched 14,823 point and bound values across releases. Integer-tenths sorted counts agreed with the decimal comparisons. Both formats derive from the same CDC estimates. [Geographic sources](geo_sources.csv), [PLACES and SAHIE](source_files.csv), [GIS agreement](gis_results.csv), [historical sources](secondary/history_sources.csv) and [control sources](secondary/control_sources.csv) include the necessary receipts.
