# Preliminary: Presence is not capacity — only 56.5% of 18,491 listed HRSA health-center sites are permanent, freestanding, and open ≥40 hours a week

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 30, 2026. Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This
record makes no first, discovery, or priority claim. Status does not
transfer or inherit through citation, grouping, or linking.

## In plain language

The federal Health Resources and Services Administration (HRSA)
publishes a register of health-center service-delivery sites —
places where federally supported clinics see patients. Headlines
often quote the count of listed sites as if each site were a
full-time clinic. It is not. Of the
18,491 active sites in the register snapshot used here (warehouse
date December 29, 2026), only **10,443 (56.5%) are permanent,
freestanding, and open at least 40 hours a week** — the tier this
record calls "full-tier", with all three conditions required. Even
under a looser tier, permanent sites open at least 30 hours a week
(no freestanding requirement), the share is only 69.3%. The rest include
seasonal sites (14.1%, almost all co-located with schools; their
operating calendar is mostly unrecorded), mobile sites (7.8%),
school co-located sites (26.2% of all listed sites), and sites open
20 or fewer hours a week (16.4%). The register does not say who may
use a site, so no general-public or restricted-access claim is
made.

Patient volume shows the same gap. In HRSA's 2024 Uniform Data
System (UDS) frame, school-based sites were 26.3% of 17,074 sites
while school-based patients were only 3.58% of 33.85 million
patients — a share ratio of about 0.14 (about 270 school-based
patients per school site versus about 1,983 patients per listed
site, by allocation of totals, not measured site volume; the
patient categories overlap). The December 2026 register school
share is 26.2%, stated separately from the 2024 volume frame.
Hours alone do not explain the gap: weighting sites by open hours
deflates the count by only about 1.03–1.06× depending on the cap.
Finally, under the same full-tier definition as the headline,
135 County Health Rankings counties have a listed site but no
permanent, freestanding site open at least 40 hours a week; those
counties hold 4.61 million residents. Under a broader floor
(permanent ≥40 hours in any setting) the count is 114 counties /
4.00 million — the wedge is 1,402 permanent school sites open
≥40 hours, excluded from full-tier nationally but counted as
county capacity under the broader floor. This
record makes **no disparity claim**: the apparent rural gradient in
thin presence collapses once county population size is taken into
account.

![Horizontal bar chart, HRSA register snapshot December 29 2026, 18,491 active sites: permanent freestanding at least 40 hours a week 56.5%, permanent at least 30 hours a week 69.3%, school co-located sites 26.2% of sites, and school-based patients 3.58% of 33.85 million UDS 2024 patients. Preliminary.](figures/tier-volume.png)

*Figure 1 (Preliminary). Tier shares use the definitions in the
labels; the school-patient bar is a patient share (UDS 2024), not a
site share. Sources:
[results/tier_sensitivity.csv](results/tier_sensitivity.csv) and
UDS 2024 totals in the text; regenerate with
`python3 scripts/make_figure.py`. The same numbers are in Table 1.*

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

Tier definitions are explicit in every row. "Full-tier" in this
record always means permanent + freestanding + ≥40 hours/week
(10,443 of 18,491 = 56.5%), and the headline thin-presence county
count uses that same definition. A broader floor — permanent
≥40 hours/week in any setting (64.5% of sites) — appears only as a
labelled sensitivity; do not interchange the two. HRSA's Form 5B
requires a proposed new site to be permanent and ≥40 hours; that
motivates the threshold and is not a standard existing sites were
required to meet. Neither definition includes calendar or who may
use the site — the register does not say.

Table 1. Site tiers and volume translation.

| Measure (definition stated) | Value |
|---|---:|
| Listed active sites (register, Dec 29, 2026) | 18,491 |
| Permanent + freestanding + ≥40 h/week ("full-tier") | 10,443 (56.5%) |
| Permanent + ≥30 h/week (no freestanding condition) | 69.3% |
| Permanent (any hours) | 78.1% |
| Seasonal | 14.1% |
| Mobile | 7.8% |
| School co-located | 26.2% |
| Open ≤20 h/week | 16.4% |
| Median open hours | 40 h/week |
| Hours-weighted deflation | 1.03× uncapped; 1.06× capped at 60 h/week (1.09× cap-50, 1.17× cap-40) |
| School-based patients, UDS 2024 | 3.58% of 33.85M |

Composition: non-full-tier sites are 43.5% of sites but 31.2% of
capped (60 h/week) site-hours. Seasonal sites are almost entirely
school sites (2,504 of 2,605 seasonal sites are school co-located);
their operating calendar is mostly unrecorded, so no school-year
claim is made. Schedule is recorded as "Unknown" for 71.4% of
sites and calendar for 71.1% — documented missing entry, reported
as a footnote, not a headline. The tier structure is broadly stable
against the UDS site file at December 31, 2024 (56.8% then, under a
slightly broader setting taxonomy that also counts "All Other
Clinic Types" as freestanding — not an identical definition).

Table 2. Thin-presence counties under different definitions.
A thin-presence county has at least one listed site but zero sites
meeting the stated definition. County frame: County Health
Rankings 2025 counties (50 states + DC); counts including site
FIPS outside that frame are in
[results/thin_presence_sensitivity.csv](results/thin_presence_sensitivity.csv)
(140 / 119 / 88 / 68 all-FIPS for the rows below).

| Definition (zero such sites) | Thin CHR counties | Residents |
|---|---:|---:|
| Permanent + freestanding + ≥40 h/week (full-tier, headline) | **135** | 4.61M |
| Permanent + ≥40 h/week, any setting (broader floor) | 114 | 4.00M |
| Permanent + ≥35 h/week, any setting | 86 | 2.55M |
| Permanent + ≥30 h/week, any setting | 66 | 1.21M |

Organization-level volume is largely mechanical and is demoted to
illustration: median visits per listed site rise from 3,417
(organizations under 40% full-tier) to 9,318 (over 80% full-tier),
but excluding school sites from the denominator the gradient is
7,129 → 9,337 (1.31×), and visits per FTE are nearly flat
(383 → 416, 1.09×). The surviving form is an elasticity: log-log
elasticity of organization visits with respect to full-tier sites
is 0.83 versus 0.13 for non-full-tier sites. All of this is
ecological, from the UDS 2024 Table 5 identifiable subset
(775 of 1,484 matched organizations, about half of patients, the
rest suppressed in the public file; 2024 visits against December
2026 site composition). No site-level volume exists in open data,
so visits must not be allocated to individual sites.

No disparity claim: unadjusted, thin presence is more common in
more rural counties, but within population-size strata the gradient
collapses or reverses. The mechanism is site-count scale — with one
listed site, thinness is just that site's type and hours. Report the
strata result wherever the unadjusted gradient is mentioned.

## Claim

A listed HRSA service-delivery site is not a unit of full-time
capacity, and site shares do not track patient-volume shares. In
the December 29, 2026 register snapshot (18,491 active sites,
including 256 with blank street address and 246 with
whitespace-blank county FIPS, excluded from county joins), 56.5%
are permanent, freestanding, and open ≥40 hours/week (full-tier);
64.5% are permanent ≥40 hours in any setting and 69.3% permanent
≥30 hours (permanent+freestanding ≥30 hours: 59.8%).
Hours-weighting alone deflates site counts by only about
1.03–1.06× (uncapped to cap-60), so composition and delivered
volume carry the gap: in the UDS 2024 frame school-based sites
were 26.3% of sites while school-based patients were 3.58% of
33.85 million patients (share ratio about 0.14, by allocation, not
measured site volume; a newer UDS 2025 is now public — see gates).
Under the headline full-tier definition, 135 County Health
Rankings counties with a listed site have no full-tier site,
holding 4.61 million residents (broader permanent-≥40h floor:
114 counties / 4.00 million; sensitivities in Table 2). County
thinness does not mean no nearby care. No rural, poverty, or race
disparity claim is made.

## Words used

- **HRSA** — Health Resources and Services Administration, the US
  federal agency that funds health centers.
- **Listed site** — an active service-delivery site in HRSA's
  register. Listing says a site is in scope; it does not say how
  many hours it opens, whom it serves, or how many patients it sees.
- **Permanent / seasonal / mobile** — the register's location-type
  field. Most seasonal sites are school co-located; operating calendar mostly unrecorded.
- **Freestanding** — the register's setting field: a standalone
  clinic site, as opposed to co-located with a school, hospital, or
  other organization.
- **Full-tier** — this record's shorthand, always meaning permanent
  + freestanding + ≥40 hours/week. Any other tier is spelled out.
- **Thin-presence county** — a county with at least one listed site
  but zero full-tier sites (headline definition). Sensitivities
  vary the definition in Table 2.
- **UDS** — Uniform Data System, HRSA's annual reporting system for
  health centers (patients, visits, staffing by organization).
- **FQHC / look-alike** — Federally Qualified Health Center /
  FQHC look-alike: the two kinds of health-center organizations in
  the register (17,580 + 911 sites here).
- **CHR** — County Health Rankings, the source of county population
  denominators here.

## Methods

Register: HRSA health-center service-delivery and look-alike sites
file, warehouse snapshot December 29, 2026, downloaded December 30,
2026 (18,491 active sites; hours present for 18,488; 256 blank
street address, 246 whitespace-blank county FIPS). Tiers cross
location type, setting, and reported hours/week. Hours-weighting
caps site hours at 60/week (sensitivities at other caps in the
analysis report). Volume: UDS 2024 public-use workbooks for
awardees and look-alikes; patient totals are organization-complete
(1,510 organizations, 33,852,313 patients), while the visits/staffing
table suppresses identifiers for about 47% of organizations, so
organization gradients use the 775-organization identifiable subset
and are labelled as subset estimates; 139 organizations have
suppressed school-patient counts summed as zero, so 3.58% is a
slight lower bound. Register-to-UDS join is by grant number
(1,484 of 1,510 organizations matched). Counties: County Health
Rankings 2025 analytic file (3,152 counties, 50 states + DC);
sites with whitespace-blank county FIPS (246) cannot join counties,
and thin counts including territory FIPS outside the CHR frame are
reported in the sensitivity CSV.
County absence or thinness does not mean no nearby care —
cross-county care is common, especially for small counties.

## Limits — read before citing

- One register snapshot (December 2026) joined to 2024 volume;
  organization composition and volume are from different dates.
- Hours are as reported in scope, not observed. A small tail
  (1.2% over 80 h/week, including 24/7 sites) is plausibly real
  crisis/respite care.
- School-based patients may also visit non-school sites, and school
  sites may serve non-students; the register does not say. The
  26.2% versus 3.58% contrast is a volume translation with
  overlapping categories, not a per-site headcount.
- No site-level patient volume exists in open data. Organization
  gradients are ecological; do not allocate visits to sites.
- County geography is crude, county denominators are modelled, and
  withheld-location sites are excluded from county joins.
- Schedule/calendar "Unknown" (about 71%) is documented missing
  entry, already noted qualitatively in December 2026 — a
  data-completeness footnote, not a finding.
- No disparity claim survives population-size strata (see Key
  numbers). Do not cite the unadjusted rural gradient without the
  strata collapse.

## Prior work

The school-site share, seasonal counts, and qualitative schedule
missingness were published by American Factbook (updated
December 4, 2026); non-permanent site growth by AcademyHealth ARM
2026 (May 31, 2026); counties with no site by gov.house (filed
December 27, 2026, on UDS 2025); and school-based patients
(1.2 million, 4%) and site totals by KFF's brief on 2025 UDS. The
residue claimed here is only: the capacity-tier census with
threshold sensitivities, thin-presence counties with definition
sensitivities and the strata collapse, the UDS volume translation
(including the small, honestly reported 1.03–1.06× hours
deflation), exact missingness as a footnote, and approximate
2024–2026 tier stability. Headlines must not claim the school
share itself as new.

## Reproduce

```bash
python3 -m pip install -r requirements.txt
bash reproduce.sh
```

One command after installing requirements: downloads the public
HRSA sites file, the UDS 2024 workbooks, and the County Health
Rankings 2025 analytic file into a scratch directory outside this
package (or `$OPENBIOLOGY_SCRATCH` if set), reruns
[scripts/01_verify_sites.py](scripts/01_verify_sites.py) and
[scripts/02_uds_capacity.py](scripts/02_uds_capacity.py) there so
committed results are not overwritten, and compares the four result
tables against [results/](results/). Exit 0 and
`REPRODUCE_STATUS=FULL` mean a match within rounding tolerance;
exit 1 means a mismatch or failure. The HRSA register is a live
file: if its warehouse date has moved past December 29, 2026, a
mismatch is expected drift, not necessarily an error — the script
prints the warehouse date. Raw downloads (about 45 MB) are never
written into this package. Figure only (no downloads):
`python3 scripts/make_figure.py`. Snapshot: analysis run
2026-12-30, independently rerun from fresh downloads by a separate
audit lane the same day (all headline numbers exact); see the
changelog.

## Gates before Settled

1. UDS 2025 volume refresh (now public; this Preliminary uses
   UDS 2024 volume, disclosed wherever it appears).
2. A second register snapshot months apart.
3. Claims/accessibility audit of this package as published.
   (Independent fresh-download rerun was completed before this
   Preliminary publish.) Site-level volume is not open data and
   must never be implied.

## Files

- [README.md](README.md) — this record.
- [scripts/01_verify_sites.py](scripts/01_verify_sites.py) — tier
  census, hours-weighting, thin-presence counties and strata.
- [scripts/02_uds_capacity.py](scripts/02_uds_capacity.py) — UDS
  2024 volume translation and organization gradients.
- [scripts/download_data.py](scripts/download_data.py) — downloads
  the public source files to scratch.
- [scripts/make_figure.py](scripts/make_figure.py) — Figure 1 from
  committed results.
- [results/tier_sensitivity.csv](results/tier_sensitivity.csv),
  [results/thin_presence_sensitivity.csv](results/thin_presence_sensitivity.csv),
  [results/county_capacity_v2.csv](results/county_capacity_v2.csv)
  (one row per county, aggregates only), and
  [results/uds_org_capacity.csv](results/uds_org_capacity.csv)
  (one row per organization in the identifiable subset, public
  organization-level aggregates only; no patient-level data).
- [figures/tier-volume.png](figures/tier-volume.png) — Figure 1.
- [KILL_CRITERIA_PRETEST.md](KILL_CRITERIA_PRETEST.md) — kill
  criteria stated before the deepening analysis.
- [DATA_PROVENANCE.md](DATA_PROVENANCE.md),
  [CHANGELOG.md](CHANGELOG.md), [reproduce.sh](reproduce.sh),
  [requirements.txt](requirements.txt), licenses, and
  [data/README.txt](data/README.txt) (why no raw downloads ship).

## AI-use disclosure

This record was produced with substantial AI assistance (internal
AI-assisted teams, not outside reviewers): candidate generation,
literature search, code, analysis, audit, and drafting. Numbers were
computed by the included code from the public files above.
Responsibility for the published content rests with the repository
owner. No priority claim is made. Corrections are welcome via
repository issues.

## License

Code MIT ([LICENSE-MIT](LICENSE-MIT)); text, figure, and derived
aggregate results CC BY 4.0 ([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)).
HRSA register/UDS files and County Health Rankings data remain
under their own terms and are not redistributed here; derived
county- and organization-level aggregates are in
[results/](results/).

## How to cite

Patil, T. (2026). *Preliminary: Presence is not capacity — only
56.5% of 18,491 listed HRSA health-center sites are permanent,
freestanding, and open ≥40 hours a week.* Biology Research Records
(TanmayPatil-1/biology-research-records), Preliminary record,
December 30, 2026. Cite with status and date accessed; do not cite
tier or county numbers without their definitions.

## Sources

- [HRSA health-center service-delivery and look-alike sites file (register download)](https://data.hrsa.gov/DataDownload/DD_Files/Health_Center_Service_Delivery_and_LookAlike_Sites.csv)
- [HRSA Uniform Data System downloads (H80-2024 and LAL-2024 workbooks)](https://data.hrsa.gov/data/download?titleFilter=Uniform+Data+System)
- [County Health Rankings 2025 analytic data file](https://www.countyhealthrankings.org/sites/default/files/media/document/analytic_data2025.csv)
- [American Factbook: health-center sites in schools, December 2026](https://americanfactbook.org/health-centers/analysis/health-centers-sites-in-schools)
- [AcademyHealth ARM 2026 (May 31, 2026): non-permanent delivery-model site growth](https://studio.m-anage.com/academyhealth/2026arm/meetingapp.cgi/Paper/77874)
- [gov.house market report (filed Dec 27, 2026, UDS 2025): counties with no site](https://gov.house/market-reports/health-centers/?c=card-health-centers)
- [KFF brief on 2025 UDS: school-based patients and site totals](https://www.kff.org/medicaid/community-health-center-patients-financing-and-services/)
- [HHS/HRSA press release: health centers serve a record number of patients](https://www.hhs.gov/press-room/hrsa-health-centers-serve-record-32-million-patients.html)
- [HRSA Form 5B: permanent site and 40-hour floor for new access points](https://bphc.hrsa.gov/sites/default/files/bphc/programopportunities/fundingopportunities/sac/form5b.pdf)
