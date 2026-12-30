# Do not average raw NWSS site WVAL: a point mass at exactly 1.0 and an astronomical tail in CDC's open wastewater file

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, 2026-12-30. Not peer-reviewed. Not clinical guidance. Preliminary is this repository's internal status label; a future “Settled” label would likewise be an internal reproducibility/status designation, not peer review.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. No first/discovery/priority claim. Status does not transfer through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) · [Key numbers](#key-numbers) · [Claim](#claim) · [Supporting checks](#supporting-checks) · [Methods](#methods) · [Limitations](#limitations) · [Prior work / CDC credits](#prior-work--cdc-credits) · [Reproduction](#reproduction) · [AI-use disclosure](#ai-use-disclosure) · [Repository layout](#repository-layout) · [How to cite](#how-to-cite) · [License](#license)

## In plain language

The US Centers for Disease Control and Prevention (CDC) National Wastewater Surveillance System (NWSS) publishes a weekly "wastewater viral activity level" (WVAL) for each sampling site, for influenza A, respiratory syncytial virus (RSV), and SARS-CoV-2. WVAL compares a site's current virus level with that site's own typical low level over the past 24 months. CDC's own state and national summaries take the **median** across sites, and that is the safe way to use the numbers.

This record is a warning label for anyone re-using the open site-level file. Two things in that file will silently wreck a naive analysis:

1. **A point mass at exactly 1.0** (not a hard floor: 0.37% of flu and 0.52% of RSV site-weeks are below 1.0, mostly State_Territory-sourced). Influenza A WVAL is exactly 1.0 in **57.2%** of pooled site-weeks and RSV in **59.1%** (SARS-CoV-2: 13.0%; 2026 alone: flu 62.5%, RSV 65.3%, SARS-CoV-2 26.1% — the pooled share mixes years as the network and baselines changed). Values just below or above 1.0 are rare for flu/RSV (under 1% in 0.9–1.1 excluding exactly 1.0), so this is a spike, not rounding. Because the pooled share at exactly 1.0 exceeds half for flu/RSV, the all-sites weekly median (constructed here across all reporting sites; not CDC's published jurisdictional median) is pinned at exactly 1.0 in about two-thirds of weeks since 2024 (flu 103/155, RSV 107/155). In those pinned weeks the median share of sites simultaneously "Very High" is small (flu 0.43%, RSV 2.15%; maxima 4.0% and 15.0% in single weeks). A median of 1.0 does **not** mean nothing is happening anywhere.
2. **An astronomical upper tail.** The largest RSV site WVAL is **2.66×10²¹**; the largest flu value is 6.9×10⁸. The tail is current, not historical: in the most recent week in the file (ending 2026-12-19) one New York RSV site reads 1.66×10¹². So in tail weeks an **arithmetic mean** of raw site WVAL — including a population-weighted mean — is dominated by one or a few sites and cannot be read as an activity level. Since 2024, the weekly all-sites mean/median ratio reaches a 90th percentile of **61× (flu)** and **32× (RSV)**, but only 1.8× for SARS-CoV-2; the top 1% of sites supply a median 17.5% (flu) / 23.4% (RSV) of the weekly sum (90th percentile ~95%). This hazard is live, not hypothetical: at least one state health department publishes a population-weighted average WVAL (Rhode Island; see Prior work), while sophisticated re-users already guard against it by median aggregation and tail exclusion (FluFollower; see Prior work). No evidence is claimed that any published state value was actually distorted.

**CDC's own published levels are not distorted by this.** CDC aggregates by median and publishes categories; applying CDC's published thresholds to the raw site values reproduces the file's category on **603,133/603,133 rows (0 mismatches)**. The hazard is downstream: a re-user who averages raw site WVAL, or who reads a floor-pinned median as "no activity." CDC's WVAL methods page (https://www.cdc.gov/wastewater/about/wval.html, updated Aug 25, 2026; checked in full 2026-12-30) does not mention the 1.0 point mass, state the exponential transform documented in older sources, or warn against averaging raw site WVAL (see Prior work). Aggregate WVAL by median/category, or on the log scale — never by arithmetic mean of raw site values.

## Key numbers

On a phone, this table may scroll sideways; read each row in full, with its labels and qualifiers, before quoting a number. "p99" is the 99th percentile (99% of site-weeks are at or below it); "p90" likewise for 90%. Maxima are in scientific notation: 2.66×10²¹ means 2.66 followed by 21 zeros, roughly.

| Pathogen | Site-weeks | Sites | Exactly 1.0 | Below 1.0 | Median | p99 | Max | Weekly mean/median p90 (2024+) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Influenza A | 164,485 | 1,390 | **57.2%** | 0.37% | 1.0 | 54.3 | 6.91×10⁸ | **61.1×** |
| RSV | 147,788 | 1,297 | **59.1%** | 0.52% | 1.0 | 59.7 | **2.66×10²¹** | **32.4×** |
| SARS-CoV-2 | 290,860 | 1,789 | 13.0% | 4.22% | 4.77 | 49.3 | 7.12×10⁵ | 1.8× |

Unit of analysis: site-week (603,133 rows, weeks ending 2022-01-01–2026-12-19; RSV from 2022-03-05), CDC dataset `atcp-73re`, vintage 2026-12-29 (see [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md)). Mean/median p90 is over 155 national weeks per pathogen from 2024-01-01, all sites reporting that week.

![Preliminary, not peer-reviewed. Bar chart: share of site-weeks at exactly WVAL 1.0 is 57.2% for influenza A, 59.1% for RSV, 13.0% for SARS-CoV-2; labels give the weekly mean-to-median ratio 90th percentile since 2024 as 61.1× flu, 32.4× RSV, 1.8× SARS-CoV-2.](figures/fig1-point-mass-and-mean.png)

**Figure in words and numbers:** three bars showing the share of site-weeks at exactly WVAL 1.0 — influenza A 57.2%, RSV 59.1%, SARS-CoV-2 13.0% — each labelled with its weekly mean-to-median ratio 90th percentile since 2024 (61.1×, 32.4×, 1.8×). Figure 1; source `results/table1_distribution.csv` and `results/table2_naive_mean_damage.csv`; regenerate with `bash reproduce.sh`. Preliminary; CDC's own median-based levels are not distorted by this (see Supporting checks).

**What a naive mean-user gets wrong, concretely.** Week ending 2026-12-19, RSV, 807 sites: median WVAL = 1.0 ("Very Low"), 53.3% of sites exactly 1.0, 15.0% of sites "Very High" — yet the arithmetic mean is 2.05×10⁹ and the population-weighted mean 5.06×10⁸ (both far above the "Very High" threshold of 8.1). One site (1.66×10¹²) is essentially the entire mean; dropping it collapses the mean to ~8.2, and Winsorizing at the weekly 99th percentile gives ~7.2 ("High") — still not the median category. At state-week level (2024+, ≥5 sites), the category implied by the mean differs from the median-implied (CDC) category in **19.0% (flu, 6,143 state-weeks) / 32.6% (RSV, 5,674) / 34.3% (SARS-CoV-2, 6,705)** of state-weeks — but most of that discordance is one category, as expected under ordinary right skew: SARS-CoV-2, with a tame 1.8× mean/median p90, has the *highest* any-category discordance and acts as a skew control. The tail-driven hazard is the **≥2-category** discordance: **4.7% flu / 12.3% RSV / 2.1% SARS-CoV-2**; the mean reads "Very High" while the median reads "Very Low/Low" in 1.29% / 4.35% / 0.31%.

**Words used below:** *site-week* — one site's WVAL for one pathogen in one week; *point mass / floor* — the spike of values at exactly 1.0 (observed, mechanism undocumented — see Limitations); *pinned median* — a weekly median equal to exactly 1.0; *naive mean* — an arithmetic (or population-weighted) average of raw site WVAL, the re-use error quantified here; *SD* — standard deviation, a measure of a site's usual week-to-week spread; *LOD* — limit of detection, the lowest virus level a lab test can reliably detect; *Winsorizing* — capping extreme values at a chosen percentile instead of using them as-is; *Socrata* — the software platform CDC uses to publish this dataset as a downloadable table/API; *WWTP* — wastewater treatment plant, i.e. a sampling site.

**Public data:** CDC dataset `atcp-73re`, https://data.cdc.gov/resource/atcp-73re.json — see [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md). Derived aggregates only are bundled in `aggregates/`; no raw bulk site-level file is redistributed here.
**Licenses:** code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures, and derived aggregate data CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)); CDC source data remain under CDC's terms and are credited, not relicensed.
**Reproduce (one command, from this folder):** `bash reproduce.sh` — stdlib-only Python, offline, recomputes both tables and the figure from the bundled aggregates and asserts the headline values.

## Claim

In CDC's open NWSS site-level file (603,133 site-weeks, 2022–2026, vintage 2026-12-29), influenza A and RSV WVAL sit at exactly 1.0 in 57.2% and 59.1% of pooled site-weeks (2026: 62.5% / 65.3%), pinning the all-sites weekly median (not CDC's jurisdictional median) at 1.0 in about two-thirds of weeks since 2024, while an extreme upper tail consistent with near-zero site denominators under the exponential transform (site SDs/baselines are not in the open file, so the mechanism is not proven per site; max RSV 2.66×10²¹; 1.66×10¹² in the most recent week) makes arithmetic or population-weighted means of raw site WVAL unreadable as activity levels in tail weeks (weekly mean/median p90 61× flu / 32× RSV / 1.8× SARS-CoV-2 since 2024; top 1% of sites supplying a median 17.5%/23.4%, p90 ~95%, of the weekly sum; mean-implied state-week category differs from the median-implied (CDC) category in 19.0% flu / 32.6% RSV / 34.3% SARS-CoV-2 of 2024+ state-weeks with ≥5 sites, of which ≥2 categories in 4.7% / 12.3% / 2.1% — discordance alone is expected under skew, SARS-CoV-2 is the skew control, and the flu/RSV hazard is its tail-driven magnitude). Not claimed: that CDC's published state/national levels are distorted (they are medians/categories and are tail-immune — falsification check below), that the 1.0 spike's mechanism is known, or anything clinical. Live dashboards already name and guard the 1.0 floor (FluFollower, Dec 2026) and at least one state publishes a population-weighted average (Rhode Island); this record's contribution is quantification of the point-mass share, tail magnitude, and mean-poisoning in the open file, not first awareness. No published quantification of those magnitudes was found in searches dated 2026-12-30 (queries in Prior work); that is a statement about those searches, not a priority claim.

## Supporting checks

- **Falsification — CDC medians/categories are undistorted.** Thresholds from CDC's August 2026 methods page (Very High: flu >15.6, COVID-19 >11.6, RSV >8.1, with the full five-category cut points) applied to raw `site_wval` reproduce `site_wval_category` on 603,133/603,133 rows. CDC aggregates state = median of sites, national = median of jurisdictional WVALs (August 2026 change). The only averaging CDC documents is within site-week (Step 5), upstream of the published value. Any "CDC aggregate is distorted by the tail" framing is killed by this check and must not be revived.
- **The floor is source-dependent, not a universal hard floor.** Several source strata never go below 1.0 at all (min exactly 1.00, 0.00% below: flu/RSV CDC_Verily and most multi-source combinations, RSV WastewaterSCAN-only); the below-1.0 values come almost entirely from State_Territory-only rows (flu 0.52% of that stratum, RSV 0.79%) and, for SARS-CoV-2, broadly (CDC_Biobot 14.8% below 1.0, only 0.57% exactly 1.0, vs State_Territory 16.5% exactly 1.0). See `aggregates/by_source.csv`. Do not pool-claim a single censoring rule.
- **Floor persistence and trend.** P(=1.0 next week | =1.0 this week, adjacent weeks, same site) = 86.1% flu / 86.2% RSV / 65.0% SARS-CoV-2. Floor share rises by year (flu 33.8% in 2022 → 62.5% in 2026; RSV 15.7% → 65.3%; SARS-CoV-2 3.4% → 26.1%; `aggregates/by_year.csv`) — partly network/pathogen-mix change and baseline recalibration, not interpretable as pure biology.
- **Tail persistence and concentration.** The top-30 tail rows (`aggregates/top30_tail.csv`, hashed site IDs) are dominated by two Oklahoma RSV sites in autumn 2022 — a site state consistent with a near-zero denominator persisting for weeks, not one-off typos. Population-weighting does not rescue the mean (weekly pop-weighted mean/median p90 43.2× flu / 11.8× RSV); the largest tail sites serve populations of ~16k–37k (`aggregates/top30_tail.csv`).
- **Log scale.** ln(max) = 49.3 (RSV), 20.4 (flu), 13.5 (SARS-CoV-2). Under the older documented form WVAL = e^x with x in site-SD units, the RSV maximum is a ~49-SD excursion; exponentiation is the amplifier and arithmetic averaging of e^x is the re-use error. Geometric-mean/median weekly ratios are modest (2024+ weekly, positive values; median 1.17 flu / 1.21 RSV), confirming the damage is specific to arithmetic averaging.
- **Converse (median) failure.** In 2024+ pinned weeks (median exactly 1.0), the share of sites simultaneously Very High has median 0.43% (flu) / 2.15% (RSV), p90 1.44% / 5.72%, max 4.03% / 14.99%. CDC's site-density caveat partially covers interpretation, but not this floor-pinning arithmetic.
- **Negative result (kept):** site churn was checked in an earlier internal pass and did not materially move the median; that check is not bundled here and no churn claim is made. Do not revive a churn framing.

### Appendix update (December 30, 2026): where the tail lives, and what weighting does to the floor

**In plain language.** This appendix adds supporting checks to
the record above; it does not change its headline or status
(Preliminary, not peer-reviewed, not clinical guidance). Three
things a re-user of CDC's open site-level file should know.
First, the extreme values (site WVAL above 1,000) are not spread
evenly: about 7 in 10 come from just two states, Virginia and
Oklahoma, while large states such as California and Texas have
none — mechanism not identified; no disease-burden ranking
by state is licensed. Second, the share of site-weeks at
exactly 1.0 (the "floor" share) depends on weighting: counting
every site-week equally gives flu 57.2% and RSV 59.1%;
row-weighting by population served (repeated weeks re-count
population; not a share of people) gives 46.6% and 48.4% — about
11 percentage points lower. Which number you quote is your
weighting choice, not a property of the virus. Third, sites
serving larger populations sit at exactly 1.0 less often, and
that gradient remains in the survivor panel of long-running
sites in 2025 onward. CDC's own median-based published
levels are not distorted by any of this (see the falsification
check above); the hazard remains downstream averaging of raw
site values. Data vintage December 29, 2026 (603,133 rows, the
same vintage as the headline record); aggregates only, in
`results/`; recompute with `python3 code/04_appendix_reproduce.py`
(needs internet access to CDC's public Socrata API and the
`requests` package; it asserts the vintage and the headline
appendix counts, and will refuse to run on a newer vintage
until the numbers are re-derived).

**Appendix key numbers.** On a phone this table may scroll
sideways; read each row in full, with its qualifiers, before
quoting.

| Appendix result (vintage 2026-12-29) | Value |
|---|---|
| Site–pathogen-week rows with WVAL above 1,000, all sources (vintage 2026-12-29, 603,133 rows) | 387 total; Virginia 167 (43.2%), Oklahoma 112 (28.9%), together 279/387 (72.1%) |
| Jurisdictions with any site-week above 1,000 | 24 of 53; California (50,803 rows), Texas (28,845), Rhode Island (5,027) have zero |
| Flu tail above 1,000 from Virginia State_Territory-source rows | 161 of 267 national flu tail rows, including all 8 flu rows above 1,000,000 |
| RSV tail above 1,000 from Oklahoma State_Territory-source rows | 46 of 103 national RSV tail rows, including 33 of 39 RSV rows above 1,000,000 |
| Floor share (exactly 1.0), unweighted → population-weighted | flu 57.2% → 46.6%; RSV 59.1% → 48.4%; SARS-CoV-2 13.0% → 5.9% (unweighted shares are the published baseline above, not new) |
| Floor share by population served, 2025+, long-running sites only (at least 104 weeks; 2,846 of 4,476 site–pathogen combinations), smallest (<10k) → largest (at least 1M) | flu 67.7% → 39.2%; RSV 73.9% → 42.5%; SARS-CoV-2 40.6% → 3.7%; falls at every one of the five population steps |
| Tail by era | flu above-1,000 rows mostly 2024–25 (200 of 267; rate 23.1 per 10,000 in 2025, 5.8 per 10,000 in 2026 (partial/accruing panel year)); RSV above-1,000,000 rows mostly 2022 (22 of 39, when RSV rows numbered only 2,695) |

![Preliminary appendix, not peer-reviewed. Two bar charts. Panel A, tail concentration: of 387 site–pathogen-week rows with WVAL above 1,000 (vintage 2026-12-29), Virginia has 167 (43.2 percent), Oklahoma 112 (28.9 percent), and all other jurisdictions together 108 (27.9 percent). Panel B, floor share at exactly WVAL 1.0, unweighted versus population-weighted: influenza A 57.2 versus 46.6 percent, RSV 59.1 versus 48.4 percent, SARS-CoV-2 13.0 versus 5.9 percent. Full numbers in the appendix key-numbers table above.](figures/fig2-appendix-tail-and-floor.png)

**Figure in words and numbers:** Panel A has three bars —
Virginia 167, Oklahoma 112, all other jurisdictions combined
108 — summing to the 387 site–pathogen-week rows above 1,000 (vintage 2026-12-29, 603,133 rows). Panel B has
paired bars per pathogen: the unweighted floor share (flu
57.2%, RSV 59.1%, SARS-CoV-2 13.0%; the published baseline) and
the lower population-weighted share (46.6%, 48.4%, 5.9%).
Source: `results/state-tail.csv` and
`results/popweighted-floor.csv`; regenerate with
`python3 code/05_make_appendix_figure.py` (needs matplotlib,
offline). Descriptive only: no state ranking of disease burden
is licensed by Panel A, and no distorted published value is
shown by either panel.

**Appendix supporting checks, in detail:**

- **Tail is two-state concentrated.** Of 387 site–pathogen-week rows above
  1,000 (all sources; vintage 2026-12-29, 603,133 rows), Virginia holds 167 (43.2%) and Oklahoma
  112 (28.9%) — 279/387 (72.1%) in two states; only 24/53
  jurisdictions have any above-1,000 row, and California
  (50,803 rows), Texas (28,845), Rhode Island (5,027) have
  zero. Virginia State_Territory-source influenza A rows alone
  are 161 of the 267 national flu above-1,000 rows (including
  all 8 flu rows above 1,000,000); Oklahoma
  State_Territory-source RSV rows are 46 of 103 national RSV
  above-1,000 rows (including 33/39 RSV rows above 1,000,000).
  Descriptive only: mechanism not identified; no disease-burden
  ranking is licensed by this.
  (`results/state-tail.csv`, `results/va-ok-state-territory.csv`)
- **Era concentration differs by pathogen.** Flu above-1,000
  rows are mostly 2024–25 (89+111 = 200/267; rate falls to
  5.8/10,000 in 2026 (partial/accruing panel year) from 23.1/10,000 in 2025); RSV
  above-1,000,000 rows are mostly 2022 (22/39, when RSV rows
  numbered only 2,695). Tail counts pooled across years
  therefore mix panel eras; denominators are inseparable from
  these counts. (`results/year-tail.csv`)
- **Population weighting moves the flu/RSV floor about
  11 percentage points (SARS-CoV-2 about 7).** Exactly-1.0
  share unweighted (published baseline) vs
  row-weighted by population served (repeated weeks re-count
  population; not a share of people): flu 57.2% → 46.6%, RSV
  59.1% → 48.4%, SARS-CoV-2 13.0% → 5.9%. A re-user's weighting
  choice, not the field, decides which "floor share" they
  quote. (`results/popweighted-floor.csv`)
- **Floor-by-population gradient survives survivor-panel restriction.**
  In 2025+ rows from site–pathogen combinations with at least
  104 observed weeks (2,846/4,476 combinations), exactly-1.0
  share from smallest (<10k population served) to largest
  (at least 1M): flu 67.7% → 39.2%, RSV 73.9% → 42.5%,
  SARS-CoV-2 40.6% → 3.7%, monotone (falls at every step)
  across all five population bins — so the gradient is not
  only site entry/exit composition. Mechanism still not
  asserted. (`results/balanced-panel-gradient.csv`)
- **Tenure pattern is pathogen-opposite (sensitivity, not
  headline).** Above-1,000 rate by weeks since first observed
  in this dataset: flu peaks at 52–103 weeks (37.1/10,000,
  176/267 flu tail rows) vs 3.9/10,000 in the first 8 weeks;
  RSV peaks in the first 8 weeks (23.4/10,000) and falls to
  4.0/10,000 at 104+ weeks. Confounded by cohort entry timing
  (the Virginia/Oklahoma concentration above), left-censoring
  of first-observed dates (a site's first row here may not be
  its first week of operation), and calendar era; no
  new-site-baseline causal claim. (`results/tenure.csv`)
- **Carried checks (rerun exact, unchanged vintage; CSVs
  included so this appendix is self-contained).** Tail
  thresholds: above 10,000 = 146 rows (flu 78 / RSV 65 /
  SARS-CoV-2 3), above 1,000,000 = 47 (8/39/0); 90
  site–pathogen combinations above 1,000, of which 84/90 (93.3%)
  are State_Territory-only at combination grain (365/387 = 94.3%
  of rows); persistence 26/90 combinations at
  least 5 weeks = 68% of tail rows; floor-by-population
  gradient over all rows flu 65.1% → 36.4%, RSV 67.6% →
  41.6%, SARS-CoV-2 24.5% → 1.8%.
  (`results/tail-thresholds.csv`, `results/tail-persistence.csv`,
  `results/population-bins.csv`)

**Words added by this appendix:** *tail* — the extreme upper
end of site WVAL values (here, above 1,000). *Floor share* —
the share of site-weeks at exactly WVAL 1.0. *Population-
weighted* — each site–pathogen-week row counts in proportion to
the population its site serves (repeated weeks re-count population;
not a share of people), instead of counting equally.
*Tenure* — weeks since a site–pathogen combination was first
observed in this dataset (not necessarily since it started
operating). *Left-censoring* — the true start may predate the
first observed row. *Vintage* — the exact dated version of
CDC's file these numbers came from; later vintages will drift.
*Site-week* and *WVAL* are defined in "In plain language"
above. Mpox, measles, and H5 have no WVAL field in this dataset
and are out of scope.

## Methods

Source: CDC Socrata dataset `atcp-73re` ("CDC Wastewater Viral Activity Level for SARS-CoV-2, Influenza A and RSV"), pulled fresh 2026-12-30 via https://data.cdc.gov/resource/atcp-73re.json (columns: state_territory, site, population_served, source, week_end, site_wval, site_wval_category, pathogen_target, date_included_in_wval; paginated 50,000; ordered by week_end, pathogen_target, site). Fresh pull: **603,133 rows, 0 missing site_wval, 0 duplicate site×week×pathogen**; by pathogen SARS-CoV-2 290,860, influenza A 164,485, RSV 147,788 — exact reproduction of the counts from the earlier pull of the same vintage. Metadata `rowsUpdatedAt` = 2026-12-29T16:03:07Z, the same vintage as that earlier pull, so this verifies exactness, not independence across vintages. Raw rows were held outside this package only and are not bundled; `code/02_fresh_pull_aggregate.py` regenerates the bundled aggregates from a fresh pull (pandas/numpy/requests), and `bash reproduce.sh` recomputes the headline tables offline from those aggregates (stdlib only) and asserts them. Categories use CDC's August 2026 thresholds. Weekly national statistics use all sites reporting that week; state-week statistics use 2024+ state-weeks with ≥5 sites. No modelling, no imputation.

## Limitations

- The mechanism of the exact-1.0 spike is **undocumented in open sources found** and is presented as an observed distributional fact. It is consistent with baseline/non-detect handling under an exponential transform (half-LOD substitution is documented in NWSS methods appendices), but source-dependence means a single intended rule is not established. Do not assert imputation/censoring as proven.
- Mean≠median category is partly expected for any right-skewed metric; even Winsorized and geometric means differ from the median. The claim is the *extreme magnitude and top-site dominance* of the arithmetic mean, not that any mean–median gap is an error. A re-user who follows CDC's documented median method is fine; this record warns users of the open file, whose metadata gives no such warning.
- Site SDs, baselines, and concentrations are not in the open file, so the near-zero-SD account of the tail is consistency, not per-site proof. The August 2026 Winsorization caps input *concentrations* at the 99th percentile of similarly grouped data; it does not cap published site WVAL, and a tiny site SD can still explode the ratio. CDC applies method updates to all historical data, so a pre/post-August-2026 split by week is not a method-vintage split and is not headlined.
- Historical values are recalibrated annually; all numbers are vintage 2026-12-29 and will drift. An independent rerun on 2026-12-30 (fresh download, same vintage, own code) reproduced every headline exactly; a new-vintage drift check is still owed before any status change.

## Prior work / CDC credits

- CDC, "Using the Wastewater Viral Activity Level" (published Aug 14, 2026; updated/reviewed Aug 25, 2026): WVAL = (current − baseline)/SD, baseline = 10th percentile of trailing 24 months, log-transform, extreme concentrations capped/Winsorized at the 99th percentile (August 2026: Winsorization instead of z>4 removal), new sites borrow lab baseline/SD (365d flu/RSV, 182d COVID-19), thresholds per pathogen, state/national aggregation by median (national = median of jurisdictional WVALs from August 2026), annual recalibration applied to all history, site-density caveat. [cdc.gov/wastewater/about/wval.html](https://www.cdc.gov/wastewater/about/wval.html) — **Checked in full 2026-12-30: the page does not mention a floor/point mass at 1.0, any censoring at baseline, the exponential transform, floor shares, tail magnitudes, or any warning against averaging raw site WVAL.**
- CDC dataset `atcp-73re` landing page and metadata: [dataset landing page](https://data.cdc.gov/Public-Health-Surveillance/CDC-Wastewater-Viral-Activity-Level-for-SARS-CoV-2/atcp-73re) and [dataset metadata API](https://data.cdc.gov/api/views/atcp-73re) — metadata defines Site_WVAL only as "the calculated site wastewater viral activity level"; no floor or anti-averaging documentation.
- Exponential form WVAL = e^x (x = SDs relative to baseline), documented in older/secondary sources, not the current CDC page: CDC 2024 via [arxiv.org/html/2512.01074](https://arxiv.org/html/2512.01074); "transformed to the linear scale" in CDC/state reports. Under e^x, 1.0 = exactly at baseline, and the Very-High thresholds are ln(15.6)=2.75 / ln(8.1)=2.09 / ln(11.6)=2.45 SD.
- Non-detect handling (half-LOD substitution before normalization) in NWSS methods appendices: [Research Square supplementary file](https://assets-eu.researchsquare.com/files/rs-11625409/v1/821f8582d6ae1dc6d43bf288.docx) — consistent with, not proof of, a low-end point mass.
- Spatial-aggregation literature noting WVAL's "highly variable performance at the individual WWTP level": [Springer article](https://link.springer.com/article/10.1186/s12982-026-02934-7); August 2026 changes blogged at [sharonlohr.com](https://www.sharonlohr.com/blog/2026/8/31/wastewater-viral-activity-level-maps). Live third-party dashboards already guard this: FluTrack/FluFollower's methodology (updated December 2026, https://flufollower.com/methodology/, checked 2026-12-30) aggregates NWSS by state median, names the "1.0 floor", excludes site values above 500 as data errors and drops sites repeating an identical above-floor value ≥3 reports; OutbreakLens (https://episurveillance.com/about-data/) and Data Driven Tech (https://data-driven.tech/data-lab/usa/health/) likewise use medians, explicitly "not an average". Conversely, Rhode Island Department of Health states it "calculates the statewide WVAL using a weighted average" (population-weighted across its facilities; https://health.ri.gov/data/wastewater-monitoring, checked 2026-12-30) — the estimator quantified here as tail-poisoned nationally; no evidence is claimed that Rhode Island's published values were distorted. This record's contribution is therefore quantification of the point-mass share, tail magnitude and mean-poisoning in the open file, not first awareness of the floor or of median aggregation.
- Searches 2026-12-30 (WVAL floor/1.0/non-detect; WVAL mean aggregation; WVAL limitations/caveats; atcp-73re data dictionary; "transformed to the linear scale"; CDC WVAL methods Winsorization) returned CDC's methods and caveats above but no source quantifying floor share, tail magnitude, or mean-vs-median poisoning in the open site-level file. Credit for the median method and caveats is CDC's; the quantification is this record's.

- **Appendix update (December 30, 2026): denominated downstream
  re-use receipt set (search-bounded; not a census of all re-users).** Mean-type WVAL aggregation (averaging site
  WVAL values, the re-use pattern this record warns against) is
  live in at least three US downstream products. Denominator,
  stated honestly: 10 named products with a stated WVAL
  aggregation method were found, of which one is CDC itself
  (the originator, not downstream); of the 9 non-CDC products,
  3 are mean-type, 3 median-guard, and 3 bounded/passthrough,
  plus 2 literature mean-aggregation items outside the
  denominator. This is search-bounded, not a census of all
  re-users. Every URL was fetched live (text only) on
  December 30, 2026; 10/10 resolve and 9/10 match the stated
  method exactly (CDC matches on median aggregation generally).
  Full list in [`RECEIPTS.md`](RECEIPTS.md).
  - Rhode Island statewide population-weighted average (already
    credited above; live re-verified):
    [Rhode Island wastewater monitoring](https://health.ri.gov/data/wastewater-monitoring).
  - California Cal-SuWers statewide/regional population-weighted
    average of sewershed WVALs (its own WVAL variant, outlier
    removal stated; dashboard updated December 25, 2026; live
    re-verified): [Cal-SuWers dashboard](https://skylab.cdph.ca.gov/calwws/).
  - oanor national endpoint serving "weekly median and mean
    site WVAL" (live re-verified):
    [oanor CDC wastewater API documentation](https://www.oanor.com/docs/cdc-wastewater-api).
  - **Qualifier, inseparable:** California and Rhode Island have
    zero above-1,000 rows in the CDC field this vintage, so no
    distorted California/Rhode Island published value is shown;
    the oanor national mean is tail-exposed in principle
    (Virginia/Oklahoma rows enter it) but its distortion
    magnitude was not audited (the endpoint requires an API
    key). This is an availability/method receipt only, not a
    shown distorted value.
  - Median-guard products (OutbreakLens; FluFollower, which
    also excludes site values above 500; South Carolina) and
    bounded category-rank averaging (Pipeworx) show the guarded
    pattern is also common; see `RECEIPTS.md` for the full
    denominator, including bounded/passthrough products
    (Pipeworx, data.co, Pennsylvania PaWSS) and the two
    literature items.
  - No source was found reporting the exactly-1.0 floor share,
    the above-1,000,000 tail census, the Virginia/Oklahoma
    concentration, or the population gradient; the closest
    prior items are CDC's methods page and a category-threshold
    analysis, neither of which censuses the raw-field
    distribution (see `RECEIPTS.md`).

## Reproduction

```bash
bash reproduce.sh
```

Stdlib-only Python 3; runs offline from the bundled aggregates, rewrites `results/table1_distribution.csv`, `results/table2_naive_mean_damage.csv`, and `results/summary.json`, and asserts: flu 57.2% / RSV 59.1% exactly 1.0, RSV max 2.66×10²¹, weekly mean/median p90 61×/32×, 603,133 rows with 0 category mismatches, state-week mean-category discordance 19.0%/32.6%/34.3%. Prints `HEADLINE_ASSERTS=PASS` and `REPRODUCE_STATUS=AGGREGATES_ONLY` on success (offline from bundled aggregates; the fresh-pull path is `code/02_fresh_pull_aggregate.py`, and an independent fresh-download rerun on 2026-12-30 reproduced every headline exactly at the same vintage). Figure 1 PNG regenerates with `python3 code/03_make_figure.py` (matplotlib). `code/02_fresh_pull_aggregate.py` regenerates `aggregates/` aggregates from live Socrata (raw held outside the package; that optional script needs pandas/numpy/requests — see `requirements.txt`). No install step is needed for `bash reproduce.sh` itself.

Owed before any Settled status: new-vintage drift check (independent same-vintage rerun and claims/attacker audits were done 2026-12-30, pre-publication).

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil), including literature search, code drafting, analysis execution, and drafting, under human direction. Responsibility for the work is Tanmay Patil's. Numbers were recomputed from the bundled aggregates and are asserted by `reproduce.sh`; the fresh pull reproduced prior counts exactly.

## Repository layout

- `README.md` — this record. `DATA_PROVENANCE.md` — sources, pull date, hashes, terms. `CHANGELOG.md` — dated changes.
- `code/01_primary_analysis.py` — stdlib pipeline. `code/02_fresh_pull_aggregate.py` — fresh Socrata pull → aggregates. `code/03_make_figure.py` — Figure 1 PNG (matplotlib). `reproduce.sh` — one command. `requirements.txt`.
- `aggregates/` — derived aggregates only (distribution, by-source, by-year, weekly national, state-week 2024+ ≥5 sites, top-30 tail with hashed site IDs, pull summary). `aggregates/README.txt` — why no raw bulk data.
- `results/` — headline tables + summary JSON. `figures/fig1-point-mass-and-mean.png` (alt text in README above).
- Appendix update: `RECEIPTS.md` — search-bounded downstream re-use receipt set; `code/04_appendix_reproduce.py` (internet, vintage-asserting) + `code/05_make_appendix_figure.py`; `figures/fig2-appendix-tail-and-floor.png`; appendix aggregate CSVs in `results/`.

## How to cite

This is a preliminary, non-peer-reviewed research record. If you use these results, cite the record and its status, e.g.:

> Patil, T. (2026). *Do not average raw NWSS site WVAL: a point mass at exactly 1.0 and an astronomical tail in CDC's open wastewater file* (Preliminary research record, Biology Research Records, December 30, 2026). Preliminary research record (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil), December 30, 2026. Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records/tree/main/nwss-wval — cite the version/commit you read; no DOI is assigned.

Cite CDC NWSS as the data source separately, per CDC terms, and carry the Preliminary status and the Limitations above with any reuse. Corrections are welcome via the repository issue tracker; please cite the commit and the exact number/table cell.

## License

Code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures, and derived aggregate data CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)); CDC source data remain under CDC's own terms and are not relicensed here.

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain language](#in-plain-language)
