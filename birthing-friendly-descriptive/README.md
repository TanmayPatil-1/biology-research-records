# CMS "Birthing-Friendly" designation in CY2025: a near-universal attestation that does not sort hospitals out of CMS's Bottom Performer quartile for severe obstetric complications (descriptive audit)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, 2026-12-30. Not
peer-reviewed. Not clinical guidance, and not a hospital-choice guide.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil);
responsibility for the work is Tanmay Patil's. This record makes no first,
discovery, or priority claim. Status does not transfer or inherit through
citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) · [Claim](#claim) ·
[Headline results](#headline-results) · [Supporting checks](#supporting-checks) ·
[Methods](#methods) · [Limitations](#limitations) · [Prior work](#prior-work) ·
[Reproduction](#reproduction) · [AI-use disclosure](#ai-use-disclosure) ·
[Repository layout](#repository-layout) · [How to cite](#how-to-cite) ·
[License](#license)

## In plain language

CMS (the US Centers for Medicare & Medicaid Services) gives hospitals a
"Birthing-Friendly" designation if they answer Yes to a structural
self-attestation (measure SM-7: participation in a perinatal quality
collaborative and implementation of maternal safety bundles). It is not based
on patient outcomes. In CMS's CY2025 maternal-health file, almost every
hospital that answered said Yes, and designated hospitals appear in CMS's
worst-quartile ("Bottom Performer") category for severe obstetric
complications (measure PC-07b) at about the same rate as scored hospitals
overall — which is what you would expect from a label that nearly everyone
has and that is not awarded on outcomes. This says something about how much
information the label carries; it says nothing about whether designated or
undesignated hospitals are safer, and this record makes no such claim in
either direction. The unit of analysis is the hospital, never the patient.

### Headline (quote only together with the qualifiers below it)

> "In CMS's CY2025 maternal-health file, 97.7% of hospitals that answered the
> Birthing-Friendly attestation (SM-7) answered Yes (2,242 Yes vs 53 No), and
> 26.3% of designated hospitals with a published severe-obstetric-complications
> score (571/2,174) sit in CMS's Bottom Performer quartile for PC-07b — about
> the 25.3% share among all scored hospitals, as expected for a
> population-relative quartile that the designation does not sort hospitals
> out of. 95.8% of all Bottom Performer hospitals carry the designation,
> because 92.1% of scored hospitals do."

**Inseparable qualifiers — these must travel with the headline, in the same
paragraph or figure caption, every time:**

1. SM-7 is a structural self-attestation (perinatal collaborative
   participation + safety bundles), never an outcome threshold. CMS has
   signalled/proposed expanding the designation criteria to outcome measures
   (PC-02/PC-07; FY2027 IPPS request for information, deferred to future
   rulemaking) — this audit describes the current attestation-only label.
2. Bottom/Top are quartile categories (hospitals with ≥25 deliveries, from
   October 2026 reporting), so ~25% Bottom overall is true by construction.
   The finding is that the designated share is not materially below that base
   rate — not that 26.3% is itself anomalous.
3. **No comparative safety claim in either direction.** The crude Yes-vs-No
   Bottom gap (26.3% vs 13.2%, Fisher exact p=0.091) is confounded by
   delivery volume / reliability shrinkage and referral case-mix; earlier
   volume-adjusted odds ratios were 1.28–1.55 with confidence intervals
   spanning roughly 0.5–4, on only 38 scored No hospitals. "Designated
   hospitals are less safe" and "undesignated hospitals are safer" are both
   forbidden readings of this record.
4. Denominators: the pass rate is among Yes/No answerers only (it excludes
   1,342 "Not Applicable" = no inpatient labor & delivery, and 1,018 "Not
   Available"). The Bottom share is among the 2,174 designated hospitals with
   a published PC-07b score (97.0% of designated), not all 2,242.
5. Prior art is credited in the record body, not a footnote: Bonheur et al.
   2025 already published the near-universal pass rate and non-differentiation
   on earlier data (96% designated, 2023 data; no outperformance on early
   elective delivery / staffing), as did a Cradle & Care audit (computed 2026-12-30) on
   HCAHPS/star outcomes. Novelty wording is search-bounded: "no published
   cross-tabulation of designation vs PC-07 performer category was found as of
   2026-12-30" — never "first".

| Group (SM-7 answer) | Hospitals | With PC-07b score | Bottom Performer (PC-07b) | Median PC-07b (/10k) | Median deliveries |
|---|---|---|---|---|---|
| Yes (designated) | 2,242 | 2,174 (97.0%) | 571/2,174 = 26.3% (Wilson 95% CI 24.5–28.2) | 64 | 933 |
| No | 53 | 38 (71.7%) | 5/38 = 13.2% (5.8–27.3) | 63 | 467 |
| Not Available | 793 | 140 (17.7%) | 19/140 = 13.6% (8.9–20.2) | 64 | 116 |
| All scored | — | 2,360 | 596/2,360 = 25.3% (base rate) | — | — |

*Unweighted hospital-level counts (CMS publishes hospital-level measures, not
a survey sample). "Not Available" is shown for completeness and is **not** a
control group — never pool it with No (see Limitations). Percentages carry
their n/N; missing scores are missing, never zero.*

*Reconciliation: group rows sum to 2,352 scored / 595 Bottom; "All scored"
(2,360 / 596) additionally includes 8 scored hospitals whose SM-7 value is
"Not Applicable" (1 Bottom), which have a PC-07b score but are in no group
row above. Excluding them, the base rate is 595/2,352 = 25.30% and the
designated share of Bottom is 571/595 = 96.0% — the headline is unchanged.
Of 1,018 SM-7 "Not Available" hospitals, 225 have no PC-07b row at all; the
793 in the table are those with a PC-07b row, and 17.7% coverage is of 793.
"Scored" means a numeric PC-07b score is published; Bottom/Top are CMS's
own published category values for scored hospitals.*

Interpretation ceiling: this is a descriptive label-information audit. The
pattern is fully consistent with a near-universal attestation label carrying
little sorting information about a population-relative outcome quartile. The
main artifacts that could produce the crude Yes-vs-No gap are delivery-volume
reliability shrinkage (small hospitals' scores shrink toward the mean, away
from the Bottom quartile) and referral case-mix (large designated hospitals
receive higher-risk transfers) — see the volume gradient below.
Because designated hospitals are 92.1% of scored hospitals, the designated
Bottom share is mechanically constrained to [18.9%, 27.4%] given the 25.3%
base rate alone; under independence of designation and Bottom status the
expected Bottom count among designated would be ~549 vs 571 observed. The
26.3%-vs-25.3% comparison and the 95.8%-vs-92.1% comparison are the same
gap stated two ways, not independent evidence.

**Words used below:** SM-7 — CMS structural attestation measure behind the
Birthing-Friendly designation. PC-07b — severe obstetric complications
excluding transfusion-only cases, per 10,000 deliveries, risk-adjusted by CMS.
PC-07a — same, including transfusion. PC-02 — cesarean rate in low-risk
first births (NTSV), %. Bottom/Top Performer — CMS quartile categories of
PC-07 (bottom/top 25% of scored hospitals). CY2025 — measurement period
2025-01-01 to 2025-12-31. pp — percentage points. IPPS — CMS Inpatient
Prospective Payment System. RFI — request for information. HCAHPS —
patient-experience survey. Wilson/Fisher/Mann–Whitney — standard
interval/test methods named where used, as guards against over-reading.

**Public data:** CMS Provider Data, "Maternal Health - Hospital"
(`nrdb-3fcy`, https://data.cms.gov/provider-data/dataset/nrdb-3fcy) and
"Hospital General Information" (`xubh-q36u`,
https://data.cms.gov/provider-data/dataset/xubh-q36u); measure definitions at
https://data.cms.gov/provider-data/topics/hospitals/maternal-health .
Metastore modified 2026-10-29; pulled 2026-12-30. Raw data are not
redistributed here.
**Licenses:** code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures, and
derived aggregate data CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0));
source data remain under their own terms.
**Reproduce (one command, from this folder):**

```bash
bash reproduce.sh
```

## Claim

In the CY2025 CMS maternal-health file (pulled 2026-12-30), 97.69% of
hospitals answering SM-7 answered Yes (2,242/2,295), and 26.3% of designated
hospitals with a published PC-07b score (571/2,174) are in CMS's Bottom
Performer quartile, versus a 25.3% base rate among all 2,360 scored hospitals;
571/596 (95.8%) of Bottom Performer hospitals are designated, versus a 92.1%
designated share of scored hospitals. What is **not** claimed: any difference
in safety, quality, or outcomes between designated and undesignated hospitals,
in either direction; any causal effect of the designation; any patient-level
risk statement. Novelty is search-bounded and narrow: the pass rate and the
general non-differentiation point were already published by Bonheur et al.
2025 on 2023 data; the residual contribution here is the CY2025
cross-tabulation of designation against CMS's own newly published PC-07
performer quartiles, the delivery-volume gradient that explains the crude
gap, and the individually re-queried n=53 No denominator — framed as an update of
Bonheur et al., not a first discovery. No published cross-tabulation of
designation vs PC-07 performer category was found in searches dated
2026-12-30; that is a statement about those searches, not a priority claim.

## Headline results

Primary (pre-stated) descriptive quantities, PC-07b:

| Measure | Estimate | 95% CI | n/N |
|---|---|---|---|
| SM-7 Yes among Yes/No answerers | 97.69% | — | 2,242/2,295 |
| Bottom Performer among designated, scored | 26.3% | 24.5–28.2 (Wilson) | 571/2,174 |
| Bottom Performer among all scored (base rate) | 25.3% | — | 596/2,360 |
| Designated share of Bottom Performer hospitals | 95.8% | — | 571/596 |
| Designated share of all scored hospitals | 92.1% | — | 2,174/2,360 |
| Top Performer among designated, scored | 26.2% | — | 569/2,174 |

Secondary / exploratory (same file): PC-07a Bottom among designated scored
546/2,174 = 25.1% vs 25.1% base rate; 92.2% of PC-07a Bottom hospitals
designated. PC-02 median 25.0% (designated, n=2,068) vs 25.5% (No, n=32);
≥30% in 22.6% vs 25.0%; Mann–Whitney p=0.572 — null, and reported only as a
null. Crude Yes-vs-No PC-07b Bottom gap 26.3% vs 13.2% (Fisher OR 2.35,
p=0.091; Mann–Whitney on scores p=0.257; median gap 1 per 10k against a
within-designated IQR width of 31) is **not** a headline and must not be
quoted as a safety difference — see qualifier 3 and the volume gradient.

Delivery-volume gradient, PC-07b Bottom % (all scored / designated / No):

| Deliveries | All scored | Designated (Yes) | No |
|---|---|---|---|
| <250 | 11.5% (51/444) | 10.7% (33/308) | 14.3% (2/14) |
| 250–499 | 18.8% (76/404) | 19.2% (73/380) | 0% (0/5) |
| 500–999 | 20.7% (96/464) | 20.5% (92/448) | 25.0% (3/12) |
| 1,000–1,999 | 28.3% (144/509) | 28.7% (144/501) | 0% (0/5) |
| ≥2,000 | 42.5% (229/539) | 42.6% (229/537) | 0% (0/2) |

The gradient is present in all scored hospitals (a shrinkage/referral
artifact of the measure), not a label effect. Quoting 42.6% as label harm is
forbidden. The No column rests on 38 scored hospitals total; its cells are
shown only to display that instability.

Reporting completeness separates the groups more cleanly than outcomes do:
PC-07b scored coverage is 97.0% (designated) vs 71.7% (No) vs 17.7% (Not
Available, 140/793). In Hospital General Information, the designation flag is
`Y` for exactly the 2,242 Yes hospitals and blank for the 53 No hospitals —
so in that file a No delivery hospital is indistinguishable from a
non-delivery hospital.

## Supporting checks

- **No-list individual re-query (53/53).** Each of the 53 SM-7 = No hospitals
  was re-queried individually against the same CMS dataset via its API
  (one conditioned query per facility — automated, not manual review): 53/53 returned exactly one SM_7 row with score "No".
  Cross-dataset check: in Hospital General Information (`xubh-q36u`, 5,435
  rows) the Birthing-Friendly flag is `Y` for 2,242/2,242 Yes hospitals,
  blank for 53/53 No hospitals, `Y` total exactly 2,242 — zero
  contradictions. The No set is identical across independent pulls on
  different days (53/53 overlap). Facility-level lists are deliberately not
  published in this package (aggregates only; no shaming list).
- **Kill criteria pre-stated and passed** (`PRESTATE.md`, written before the
  verifying fetch): identity reproduction, No-list validity (>10%
  misclassified would kill), pass-rate materiality (<90% would kill),
  non-discrimination materiality (designated Bottom share >5pp below base
  would kill), denominator coverage (≥80%), novelty scoop, framing integrity,
  reproducibility.
- **No-group composition (aggregates):** geographically clustered (WI 7,
  GA 6, WY 5, OR/TX/VA 4 each, TN 3, CA/ND/NM 2 each, 14 states/territories
  with 1); 43 acute-care / 10 critical-access; mixed ownership, zero
  Government-State (the high-Bottom academic-referral stratum). A selected,
  clustered n=53 — another reason no comparative claim survives.
- **Sensitivity:** PC-07a (including transfusion) shows the same pattern
  (25.1% vs 25.1% base). PC-02 is null. Earlier volume-adjusted models
  (volume-bin Mantel–Haenszel OR 1.55; logistic OR 1.55, 95% CI 0.59–4.08
  with log-volume; OR 1.28, 0.48–3.37 adding ownership) are reported only to
  show the comparative claim is unsupported, never as an effect estimate.
Those adjusted models are earlier exploratory analyses not regenerated by
this package's script and not in `results/`; they are reported only as a
ceiling on the comparative claim. Fragility: 15 of 53 No hospitals are
unscored, so the Bottom share among all 53 No hospitals is bounded only to
[9.4%, 37.7%] (5/53 to 20/53) without assumptions about the unscored.

## Methods

Sources: CMS Provider Data API datasets `nrdb-3fcy` (Maternal Health -
Hospital; 17,945 rows pulled: SM_7 4,655; PC_02/PC_07a/PC_07b 4,430 each;
all periods 2025-01-01–2025-12-31) and `xubh-q36u` (Hospital General
Information; 5,435 rows), pulled fresh 2026-12-30 via
`https://data.cms.gov/provider-data/api/1/datastore/query/<dataset>/0`
(paginated, limit=1000). Metastore title "Maternal Health - Hospital",
modified 2026-10-29; no downloadable CSV distribution is exposed for
`nrdb-3fcy`, so the API is the primary route. Hospitals are joined on
`facility_id`; SM-7 group is each hospital's SM_7 score. "Scored" means a
non-missing numeric PC-07/PC-02 score in the file; Bottom/Top are CMS's own
published `category` values, not recomputed quartiles. Pass rate denominator
is Yes+No answerers only. Wilson intervals for headline proportions; Fisher
exact and Mann–Whitney tests are reported as descriptive guards against
over-reading the crude gap, not as confirmatory inference (no multiplicity
claim; the primary quantities are the pre-stated descriptive shares in
`PRESTATE.md`). Unweighted: CMS hospital measures are a census of reporting
hospitals, not a sample. Code: `code/01_primary_analysis.py` (pulls fresh,
recomputes everything, asserts the headline numbers); aggregates out only.

## Limitations

- **Attestation, not outcomes.** SM-7 measures reported participation and
  bundle implementation. A Yes hospital may or may not deliver safer care;
  this record cannot tell, and does not try.
- **Quartile construction.** ~25% Bottom is guaranteed. Only the comparison
  of the designated share to that base rate carries information, and it is
  small (+1.0pp).
- **Volume shrinkage and referral case-mix** confound every Yes-vs-No
  contrast: designated scored hospitals are much larger (median 933 vs 467
  deliveries), large hospitals are far more likely to land in Bottom
  (42.5% at ≥2,000 deliveries vs 11.5% at <250), and the No group (n=53,
  38 scored) is selected and geographically clustered. These limitations ban
  comparative safety claims in both directions.
- **Missingness is informative.** 1,018 hospitals are "Not Available" on
  SM-7 and only 17.7% of the 793 Not-Available hospitals in the PC-07b rows
  have a score; Not Available must never be pooled with No or treated as a
  control group. 1,342 "Not Applicable" hospitals have no inpatient labor &
  delivery and are out of scope.
- **One vintage.** CY2025 file as modified 2026-10-29, pulled 2026-12-30.
  CMS refreshes will change counts; the reproduce script asserts this vintage
  and will fail loudly on a refresh rather than silently drift.
- **Hospital-level only.** Nothing here estimates any individual patient's
  risk, and hospital quartile membership is a population-relative label, not
  an absolute safety threshold.

## Prior work

| Source | What it already showed | Residual gap this record fills |
|---|---|---|
| Bonheur, Floyd James & Andrew 2025, Health Affairs Scholar (RAND) — https://pmc.ncbi.nlm.nih.gov/articles/PMC12449076/ · https://rand.org/pubs/external_publications/EP71064.html | ~96% of eligible hospitals designated (2023 CMS data); no significant outperformance on early elective delivery or births-to-staff (2022 data); calls for incorporating outcomes. **The pass rate and non-differentiation concept are already published here.** | CY2025 update against the outcome measure Bonheur et al. asked for: designation × PC-07 performer quartile cross-tab + volume gradient. |
| Cradle & Care audit, computed 2026-12-30 — https://www.cradleandcare.com/research/birthing-friendly-designation | Designated vs not on HCAHPS recommend + overall star (older file vintage, 2,263/5,419); within-badge spread. | Different outcome family (experience/stars vs PC-07 severe complications); cited and differentiated, not duplicated. |
| HospitalStars consumer guide (CY2025 file) — https://hospitalstars.com/articles/choosing-a-hospital-to-give-birth/ | "2,242 Birthing-Friendly hospitals… not a rating of results"; PC-02/PC-07 descriptives. | No designation × performer-category cross-tab. |
| CMS expansion context: FY2027 IPPS RFI on adding PC-02/PC-07 + scoring/peer groups, deferred to future rulemaking — https://www.jdsupra.com/legalnews/cms-releases-fiscal-year-2027-ipps-and-6881001/ ; Yale CORE TEP summary Dec 2025 — https://mmshub.cms.gov/sites/default/files/Del4-3nHOP1BFHDSummaryTEPEvaluation-Meetings1-2.pdf | CMS itself is considering outcome-based criteria. | This record is a baseline description of the attestation-only label before any expansion; CMS must not be read as claiming attestation = outcomes. |
| Counts-only republications of 2,242 (e.g. http://americanfactbook.org/health/how-many-hospitals-are-birthing-friendly · https://insights.moraph.com/cms-hospital-overall-star-ratings-2026-by-ownership-and-type) and OpenHealthData maternal report (https://www.openhealthdata.com/report-maternal-health) | Designated counts / PC-07 descriptives. | No designation cross-tab. |
| CMS measure definitions — https://data.cms.gov/provider-data/topics/hospitals/maternal-health | SM-7 attestation; PC-07 Top/Middle/Bottom = top 25% / middle 50% / bottom 25%, ≥25 deliveries, from Oct 2026 reporting. | Definitions used verbatim. |

Searches dated 2026-12-30 (pass-rate/SM-7 attestation; "Birthing-Friendly"
"Bottom Performer" PC-07; designation non-discrimination 2025–26;
`nrdb-3fcy`/`SM_7`+`PC_07b` analysis; "2,242" designated count; CMS expansion
proposal) found no source cross-tabulating SM-7 Yes/No against PC-07
Top/Middle/Bottom categories on CY2025 data. That is a statement about those
searches, not a priority claim.

## Reproduction

```bash
bash reproduce.sh
```

Pulls both CMS datasets fresh from the provider-data API, re-runs the
per-facility No-list verification (53 conditioned queries), recomputes all
aggregates into `results/summary.json` and `results/aggregates.csv`, and
asserts the headline numbers, printing `HEADLINE_ASSERTS=PASS` and
`REPRODUCE_STATUS=FULL`. Verified 2026-12-30 (exit 0; summary identical to
the analysis run). Runtime ~2–3 minutes, mostly the 53 verification queries.
Python 3 with numpy/pandas/scipy (`requirements.txt`). No raw data are
written to the package; facility-level verification results are counted, not
stored. If CMS refreshes the file, the asserts will fail — that is intended;
update the vintage note and numbers together, never one without the other.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil), including literature search, code drafting, and analysis execution
under human direction. Responsibility for the work is Tanmay Patil's.
Validation: the 53-hospital No list was re-queried hospital-by-hospital
in the same CMS dataset (per-facility API queries) and cross-checked as
not flagged `Y` in Hospital General Information (blank there proves only
"not Y", since blank also covers non-delivery hospitals), 53/53 concordant; kill criteria were pre-stated in
`PRESTATE.md` before the verifying fetch.

## Repository layout

- `README.md` — this record. `PRESTATE.md` — frozen definitions and kill gates.
- `DATA_PROVENANCE.md` — sources, versions, pull dates, terms.
- `code/01_primary_analysis.py` — full pipeline (aggregates out only).
  `reproduce.sh` — one command. `requirements.txt` — Python dependencies.
- `results/summary.json`, `results/aggregates.csv` — derived aggregates only.
- `figures/README.md` — no figure in this Preliminary record; the volume table carries
  the values. `data/README.txt` — why raw data are not redistributed.
- `CHANGELOG.md` — dated changes.

## How to cite

Cite this record folder in the Biology Research Records repository, with its
Preliminary status and date (2026-12-30), and quote the headline only together
with its five qualifiers. Cite CMS Provider Data and Bonheur et al. 2025
separately for the source data and the prior non-differentiation result.

## License

Code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures, and derived
aggregate data CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)); source
data remain under their own terms and are not relicensed here.
