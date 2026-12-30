# Preliminary: Labels, not air — 15.08% of 177,542 monitored PM2.5 county-days in 2019 (15.97% of 200,832 in 2023) change AQI category under EPA's documented 2024 breakpoints applied to history

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 30, 2026. Not peer-reviewed. Not clinical or exposure guidance.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim. Status does not transfer or inherit through citation, grouping, or linking.

## In plain language

In May 2024 the US Environmental Protection Agency (EPA) tightened the
fine-particle (PM2.5) air-quality index (AQI) scale: a day now stops
counting as "Good" at 9.0 micrograms per cubic metre (µg/m³) instead of
12.0. EPA documents that its AirData AQI summaries apply today's breakpoints
(the concentration cutoffs between categories) to every past year (EPA
FAQ); the underlying concentration files are unchanged. So if you download 2019 today, 26,774 of 177,542 monitored
county-days (15.08%; 2023: 32,063 of 200,832, 15.97%) wear a different
category label than they wore at the time — almost all "Good" becoming
"Moderate" — and PM2.5-subindex Moderate county-days roughly double
(×2.08 in 2019, ×1.86 in 2023) versus contemporaneous labels. **The air did not
change; the labels did. This is a quantified re-use audit of documented
EPA behaviour, not a silent revision, not noncompliance, and not a claim
that air got worse.** The orange "Unhealthy for Sensitive Groups"
boundary (35.4 µg/m³) did not move. It matters when comparing today's
downloads against category counts published before 2024; a trend computed
inside one current download is internally consistent and is not biased
by this.

![Bar chart, Preliminary: share changing category is 15.08 percent of 177,542 PM2.5 county-days in 2019, 15.97 percent of 200,832 in 2023, 18.66 and 18.74 percent of population-weighted person-days, and 12.79 and 13.39 percent for four-pollutant overall-AQI variant on PM county-days. EPA documents current breakpoints for all years; labels changed, concentrations did not; monitored counties only.](figures/changed-share.png)

*Figure 1 (Preliminary). Share of days whose category label changes when
2024 breakpoints replace the breakpoints in force at the time. Denominators
are in the labels and Table 1; same numbers in `results/table.csv`.
EPA documents the current-breakpoints rule — labels, not air; monitored
counties only.*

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

Table 1. Days changing category, 2024 breakpoints vs breakpoints in force
then. 2019 was a low-smoke year and 2023 a Canadian-smoke year; no trend
claim is made from two years.

| Unit (denominator named) | 2019 changed / n | 2023 changed / n |
|---|---|---|
| PM2.5 county-days (highest monitor in county) | 26,774 / 177,542 (15.08%) | 32,063 / 200,832 (15.97%) |
| Monitor-days | 51,418 / 364,530 (14.11%) | 67,782 / 451,013 (15.03%) |
| County-days incl. non-reference monitors | 34,030 / 231,199 (14.72%) | 36,810 / 238,638 (15.43%) |
| Person-days, population-weighted* | 13.33B / 71.40B (18.66%) | 14.25B / 76.06B (18.74%) |
| Four-pollutant overall-AQI variant† (PM county-days) | 22,710 / 177,542 (12.79%) | 26,886 / 200,832 (13.39%) |
| Four-pollutant overall-AQI variant† (any-pollutant county-days) | 22,710 / 301,335 (7.54%) | 26,886 / 306,689 (8.77%) |

\* Monitored counties only (about 227 million residents summed over
ever-matched counties, 624 counties; 176,481/177,542 county-days matched
in 2019 — not average daily covered population); the whole county
population is assigned the county's max-monitor category — not personal
exposure, and not a bound in either direction. Population weighting
raises the share: changed days concentrate in populous counties.
† PM2.5 recomputed old/new plus ozone, PM10, and nitrogen dioxide file AQI
(their breakpoints did not change in 2024), county-day maximum. Carbon
monoxide (CO) and sulfur dioxide (SO2) are omitted: CO was the defining
pollutant on at most 0.24% of county-days; SO2 was in contemporaneous
2019 overall AQI and has been excluded from EPA county AQI since
December 2021. (CSV/JSON keys `all_pollutant_*` mean this four-pollutant
variant. Pre-stated plan included CO 42101 + SO2 42401; shipped variant
omits both, bounded as stated.) State which denominator you quote — both are honest, they
answer different questions.

- Migration is almost entirely Good → Moderate (2019: all 26,774
  county-days; 2023: 31,984 of 32,063).
- Good share of PM2.5 county-days: 85.79% → 70.71% (2019) and
  80.49% → 64.57% (2023) — a roughly 15–16 percentage-point splice if
  pre-2024 published counts are compared with current downloads.
  PM2.5-subindex Moderate county-days multiply by 2.08 (2019) and 1.86
  (2023) versus contemporaneous labels.
- Counties with at least 300 monitored days: median 55 (2019) / 58 (2023)
  changed days per year.
- Proof of restatement: the current files' AQI field matches the new
  breakpoints within 1 point for 100.0% of monitor-days in both years,
  versus 1.92% / 2.58% for the breakpoints in force then.
- EPA's FAQ states the current-breakpoints rule, but the word
  "breakpoint" does not occur in the pre-generated-files download page
  text as retrieved 2026-12-30; the rule is stated in EPA's FAQ, not on
  that page.

## Claim

Applying EPA's documented rule — current (2024) PM2.5 breakpoints for all
years in AirData downloads — relabels 15.08% of monitored PM2.5
county-days in 2019 and 15.97% in 2023 relative to the breakpoints in
force at the time, almost entirely Good → Moderate; 18.66% / 18.74% of
population-weighted person-days in monitored counties; and 12.79% /
13.39% of PM county-days on the four-pollutant overall-AQI variant
(7.54% / 8.77%
of any-pollutant county-days). A fresh-download independent rerun on
2026-12-30 matched every count exactly.

### What this does not claim

- Not that EPA hid anything: EPA documents the rule in its FAQ. The gap
  is at the download page, not in EPA's documentation as a whole.
- Not that air quality worsened, and not that trends inside one current
  download are biased — they are internally consistent under today's
  definition. The hazard is splicing vintages: pre-2024 published counts
  against current downloads of the same year.
- Not a health or exposure claim: concentrations are unchanged. The mass
  of the change is Good→Moderate and does not cross the orange USG
  boundary (35.4 µg/m³, unmoved); Moderate does carry advice for
  unusually sensitive people and the small upper-tail shifts (2023: 79
  county-days) move days across Unhealthy/Very Unhealthy/Hazardous advice
  thresholds. No health harm is measured or claimed. Person-days are
  whole-county assignment, not breathing.

### Qualifiers that must travel with any quoted number

1. Documented mechanism; labels, not concentrations; monitored counties
   only; county-day = highest monitor in the county.
2. Denominator: PM county-days, any-pollutant county-days, and
   person-days give different shares (Table 1) — name yours.
3. File vintage 2026-06-25, fetched 2026-12-30; AirData files are
   re-issued in place, so re-pull before quoting after a delay.
4. No prior national quantification was found in this audit (web search
   only) — do not claim "first."

## Words used

- **AQI** — Air Quality Index, EPA's 0–500 scale with named categories
  (Good, Moderate, Unhealthy for Sensitive Groups, Unhealthy, Very
  Unhealthy, Hazardous).
- **Breakpoint** — the concentration cutoff between two categories.
- **PM2.5** — fine particulate matter, particles up to 2.5 micrometres.
- **County-day** — one county on one day, here scored by its highest
  monitor (EPA's convention).
- **Person-day** — one resident assigned their county's category for one
  day; an assignment, not measured exposure.
- **Restatement / vintage splice** — history re-labelled under today's
  scale; the error from comparing counts across that change.

## Methods

EPA AirData daily summaries, parameter 88101 (PM2.5 reference/equivalent
monitors), rows with Pollutant Standard "PM25 24-hour 2012", exceptional
events excluded, negative means dropped; the 88502 sensitivity adds
non-reference monitors (24-hour durations). Breakpoints from EPA's fact
sheet, effective 2024-05-06 (Good ceiling 12.0 → 9.0, Unhealthy
150.4 → 125.4, Very Unhealthy 250.4 → 225.4 µg/m³); PM2.5 truncated to
one decimal before lookup. Population: Census county estimates for 2019
and 2023. Four-pollutant variant as footnoted in Table 1. Pre-stated kill
criteria and outcomes: `KILL_CRITERIA_PRETEST.md` (all passed; the uptake
leg is mixed — several agencies handle the change correctly, while some
republication sites and dataset mirrors present restated Good/Moderate
history uncaveated in retrieved text, 2026-12-30).

## Limits — read before citing

- Two years only (2019, 2023); no trend claim. Exceptional-event-excluded
  rows are out of scope.
- Monitored counties only (about 625 with population match) — not
  national exposure, and unmonitored counties are invisible here.
- Four-pollutant variant omits CO and SO2 (bounded in Table 1) and
  non-reference PM2.5 monitors.
- The measured consequence is label, communication, and label-tied
  programs (e.g. burn approvals keyed to Moderate, WESTAR 2023); no
  health harm is measured or claimed (see Claim). Repeat the inseparable
  caveat — **EPA documents that AirData AQI summaries use current
  breakpoints regardless of year; this is a quantified re-use audit of
  documented behaviour, and the orange USG boundary did not move.**

## Prior work

EPA's FAQ documents the mechanism and its 2024 fact sheet says only that
"many areas can expect more Moderate days" — no national quantification
of historical reclassification. Oregon DEQ, Puget Sound Clean Air Agency,
the American Lung Association, and CDC handle the change (recompute from
concentrations, concentration-based measures, or orange-threshold grades).
Dual-scoring republications exist for the 2013/2015 breakpoint changes,
not a 2024-splice national census. No prior national quantification of
the 2024 splice was found in this audit (web search only, not a
systematic literature review); the residue is the magnitude, the
population-weighted and four-pollutant robustness, the download-page
warning gap, and the vintage-splice hazard. EPA, WA DOH, WESTAR and
Oregon DEQ document or expect the direction of this effect; no prior
national quantification of the 2024-splice reclassification share was
found in this audit (web search only, 2026-12-30 — not a systematic
literature review). Do not claim "first."

## Reproduce

```sh
./reproduce.sh               # fresh download + rebuild + headline asserts
./reproduce.sh --check-only  # offline check of shipped aggregates
```

`reproduce.sh` downloads the listed EPA zips and Census CSVs to a scratch
directory outside the package, verifies each zip (truncated downloads
occur), runs `code/analyze.py` (Python 3 standard library only), and
asserts the headline cells, exiting non-zero on DRIFT. Raw downloads are
never shipped; aggregates only.

REPRODUCE_STATUS: **PARTIAL** at staging. The offline `--check-only`
asserts were run against the shipped aggregates at staging; the
fresh-download path was run by the analysis worker on 2026-12-30 with an
exact match, and must be re-run on the publication date because AirData
file vintages drift in place.

## Gates before Settled

Settled requires all of: (1) independent re-run from source data,
(2) claims audit of this README against `results/`, (3) record-specific
gates below, (4) promotion logged in `CHANGELOG.md`. Passing (1)+(2)
alone does not make this record Settled.

- [x] Independent re-run: fresh download 2026-12-30, own code, exact
  match to every headline count (publish-date re-pull, same day).
- [x] Claims audit by a second coder: done 2026-12-30, fixes applied
  pre-publication; attacker rescore 21/30.
- [x] Publication-date re-pull (file-vintage drift): done 2026-12-30;
  download page re-checked, zero "breakpoint" mentions.
- [ ] Licence check: sources are US federal public domain (low risk);
  confirm at publish.

## Files

- `README.md` — this file.
- `CHANGELOG.md` — corrections/changes, dated.
- `DATA_PROVENANCE.md` — source, snapshot, access route, terms.
- `KILL_CRITERIA_PRETEST.md` — pre-stated kill criteria and outcomes.
- `code/analyze.py` — analysis (standard library only).
- `results/table.csv`, `results/results.json` — shipped aggregates.
- `figures/changed-share.png` — Figure 1; alt text in this README.
- `reproduce.sh`, `requirements.txt` — rebuild route.
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0` — see License.
- `ALLOWLIST.txt` — staging allowlist.

## AI-use disclosure

This record was produced with substantial AI assistance (analysis, code,
drafting) directed and reviewed by Tanmay Patil. Checking recorded: a
fresh-download independent rerun on 2026-12-30 matched every headline
count exactly, and a second-coder claims audit was applied
pre-publication (see Gates). Status labels follow the repository
definitions; status does not transfer through citation or linking.

## License

Code: MIT (`LICENSE-MIT`). Writing, tables, figures: CC BY 4.0
(`LICENSE-CC-BY-4.0`). EPA and Census source data are US federal
government works in the public domain and are not redistributed here; no
source-data rights are granted by this package.

## How to cite

Cite this component record, not a synthesis/theme/guide page, for any
specific number: Tanmay Patil, "Labels, not air — PM2.5 AQI breakpoint
restatement," Biology Research Records,
https://github.com/TanmayPatil-1/biology-research-records — cite the
version and commit you read. No DOI is assigned.

## Sources

- EPA AirData download files (fetched 2026-12-30, vintage 2026-06-25):
  https://aqs.epa.gov/aqsweb/airdata/download_files.html
- EPA FAQ, current breakpoints regardless of year:
  https://www.epa.gov/outdoor-air-quality-data/do-all-aqi-plots-use-most-current-aqi-breakpoints-regardless-which-year
- EPA PM NAAQS AQI fact sheet (breakpoints effective 2024-05-06):
  https://permanent.fdlp.gov/websites/www.epa.gov/2026/https@www.epa.gov/system/files/documents/2024-02/pm-naaqs-air-quality-index-fact-sheet.pdf
- WA Dept. of Health (May 2024), WESTAR (2023), Oregon DEQ (Dec 2025) —
  direction/handling credited in Prior work; other-pollutant breakpoints:
  EPA fact sheet / 40 CFR 58 App. G.
- US Census Bureau county population estimates (2019, 2023 vintages),
  via `reproduce.sh`.
