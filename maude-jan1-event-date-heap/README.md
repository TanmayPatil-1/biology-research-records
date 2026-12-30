# MAUDE event dates heap on Jan 1 / first-of-month: death-coded composition differs, long lag (Preliminary)

**Status: Preliminary** — aggregate audit of openFDA MAUDE records,
2026-12-30, snapshot `last_updated 2026-12-09`; counts will drift as
openFDA updates. Not peer-reviewed. Not clinical guidance, and not a
device or manufacturer safety ranking. Not yet Settled: full-text
uptake sweep beyond this convenience census, deduplication and
death-outcome sensitivities are owed (see Limitations).

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil); responsibility for the work is Tanmay Patil's. No
first/discovery/priority claim. Status does not transfer through
citation, grouping, or linking.

## Summary first (plain language)

Plain claim: in openFDA `device/event` (FDA MAUDE;
[API endpoint](https://api.fda.gov/device/event.json)), `date_of_event` is not a clean
incident date. It is the only MAUDE date field that heaps on Jan 1, and its
first-of-month elevation is likewise the largest — the signature of
year-only / month-only knowledge (or a retrospective study/registry
window) being defaulted to Jan 1 / the 1st. The Jan-1 slice is
disproportionately death-coded and long-lag, but that enrichment is
compositional: within product code, Jan-1 records are not generally
more death-coded than other dated records (standardized ratio ~1.0,
below). Day-level seasonality, time-to-event, reporting-lag, or
death-timing analyses on `date_of_event` that do not flag/exclude
Jan-1 and first-of-month defaults will manufacture a New Year spike
that is disproportionately death-coded. Timing within the year is
where the distortion is largest. Annual counts by event year are less
affected when Jan 1 is a year-only placeholder for an event in that
year (~1.1% of dated reports pooled), but study-window-start dates
can also shift records into earlier years than the true event.
Event-year cohorts are right-truncated at the snapshot date (older
years have had longer for retrospective records to arrive), so the
declining Jan-1 share over 2015-2025 should not be read as the
practice disappearing.

This is a reporting artifact, not evidence of fabrication, and not a
device or manufacturer safety ranking. MAUDE cannot support incidence or
causality; openFDA counts are unvalidated per its disclaimer.

Unit of counting: openFDA records as returned by the count/total
endpoints. Records are not deduplicated by report number and are not
distinct clinical events or patients: the same event can be reported by
more than one party, and bulk literature/registry submissions contribute
many records per source. Follow-up information may be incorporated into
an existing record rather than appearing separately (openFDA overview).
All shares below are shares of records in the stated denominator.
"Death share" throughout = share of records with `event_type = Death`
among records with an event-type value. This is a coding field, not a
verified fatality count: deaths can be coded under other event types,
and a Death-coded record does not establish that the device caused the
death.

**Terms in plain language:** MAUDE (Manufacturer and User Facility
Device Experience) is the FDA database of medical-device adverse-event
reports (MDRs); openFDA is the FDA's public API over it. A date "heaps"
when far more reports than expected carry one particular date — here
Jan 1 and the 1st of the month — which is what happens when only the
year (or month) is known and the missing part is filled in with the
first possible day. "Reporting lag" is the time from the event date to
the date FDA received the report. "Death share" is the percentage of
records in a slice coded `event_type = Death` (among records with an
event type); it is not a death rate for any device.

![Bar chart of the share of dated MAUDE reports from 2015 to 2025 pooled, by day of month of the event date. Day 1 stands out at 5.59 percent of dated reports, about 1.75 times the median day, while most other days are near 3.2 percent, day 15 is mildly elevated at 3.56 percent, and day 31 is low at 1.73 percent.](figures/fig1-day-of-month.svg)

*Figure 1 alt text: pooled day-of-month shares of `date_of_event`
(2015-2025); day 1 = 5.59% (971,003 reports, 1.75x the median
day-of-month), day 15 = 3.56%, day 31 = 1.73% (only seven months have a
31st). Full data in `results/day_of_month_pooled.csv`.*

## Key numbers (2015-2025, openFDA last_updated 2026-12-09; independent rerun reproduced the heap exactly)

Table 1. Selected years (full 2015-2025 series, including dated-report
counts, in `results/maude_jan1_by_year.csv`).

| Year | Jan-1 reports | Jan-1 share of dated | Jan 1 / median day | Death % Jan 1 | Death % other days |
|---|---|---|---|---|---|
| 2015 | 8,052 | 1.281% | 4.09x | 2.496% | 1.318% |
| 2018 | 16,361 | 1.690% | 5.63x | 1.167% | 0.918% |
| 2021 | 21,895 | 1.220% | 3.88x | 2.014% | 0.519% |
| 2024 | 23,190 | 0.894% | 2.89x | 1.859% | 0.391% |
| 2025 | 22,573 | 0.804% | 2.56x | 1.134% | 0.393% |

Dated reports in those years: 628,634 (2015), 967,918 (2018),
1,794,308 (2021), 2,594,811 (2024), 2,808,977 (2025). Received reports
missing an event date: 27.1% (2015), 14.1% (2018), 12.2% (2021), 7.7%
(2024), 5.9% (2025).

'Dated reports' = records with a `date_of_event` in that calendar year;
records missing an event date are excluded (5.5-27.1% of received
reports by received year, `results/maude_jan1_by_year.csv`), so dated
reports are a selected subset. 'Median day' = median daily record count
within the year, including weekends, holidays and Jan 1 itself; a
uniform day would hold 0.274% of a year's dated reports. First-of-month
ratios in the text are median first-of-month / median non-first day
unless stated otherwise.

Full series: `results/maude_jan1_by_year.csv`. Every year 2015–2025:
Jan 1 = 0.80–1.69% of dated reports, 2.56–5.63× the median day; death
share on Jan 1 exceeds the rest of the year. Pooled: 189,661 Jan-1
reports of 17,378,935 dated (1.09%); death share 1.732% on Jan 1 vs
0.595% on all other dated days (2.9×). Compare ordinary days pooled over
11 years: Jun 15 = 49,454 reports, Jan 15 = 47,936, Dec 31 = 29,419
(depleted, 0.35–0.76× median day each year), Jul 1 = 77,662 (consistent with the general first-of-month elevation). Day-of-month pooled:
the 1st holds 971,003 reports (5.59%, 1.75× the median day-of-month);
the 15th is mildly elevated (1.11×), which may reflect mid-month
defaults, weekday composition, or both; we do not separate these. Median first-of-month is 1.25–1.89× the median non-first day.

## Which field heaps

Only `date_of_event`. Jan 1 / median day by field, every year:
`date_of_event` 2.56–5.63×; `date_received` 0.01–0.44×, `date_report`
0.04–0.18×, `date_manufacturer_received` 0.04–0.60× (Jan 1 is a holiday
for actual receipt/reporting). First-of-month elevation is likewise largest in `date_of_event`
(median first / median day 1.25-1.87x) and small or absent in the
other fields (<=1.25x; `results/field_heap_by_year.csv`). So the heap
is in the recalled/estimated incident date, not in FDA processing.

## Mechanism: long lag + retrospective composition

Reporting lag (`date_received` − event date), pooled 2015–2025:

| event date | median lag | lag >1 y | lag >2 y | received ≤30 d |
|---|---|---|---|---|
| Jan 1 | 259 d | 31.7% | 15.3% | 8.4% |
| Jul 1 | 39 d | 11.7% | 5.0% | 41.9% |
| Jun 15 | 28 d | 9.4% | 5.0% | 54.8% |
| Dec 31 | 24 d | 9.0% | 3.6% | 64.1% |

Death-coded enrichment sits in the long-lag tail (2019-2024 Jan-1
cohort; this breakdown is restricted to 2019-2024 in the bundled
analysis, extending it to all years is owed before Settled):
death share 0.54% at lag 0-30 d (Jun-15: 0.42%), 1.17% at 31-90 d,
1.07% at 91-365 d, 4.03% at 1-2 y, 2.80% at >2 y. Promptly received
Jan-1 records look near-ordinary; the death-coded excess sits in the
long-lag tail. We interpret this as retrospective backfill — literature,
registry and study-window cohorts recorded with a Jan-1 placeholder —
but this is an inference from composition, lag and narrative phrases,
not a record-level classification: we do not identify which Jan-1
records are placeholders. Note also that measured lag is mechanically
inflated for year-only placeholders (true event later in the year,
recorded Jan 1), by up to ~364 days; the >1-year and >2-year tails
exceed what that arithmetic alone can produce.
Individual MAUDE narratives state the placeholder practice explicitly,
via at least three routes: only the event year known; Jan 1 chosen as
the start of a multi-year study window; and de-identified registry data
limited to year only under safe-harbor rules, captured as Jan 1. We do
not establish where in the reporting chain (reporter, manufacturer
system, FDA, openFDA) a partial date becomes Jan 1 / the 1st. Aggregate
narrative-phrase rates are consistent with this mechanism — 'only event
year is known' 252 per 100k Jan-1 records vs 0.3 per 100k non-Jan-1;
'exact date of event is unknown' 431 vs 8; 'event date was estimated'
247 vs 5; full table in `results/narrative_phrases.csv` (phrase counts
only, no narratives saved) — but phrases are manufacturer boilerplate
templates, so these rates confirm the mechanism exists; they do not
estimate what fraction of Jan-1 dates are placeholders.

## Concentration: composition differs, concentration does not

(Manufacturer/brand/product-code counts are nested device entries: a
multi-device record contributes to several terms, so these are entry
counts per 100 cohort records, not shares of records. Manufacturer
groupings such as 'J&J family' aggregate separate manufacturer
strings.) The heap is not one reporter: top device manufacturer is
8.6% of Jan-1
reports (top-10 = 58.5%), similar to ordinary MAUDE concentration
(non-Jan-1 top-10 = 53.0%; Jun-15 = 55.8%), and Jan-1 product codes are
*less* concentrated (top-10 = 39.6% vs 57.9% non-Jan-1). But the
composition is entirely different: Jan 1 is led by Synthes/Ethicon/
DePuy (J&J family), HeartWare, and Mentor/Allergan breast implants,
whereas ordinary days are led by Dexcom/Medtronic/Tandem diabetes
devices. Manufacturer reports are 98.7% of Jan 1 vs 94.6% of non-Jan-1.
One brand-phrase slice drives much of the death-coded excess: records
matching the brand phrase 'HEARTWARE VENTRICULAR ASSIST SYSTEM - PUMP'
are 6.7% of Jan-1 records (12,713/189,661; the exact brand term alone
is 6.58% in `results/top_terms.csv`) but 37.8% of Jan-1 death-coded
records (1,241/3,284; 9.8% death-coded within the slice). This is
composition, not culpability: within product code DSQ overall, Jan-1
records are *less* death-coded than all dated DSQ records (9.94% vs
15.17%, `results/death_composition.csv`), and individual Jan-1 records
in this slice state they derive from journal literature with unknown
event/death dates. Excluding the slice, Jan-1 death-coded share falls
1.73% -> 1.16%, still ~1.9x the non-Jan-1 rate. No safety ranking is
implied: these are reporting-pattern differences.
(`results/concentration.csv`, `results/top_terms.csv`,
`results/death_composition.csv`.)

Product-code standardization (publish-lane addition,
`results/product_code_standardization.csv`, `code/standardize_death_share.py`):
63 product-code strata (union of top Jan-1 / non-Jan-1 / death-coded
codes; 72.9% of Jan-1 typed records, 79.6% of non-Jan-1) plus a
remainder stratum; a multi-code record is counted in each stratum it
carries. Crude pooled death-coded share is 1.732% Jan-1 vs 0.595%
non-Jan-1 (2.91x). Applying non-Jan-1 stratum rates to the Jan-1
product-code mix predicts 3,280 death-coded Jan-1 records vs 3,284
observed (ratio 1.00; 63-strata-only 0.96; Mantel-Haenszel odds ratio
1.03, strata-only 0.99): at the Jan-1 mix, the enrichment is fully
compositional. Standardizing in the other direction (Jan-1 stratum
rates at the ordinary-day mix) gives 1.036% vs 0.595% (1.74x), but that
figure is fragile — it extrapolates small Jan-1 strata with high
death-coded shares to large ordinary-day populations, and restricting
to strata with >=1,000 Jan-1 records drops it to ~1.09x. The defensible
statement is compositional: different devices report on Jan 1, and the
Jan-1 slice inherits their death-coding rates; within product code,
Jan-1 records are not generally more death-coded.

## Docs audit

FDA's About MAUDE page defines Date of Event as 'date of the actual or
best estimate of the first onset' and warns that MDR data should not be
used to evaluate rates or changes over time
(https://www.fda.gov/medical-devices/mandatory-reporting-requirements-manufacturers-importers-and-device-user-facilities/about-manufacturer-and-user-facility-device-experience-maude-database).
Form FDA 3500A instructions explicitly allow partial event dates
(month+year, or year only, if day/month unknown) and direct
literature-based reports to use the publication date as date of event
(https://www.fda.gov/media/133177/download). openFDA's device/event
overview warns of incomplete/inaccurate/untimely data
(https://open.fda.gov/apis/device/event). MAUDE narratives themselves
state Jan-1 placeholder use (see Mechanism), third-party guides note it
qualitatively (e.g. https://rhizomeai.com/coverage/fda-maude), and a
Dec-2026 GitHub forensic audit (sneed-and-feed/maude-verify,
https://github.com/sneed-and-feed/maude-verify) quantifies sentinel
dates (1900/1970) and temporal-order inversions. What none of these
provides — and what this record adds — is the size of the Jan-1 /
first-of-month heap by year, its restriction to `date_of_event`, and
its death-coded composition and long-lag enrichment. Partial-date
imputation to Jan 1 / the 1st is standard practice in other domains
(clinical-trial conventions, administrative birth dates); the claim
here is the MAUDE quantification and use-gate, not discovery of the
practice.

Uptake census (convenience sample of 15 temporal MAUDE papers/tools +
the maude-verify audit, `results/uptake_census.csv`; not systematic, no
claim of completeness): several items use date received for trends
(the field that does not heap on Jan 1); most do not state the date
field in the abstract. In the publish lane all 15 PMC full texts were
additionally coded (`results/uptake_fulltext_coding.csv`): of the 3
items that state an event-date basis for timing (Barrx cohort,
MAUDE-Dash event-date filter, Barricaid cohort), none mentioned
Jan-1/first-of-month heap handling in full text; no item in the census
mentioned Jan-1 placeholder handling (PyMAUDE notes sentinel
placeholder years 1900/1901 in DATE_OF_EVENT; maude-verify handles
sentinel dates but does not quantify the Jan-1 heap). This shows heap
handling is not routine visible practice among stated event-date users
in this convenience census; it does not estimate its prevalence.

## Use gate / fix

- Day-level timing/seasonality: exclude or separately flag Jan-1 and
  first-of-month event dates (5.59% of dated records fall on a 1st, most
  of them genuine); report sensitivity with/without rather than treating
  every 1st as a placeholder.
- Month-level seasonality: the main distortion is the Jan-1 mass
  inflating January; month-only placeholders land in the correct month.
  Sensitivity-check January (and annual totals) with Jan-1 flagged.
- Reporting-lag / time-to-event: Jan-1 dates are at best year-precision
  and other 1sts at best month-precision for the placeholder subset;
  treat flagged dates as interval-censored or drop them in sensitivity
  analyses. Measured lag for placeholders is inflated by construction.
- Prefer `date_received` for report-volume trends (it does not heap on
  Jan 1), while remembering it measures reporting, not occurrence.
- State the missing-event-date share for your cohort (5.5-27.1% of
  received reports by received year); dated reports are a selected
  subset. Do not read the Jan-1 death-coded excess as within-device
  fatality: it is compositional (see standardization above).

## Limitations

- Reporting-pattern audit only: MAUDE cannot support incidence,
  causality, or device/manufacturer safety rankings, and openFDA counts
  are unvalidated (see Summary). The heap shows defaulted/estimated
  dates, not fabrication.
- Dated reports are a selected subset: 5.5-27.1% of received reports by
  year have no event date, so within-year timing shares describe dated
  reports only.
- The uptake census is a convenience sample, not systematic; full-text
  coding in the publish lane covers the 15 PMC items, but the census
  itself has no search strategy and cannot estimate prevalence of heap
  handling. Owed before Settled: systematic full-text sweep with an
  at-risk (stated event-date) denominator, deduplication-by-report-number
  sensitivity, death-outcome vs event-type cross-check, and
  truncation-equalized trend.
- Nested device counts in the concentration tables can double-count
  multi-device records (entry counts per 100 cohort records). The
  product-code standardization counts a multi-code record in each
  stratum it carries, and its remainder stratum is heterogeneous.
- Counts are a snapshot (openFDA last_updated 2026-12-09) and will drift
  as openFDA updates.

## Reproduction

```bash
bash reproduce.sh
```

Needs network access to api.fda.gov: openFDA count/total endpoints only,
aggregates only, no report-level records or narratives saved; roughly
270 requests for `code/analyze.py` plus ~260 for
`code/standardize_death_share.py`, several minutes, no API key needed,
stdlib-only Python 3 (see `requirements.txt`). It overwrites
`results/` (except the manual `results/uptake_census.csv` and
`results/uptake_fulltext_coding.csv`, which are not regenerated) and
then rebuilds
Figure 1 offline via `python3 code/make_figure.py` (that step alone runs
offline from the bundled aggregates). Counts will drift as openFDA
updates (`last_updated` is recorded in `results/summary.json`), so a
rerun need not match Table 1 exactly; the heap ratios are the claim.

**Public data:** openFDA `device/event` (FDA MAUDE) — see
[DATA_PROVENANCE.md](DATA_PROVENANCE.md) for source, snapshot, and terms.
Only aggregates are bundled here.
**Licenses:** code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures,
and derived aggregate data CC BY 4.0
([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)); source data remain under
openFDA/FDA terms and are credited, not relicensed.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil), including literature search, code drafting, analysis execution,
and drafting, under human direction. Responsibility for the work is
Tanmay Patil's. Numbers come from live openFDA count endpoints at run
time (snapshot above) and are cross-checked against the bundled
`results/` tables in this record.

## Repository layout

- `README.md` — this record. `DATA_PROVENANCE.md` — source, snapshot,
  terms. `CHANGELOG.md` — dated changes.
- `code/analyze.py` — openFDA aggregate queries -> `results/`.
  `code/standardize_death_share.py` — product-code standardization.
  `code/make_figure.py` — offline figure from bundled aggregates.
  `reproduce.sh` — one command. `requirements.txt` — stdlib only.
- `results/` — aggregate tables + summary JSON (no report-level data).
  `figures/fig1-day-of-month.svg` (+ alt text in `figures/README.md`).

## How to cite

Cite this record folder in the Biology Research Records repository, with
its Preliminary status and date (2026-12-30). Cite openFDA / FDA MAUDE
separately as the data source.

## License

Code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures, and derived
aggregate data CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0));
source data remain under openFDA/FDA terms and are not relicensed here.
