# Same-year MCV1-MCV2 "dropout" in WUENIC is a schedule-age artifact — quantified (Preliminary)

**Status: Preliminary (descriptive measurement record). Not peer
reviewed. Not a discovery of a new mechanism.** The cohort mismatch is already stated by Peck et al. (MMWR 2019)
and Yilmaz (Glob Epidemiol 2026). The contribution is quantification in current
WUENIC data, stratification by scheduled MCV2 age and era, magnitude and
birth-weighted versions, a consequence analysis (rankings / thresholds /
trends under alternative handlings), and an expanded census showing downstream
papers still compute and interpret the same-year statistic — including printing
negative dropout without comment.

> **Inseparable caveat.** A negative same-year gap (MCV2 > MCV1) is an
> artifact of the definition applied across different birth cohorts and
> nationally varying MCV2 schedule ages. It is **not** evidence of coverage
> fraud or error by any country. Neither the same-year nor the lag-aligned
> gap is cohort dropout: MCV2 is also a second opportunity for children who
> missed MCV1, so MCV2 recipients are not a subset of MCV1 recipients.

## Plain summary

WUENIC (WHO/UNICEF Estimates of National Immunization Coverage)
reports MCV1 (first measles-containing vaccine dose, in infancy) and
MCV2 (second dose, at a nationally scheduled age from the second year
of life to age 13 in the pairs analysed here). Subtracting same-year
MCV2 from MCV1 and calling it "dropout" compares different birth
cohorts, so the gap is often negative (MCV2 > MCV1) where MCV2 is
scheduled late — 12.0% of country-years 2015-2024, 27.6% where MCV2
is scheduled at age 6 or older, but 6.0% of births. This is a
definitional artifact, not coverage fraud or error (caveat below,
inseparable). Downstream papers still compute the statistic and
print negative values without comment. Sources: [UNICEF SDMX
API](https://sdmx.data.unicef.org/ws/public/sdmxapi/rest/data/UNICEF,IMMUNISATION,1.0/.IM_DTP1+IM_DTP3+IM_MCV1+IM_MCV2.?format=csv)
and World Bank population/birth-rate data (see
[DATA_PROVENANCE.md](DATA_PROVENANCE.md)).

## Headline results (WUENIC 2025 revision, fresh UNICEF SDMX pull, 2026-12-30)

- 2015-2024, 1,771 country-years (191 countries): MCV2 > MCV1 same-year —
  i.e. negative "dropout" — in **212 (12.0%, Wilson 95% confidence interval 10.5-13.6)**;
  66 countries ever negative. Most extreme: Montenegro 2021, MCV1 18%
  (12-23 mo) vs MCV2 79% (scheduled age 6), gap -61 pp (percentage points; different birth cohorts: MCV2 at
  scheduled age 6 vs MCV1 in infancy — not a coverage error claim).
- By scheduled MCV2 age (AGE field of each country-year row):
  <=2y **6.0%** (66/1,107), 3-5y **14.4%** (41/284), >=6y **27.6%** (105/380).
  Median same-year gap falls 8 -> 3 -> 1 pp; mean gap 11.9 -> 4.7 -> 0.7 pp.
  By exact age: age 2 6.0% (n=1,104), age 6 28.1% (n=249), age 7 45.7% (n=46).
- Magnitude of negatives: median -3 pp (relative dropout median -3.1%);
  27.4% exceed 5 pp and 14.2% exceed 10 pp — not rounding noise.
- Birth-weighted (World Bank population x crude birth rate, 98.9% weight
  coverage): negative country-years hold **6.0% of births** vs 12.0%
  unweighted — the artifact concentrates in smaller, older-schedule
  countries. Birth-weighted mean gap 10.5 pp raw, 10.7 pp truncated.
- Era: negative share fell 22.2% (2000-04) -> 10.4% (2020-24), but this is
  largely composition: the >=6y-schedule share of country-years fell
  46.8% -> 18.6% as MCV2 moved into the second year of life, while within-band
  negative rates stayed high (>=6y: 30.7% in 2000-04, 23.6% in 2020-24,
  27.3% in 2025).
- Lag-aligning MCV2(t) to MCV1(t-(age-1)) flips the sign of the gap in
  **13.7%** of country-years (25.8% where scheduled >=6y) and moves it by
  mean 3.7 pp — but negative gaps persist (11.9%): lag alignment is not a fix.
- Contrast: DTP3 > DTP1 (third vs first diphtheria-tetanus-pertussis dose) in 0/1,950 (2015-2024) — same-cohort series are
  internally ordered; MCV1/MCV2 are not, because they measure different birth
  cohorts at nationally scheduled ages. The 99% ceiling (DTP1 ==99 in 25.9%
  of country-years) is documented WUENIC practice, not claimed as novelty.


| Scheduled MCV2 age | Country-years | Negative gap | Median gap |
|---|---:|---:|---:|
| ≤2y | 1,107 | 6.0% | 8 pp |
| 3-5y | 284 | 14.4% | 3 pp |
| ≥6y | 380 | 27.6% | 1 pp |

![Bar chart of share of country-years with negative same-year MCV1-MCV2 gap by scheduled MCV2 age: 6.0% at age 2 or younger, 14.4% at ages 3-5, 27.6% at age 6 or older, Wilson 95% intervals.](figures/fig1_negative_by_schedule_age.svg)

*Figure 1 (Preliminary). Negative same-year gap by scheduled MCV2 age,
2015-2024. Definitional artifact, not coverage error.*

![Line chart of unweighted mean same-year MCV1-MCV2 gap 2015-2024 under raw, truncated-at-zero, and lag-aligned handlings; all roughly flat, truncation raises the mean each year, lag alignment notably higher in 2020-2021.](figures/fig2_trend_by_handling.svg)

*Figure 2 (Preliminary). Mean gap by handling; trend direction robust,
levels and rankings are not. Values:
[table4_yearly_trend.csv](results/table4_yearly_trend.csv).*

## Consequence: is it just arithmetic with no effect?

Partly no. Handling of negatives and cohort alignment changes country-level
conclusions, even though the 2015-2024 unweighted country-mean trend
(endpoint change and slope) is robust to handling; lag-aligned levels
differ year-to-year, notably 2020-2021:

- **Rankings (2024, 191 countries):** raw vs lag-aligned gap Spearman
  rho = 0.835; median absolute rank shift 7.5 places, 47.1% of countries
  shift >=10 places, 32.5% shift >=20, max 148. (2019: rho = 0.837, similar.)
- **Threshold classification:** using the WHO measles risk-tool style cutoff
  (relative dropout >10%), 26/191 countries (13.6%) change class between raw
  and lag-aligned gaps in 2024 (lag-aligned relative dropout divides
  the lag gap by same-year MCV1; a cohort-consistent lagged-MCV1
  denominator gives 24/191, 12.6%); 21/191 change on a >10 pp cutoff.
- **Levels:** pooled 2015-2024 mean gap is 8.36 pp raw, 9.07 pp with
  negatives truncated at zero (+8.5% relative), 10.30 pp excluding negatives,
  9.20 pp lag-aligned. Any paper averaging same-year dropout inherits whichever
  unstated choice it made.
- **Trends (falsification check that passes):** 2015-2024 mean-gap slopes are
  ~flat under all three handlings (+0.03 / +0.03 / +0.00 pp/yr; 2015->2024
  change -0.45 pp under each). The artifact distorts levels, rankings and
  classifications far more than trend direction.
- **Cross-country comparability:** mean raw gap is 11.9 pp where MCV2 is
  scheduled <=2y vs 0.7 pp where >=6y — a schedule-age composition effect
  larger than most programme effects the statistic is used to rank.

## Literature census (expanded, Table 5)

Europe PMC queries 2026-12-30 (6 query variants, 107 unique records screened;
WUENIC/WHO-UNICEF in title/abstract: 13) plus earlier-found items and web search.
**Eight** analyses compute same-year MCV1-MCV2 dropout/gap from WUENIC
(7 multi-country/report + 1 single-country): Masresha 2018, WHO GVAP 2017,
Masresha 2024, Missed Measles Immunisations (Vaccines) 2025, WHO Eastern
Mediterranean Region (Vaccines) 2026, Mwale (Vaccine) 2026, Mohammed
(Int J Infect Dis) 2026, Lesotho (PLoS One) 2026.

- **0/7 assessable discusses negative dropout** as a definitional
  artifact (1 abstract-only; Masresha 2018 notes 4 countries with
  MCV2 >= MCV1 without explanation). **3/8 print negative dropout**
  in tables without comment: Masresha 2018 (-14.1%, -4.2%, -3.3%),
  Masresha 2024 (-13%, -5%, -5%), and WHO Eastern Mediterranean
  Region 2026 (-1.0% Tunisia, 2023 and 2024).
- **0/8 states truncation at zero** — 3/8 demonstrably do not
  truncate, 5/8 unobservable from published output; **0/7 assessable
  uses a cohort-appropriate lag** (1 abstract-only); 1/8 partially
  mitigates by age restriction (GVAP 2017 — Global Vaccine Action
  Plan — MCV2 <2y) while still calling it dropout.
- Downstream uses include benchmarking vs 10%, k-means clustering inputs
  (Mwale 2026), and defining the gap as "loss to follow-up" (Mohammed 2026)
  or children who "do not go on to receive" MCV2 (Vaccines 2025).
- Correct handling exists but is not the norm: Peck/MMWR 2019 (pp difference,
  explicitly different birth cohorts), MMWR 2024 (avoids MCV dropout),
  Papadopoulos 2025 (true cohort dropout in DHS surveys), Yilmaz 2026
  (conceptual warning, administrative doses).
- Second-coder recode: all 8 items were independently recoded
  (7 full/report text + 1 abstract-only, Mwale 2026); the recode
  corrected printed negatives from 2/8 to 3/8 and truncation from
  "0/8" to 3 proven-no / 5 unknown (see
  [table5](results/table5_literature_census.csv)). Screened-out near
  misses are listed in [DATA_PROVENANCE.md](DATA_PROVENANCE.md).
  This is a coded census of a defined search, not a systematic
  review; screening exclusions single-coder; grey literature not
  exhaustively searched.

## What WHO/UNICEF documentation actually sanctions

Mixed, and the mixture explains downstream practice:

- **WUENIC metadata** defines MCV1 among children under one year
  (12-23 months where first dose is recommended after 12 months) and
  MCV2 "according to the nationally recommended schedule" — no
  MCV1-MCV2 dropout indicator is defined there, and no caveat about
  subtracting them (dropout is mentioned only for recall-bias
  adjustment of infant series).
  https://www.who.int/data/gho/indicator-metadata-registry/imr-details/3451
- **Peck et al. (MMWR 2019, WHO/UNICEF coverage report) explicitly
  decline the statistic:**
  "Because MCV2 is administered during the second year of life, the 2 MCV
  doses are administered to different birth cohorts; therefore, rather than
  dropout rates, the percentage point differences in coverage with MCV1 and
  MCV2 were calculated." (Peck et al. 2019)
  https://www.cdc.gov/mmwr/volumes/68/wr/mm6842a1.htm
- **WHO facility-data guidance (2018) sanctions the formula** for
  administrative dose counts — "MCV1 to MCV2 dropout = 100x (MCV1-MCV2)/MCV1",
  "assesses the ability of the program to vaccinate beyond the first year of
  life", framed as vaccinating "beyond the first year of life"
  (Feb 2018 working document); the same guide treats negative
  dropout as a data-quality inconsistency flag for infant series,
  not as a cohort artifact.
  https://cdn.who.int/media/docs/default-source/documents/ddi/facilityanalysisguide-immunization.pdf
- **WHO Measles Programmatic Risk Assessment Tool** scores districts on
  MCV1-MCV2 dropout <=10% vs >10% from administrative coverage, previous year.
  https://cdn.who.int/media/docs/default-source/immunization/disease-burden/technical_appendix_risk_assessment_tool.pdf
- **IA2030 M&E framework** dropout indicators are DTP1-DTP3 and DTP1-MCV1;
  MCV2 enters as a coverage level (90% target), not a dropout.
  https://www.immunizationagenda2030.org/images/documents/IA2030_Annex_FrameworkForActionv04.pdf
- **Gavi grant KPIs** sanction a related cross-cohort statistic: dropout from
  DTP1 to last routine MCV dose (MCV1 or MCV2), from WUENIC, annually.
  https://www.GAVI.org/sites/default/files/support/INSTRUCTIONS_Country-Monitoring-Learning-Guidelines_ENG.pdf

Reading: same-year MCV dropout is sanctioned for within-schedule
administrative monitoring where MCV2 is a second-year dose; it is not
sanctioned — and in the 2019 MMWR coverage report is explicitly
declined, though WHO's GVAP 2017 report itself called the <2y
difference "drop out" — as a WUENIC statistic pooled across schedule
ages (second year to age 13 in the 2015-2024 pairs analysed here).
Census papers — mostly second-year-schedule regions — apply the
same-year formula to WUENIC without discussing negatives; the
older-schedule gradient is quantified here, not shown to be census
practice.

## Recommendation

Report MCV1 and MCV2 coverage levels separately; if a gap is shown, label it
"same-year coverage difference (different birth cohorts; MCV2 scheduled age
varies from the second year of life to age 13 by country in
2015-2024 WUENIC pairs)", stratify or restrict by scheduled age, state
the handling of negative values, and do not benchmark it against
cohort-dropout thresholds or average it across schedule ages. True dropout
requires cohort data (surveys/records), per Papadopoulos 2025.

## Reproduce

`bash reproduce.sh` — downloads the UNICEF SDMX CSV and World Bank population /
birth-rate JSON to `data/` if absent (public, no credential), writes
`results/table1-4*.csv`, `results/summary.json`, `figures/fig1-2*.svg`.
Stdlib-only Python 3. Table 5 is a hand-coded census (URLs in file).

## Limitations

WUENIC values are modelled estimates capped at 99, integer-rounded; AGE is
the nationally recommended age in the SDMX record (39/191 countries change
AGE within 2015-2024, handled per-row). Lag alignment assumes MCV1 at ~1y
and ignores catch-up campaigns, schedule changes mid-cohort, and migration;
it is a sensitivity contrast, not a corrected dropout. Birth weights are
approximate (population x crude birth rate), not WUENIC target populations;
2025 birth weights are unavailable, so 2015-2025 weighted figures cover
2015-2024 weights only. Literature census is a coded sample from Europe PMC
plus web search, not a systematic review; one item abstract-only, one
report-text only; census items second-coded; screening exclusions single-coder.
Country-years are not independent; Wilson CIs are descriptive.

Figure alt text: see `figures/README.md`. Licenses: code MIT, text/figures/
aggregates CC BY 4.0; source data remain under WHO/UNICEF terms
(see DATA_PROVENANCE.md).

## AI disclosure

Literature search/coding, analysis code, and drafting were
AI-assisted under human direction; all
headline numbers are reproduced by `reproduce.sh` from the cited public
sources, and literature coding should be spot-checked before citation.
