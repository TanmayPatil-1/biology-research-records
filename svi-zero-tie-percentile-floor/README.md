# Preliminary: CDC SVI zero-tie percentile floor — 46.20% of ranked tracts sit at percentile 0 for published EP_MOBILE = 0.0%, and 4,545 of 83,342 tracts change overall quartile under the zero-groups-only midrank counterfactual (SVI 2022 national tract ranking, checked 2026-12-30)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 30, 2026. Not peer-reviewed. Not clinical or policy guidance. National census-tract ranking only (SVI 2022, ACS 2018–2022); county, ZCTA and state-ranked files were not audited. This is a re-use/methods audit, not a claim that CDC made an error. Aggregates only; no tract-level rows are packaged.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim. Status does not transfer or inherit through citation, grouping, or linking.

## In plain language

The CDC/ATSDR Social Vulnerability Index (SVI) ranks every census tract from 0 (least vulnerable) to 1 (most vulnerable) on 16 variables, such as the share of housing that is mobile homes. When many tracts tie at a published percentage (EP) of exactly 0.0% on a variable — EP is published rounded to 0.1%, so 0.0% is not verified absence — the ranking rule gives every one of them percentile 0, however large that tied group is. In SVI 2022 that zero group is 46.20% of ranked tracts for mobile homes, so a tract whose published EP_MOBILE is 0.0% and a tract at the smallest published positive value, 0.1%, differ by 0.4622 on that variable's percentile — nearly half its whole range — purely from the tie convention. The counterfactual below midranks (average-rank) the zero groups only; all other ties and the theme/overall re-ranking keep CDC's smallest-rank rule. It is a sensitivity analysis, not a correction and not a proposed replacement index. Under that zero-groups-only midrank counterfactual (national tract ranking, SVI 2022), 4,545 tracts (5.45%) move across an overall quartile boundary and 1,326 tracts cross the 0.75 cutoff (total population of those tracts 5.05M; not a count of people exposed to the variable or gaining/losing any program eligibility). **Inseparable qualifier: this is a re-use / methods audit of sensitivity to a documented tie rule, not a claim that CDC made an error, and neither convention is "the correct one."**

![Preliminary bar chart of the share of SVI 2022 ranked tracts (83,342) with EP equal to zero, all assigned EPL 0, for each of the 16 variables: mobile homes 46.20% (next EPL 0.4622), group quarters 37.03% (next 0.3692), 10+ unit structures 25.51% (next 0.2553), crowding 23.95% (next 0.2396), limited English 22.85% (next 0.2290), no vehicle 6.82% (next 0.0684), single-parent 5.65% (next 0.0566), unemployment 2.70% (next 0.0276), no high-school diploma 1.14% (next 0.0124), no health insurance 0.89% (next 0.0094), age 17 and under 0.36% (next 0.0056), age 65 and over 0.35% (next 0.0049), below 150% poverty 0.16% (next 0.0017), housing cost burden 0.15% (next 0.0017), disability 0.11% (next 0.0014), minority status 0.10% (next 0.0012). Red ticks show the next-positive EPL almost exactly at the end of each bar — the size of the percentile cliff at zero. Preliminary.](figures/figure_zero_tie_share.png)

*Figure 1 (Preliminary). Blue bars: share of the 83,342 ranked SVI 2022 tracts with EP = 0 on each variable (all assigned EPL 0). Red ticks: the EPL assigned to the smallest positive EP, on the same scale (×100). Source: `results/aggregates_tie_census_2022.csv`; regenerate the numbers with `./reproduce.sh`. Same numbers in Table 1.*

## Contents

- [Key numbers](#key-numbers)
- [Claim](#claim)
- [Words used](#words-used)
- [Methods](#methods)
- [Limits — read before citing](#limits--read-before-citing)
- [Prior work](#prior-work)
- [Reproduce](#reproduce)
- [Gates before Settled](#gates-before-settled)
- [Files](#files)
- [AI-use disclosure](#ai-use-disclosure)
- [License](#license)
- [How to cite](#how-to-cite)
- [Sources](#sources)

## Key numbers

How the index is built: tracts are percentile-ranked on each variable (EP = the percentage, EPL = its percentile rank), the EPLs are summed into themes and overall, and the sums are re-ranked (RPL_THEMES = overall score, 0–1). Ties get the smallest rank (percentile = (rank−1)/(N−1)), so every tract with EP = 0 on a variable gets EPL = 0 — however large that tied group is.

In SVI 2022 (U.S. tract database, ACS 2018–2022; 84,120 rows, 83,342 ranked tracts), the zero groups are enormous for some variables:

Table 1. Zero groups in SVI 2022, by variable (ranked tracts N=83,342).

| Variable | Tracts at EP=0 → EPL 0 | Population in them | EPL of smallest positive EP (0.1%) |
|---|---:|---:|---:|
| MOBILE (mobile homes) | 38,501 (46.20%) | 153.7M | 0.4622 |
| GROUPQ (group quarters) | 30,862 (37.03%) | 116.6M | 0.3692 |
| MUNIT (10+ unit structures) | 21,258 (25.51%) | 78.6M | 0.2553 |
| CROWD (>1 person/room) | 19,961 (23.95%) | 71.8M | 0.2396 |
| LIMENG (limited English) | 19,043 (22.85%) | 63.5M | 0.2290 |
| NOVEH (no vehicle) | 5,685 (6.82%) | 22.2M | 0.0684 |
| SNGPNT (single-parent) | 4,706 (5.65%) | 14.1M | 0.0566 |
| other 9 variables | each ≤2.70% | — | ≤0.0276 |

70,594 ranked tracts (84.7%) have at least one EP = 0 variable; 19,583 have three or more. 778 tracts are unranked (population 517,300). Full table: `results/aggregates_tie_census_2022.csv`.

So a tract whose published EP_MOBILE is 0.0% (EP published rounded to 0.1%) and a tract at the smallest published positive value, 0.1%, differ by 0.4622 on that variable's percentile — nearly half the variable's whole range — purely from the tie convention, and that cliff propagates through the theme/overall sums into RPL_THEMES.

This is a re-use / methods audit, not a claim that CDC made an error. The smallest-rank tie rule is documented in CDC's SVI 2000 documentation ("all sequences of ties are assigned the smallest of the corresponding ranks"), and the 2018 and 2020 data dictionaries name the Excel function PERCENTRANK.INC, which implements exactly that rule. In the SVI 2022 documentation PDF checked (version dated May 2024), the data dictionary defines EPL only as "Percent rank EP_… with 4 significant digits" and states no tie rule (verified by text search 2026-12-30: no PERCENTRANK/tie-rule mention); the 2018 and 2020 dictionaries name PERCENTRANK.INC, and the 2000 documentation states the smallest-rank tie rule explicitly.

### Counterfactual: how much does the convention move?

Zero groups only: give each zero group its average-rank (midrank) percentile (k−1)/(2(N−1)) instead of 0 (e.g. MOBILE 0.2310, GROUPQ 0.1851); keep every other published EPL; rebuild sums and re-rank with CDC's own smallest-rank rule. Scores computed in exact integer arithmetic (see `code/reproduce.py`). Validated first: SPL_THEMES equals the sum of the 16 EPLs for all 83,342 ranked tracts (max diff ~5e-15), and re-ranking SPL_THEMES reproduces published RPL_THEMES within 0.00005 (4-decimal rounding). No ranked tract has a missing/−999 EPL.

Table 2. Movement under the zero-only midrank counterfactual (N=83,342 ranked tracts; full table `results/aggregates_counterfactual_2022.csv`).

| What moves | Tracts | Share of ranked | Population in those tracts |
|---|---:|---:|---:|
| Overall quartile change | 4,545 | 5.45% | 17.80M |
| Overall quintile change | 5,847 | 7.02% | 22.68M |
| Overall decile change | 12,453 | 14.94% | 48.58M |
| Cross 0.50 cutoff | 1,654 (825 up / 829 down) | 1.98% | 6.37M |
| Cross 0.75 cutoff | 1,326 (661 up / 665 down) | 1.59% | 5.05M |
| Cross 0.80 cutoff | 1,233 (615 up / 618 down) | 1.48% | 4.58M |
| Cross 0.90 cutoff | 882 (439 up / 443 down) | 1.06% | 3.40M |

- Mean |change in overall RPL| = 0.0154 (median 0.0125, max 0.0889; population-weighted 0.0152). Mean signed change ≈ 0 (pure re-ranking).
- Tract counts above each cutoff are almost unchanged (net −3 to −4 tracts), but the population above the cutoff falls under midrank (net −0.37M at 0.90 to −0.74M at 0.50; −0.67M at 0.75), because down-crossing tracts are larger on average (mean population 4,302 vs 3,311 at the 0.75 crossing).
- Direction: tracts with no zero variables move down on average (mean ΔRPL −0.0265), tracts with ≥2 zero variables move up (+0.008 to +0.022). Multi-zero tracts are ranked less vulnerable under the published convention than under midrank; just-above-zero tracts are ranked more vulnerable.
- Theme level (crossing 0.75): Theme 4 housing/transportation 3,836 tracts (4.60%, mean |Δ| 0.0351; crossing 0.90: 2,262); Theme 2 household characteristics 1,269 (1.52%); Theme 3 minority status 59; Theme 1 socioeconomic 10. The floor is a Theme-4 phenomenon first.
- Sensitivity: midranking *all* EP ties (published EP is rounded to 0.1%, so this inflates tie groups) gives similar movement (mean |Δ| 0.0145; 4,297 quartile changes; 854 crossings of 0.90), so the result is driven by the zero groups, not rounding artefacts.

Neither convention is "correct"; the audit quantifies sensitivity to the tie convention. Under the zero-groups-only midrank counterfactual (national tract ranking, SVI 2022), roughly 1 in 18 tracts changes quartile and 1,326 tracts cross the 0.75 line (total population of those tracts 5.05M, not people gaining/losing eligibility).

### Downstream cutoffs (bounded, dated sample — historical and current uses mixed)

`results/aggregates_uptake_cutoffs.csv` lists cutoff values downstream documents have used, as dated there, accessed and currency-rechecked 2026-12-30. **None of the funding cutoffs below was live in an open round as of 2026-12-30** — they are dated/historical uses, and crossing counts in Table 2 are counts on this record's four-theme tract RPL_THEMES counterfactual, not predicted eligibility changes in any named program: USDA ReConnect SVI ≥ 0.75 scoring points (FY2024 FOA, round closed May 2024; no newer FOA found as of 2026-12-30 — current status unverified); USDA Rural Development / Distance Learning & Telemedicine priority points at SVI ≥ 0.75 (removed from 14 RD funding opportunities 2025-03-25, 90 FR 13580 — historical); FEMA Flood Mitigation Assistance priority at ≥0.7501 (FY2021; superseded by a ≥0.6 priority in FY2022 — historical) and the IIJA 90% federal cost share at SVI ≥ 0.5001 (FY2022–FY2024-original; absent from the amended FY2024 and current open FY2026 FMA notices checked 2026-12-30; FEMA's operative score also used three of the four themes and, for some activities, an area average, so this record's crossing counts do not directly predict FMA eligibility movement); FEMA BRIC FY2022 priority band 0.60–0.79 and benefit-cost-analysis assistance above 0.80 (historical; BRIC was court-restored for a combined FY2024–25 round that closed 2026-07-23 with no SVI mentions in the notice checked). The live documented boundary is CDC's own quartile map classes (top class 0.7501–1.0) and ≥0.90 variable/theme flags — CDC states it has no required cutoffs and quantile categorisation is merely common. Routine quartile/quintile/decile categorisation in the research literature (e.g. MMWR, Preventing Chronic Disease) is also documented in the CSV. Note the ≥0.90 *variable* flags are not moved by the zero floor (zero and just-above-zero EPLs are both far below 0.9); theme and overall cutoffs are.

### Vintages: present in 2018, 2020 and 2022; size varies by variable and vintage

Same audit on SVI 2020 and 2018 national tract files (`results/aggregates_vintages.csv`):

| Vintage | Ranked tracts | MOBILE % at 0 (next EPL) | GROUPQ % at 0 (next EPL) | Mean \|ΔRPL\| |
|---|---:|---:|---:|---:|
| 2018 | 72,173 | 42.28% (0.4231) | 37.97% (0.3791) | 0.0143 |
| 2020 | 83,331 | 45.90% (0.4592) | 42.60% (0.4248) | 0.0163 |
| 2022 | 83,342 | 46.20% (0.4622) | 37.03% (0.3692) | 0.0154 |

| Vintage | Quartile change | Cross 0.75 |
|---|---:|---:|
| 2018 | 3,522 (4.88%) | 1,053 |
| 2020 | 4,805 (5.77%) | 1,343 |
| 2022 | 4,545 (5.45%) | 1,326 |

The floor is present in every vintage checked; MOBILE zero share rose across the three vintages (42.28% → 45.90% → 46.20%) while GROUPQ peaked in 2020 (42.60%, vs 37.97% in 2018 and 37.03% in 2022), and mean |ΔRPL| was largest in 2020. CDC cautions that percentile scores are not comparable across vintages (boundaries and variable sets change); vintage differences here are not a pure trend. Comparability caveats: tract boundaries were redrawn for 2020 (72,173 → 83,331 ranked tracts) and the variable set changed in 2020 (below-150%-poverty replaced below-poverty, per-capita income was dropped, housing cost burden and no-health-insurance were added, limited English moved themes), so vintage differences are not pure trend. The 2018/2020 dictionaries name PERCENTRANK.INC; the 2022 documentation PDF checked states no tie rule.

## Claim

In SVI 2022 (83,342 ranked tracts), the documented smallest-rank tie rule assigns percentile 0 to zero groups covering up to 46.20% of tracts (MOBILE), creating a percentile cliff of up to 0.4622 at the smallest positive value; replacing only the zero groups' percentile with the average-rank (midrank) value — the zero-groups-only midrank counterfactual, national tract ranking — moves 4,545 tracts (5.45%; total population of those tracts 17.80M, not people gaining/losing eligibility) across an overall quartile boundary and 1,326 tracts across the 0.75 cutoff, with similar movement in the 2018 and 2020 vintages. The SVI 2022 documentation PDF checked (May 2024 version) states no tie rule.

### What this does not claim

- Not a claim that CDC made an error: the smallest-rank rule is documented in the 2000 documentation and named (PERCENTRANK.INC) in the 2018/2020 dictionaries.
- Not a claim that midrank is the correct replacement, or that any specific tract was wrongly funded or denied funding; crossing counts are sensitivity, not allocation outcomes.
- Not a claim about state-ranked, county, or ZCTA SVI files, which were not audited.

### Qualifiers that must travel with any quoted number

1. National tract ranking only, SVI 2022 vintage (ACS 2018–2022), 83,342 ranked tracts (ranked = non-missing RPL_THEMES in the pulled U.S. tract file; 778 unranked); county/ZCTA/state-ranked files were not audited and will differ (direction will vary by state).
2. Counterfactual is zero-groups-only midrank with all other published EPLs kept; it is a sensitivity convention, not a proposed index.
3. EP is published rounded to 0.1%; boundary counts are sensitive at the ±1–5 tract level to tie handling, so exact-integer scores were used.
4. Novelty is search-bounded and wounded by prior regional work (see Prior work); no priority claim.

## Words used

- **SVI** — Social Vulnerability Index, CDC/ATSDR's tract-level ranking of vulnerability to hazards and health stressors.
- **Census tract** — a small Census Bureau area, typically a few thousand residents; the unit SVI ranks.
- **EP / EPL** — for each variable, EP is the percentage (e.g. EP_MOBILE = % of housing that is mobile homes) and EPL is that percentage's percentile rank across tracts, 0–1.
- **RPL_THEMES** — the overall SVI score: the sum of all 16 EPLs, re-ranked to 0–1. SPL_THEMES is the sum before re-ranking.
- **Percentile rank** — where a tract sits in the national ordering; 0.75 means more vulnerable than about 75% of tracts on that measure.
- **Tie** — tracts with exactly the same EP value; a "zero group" is the set of tracts tied at EP = 0.
- **Smallest-rank rule** — tied tracts all get the lowest rank in their tied block (so the whole zero group gets percentile 0).
- **Midrank (average-rank)** — tied tracts all get the average rank of their tied block (so a zero group covering 46.20% of tracts gets percentile ≈0.2310, the middle of its block).
- **ACS** — American Community Survey, the Census Bureau survey SVI percentages come from.
- **Quartile / quintile / decile** — splitting tracts into 4 / 5 / 10 equal-count bands by score; "top quartile" = RPL ≥ 0.75.

## Methods

- Source: public CDC OneMap ArcGIS tract layer for SVI 2022 (CDC_ATSDR_Social_Vulnerability_Index_2022_USA), fetched 2026-12-30; canonical CSVs are at https://svi.cdc.gov/Documents/Data/2022/csv/states/SVI_2022_US.csv (and analogously 2020/2018). From this network those CSV downloads truncated repeatedly at ~18–25 MB, so the ArcGIS services (CDC OneMap / data_cdc) were used and cross-checked against the CSV header and partial rows. See `DATA_PROVENANCE.md`.
- Ranked tracts: RPL_THEMES present and ≥ 0 (83,342 of 84,120 rows; 778 unranked). No ranked tract has a missing/−999 EPL.
- Validation before counterfactual: SPL_THEMES = sum of 16 EPLs for all ranked tracts (max diff ~5e-15); re-ranking SPL_THEMES with the smallest-rank rule reproduces published RPL_THEMES within 0.00005.
- Counterfactual scores in exact integer arithmetic (score × 20000(N−1) is integral), avoiding float tie-splitting at quartile/decile boundaries.
- Downstream-cutoff census is a bounded, verified sample accessed 2026-12-30, not an exhaustive census of SVI uses (`results/aggregates_uptake_cutoffs.csv`).
- Aggregates only: no tract rows are saved or packaged.

## Limits — read before citing

- **Inseparable qualifier (repeated): this is a re-use / methods audit of sensitivity to a documented tie rule, not a claim that CDC made an error, and neither convention is "the correct one."**
- National tract ranking only; county, ZCTA and state-ranked files were not audited (not audited here; direction will vary by state).
- EP is published rounded to 0.1%; EPL is constant within each published EP value. Reconstructing EPL from rounded EP by the smallest-rank rule matches published EPL within 0.0032 for every variable (largest: GROUPQ, whose first-positive EPL is 0.3692 vs k/(N−1) = 0.3703 predicted, ~91 tract-ranks — consistent with ranking on unrounded EP while publishing EP rounded to 0.1%, or another undocumented detail). This does not affect the counterfactual, which uses published EPLs.
- Midrank is a sensitivity convention, not a proposed replacement index. A fuller fix (e.g. ranking on unrounded EP, or a two-part zero/positive model) is out of scope.
- Boundary counts (quartile/decile changes) are sensitive at the ±1–5 tract level to float tie-splitting; numbers here use exact integer scores.
- Downstream uses are a bounded, dated sample; as of the 2026-12-30 currency recheck none of the funding cutoffs was live in an open round (see Downstream cutoffs), and FEMA's operative score differed from four-theme tract RPL_THEMES — crossing counts are not eligibility predictions.

## Prior work

Rosenheim et al., Natural Hazards 2026 (doi:10.1007/s11069-026-08249-9), already noted regionally (128 Southeast Texas tracts; 25% published EP_MOBILE = 0, 50% EP_GROUPQ = 0; next percentile ranks 44.5/60.6 in their ranking context) that mobile-home/group-quarters percentile ranks are zero for many tracts with a skewed next rank; Vogel et al., PLoS One 2026, critique SVI's rank-based equal weighting in the firearm-violence construct-validity context (general construction critique, not zero-tie prior art); 2026 work quantifies SVI sampling-error and construction uncertainty regionally. The residue here is the national all-variable census, the quartile/decile/cutoff movement under midrank, the downstream-cutoff census, and the vintage and documentation comparison. No prior national quantification of the zero-tie floor or its cutoff movement was found in searches (2026-12-30). No priority claim is made.

## Reproduce

```sh
./reproduce.sh
```

One command; Python 3 standard library only (see `requirements.txt`). It fetches the public CDC OneMap ArcGIS tract layer for SVI 2022, verifies the published SPL/RPL fields, prints aggregates only (zero-tie census and zero-only midrank counterfactual), asserts the headline cells, prints MATCH/DRIFT per checked cell, and exits non-zero on drift. No tract rows are saved or packaged.

Expected runtime: several minutes — the script pages through the full 84,120-row tract layer (2,000 rows per request, with per-page retries) before printing aggregates; a slow ArcGIS response is not a failure.

REPRODUCE_STATUS: **PARTIAL.** A fresh run rebuilds and asserts the 2022 tie census and counterfactual headline cells (Tables 1–2). It does **not** rebuild the 2018/2020 vintage table, the all-ties sensitivity, or the downstream-cutoff census; those shipped aggregates in `results/` are the record for those parts.

## Gates before Settled

Settled requires all of: (1) independent re-run from source data, (2) claims audit of this README against `results/`, (3) record-specific gates below, (4) promotion logged in `CHANGELOG.md`. Passing (1)+(2) alone does not make this record Settled.

- [x] Independent re-run: done 2026-12-30 (fresh CDC OneMap ArcGIS download, own exact-arithmetic code; every headline number matched exactly).
- [x] Claims/novelty audit: done 2026-12-30; fixes applied pre-publication.
- [x] Downstream-cutoff currency recheck: done 2026-12-30 (no funding cutoff live in an open round; all re-dated in text and uptake CSV; CDC map quartile boundary documented/current).
- [ ] Canonical-CSV parity: the 61 MB `SVI_2022_US.csv` download truncated repeatedly from this network, so verification used the CDC OneMap ArcGIS tract layer (84,120 rows, unique IDs) cross-checked against CSV header/partial rows; full CSV-vs-service equivalence is owed before Settled.

## Files

- `README.md` — this file.
- `CHANGELOG.md` — corrections/changes, dated, old → new.
- `DATA_PROVENANCE.md` — source, snapshot, access route, terms.
- `code/reproduce.py` — reproduction script (run via `reproduce.sh`).
- `results/aggregates_tie_census_2022.csv` — Table 1 aggregates, all 16 variables.
- `results/aggregates_counterfactual_2022.csv` — Table 2 aggregates, cutoffs, themes, sensitivity.
- `results/aggregates_vintages.csv` — 2018/2020/2022 vintage aggregates.
- `results/aggregates_uptake_cutoffs.csv` — downstream-cutoff uses with URLs and access dates.
- `figures/figure_zero_tie_share.png` — Figure 1; alt text in this README.
- `reproduce.sh`, `requirements.txt` — rebuild route.
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0` — see License.
- `ALLOWLIST.txt` — exact staging allowlist for this package.

## AI-use disclosure

Analysis, code and text were produced with AI assistance (Muse) under human direction (Tanmay Patil); all numbers were computed from the cited primary CDC data by the included script (2022) and the same method applied to the 2020/2018 services, and cross-validated against published SPL/RPL fields before use. Preliminary: independent rerun, claims/novelty audit, and cutoff-currency recheck logged 2026-12-30; canonical-CSV parity still owed before any Settled claim (see Gates). Status labels follow the repository definitions; status does not transfer through citation or linking.

## License

Code: MIT (`LICENSE-MIT`). Writing, tables, figures: CC BY 4.0 (`LICENSE-CC-BY-4.0`). Source data: CDC/ATSDR SVI data and documentation are U.S. Government work, public domain (cite CDC/ATSDR GRASP as requested on the download page); no source-data rights are granted by this package.

## How to cite

Cite this component record, not a synthesis/theme/guide page, for any specific number: Tanmay Patil, "Preliminary: CDC SVI zero-tie percentile floor — 46.20% of ranked tracts sit at percentile 0 for mobile homes," Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records — cite the version and commit you read. No DOI is assigned.

## Sources

- CDC/ATSDR SVI data and documentation (2022, 2020, 2018, 2000), accessed 2026-12-30: https://www.atsdr.cdc.gov/place-health/php/svi/svi-data-documentation-download.html
- SVI 2022 documentation: https://svi.cdc.gov/map/data/docs/SVI2022Documentation_5.17.2024.pdf
- SVI 2018 documentation: https://svi.cdc.gov/map25/data/docs/SVI2018Documentation_01192022_1.pdf
- SVI 2000 documentation: https://svi.cdc.gov/map25/data/docs/SVI2000Documentation-H.pdf
- SVI 2022 U.S. tract CSV (canonical): https://svi.cdc.gov/Documents/Data/2022/csv/states/SVI_2022_US.csv
- Prior art: https://link.springer.com/article/10.1007/s11069-026-08249-9 and https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0355673
- Downstream uses: see `results/aggregates_uptake_cutoffs.csv` for URLs and access dates.
