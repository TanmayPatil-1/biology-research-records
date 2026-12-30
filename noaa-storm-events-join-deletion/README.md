# NOAA Storm Events — an inner join to the locations file deletes most recorded deaths (sampled years 2007–2025) (Preliminary)

**Status: Preliminary** — aggregate audit of NOAA/NCEI Storm Events bulk
files, 2026-12-30, 17 sampled years (1996, 2000, 2005–2010, 2015,
2018–2025; pinned file vintages in `code/analyze.py`). Not
peer-reviewed. This is a join/grain use-gate, **not** evidence that
NOAA undercounts: details-file death totals (direct + indirect) and
fatalities-file row counts agree within 14 deaths in every sampled
year (2024: 1,141 vs 1,142). The deaths are present in the details
file; an inner join to locations drops them. This record says nothing
about whether NOAA's recorded totals match external mortality
estimates, and it is not a ranking of how dangerous any place or
weather type is. Deaths/injuries throughout are direct + indirect as
recorded in the details file.

"Preliminary" and "Settled" are this repository's own status labels,
not peer review. Settled would mean this record had passed the
repository's own extra checks (an independent re-run from source data,
an audit of its written claims against its results files, any
record-specific gates, and a logged promotion). Even a Settled record
is not peer-reviewed. This record is Preliminary: those checks are
still owed (see Limitations). Status does not transfer through
citation, grouping, or linking.

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil); responsibility for the work is Tanmay Patil's. No
first/discovery/priority claim.

## Summary first (plain language)

NOAA's Storm Events data comes as three linked tables per year: one row
per event with its deaths and injuries ("details"), one row per
reported location point ("locations"), and one row per person killed
("fatalities"). The natural way to put events on a map is to join the
details table to the locations table and keep only events that match
— an "inner join", which is also the default in R's and pandas'
`merge()`.

In every sampled year from 2007 to 2025, that step silently deletes
most recorded deaths. Location rows exist only for a subset of event
types — in 2024, 15 of 50 types, all county- or marine-designated in
the NWS designator table (tornado, hail, thunderstorm wind, flash
flood, flood, lightning, some marine types, …) — and coverage within
those types is partial. Zone-designated types — Heat, Excessive
Heat, Winter Storm/Weather, Hurricane, Tropical Storm, Rip Current,
Cold/Wind Chill, High Wind, … — have zero location rows in every
sampled year 2007–2025. That exclusion is legitimate design (a
zone-wide heat event has no damage-path point); the hazard is the
interface: nothing in the bulk documents warns that the default join
filters on it. Heat alone is about a third of recorded deaths in the
13 sampled years 2007–2025, and none of it survives the join. In
2024, only 110 of 1,141 recorded deaths (9.6%) belong to events that
survive the join (distinct events; summing the death column after
joining yields 370, 32.4%, via multi-location repetition — neither
is 1,141, and rankings invert either way). Arizona, highest by
recorded deaths in 2024 with 266, drops to 2 retained after the join.

Joining the other way is also unsafe: joining details to the
fatalities table and then adding up the details death column counts
each event's deaths once per person killed, inflating the total
several-fold. A public RPubs analysis of 2024 did both joins and
reported flash floods as most harmful by its total-harmed measure,
with 826 fatalities; the details-file recorded total is 118, and
heat (472 recorded deaths) was absent entirely. We reproduced that
analysis's three headline numbers exactly.

The fix is simple: total deaths and injuries from the details table
alone, and use locations only after collapsing them to one row per
event — never as a filter. Details are in "Use gate / fix" below.

**Terms in plain language:** NOAA is the US National Oceanic and
Atmospheric Administration; NCEI is its National Centers for
Environmental Information, which distributes this data. A "join"
combines two tables by matching a shared ID column. An "inner join"
keeps only rows that match in both tables, deleting the rest without
warning; a "left join" keeps every row of the first table. "Grain"
means what one row represents (one event, one location point, or one
person killed). "County-designated" and "zone-designated" are NOAA's
own labels for how an event's area is recorded: by county, or by a
larger forecast zone. "Retained" below means still present after the
join. "Spearman" is a rank correlation: 1.0 would mean state rankings
are unchanged by the join, 0 would mean no relationship.

![Bar chart of the percentage of deaths retained after an inner join of NOAA Storm Events details to locations, for 16 sampled years. 1996, 2000 and 2005 retain 100 percent. Every sampled year from 2007 onward retains far less: 36 percent in 2007, 47 percent in 2015 (the highest since 2007), 12 percent in 2021, 8 percent in 2022, 7 percent in 2023, 10 percent in 2024, and 27 percent in 2025. 2006 is excluded because its locations file is anomalous.](figures/fig1-deaths-retained.svg)

*Figure 1 alt text: deaths retained by an inner join of details to
locations (distinct events), by sampled year. 1996/2000/2005 = 100%;
2007 onward ranges from 6.8% (2023) to 47.3% (2015), with 2024 at
9.6%. 2006 excluded (anomalous locations file; see Limitations).
Full data in `results/by_year.csv`.*

## Key numbers

Table 1. Selected sampled years (full 17-year series in
`results/by_year.csv`; deaths and injuries are details-file totals,
direct + indirect; "retained" counts each event once).

| Year | Deaths | Deaths retained | Injuries retained | Heat share of deaths |
|---|---|---|---|---|
| 2005 | 1,451 | 100.0% | 100.0% | 10.9% |
| 2007 | 713 | 36.2% | 26.4% | 15.7% |
| 2015 | 702 | 47.3% | 48.4% | 9.1% |
| 2021 | 1,260 | 12.0% | 23.2% | 38.7% |
| 2023 | 1,463 | 6.8% | 8.9% | 60.1% |
| 2024 | 1,141 | 9.6% | 23.1% | 41.4% |
| 2025 | 926 | 27.0% | 20.6% | 29.9% |

Pooled over the 13 sampled years 2007–2025, the inner join retains
21.4% of recorded deaths (2,602 of 12,174, distinct events) and
33.8% of injuries (12,153 of 35,968); summing the death column after
joining instead yields 64.0% pooled via repetition. Heat and
Excessive Heat together are 34.2% of recorded deaths in those years
(4,165 of 12,174), with 0.0% location coverage in every sampled year
2007–2025, and details-file `BEGIN_LAT` null for effectively all heat
events in those years (exactly 0.0% non-null) — so heat cannot be
recovered by mapping details coordinates instead. `CZ_TYPE=Z` events
(zone-designated types plus marine types as coded in details) have
location coverage of 5.4–12.5% across sampled years 2007–2025,
entirely from marine types.

## What changed, and when

- **Era break (bracketed 2005 → 2007).** In 1996, 2000 and 2005 the
  locations file covers ≈100% of events (1996: 99.99%; 2000/2005:
  100.0%), heat included. In every sampled year 2007–2025, heat
  coverage is 0.0% and 32–38 of
  46–53 event types have no location rows at all. The 2006 locations
  file is anomalous (217,409 rows covering 150,326 distinct event
  IDs, against 56,400 events in 2006 details), so the break can only
  be bracketed between 2005 and 2007, not pinpointed to a year. Long
  panels are the trap: pre-2007 files teach exactly the expectation
  that fails later.
- **County coverage breaks again after 2020.** County-designated
  events with any location row: 99.6% (2007), still 96.7% (2020),
  then 86.3% (2021), 71.5% (2022), 60.4% (2023), 58.4% (2024),
  66.7% (2025) (`results/by_year_cz_type.csv`). Cause is not
  identified here (entry-practice change and backfill lag are both
  consistent with parts of the pattern); the drop is stated as
  observed in the pinned vintages. In 2024 only 38.8%
  of tornado events and 53.7% of flash-flood events have a location
  row, so even the "mappable" types are now majority-deleted by the
  inner join.
- **Rankings invert.** By details-file recorded deaths (direct +
  indirect), 2024's highest `STATE` value is Arizona (266), which
  falls to 2 retained deaths after an inner join to locations
  (distinct events); Nevada 162 → 1; the inner-join maximum is
  Tennessee (18 of its recorded 52). 21 of 51 death-bearing `STATE`
  values (states, territories, and marine areas as coded) drop to 0.
  Spearman correlation between recorded and inner-join-retained deaths
  across all 68 `STATE` values is 0.68 in 2024 (0.58 across 67 values
  in 2023; over death-bearing values only, 0.55 and 0.39). 2023:
  Arizona 771 → 0, Hawaii 103 → 0. By type 2024: Heat+Excessive Heat
  472 → absent; flash flood is the largest retained type at 26 of its
  recorded 118 deaths (`results/by_year_state.csv`,
  `results/by_year_event_type.csv`).

## The other direction: multiplication

Summing the details-file death columns after joining to fatalities
(one row per person killed) repeats each event's deaths once per
fatality row and inflates the total by a median of 6.43× across the
13 sampled years 2007–2025 (range 2.45×–30.09×; 2024 is also 6.43×,
2023 is 30.09×). A left join to locations followed by summing
inflates by 1.13×–2.15× over the same scope, because events can have
up to 8 location rows. The details measures repeat across joined
rows; neither bulk document checked below warns about this.

## Demonstrated naive-join error, and correct use

A public RPubs analysis of 2024 (course-style, not peer-reviewed)
([Rpubs analysis](https://rstudio-pubs-static.s3.amazonaws.com/1374909_734ea33797f7436e914ff31b9a7f4abe.html))
runs `merge(details, fatalities)` then `merge(..., locations)` — R's
`merge()` defaults to an inner join — and reports Flash Flood 826
fatalities, Tornado 137, Flood 174, with heat absent, concluding
flash floods were most harmful by its total-harmed measure. The
details-file recorded totals are 118, 53 and 35, with heat at 472.
Recomputing that exact double merge on the c20261119 vintage
reproduces 826/137/174 exactly (the analysis used c20250818 files;
`double_merge_deaths` in `results/by_year_event_type.csv`).

This is demonstrated, not shown to be typical: in a convenience
sample of 4 other public 2024/2025 three-file analyses
([1](https://rstudio-pubs-static.s3.amazonaws.com/1480683_5a0fc0c203ea4c709762446d0cdf3ab9.html),
[2](https://rstudio-pubs-static.s3.amazonaws.com/1480814_a0a10e3abc63409ab42820b141741241.html),
[3](https://rstudio-pubs-static.s3.amazonaws.com/1480633_d897e06f37d24e8ba72380897fed1961.html),
[4](https://rstudio-pubs-static.s3.amazonaws.com/1428462_beb6efb9c7534771bd1ad4e08c16b73d.html)),
handling was correct (left join plus one row per event, or details
only) — 1 demonstrated error against 4 correct, not a prevalence
rate. The three-file join appears to be template-mandated in that
assignment ecosystem, which is the exposure path.

## Documentation check

Documentation check (accessed 2026-12-30): the
[bulk-format PDF](https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/Storm-Data-Bulk-csv-Format.pdf)
and [bulk-data page](https://www.ncei.noaa.gov/access/storm-events-database/bulk-data)
— the two documents a bulk downloader is pointed to — say only that
the three files are "linked by the event ID number". Neither states
that locations coverage is restricted to a subset of event types,
neither warns against inner joins, and neither warns that
details-file measures repeat across location/fatality rows. The
database-details and metadata pages likewise contain no such warning.
We did not audit NWS Directive 10-1605 or the cloud-bucket tutorial.
Wound: the PDF's C/Z/M designator table lets an expert infer
zone-designated types may lack point locations; nothing quantifies
the coverage, and pre-2007 files (≈100% coverage) teach the opposite
expectation.

## Prior art

That Storm Events mixes county-designated and zone-designated event
types, and that county-only views therefore omit heat/winter/wind, is
documented in public methodology pages
([stormhistoryreport](https://stormhistoryreport.com/guides/noaa-storm-events-database/),
[big-electron](https://www.big-electron.com/storms/about.html),
[severeweatherhistory](https://severeweatherhistory.com/methodology/));
coordinate (`BEGIN_LAT`) coverage by county/zone code has been
quantified for 2025
([spatialworkflow](https://www.spatialworkflow.io/noaa-storm-events-python/)).
In searches on 2026-12-30 we did not find a published quantification
of death/injury retention under an inner join to the locations file,
of the 2005→2007 coverage break, or of fatalities-join
multiplication. That is a search result, not a novelty claim.

## Use gate / fix

- Total deaths and injuries from the **details file alone**.
- Use locations only after collapsing to one row per `EVENT_ID`;
  never inner-join details to locations. Expect no point location for
  zone-designated types (heat, winter, hurricane, rip current, cold,
  high wind, …) — use zone/county geography for those instead.
- Count fatalities from fatalities-file rows, never by summing
  details columns after a fatalities join.
- Check coverage by era before pooling years: pre-2007, sampled
  2007–2025, and post-2020 county coverage behave differently. Report the share of deaths your
  join retained, by year and type, as a sanity check.

## Limitations

- Sampled years, not every year: 1996, 2000, 2005–2010, 2015,
  2018–2025. Unsampled years (2011–2014, 2016–2017) are assumed, not
  shown, to follow the post-2007 pattern.
- The era break is bracketed 2005 → 2007 only, because the 2006
  locations file is anomalous (217,409 location rows / 150,326
  distinct event IDs vs 56,400 details events; above). A second
  anomaly: the 2022 locations file contains 7,487 rows whose event
  IDs are not present in 2022 details (orphan columns in
  `results/by_year.csv` count rows, not distinct IDs). Neither
  anomaly affects the headline numbers; both are recorded here as an
  appendix note rather than separate claims.
- Deaths/injuries are as recorded in the details file (direct +
  indirect). This record audits join behaviour, not the completeness
  or accuracy of NOAA's underlying counts, and says nothing about
  external weather mortality.
- The uptake check is a small convenience sample (1 demonstrated
  error, 4 correct), not a systematic survey; it does not estimate
  how common the error is. Unsampled years 2011–2014 and 2016–2017
  are not shown to follow the sampled pattern.
- File vintages are pinned in `code/analyze.py`; NCEI reissues files,
  so a rerun against newer vintages may drift slightly.
- Owed before Settled: a systematic uptake sweep, census of the
  unsampled years, and `BEGIN_LAT` × type / state × type cross-tabs.
  Until then this record is Preliminary. (Independent re-run and
  claims audit were completed 2026-12-30 before first publication;
  see CHANGELOG.)

## Reproduction

```bash
bash reproduce.sh
```

Needs network access to `www.ncei.noaa.gov` and Python 3 with pandas
(see `requirements.txt`). Use an empty `scratch/` (the script reads
only the 51 exact pinned filenames, but stale files from other
vintages in scratch are ignored, not merged). It downloads the 51
pinned bulk files into `scratch/` (raw bulk data — not part of this
package), recomputes the four aggregate tables in `results/`
(pooled printout restricted to the 13 sampled years 2007–2025),
rebuilds Figure 1 offline from `results/by_year.csv`, and deletes
`scratch/` afterwards. Only aggregates are bundled here; no raw bulk files and no
person-level records are included. The figure step alone runs offline:
`python3 code/make_figure.py`.

**Public data:** NOAA/NCEI Storm Events bulk CSV files — see
[DATA_PROVENANCE.md](DATA_PROVENANCE.md) for source, vintages, and
terms. Only aggregates are bundled here.
**Licenses:** code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures,
and derived aggregate data CC BY 4.0
([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)); source data are US
government data, credited to NOAA/NCEI and not relicensed here.

## Data source and license

Source: NOAA National Centers for Environmental Information (NCEI),
Storm Events Database (NWS Storm Data), bulk CSV files, vintages
pinned in `code/analyze.py`, accessed 2026-12-30.
https://www.ncei.noaa.gov/access/storm-events-database/bulk-data
Per the NESDIS/NCEI Open Data Policy, environmental data produced by
NOAA are in the public domain in the United States
(https://www.ncei.noaa.gov/data-submission/data-licensing); the
dataset metadata asks users to cite the dataset when used as a
source. This package contains only aggregates computed from that data
plus original code and text; it does not redistribute NOAA bulk files
and does not relicense NOAA data. NOAA/NWS do not guarantee the
accuracy of Storm Data and do not endorse this record.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil), including literature/documentation search, code drafting,
analysis execution, and drafting, under human direction.
Responsibility for the work is Tanmay Patil's. Numbers come from the
pinned NCEI bulk files listed in `code/analyze.py` and are
cross-checked against the bundled `results/` tables in this record.

## Repository layout

- `README.md` — this record. `DATA_PROVENANCE.md` — source, vintages,
  terms. `CHANGELOG.md` — dated changes.
- `code/analyze.py` — downloads pinned bulk files, writes aggregate
  tables. `code/make_figure.py` — offline figure from aggregates.
  `reproduce.sh` — one command. `requirements.txt` — pandas.
- `results/` — aggregate tables (`by_year.csv`,
  `by_year_event_type.csv`, `by_year_cz_type.csv`,
  `by_year_state.csv`) and `summary.json`. No raw bulk data.
- `figures/fig1-deaths-retained.svg` (+ alt text in
  `figures/README.md`).

## How to cite

Cite this record folder (`noaa-storm-events-join-deletion`) in the
Biology Research Records repository, with its Preliminary status and
date (2026-12-30). Cite NOAA/NCEI Storm Events separately as the data
source.

## License

Code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures, and derived
aggregate data CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0));
source data remain under NOAA/NCEI terms and are not relicensed here.
