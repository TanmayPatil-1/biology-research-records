# Methods

## Source and snapshot
openFDA `drug/event.json` (FAERS), public API, no key. Frozen snapshot:
`meta.last_updated` **2026-10-28**; queries run 2026-12-30 (initial audit)
and independently re-run 2026-12-30 with separately written queries/code —
every headline number below reproduced exactly on the same snapshot.
Date basis throughout is `receivedate` (date FDA received the report),
not event/onset date. 2026 is a partial year in this snapshot
(received January–September 2026; maximum receivedate 2026-09-30).

## The trap being measured
A FAERS report contains a nested list `patient.drug[]`; each entry has its
own `medicinalproduct` (free-text name, not normalized), 
`drugadministrationroute` (ICH E2B code: `061` topical, `003` cutaneous,
`062` transdermal, `048` oral), and `drugcharacterization`
(`1` = suspect, `2` = concomitant, `3` = interacting).
openFDA search ANDs across the nested array: 
`patient.drug.medicinalproduct:FINASTERIDE AND patient.drug.drugadministrationroute:"061"`
matches a report if *any* entry mentions finasteride and *any* (possibly
different) entry has route 061. Adding
`AND patient.drug.drugcharacterization:"1"` does not fix this — it only
requires *some* suspect drug in the report. This is the "naive" or
"mention-level" query. It is a retrieval superset, never a count.

## Retrieval and record-level classification
Retrieval superset (all records pulled, `limit=100` pagination, gzip,
parallel): finasteride mention AND route in {061, 003, 062},
`receivedate` 2019-01-01–2026-12-31 → 1,671 reports.
Each report is then classified at record level, requiring name, route,
and role on the **same drug entry** (finasteride = substring `FINASTERIDE`
in upper-cased `medicinalproduct`):
- **Suspect topical, same entry:** a finasteride entry with the route in
  question and `drugcharacterization="1"`.
- **Non-suspect topical, same entry:** a finasteride entry with the route,
  none suspect.
- **Contaminant:** no finasteride entry with that route at all (the route
  belongs to another drug entry).
Route-061-only and broad-route (061+003+062) suspect counts are reported
separately. The naive-061 set is reconstructed from the superset as:
any finasteride entry AND any route-061 entry; its size matches the
mention-level API count exactly (749 for 2019–2024), validating the
reconstruction.

## Country, reporter, sex
Country uses `primarysourcecountry`. `occurcountry` is reported only to
show its missingness (it would give 2 US reports where
`primarysourcecountry` gives 28 — using it as "US cases" is a second trap).
Reporter is `primarysource.qualification` (1 physician, 2 pharmacist,
3 other health professional, 4 lawyer, 5 consumer). Sex is
`patient.patientsex` (1 male, 2 female).

## Plausibility ("clean") screen
A suspect-topical report passes if it has ≤5 drug entries AND a
finasteride entry carries an alopecia indication OR a combination/topical
product name (contains `MINOXIDIL`, `%`, `SOLUTION`, or `SPRAY`). This
removes route-miscoded polypharmacy cases (e.g. hundreds of entries all
coded suspect + topical). Screened and unscreened counts are always
reported side by side; the screen is a plausibility filter, not verified
topical use.

## Duplicate fingerprint
`safetyreportid` is unique per submission and `companynumb` is often
missing, so ID-based dedup cannot see the same case submitted by many
manufacturers. Two fingerprints are reported: (`patientsex`,
`patientonsetage`, sorted `reactionmeddrapt` set) and (`patientonsetage`,
reaction set) — sex is missing in some duplicate submissions, so the
sex-including fingerprint splits those cases. Fingerprint-unique counts
are reported as the range over both; excess = reports − unique. The
largest 2026 case cluster (17 near-identical reports: 16 with an
identical 5-term reaction set, 1 with an extra term, sex missing in 2)
is described as a near-duplicate cluster because no single fingerprint
returns 17. Alert split: received ≤2025-04-22 counts as pre-alert,
≥2025-04-23 as post-alert. Fingerprints can false-merge
distinct patients sharing age/sex/reaction set (see LIMITATIONS.md);
the largest clusters additionally share country, reporter type, drug
list, and near dates.

## Negative control
Application-site reaction terms (`APPLICATION SITE` substring in
`reactionmeddrapt`) should mark genuinely topical exposure. They are
compared between the suspect-topical set and the contaminant set as a
reporting-composition check only.

## Reconciliation anchors (external, not re-derived)
- FDA alert, 2025-04-22: no FDA-approved topical finasteride; 32 FAERS
  cases 2019–2024 with systemic events persisting after discontinuation.
  https://www.fda.gov/drugs/human-drug-compounding/fda-alerts-health-care-providers-compounders-and-consumers-potential-risks-associated-compounded
- Gupta et al., Int J Dermatol 2026;65:108–118 (epub 2025-07-15): FAERS
  quarterly files, topical finasteride 2019–2024 N=35 in a
  post-finasteride-syndrome adverse-event subset (33/35 US, 100% consumer).
  https://pmc.ncbi.nlm.nih.gov/articles/PMC12712763/
These anchors are different universes (FDA-adjudicated US compounded
cases; deduped raw-file subset) from the public openFDA counts here.
Ratios against them are not precision ratios and are not headlined.
