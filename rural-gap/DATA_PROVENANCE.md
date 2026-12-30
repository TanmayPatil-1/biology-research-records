# Data provenance — rural-gap leveling-down replication (Preliminary)

No raw data are included in this package. One open source file is
re-downloaded by `reproduce.sh` to scratch **outside** the package tree;
only aggregate tables/figures are written in-package. No participant-level,
controlled, or account-gated data are used.

## Source file

- **County Health Rankings & Roadmaps (CHR) 2025 analytic data**, annual
  release file `analytic_data2025_v3.csv` (3,152 counties + state/US
  summary rows, dropped in code):
  https://www.countyhealthrankings.org/sites/default/files/media/document/analytic_data2025_v3.csv
- Downloaded fresh for the independent rerun on 2026-12-30.
  Size 13,085,361 bytes; SHA-256
  `5a129b856489fe6646013d7fcf85397dd576f6d67a65f5db72738a1df29643de`
  (pinned and asserted in `code/analysis.py`; a changed upstream file
  fails loudly rather than silently changing numbers).
- Portal / documentation:
  https://www.countyhealthrankings.org/health-data/methodology-and-sources/data-documentation
  Measure definitions and years:
  https://www.countyhealthrankings.org/sites/default/files/media/document/2025%20Select%20and%20additional%20measures%2C%20data%20sources%20and%20years.pdf
  Premature-death measure page:
  https://www.countyhealthrankings.org/health-data/population-health-and-well-being/length-of-life/life-span/premature-death

## Measures used (CHR labels, race-specific Black / White as published)

Core/supporting, 2025 annual release pooled years per CHR documentation:
Premature Death (YPLL-75 per 100,000, age-adjusted; 2020–2022),
Life Expectancy (2020–2022), Premature Age-Adjusted Mortality
(2020–2022), Preventable Hospital Stays (Medicare-based; see CHR docs).
Underlying deaths largely National Center for Health Statistics
natality/mortality files (via CDC WONDER) with Census Population
Estimates Program denominators. % Rural, population, and race shares are
Census/ACS-derived via CHR. Segregation and race-specific median
household income (full-controls sensitivity only) are CHR/ACS measures.

Exploratory appendix causes (pooled years differ by measure, per CHR
docs; e.g. Child Mortality 2019–2022, Infant Mortality 2016–2022):
Child Mortality, Infant Mortality, Injury Deaths, Suicides, Drug
Overdose Deaths, Homicides, Motor Vehicle Crash Deaths, Firearm
Fatalities, Low Birth Weight, plus Hispanic premature death for the
negative control.

Suppression/flags: CHR suppresses race-specific values for small
sub-populations (Black YPLL present in 1,443/3,152 counties) and flags
values based on small counts as unreliable (flag = 1; 315 Black YPLL
values, 21.8% of those present). Both are quantified in
`results/selection_coverage.csv` and the README Limits; neither the
suppressed values nor any county-level row is shipped.

## Terms

CHR data are published for public use with attribution to County Health
Rankings & Roadmaps (University of Wisconsin Population Health
Institute); underlying NCHS/Census data remain under their own terms.
Third-party data are **not** relicensed by this package's MIT / CC BY
4.0 licenses (see `LICENSE-MIT`, `LICENSE-CC-BY-4.0` scope headers).
Cite CHR as the data source alongside this record.

## Prior-art sources

Listed with URLs in the README "Prior art" section (Cohen et al. 2024
is the core prior result). No text, tables, or figures are reproduced
from them; only their published headline values are cited for
comparison.
