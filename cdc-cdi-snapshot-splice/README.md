# CDC Chronic Disease Indicators is a snapshot splice, not a yearly panel (Preliminary): each year contains a different set of indicators, so all-rows year averages are confounded by what was loaded

**Status: Preliminary descriptive record. Not peer reviewed. Aggregates only. No raw CDC records redistributed.**

Licenses: code MIT ([LICENSE-MIT](LICENSE-MIT)); text, figure and aggregate results CC BY 4.0 ([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)); CDC source data are U.S. government public-domain (see [DATA_PROVENANCE.md](DATA_PROVENANCE.md)).

## Plain summary

The CDC's U.S. Chronic Disease Indicators (CDI) table looks like one
dataset covering 2015–2023, so it is tempting to average it by year or
rank states by their average value. That does not work. Each year
contains a different set of indicators ("questions" in the table):
2015–2017 contain only 7 cancer questions, 2019 contains 85 questions
across 18 topics, and 2023 contains 48 questions and no NVSS-source rows (NVSS is also
absent 2015–2018). A change in an all-rows average between years is
confounded by which indicators happened to be loaded that year, in
unknown proportion (no decomposition was run) — it cannot be read as
health getting better or worse.

This is not a CDC error claim. The splice comes from source cycles —
survey modules that run in some years and not others, and reporting
lags — and CDC's own 2024 refresh paper warns readers to "exercise
caution when comparing estimates for the same indicator over time"
([Preventing Chronic Disease 2024](https://www.cdc.gov/PCD/issues/2024/24_0109.htm)).
What CDC documentation does not publish is the per-year
question/topic table below. The fix for users: analyse one indicator
at a time, in one stratum (a population slice, e.g. Overall, or one
race/sex/age group), with one value type — or restrict to a constant
indicator set present in every year you compare.

## Headline numbers (snapshot retrieved 2026-12-30)

Source: [CDC Socrata table `hksd-2xuw`](https://data.cdc.gov/Chronic-Disease-Indicators/U-S-Chronic-Disease-Indicators/hksd-2xuw)
(Socrata is the open-data platform behind data.cdc.gov) — 398,793
rows, 108 distinct questions, 19 topics, 55 locations (including a US
aggregate "location" with 7,479 rows, so summing over locations
double-counts the nation). Full aggregates:
[results/results.json](results/results.json);
per-year table: [results/table1_by_year.csv](results/table1_by_year.csv).

| YearStart | Questions | Topics | Rows | Missing value |
|---|---:|---:|---:|---:|
| 2015 | 7 | 1 (cancer only) | 7,824 | 16.4% |
| 2016 | 7 | 1 | 7,824 | 16.1% |
| 2017 | 7 | 1 | 7,824 | 16.0% |
| 2018 | 5 | 4 | 2,733 | 26.5% |
| 2019 | 85 | 18 | 88,639 | 33.5% |
| 2020 | 65 | 18 | 69,810 | 31.4% |
| 2021 | 85 | 18 | 87,769 | 33.0% |
| 2022 | 66 | 18 | 72,487 | 31.4% |
| 2023 | 48 | 14 | 53,883 | 35.1% |

![Bar chart of distinct questions per YearStart in the CDC Chronic
Disease Indicators table (snapshot retrieved 2026-12-30): 2015: 7,
2016: 7, 2017: 7, 2018: 5, 2019: 85, 2020: 65, 2021: 85, 2022: 66,
2023: 48. The indicator set changes sharply between years, so
all-rows averages by year are confounded by which indicators were
loaded, not a health-change estimate.](figures/fig1_questions_by_year.png)

*Figure 1 (Preliminary). Distinct questions per year. Alt text:
[figures/fig1_alt.txt](figures/fig1_alt.txt). Data:
[results/table1_by_year.csv](results/table1_by_year.csv).*

- 2015–2017 rows come exclusively from the source labelled
  "US Cancer DVT" (7,824 rows each year). Separately, 23,472 rows
  (5.9% of the table) span 5 years (YearEnd − YearStart = 4) — the
  same count as 3 × 7,824, though set identity was inferred from
  equal counts, not a span-by-year cross-tab — so grouping by
  YearStart alone can misplace multi-year rows in a single year.
- 2023 sources are only BRFSS (Behavioral Risk Factor Surveillance
  System; 36 questions), YRBSS (Youth Risk Behavior Surveillance
  System; 11 questions) and ANRF (source label as in the table;
  1 question). Mortality rows from NVSS (National Vital Statistics
  System) in 2023 = 0; NVSS is present 2019–2022. Per-source detail:
  [results/table2_source_by_year.csv](results/table2_source_by_year.csv).
- Stratification: the OVERALL stratum is only 38,391 of 398,793 rows
  (9.6%); RACE strata are 61.1%. Averaging all rows therefore weights
  population subgroups, not people. Detail:
  [results/table3_stratification.csv](results/table3_stratification.csv).
- Crude and age-adjusted value types coexist (12 value-type IDs,
  e.g. crude prevalence, age-adjusted prevalence, counts, rates,
  means, medians), so a raw average also mixes units. Detail:
  [results/table4_value_types.csv](results/table4_value_types.csv).
- Missing values (16–35% by year; missing = null `DataValue`) are
  not zeros; dropping or zero-filling them silently changes any
  average. Why values are missing was not audited here.

## Do public re-uses fall into the trap?

Uptake census, 9 public re-uses with stated methods found by web
search on 2026-12-30 (convenience sample, not a systematic census;
unstated methods were coded uncodable, not misuse; full list with
URLs in [results/table5_uptake_census.csv](results/table5_uptake_census.csv)):

- 3 of 9 (33%) pool naively: all-rows/year averages or
  cross-indicator `AVERAGE(DataValue)` trends and state rankings
  over changing indicator sets, strata and units.
- 6 of 9 restrict correctly to a single indicator, year or topic —
  the use this record recommends. Peer-reviewed use in the census
  restricts; naive pooling was found in student/portfolio exploratory
  analyses, so 33% is a share of codable examples found, not a
  population prevalence.

Naive pooling is demonstrated, not hypothetical; most careful users
already restrict to one indicator. Census honesty: the naive
examples used older CDI extracts/vintages (including `g4ie-h725`),
not necessarily the current 398,793-row snapshot, and 2 of the 3
naive items partially acknowledge mixing; one restrict item (a
Kaggle kernel) has no recorded URL — dropping it would make the
naive share 3/8 (37.5%) instead of 3/9. No prior public per-year
question/topic census of this table was found in searches on
2026-12-30; that is a search result, not a priority claim.

## Data and methods

Aggregate-only queries against the live Socrata table on 2026-12-30
([code/reproduce.py](code/reproduce.py)); no raw rows were
downloaded. The dataset's changelog shows a data update on
2026-06-04; years covered are 2015–2023. Counts in CDC's own
descriptions conflict and are not reconciled here — the dataset description says
"115 indicators", the 2024 refresh paper says 113 measures / 21
topics, while the table itself contains 108 questions / 19 topics —
so do not quote any one of these as "the" panel size. Older CDI
extracts (e.g. `g4ie-h725`, a Kaggle 2001–2021 extract) have
different indicator universes again. See
[DATA_PROVENANCE.md](DATA_PROVENANCE.md).

## Files

- [results/results.json](results/results.json) — all aggregates.
- [results/table1_by_year.csv](results/table1_by_year.csv) — questions,
  topics, locations, rows, missing values by year.
- [results/table2_source_by_year.csv](results/table2_source_by_year.csv)
  — questions and rows by source and year.
- [results/table3_stratification.csv](results/table3_stratification.csv),
  [results/table4_value_types.csv](results/table4_value_types.csv).
- [results/table5_uptake_census.csv](results/table5_uptake_census.csv)
  — coded re-uses with URLs.
- [figures/fig1_questions_by_year.png](figures/fig1_questions_by_year.png)
  + [figures/fig1_alt.txt](figures/fig1_alt.txt).
- [code/reproduce.py](code/reproduce.py),
  [code/02_make_figure.py](code/02_make_figure.py),
  [reproduce.sh](reproduce.sh), [DATA_PROVENANCE.md](DATA_PROVENANCE.md),
  licenses.

## Reproduce

```
bash reproduce.sh
```

One command; aggregate Socrata queries only, no raw rows downloaded.
It prints JSON to compare with
[results/results.json](results/results.json) and regenerates the
figure. CDC refreshes the table, so a later run may differ from the
2026-12-30 snapshot above.

## Caveats

- Descriptive use-gate for the current Socrata snapshot only
  (retrieved 2026-12-30). It says nothing about whether any single
  indicator's values are correct.
- Source cycles (BRFSS modules, YRBSS odd years, cancer-registry lag,
  NVSS lag) explain the splice; this is a composition warning for
  reusers, not a claim that CDC miscounts anything.
- Indicator counts conflict across CDC descriptions (unresolved, non-comparable)
  (115 / 113 / 108; 21 vs 19 topics). The table above counts what is
  actually in `hksd-2xuw` on the retrieval date.
- Uptake coding is limited to publicly stated methods; "uncodable"
  means exactly that, not an accusation, and the census skews to
  search-visible exploratory work.

## AI disclosure

This record was produced with AI assistance (Muse, Meta) under human
direction: aggregate queries, uptake census, figure and text were
AI-generated and checked against the aggregate outputs in
[results/](results/). No outreach, contact, or spend was involved.
Verify headline numbers via `bash reproduce.sh` before citing.
Preliminary — not peer reviewed; do not cite as settled.
