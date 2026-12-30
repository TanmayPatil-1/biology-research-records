# CDC Heart/Stroke Atlas county rates exist for 99.4% of counties for White adults but 3.1% for Native Hawaiian/Pacific Islander adults — an availability census, not a mortality disparity

[Back to Biology Research Records — index of all records and their status labels](../README.md)

> **Status: Preliminary** — exploratory research record, not peer reviewed,
> not clinical guidance. Prepared 2026-12-30. Preliminary means numbers may
> change as checking continues. "Settled" in this repository is an internal
> checking label (independent re-run + claims audit + record gates in
> `GATES.md` + logged promotion), not peer review; passing two checks alone
> is not Settled. Status does not transfer through citation, grouping, or linking.
>
> Produced with substantial AI assistance (Muse agents directed by Tanmay
> Patil); responsibility is Tanmay Patil's. No first, discovery, or priority
> claim is made.

**Contents:** Plain-language summary · Scope partition · Claim · Key numbers ·
Figures · Methods in brief · Limitations — read before citing · Data
provenance · Reproduce · AI-use disclosure · License · How to cite

## Plain-language summary

The CDC Heart Disease and Stroke Atlas publishes a county death rate only
when the numbers are statistically reliable enough. For which racial/ethnic
groups does a county rate actually exist?

1. (Core) For heart disease (adults 35+, 2022–24, 3,142 counties in the
   50 states + DC), a county rate exists for **99.4%** of counties for White
   adults, but **66.7%** Black, **54.9%** Hispanic, **31.9%** Asian,
   **21.7%** American Indian/Alaska Native (AIAN), and **3.1%** Native Hawaiian/Pacific Islander (NHPI) adults. Stroke is
   sparser (NHPI 1.7%, AIAN 7.0%, White 98.9%).
2. (Core) County counts overstate the gap for most groups: weighting by
   where people live (all-age ACS residents of matched counties in the
   50 states + DC; territories excluded), **≥97%** of Black, Hispanic, and
   Asian residents are in a county with a 35+ heart rate — but only
   **75.2%** of AIAN and **61.1%** of NHPI residents (stroke 58.5% /
   55.3%; national NHPI coverage including territories is lower). The population-coverage gap is
   concentrated in NHPI/AIAN.
3. (Exploratory) State-level rates are also incomplete for small groups
   (NHPI heart 18 of 51 states+DC, stroke 8 of 51; count-only framing),
   and county availability changed little across overlapping 3-year
   windows 2014–16…2022–24 (overlap and the 2019–21 category split flatter
   stability; no continuous trend). Multiracial county availability is
   18.1% (county-count only; population coverage not computed, do not
   compare with dual-metric groups).

What this does not show: any mortality level or disparity. No rate published
reflects documented "Insufficient Data" reliability rules for small
populations (cell-level reasons not audited), and counties with a
rate are a selected, larger-population subset — comparing rates only where
they exist inherits that selection.

**Words used below:** *Atlas* — CDC Heart Disease and Stroke Atlas;
*suppression* — withholding a rate judged statistically unreliable;
*spatially smoothed* — county rates borrow strength from neighbouring
counties; *population-weighted* — weighting counties by how many group
members live there, instead of counting counties equally; *AIAN* — American
Indian/Alaska Native; *NHPI* — Native Hawaiian/Pacific Islander; *pp* —
percentage points.

## Scope partition — core vs exploratory appendix

- **Core:** 2022–24 county availability by group (50 states + DC) for heart
  and stroke, plus the population-weighted coverage for the same window —
  the two metrics are inseparable.
- **Exploratory appendix (never headline without the tag):** 2014–16…
  2021–23 windows, state-level availability, sex splits, territory-included
  denominators.

## Claim (exact wording)

In CDC Atlas spatially smoothed county mortality (adults 35+, 2022–24,
50 states+DC, 3,142 counties), a heart-disease rate exists for **99.4%** of
counties for White adults but **3.1% NHPI, 21.7% AIAN,
31.9% Asian, 54.9% Hispanic, 66.7% Black** (stroke: NHPI **1.7%**, AIAN
**7.0%**, White **98.9%**) — yet by population (all-age ACS
residents of matched 50+DC counties; territories excluded) **≥97%** of
Black/Hispanic/Asian residents live in a county with a 35+ heart rate,
vs **61.1%** of NHPI and **75.2%** of AIAN residents (stroke
55.3%/58.5%). Availability census only, not a mortality/disparity
finding; no published rate reflects documented reliability suppression
for small populations (cell-level reasons not audited), and available
counties are a selected, larger-population subset — the county% vs
pop% gap in the table is itself that evidence. Multiracial: 18.1%
county-count only, population coverage not computed.

## Key numbers

On a phone this table may scroll sideways; read each row in full — county
share and population coverage together — before quoting a number.

| Group | Heart: counties with rate | Heart: population covered | Stroke: counties with rate | Stroke: population covered | Source file + field |
|---|---|---|---|---|---|
| White | 99.4% (3,122/3,142) | ~100% | 98.9% (3,107/3,142) | ~100% | `results/sensitivity_50dc.csv`; `results/population_weighted.csv` |
| Black | 66.7% (2,096/3,142) | 99.4% | 51.7% (1,625/3,142) | 98.6% | same |
| Hispanic | 54.9% (1,725/3,142) | 98.3% | 39.0% (1,224/3,142) | 97.1% | same |
| Asian | 31.9% (1,003/3,142) | 97.3% | 22.6% (710/3,142) | 96.3% | same |
| AIAN | 21.7% (682/3,142) | 75.2% | 7.0% (221/3,142) | 58.5% | same |
| Multiracial (county-only; do not compare with dual-metric groups) | 18.1% (570/3,142) | not computed (no population numerator; do not impute) | 10.2% (319/3,142) | not computed | `results/sensitivity_50dc.csv` only |
| NHPI | 3.1% (98/3,142) | 61.1% | 1.7% (53/3,142) | 55.3% | `results/sensitivity_50dc.csv`; `results/population_weighted.csv` |

Uncertainty: these are complete-count censuses of published tables, not
samples, so no standard errors apply; the qualifiers in Limitations are the
uncertainty that matters. Full tables: `results/availability_by_window.csv`
(280 rows, all windows), `results/population_weighted.csv`,
`results/sensitivity_50dc.csv`.

## Figures

![Preliminary, not peer-reviewed. Paired horizontal bar chart, heart disease 2022-24, adults 35+, 3,142 counties in 50 states plus DC: share of counties with a published rate versus share of the group's population living in such a county. White 99.4 and about 100; Black 66.7 and 99.4; Hispanic 54.9 and 98.3; Asian 31.9 and 97.3; AIAN 21.7 and 75.2; NHPI 3.1 and 61.1. Multiracial county share 18.1 has no population bar. Core result. Availability census only, not a mortality disparity; missing is reliability suppression by design. Same numbers in the key-numbers table.](figures/fig1_availability_vs_coverage.png)

*Figure 1 (core). County-count availability (hatched) vs population
coverage (solid): the gap mostly closes for Black/Hispanic/Asian residents
and remains for AIAN/NHPI. Availability only — not a mortality disparity.
Figure data: `results/figure_data.csv`.*

## Methods in brief

Aggregate queries (SoQL count of non-missing rates) against CDC Atlas
datasets on data.cdc.gov: 8 heart + 8 stroke windows (2014–16…2022–24; no
2020–22 window), county and state, overall-sex plus sex splits for the
latest two windows. Population weighting joins County Health Rankings 2025
analytic-file ACS group numerators to county availability in memory
(3,141 matched counties; aggregates out only). An independent re-run
reproduced the earlier 2021–23 heart counts exactly. Suppression criteria
are documented by CDC; modelled alternatives exist (IHME county race
mortality, CDC Local Trends dashboard) — the Atlas is not the only route to
county estimates. No Atlas availability-by-race census across windows, and
no population-weighted version, was found in searches on 2026-12-30;
novelty is the census plus dual metric, not the suppression phenomenon.

## Limitations — read before citing

- **Availability ≠ disparity, inseparable from the headline:** no rate
  published reflects documented reliability rules (cell-level reasons
  not audited). Barred: "CDC hides minority mortality"; any rate or
  disparity comparison across groups with different availability
  without a both-available restriction.
- Population numerators are all-age ACS counts vs Atlas rates for 35+;
  Puerto Rico/territories are excluded, which overstates NHPI coverage
  (territorial NHPI populations sit in missing-rate counties).
- Multiracial population coverage cannot be computed from the numerators
  used; do not impute it. Group definitions are joined by label between
  Atlas and CHR numerators; exact ethnicity/alone-vs-combination
  definitions in both sources are a publish gate (GATES.md). Earlier
  windows and sex splits in the full table use territory-inclusive
  denominators (~3,226) and are not comparable to the 3,142 headline.
- County-count alone overstates the gap for most groups; quote both
  metrics or neither.
- Race/ethnicity categories are the Atlas's; Asian/NHPI/multiracial split
  from the combined category begins 2019–21.

## Data provenance

Summary here; full record in `DATA_PROVENANCE.md`. [CDC Heart Disease and
Stroke Atlas](https://www.cdc.gov/dhdsp/maps/atlas/index.htm) via
[data.cdc.gov](https://data.cdc.gov/) (heart 2022–24 dataset mri7-5jtw,
stroke 2022–24 y5ii-knwc; all dataset IDs in
`results/availability_by_window.csv`); [County Health Rankings 2025
analytic data](https://www.countyhealthrankings.org/health-data/methodology-and-sources/data-documentation).
Aggregates only ship here; no county-level rows. Source data remain under
their providers' terms and are not relicensed (see License).

## Reproduce (one command, honest status)

```sh
bash reproduce.sh
```

Expected status: **FULL for the aggregate tables** (exit 0 if the public
APIs respond): aggregate queries plus one public CSV download, regenerated
into scratch outside this tree, headline counts asserted, figure redrawn to
scratch. It does not overwrite committed `results/`. What it does not
regenerate: the literature/novelty search. Python 3.12.3 verified
2026-12-30; see `requirements.txt`.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil, 2026-12-30). Preliminary, not peer-reviewed; independent checking is
welcomed and should precede citation or clinical use. Publish-lane independent re-run matched exactly and the binding attacker
score is 20/30 conditional (2026-12-30); claims-audit must-fixes are
applied in this staging and a re-audit of this artifact is still owed
(see `GATES.md`). Responsibility is Tanmay Patil's.

## License

Code: MIT (`LICENSE-MIT`). Written notes, figures, and derived aggregate
results: CC BY 4.0 (`LICENSE-CC-BY-4.0`). Source data are not covered by
either license, remain under their providers' terms, and are not
relicensed or redistributed here.

## How to cite

Tanmay Patil. CDC Heart/Stroke Atlas county rates exist for 99.4% of
counties for White adults but 3.1% for Native Hawaiian/Pacific Islander
adults — an availability census, not a mortality disparity. Biology
Research Records, Preliminary, 2026-12-30.
https://github.com/TanmayPatil-1/biology-research-records/tree/main/heart-stroke-atlas-county-rate-availability
— cite this component record with its Preliminary status and the commit you
read. No DOI assigned. See `CITATION.cff`.
