# Scope and reproducibility

The linked Annual reports supply official “Report Data (All States)” files. The [source manifest](sources.csv) records the exact URLs and byte hashes. The 2025 release uses the filename ending in `_12.12.csv`. Source downloads remain with their publishers.

## Coding choices

Read each file as Windows-1252. Select rows with “Behavioral Risk Factor Surveillance System” in Source and a single Data Year(s) equal to report year minus one. Use headline labels without the literal substring space followed by hyphen. This retains E-Cigarette Use and omits a 2025 subgroup label with no space after its hyphen. The screen is a reproducible naming rule across the CSV, broader than the set of measures weighted for rankings. Names and included measures change between editions.

Take national values from `ALL`. For comparison take nonmissing state values including DC, keeping zero and excluding blank and NULL. Each jurisdiction has one vote. Compare the middle value, or midpoint for even counts, with ALL after decimal half-up rounding to tenths. Use the same rounding for a median excluding DC and a mean including DC. This convention tests a reconstruction using numbers already rounded for display. An exact match does not identify the procedure. In particular, the study does not show that subgroup values pool individual records.

For each headline with both ` - Female` and ` - Male` national rows, compare each subgroup to its own available-jurisdiction median. Preserve AHR's printed category names. The [gender methods](https://www.americashealthrankings.org/publications/reports/2026-annual-report/appendix-methodology) describe limitations in how gender and sex are recorded. The subgroup labels alone do not prove exhaustive membership or equal denominator policies.

A nonnegative weighted average of two group proportions must lie between them if the groups partition the same denominator using the same weights. The distance outside this range can increase by up to 0.1 point when the headline and both subgroups round separately to one decimal. Count only distances strictly above 0.1. The local comparison repeats this calculation wherever all three values are present. The 2026 Annual male COPD value for DC is missing. We do not infer sampling uncertainty from rounding distances. AHR’s [FAQ](https://www.americashealthrankings.org/faq) describes complex-survey analyses in Stata. Its scoring rules and prior-year substitutions for missing state scores are distinct from reported prevalence. We use no `Score` or `Rank` values.

A paired comparison addresses differences in the measure lists. All 71 headline values with two subgroup counterparts match their state-plus-DC medians under the display rule. Even allowing up to 0.1 point between a subgroup's ALL value and its unrounded median of displayed state/DC values, only 22 of 142 subgroup entries qualify. Neither national confidence-limit field is populated on any of the 71 headlines. Both fields are present on all 142 subgroup rows. This metadata difference is a clue about interpretation, insufficient to identify any underlying survey estimator.

We explored 2025 and 2026 Annual first. All three [directional predictions](PLAN.md) for 2024 Annual passed. The sole 2024 Annual headline beyond the 0.1-point threshold was obesity. Repeated use of the same publisher limits generalization. The screening and internal checks used AI assistance.

## Reproduction

With Python 3.10 or later, run `python -B verify.py` here to recount the published comparisons. To reconstruct from the original sources in fresh directories, use the standard library.

```sh
W="$(mktemp -d)"
python -B rebuild.py --inputs "$W/inputs" --out "$W/out" --refresh
cmp screen.csv "$W/out/screen.csv"
cmp obesity.csv "$W/out/obesity.csv"
```

The second command retrieves four inputs, about 44 MB in total. For a local replay, omit `--refresh` and provide those files under the filenames in the manifest. The script rejects changed bytes and existing output files. The [recount](verify.py) checks arithmetic on derived rows. [Source reconstruction](rebuild.py) checks the source files and reproduces the comparisons. Neither script runs the repository’s respondent-level BRFSS program.
