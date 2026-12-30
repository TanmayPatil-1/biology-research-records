# Data provenance and licenses

## Source (retrieved 2026-12-30)

- U.S. Centers for Disease Control and Prevention (CDC), U.S. Chronic
  Disease Indicators, Socrata table `hksd-2xuw`:
  https://data.cdc.gov/Chronic-Disease-Indicators/U-S-Chronic-Disease-Indicators/hksd-2xuw
  - Aggregate queries only (Socrata SoQL `count`/`count(distinct)`);
    no raw rows downloaded or redistributed.
  - Snapshot: 398,793 rows, years 2015-2023; dataset changelog data
    update 2026-06-04. CDC refreshes the table, so later runs may
    differ.
  - Dataset description says "115 indicators"; CDC refresh paper
    (Prev Chronic Dis 2024, https://www.cdc.gov/PCD/issues/2024/24_0109.htm)
    says 113 measures / 21 topics; the table itself contains 108
    questions / 19 topics. Counts conflict across descriptions and are not reconciled here.
- Uptake census sources are listed with URLs in
  `results/table5_uptake_census.csv` (accessed 2026-12-30).

## License / terms

CDC data are U.S. federal government works in the public domain.
Attribution: U.S. Centers for Disease Control and Prevention,
U.S. Chronic Disease Indicators (data.cdc.gov, table `hksd-2xuw`).

This package redistributes only aggregate statistics derived from
the above, plus original code and text. No row-level records are
included. Code is MIT (`LICENSE-MIT`); text, figure, and derived
aggregate tables are CC BY 4.0 (`LICENSE-CC-BY-4.0`).

## Processing provenance

`code/reproduce.py` issues eight aggregate Socrata queries (by year,
totals, year span, stratification, source by year, US rows, value
types, 2023 NVSS rows) and prints JSON; `results/results.json` is
that output for the 2026-12-30 snapshot. Tables in `results/` are
mechanical reshapes of those aggregates (missing-value percentages
are missing rows / rows, one decimal). Figure 1 plots questions per
year from the same aggregates (`code/02_make_figure.py`).
