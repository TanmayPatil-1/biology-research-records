# Preliminary: CDC PLACES county uninsured (ACCESS2) crude prevalence sits 3.149 percentage points below its age-adjusted value in the 2024 release only — a one-release anomaly, cause not established (pulled 2026-12-30)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 30, 2026. Not peer-reviewed. Not clinical or policy guidance. Numbers may change as checking continues. Aggregates only; no individual data.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim. Status does not transfer or inherit through citation, grouping, or linking.

## In plain language

CDC PLACES publishes model-based county estimates of the share of adults aged 18–64 with no health insurance (measure `ACCESS2`, for "access" to care), as both a crude prevalence (the plain estimated share) and an age-adjusted prevalence (the share recalculated as if every county had the same age mix). In the 2022, 2023, and 2025 releases we checked, the county crude value sits about half a percentage point (pp) below the age-adjusted value. In the **2024 release only** (2022 survey data), the county crude values sit about **3.1 pp below** the age-adjusted values — roughly a quarter lower in relative terms — while the age-adjusted values, and the crude values at census-tract and ZIP-code-area (ZCTA) level in the same release, follow the usual pattern. All means in this record are unweighted across counties (each county one observation); they describe the published county values, not the U.S. population, and are not an estimate of how far any true uninsured rate is misstated. Anyone comparing county crude uninsured rates between the 2024 and 2025 releases would see a large apparent increase that the age-adjusted series does not show — CDC cautions that PLACES' modelling procedure does not support tracking local change over time, so that comparison is shown only to display the internal inconsistency, not as a trend estimate; it covers the 2,956 counties with values in both releases (Kentucky and Pennsylvania counties are absent from 2023-survey measures in the 2025 release). **Inseparable qualifier: this is an inconsistency inside the published estimates, not a claim about the true uninsured rate in any county or year, and the wider-denominator explanation below is an inference, not a documented fact.**

![Preliminary grouped bar chart of CDC PLACES county uninsured (ACCESS2) unweighted county means, pulled 2026-12-30. Crude vs age-adjusted: 2022 release (2020 data) 16.142% vs 16.798%, gap −0.657 pp; 2023 release (2021 data) 11.683% vs 12.258%, gap −0.575 pp; 2024 release (2022 data) 8.737% vs 11.886%, gap −3.149 pp; 2025 release (2023 data) 11.142% vs 11.674%, gap −0.532 pp. Only the 2024 release shows the large gap. Preliminary.](figures/figure-places-access2-gap.png)

*Figure 1 (Preliminary). Blue bars: crude prevalence; red bars: age-adjusted prevalence. Each bar is the unweighted mean across counties with values in that release (county counts in Table 1), so each county counts once regardless of population. Source: `results/results.json`; regenerate the numbers with `./reproduce.sh`. Same numbers in Table 1.*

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

Table 1. County means, unweighted across counties with values (national summary row excluded).

| Release (data year) | Crude mean % | Age-adj. mean % | Crude − age-adj. (pp) |
|---|---:|---:|---:|
| 2022 release (2020) | 16.142 | 16.798 | −0.657 |
| 2023 release (2021) | 11.683 | 12.258 | −0.575 |
| **2024 release (2022)** | **8.737** | **11.886** | **−3.149** |
| 2025 release (2023) | 11.142 | 11.674 | −0.532 |

| Release (data year) | Counties n | Mean crude/age-adj. ratio |
|---|---:|---:|
| 2022 release (2020) | 3,143 | 0.958 |
| 2023 release (2021) | 3,076 | 0.949 |
| **2024 release (2022)** | **3,144** | **0.735** |
| 2025 release (2023) | 2,956 | 0.951 |

Release-to-release change, 2024 → 2025 releases, 2,956 counties present with values in both (Kentucky/Pennsylvania counties are absent from 2023-survey measures in the 2025 release; one further county is suppressed):

- Crude: mean change **+2.226 pp**, median +2.2 pp, **94.6%** of counties increase.
- Age-adjusted: mean change **−0.453 pp**, median −0.2 pp, 43.2% of counties increase.
- Among 2,176 counties where both changes are at least 0.5 pp in magnitude, crude and age-adjusted changes disagree in sign in **1,136 (52.2%)**. The next-largest sign-disagreement share is 7.38% (ARTHRITIS, 157/2,127; independently re-verified 2026-12-30), and ≤0.8% for every other comparable measure (five carry-forward measures have zero qualifying pairs, so the share is undefined for them, not 0%).

Uniqueness across measures (2024 → 2025 releases, 39 measures present in both; `ISOLATION` was renamed `LONELINESS`): the change in the mean crude−age-adjusted gap is 2.617 pp for `ACCESS2`; the next largest is 0.502 pp (`BPMED`, blood-pressure medication), and the median measure changes by about 0.05 pp (see `results/gap_change_by_measure.json` and `results/all_measure_change_2024_2025.json`).

Other geographies, same 2024 release: tract and ZCTA files publish crude values only (CDC publishes age-adjusted estimates only at county and place level), so no crude−adjusted gap can be computed there; their unweighted crude means are continuous between the 2024 and 2025 releases (tract 11.478% → 11.336%; ZCTA 10.025% → 9.951%, on differing counts), i.e. no dip in level. Place level (checked 2026-12-30, dataset `sd8v-uq83`): paired n=28,650, crude 10.304%, age-adjusted 10.885%, gap −0.581 pp, ratio 0.951 — normal, matching place 2025 (−0.580 pp) and county 2025 (−0.532 pp). The anomaly is therefore specific to the county file's 2024 crude values, as far as checked (county, place, tract, ZCTA).

Context that is documented and is **not** part of the claim: five measures in the 2025 release are exact carry-forwards of 2022-survey estimates (county values identical to the 2024 release in 100% of counties), Kentucky/Pennsylvania are missing from 2023-survey measures, and CDC cautions against using PLACES to track local change over time. Those features are in CDC's release notes (as checked in the files pulled 2026-12-30); no published erratum for the ACCESS2 county-crude dip was found in CDC release notes/FAQ and web search on 2026-12-30 — absence of a found erratum is not proof none exists.

## Claim

County-level `ACCESS2` crude prevalence in the PLACES 2024 release (dataset `fu4u-a9bh`, data year 2022) is inconsistent with (a) its own age-adjusted counterpart in the same release, (b) the crude values in the 2022, 2023 and 2025 releases, and (c) place/tract/ZCTA values in the 2024 release: the crude−age-adjusted gap is −3.149 pp in the 2024 release versus about −0.53 to −0.66 pp in the other three releases checked — an excess of roughly 2.6 pp (unweighted county means). The pattern is consistent with — but does not prove — the 2024 county crude values having been poststratified (weighted up from the survey sample to the population) over a wider age denominator than 18–64 (for example all adults 18+, which adds the near-universally insured 65+ group; inference, labelled as such — we did not test this mechanism against population age shares, and other processing errors with the same footprint cannot be excluded from public data alone). We do not claim to know CDC's internal cause, and we found no published erratum as of 2026-12-30 (search-bounded; see Limits).

### What this does not claim

- No claim about the true uninsured rate in any county or year; PLACES values are model-based small-area estimates, not counts.
- No claim that CDC has confirmed an error, or that the wider-denominator mechanism is the actual cause.
- No claim beyond the geographies checked: county (anomalous), place (normal gap), tract/ZCTA (crude level only, no dip).

### Qualifiers that must travel with any quoted number

1. Means are unweighted across counties with values (each county one observation, national summary row excluded); they describe the published county values, not the US population.
2. Release year is not data year: the anomalous "2024 release" carries 2022 survey data. Quote both.
3. Numbers are as pulled 2026-12-30; release datasets can be updated in place, so re-pull before citing as current.
4. Novelty is search-bounded: no published erratum or prior quantification of this dip was found in the bounded search described in Limits; that is not proof none exists.

## Words used

- **PLACES** — CDC's "Population Level Analysis and Community Estimates" program: model-based health estimates for counties, tracts, and other small areas, built mainly from the Behavioral Risk Factor Surveillance System (BRFSS) survey.
- **ACCESS2** — the PLACES measure code for "current lack of health insurance among adults aged 18–64."
- **Crude prevalence** — the estimated share as-is, without adjusting for age mix.
- **Age-adjusted prevalence** — the estimated share recalculated against a standard age distribution, so places with older or younger populations can be compared.
- **pp** — percentage points: the arithmetic difference between two percentages.
- **ZCTA** — ZIP Code Tabulation Area, the Census Bureau's area approximation of a ZIP code.
- **Poststratification** — weighting survey-based estimates so they match known population totals for groups such as age bands; the choice of which groups (the denominator) changes the result.
- **Socrata** — the open-data platform hosting data.cdc.gov; each dataset has a short ID such as `fu4u-a9bh`.

## Methods

- Sources (open, public domain): data.cdc.gov Socrata datasets county 2022 release `duw2-7jbt`, 2023 `h3ej-a9ec`, 2024 `fu4u-a9bh`, 2025 `swc5-untb`; tract 2024 `ai6z-tcin`, 2025 `cwsq-ngmh`; ZCTA 2024 `4r2x-hcfq`, 2025 `qnzd-25i4`. Pulled 2026-12-30. See `DATA_PROVENANCE.md` and Sources for public links.
- County rows are 5-digit FIPS `locationid`; the national summary row (`locationid` 59) is excluded from all county means.
- Means are unweighted across counties (each county one observation); they describe the published county values, not the US population.
- `code/reproduce.py` re-pulls the ACCESS2 county subsets and tract/ZCTA aggregates from Socrata and asserts the headline numbers within rounding. The all-measure tables (`results/all_measure_change_2024_2025.json`, `results/gap_change_by_measure.json`) come from full county downloads of the 2024 (240,886 rows) and 2025 (229,298 rows) releases and are shipped as aggregates; the default reproduce run does not rebuild those two tables (see Reproduce).

## Limits — read before citing

- **Inseparable qualifier (repeated): this is an inconsistency inside the published estimates, not a claim about the true uninsured rate in any county or year, and the wider-denominator explanation is an inference, not a documented fact.**
- The wider-denominator explanation is an inference from the size and shape of the dip (ratio 0.735 vs ~0.95 in adjacent releases), not a documented fact. A different processing error with the same footprint cannot be excluded from public data alone.
- Erratum search was bounded (CDC release notes/FAQ and web search, 2026-12-30); absence of a found erratum is not proof none exists.
- The 2024 release was the first to use 2020 Census population data and Connecticut planning regions as county equivalents, so county sets differ slightly across releases; this does not account for a gap shift of this size, but means are over the counties present in each release.
- Population-weighted sensitivity was not computed; every mean is explicitly unweighted across counties.
- Release datasets can be updated in place on Socrata; numbers are as pulled 2026-12-30 and must be re-pulled before any publication or citation as current.
- CDC cautions against using PLACES to track local change over time; this record audits the published values' internal consistency, it does not endorse trend use.

## Prior work

CDC's own release notes document the neighbouring features that are explicitly not part of this claim: exact carry-forward measures in the 2025 release, Kentucky/Pennsylvania absence from 2023-survey measures, and the caution against tracking local change over time. No published erratum or prior quantification of the ACCESS2 county-crude dip in the 2024 release was found in the bounded search (CDC release notes/FAQ and web search, 2026-12-30). The residue claimed here is only the quantified one-release inconsistency above. No priority claim is made.

## Reproduce

```sh
./reproduce.sh
```

One command; Python 3 standard library only (see `requirements.txt`). It downloads the public ACCESS2 county subsets and tract/ZCTA aggregates from data.cdc.gov (dataset IDs in Methods), prints aggregates only, asserts the headline county gaps and tract/ZCTA means within rounding, prints MATCH/DRIFT per checked cell, and exits non-zero on drift. No raw rows are saved into this package.

Expected runtime: about a minute on a normal connection (four county subsets plus tract/ZCTA aggregate queries).

REPRODUCE_STATUS: **PARTIAL.** A fresh run rebuilds and asserts the Table 1 county means/gaps, the 2024→2025 crude and age-adjusted mean changes and sign-disagreement count, and the tract/ZCTA crude means. It does **not** rebuild the two all-measure tables in `results/` (uniqueness across 39 measures), which came from full county downloads of the 2024 and 2025 releases; those shipped aggregates are the record for that part until a full-pull mode is added and checked.

## Gates before Settled

Settled requires all of: (1) independent re-run from source data, (2) claims audit of this README against `results/`, (3) record-specific gates below, (4) promotion logged in `CHANGELOG.md`. Passing (1)+(2) alone does not make this record Settled.

- [x] Independent re-run: done 2026-12-30 (fresh Socrata JSON pull, own code path; all headline numbers matched exactly, including the all-measure gap-change table; one comparison sentence corrected — ARTHRITIS sign-disagreement 7.38%).
- [x] Claims/novelty audit: done 2026-12-30; fixes applied pre-publication.
- [x] Place-level 2024 `ACCESS2` check (dataset `sd8v-uq83`): done 2026-12-30, gap −0.581 pp (normal).
- [x] Re-pull on publication date (2026-12-30): anomaly still present; 2024 dataset `fu4u-a9bh` rowsUpdatedAt 2025-09-11, not corrected in place as of the pull.
- [ ] Population-weighted sensitivity; mechanism test against population age shares (owed before Settled).

## Files

- `README.md` — this file.
- `CHANGELOG.md` — corrections/changes, dated, old → new.
- `DATA_PROVENANCE.md` — source, snapshot, access route, terms.
- `code/reproduce.py` — reproduction script (run via `reproduce.sh`).
- `results/results.json` — headline county aggregates quoted above.
- `results/gap_change_by_measure.json` — per-measure gap-change aggregates (39 measures).
- `results/all_measure_change_2024_2025.json` — per-measure change aggregates, 2024 → 2025 releases.
- `figures/figure-places-access2-gap.png` — Figure 1; alt text in this README.
- `reproduce.sh`, `requirements.txt` — rebuild route.
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0` — see License.
- `ALLOWLIST.txt` — exact staging allowlist for this package.

## AI-use disclosure

This record was produced with substantial AI assistance (Muse, directed by Tanmay Patil): candidate generation, data pulls, analysis code, and drafting were AI-performed; claims are limited to the aggregates above and remain Preliminary until the gates listed are met. Checking recorded for this record: independent fresh-pull re-run, claims/novelty audit, place-level check, and same-day re-pull, all 2026-12-30 (see Gates). Status labels follow the repository definitions; status does not transfer through citation or linking.

## License

Code: MIT (`LICENSE-MIT`). Writing, tables, figures: CC BY 4.0 (`LICENSE-CC-BY-4.0`). Source data: CDC PLACES datasets are listed public domain at dataset level (cite CDC PLACES, the release, and dataset IDs above; pulled 2026-12-30); no source-data rights are granted by this package.

## How to cite

Cite this component record, not a synthesis/theme/guide page, for any specific number: Tanmay Patil, "Preliminary: CDC PLACES county uninsured (ACCESS2) crude prevalence sits 3.149 percentage points below its age-adjusted value in the 2024 release only," Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records — cite the version and commit you read. No DOI is assigned.

## Sources

- CDC PLACES county data, 2024 release (2022 data), dataset `fu4u-a9bh`: https://data.cdc.gov/resource/fu4u-a9bh.csv (pulled 2026-12-30)
- CDC PLACES county data, 2022 release `duw2-7jbt`, 2023 release `h3ej-a9ec`, 2025 release `swc5-untb`: https://data.cdc.gov/resource/duw2-7jbt.csv , https://data.cdc.gov/resource/h3ej-a9ec.csv , https://data.cdc.gov/resource/swc5-untb.csv (pulled 2026-12-30)
- CDC PLACES tract data, 2024 release `ai6z-tcin`, 2025 release `cwsq-ngmh`: https://data.cdc.gov/resource/ai6z-tcin.csv , https://data.cdc.gov/resource/cwsq-ngmh.csv (pulled 2026-12-30)
- CDC PLACES ZCTA data, 2024 release `4r2x-hcfq`, 2025 release `qnzd-25i4`: https://data.cdc.gov/resource/4r2x-hcfq.csv , https://data.cdc.gov/resource/qnzd-25i4.csv (pulled 2026-12-30)
