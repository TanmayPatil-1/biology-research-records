# PRESTATE — Birthing-Friendly descriptive audit (written BEFORE fresh fetch/search, 2026-12-30)

Prior D2 claim under test (descriptive only): SM-7 Yes 97.7% pass (2242 vs 53 No);
26.3% of labelled scored are PC-07b Bottom Performer ≈ 25.3% base rate;
95.8% of Bottom hospitals carry badge. Comparative/safety claim already KILLED.

## Kill criteria (any one kills or demotes as stated)
K1 Identity: fresh primary CMS pull does not reproduce Yes/No counts within ±2% relative
   (or No-list overlap <90% by facility_id) AND discrepancy is not a documented CMS refresh
   (new period/vintage) -> KILL numbers as stale/wrong; report new vintage only if internally consistent.
K2 No-list validity: individual re-query of the 53 No facility_ids against the primary CMS
   surface (second CMS dataset / Care Compare provider-data API query by facility, or CMS
   downloadable file distinct from nrdb-3fcy datastore query) finds >10% misclassified
   (flagged Birthing-Friendly Y, absent, or SM-7 != No) -> KILL pass-rate headline.
   Note pre-registered expectation: Hospital General flag is Y-or-blank, so No hospitals
   should be blank there; a Y for a No hospital = contradiction.
K3 Pass-rate materiality: fresh Yes/(Yes+No) <90% -> "excludes almost no one" headline KILLED
   (descriptive audit loses its core).
K4 Non-discrimination materiality: fresh P(Bottom|Yes, scored) differs from all-scored base
   rate by >5pp in the label-favouring direction (i.e. labelled materially under-represented
   in Bottom) -> non-discrimination headline KILLED. (Difference in adverse direction also
   cannot be headlined comparatively per D2 volume confounding; would demote to volume-gradient note.)
K5 Denominator trap: if scored coverage among Yes <80% or Bottom share among Yes is driven
   by a category-definition change (not quartile Top/Middle/Bottom) -> KILL quartile framing.
K6 Novelty scoop: a published source (peer-reviewed, CMS, or reputable audit) already reports
   BOTH (a) SM-7 pass rate >=95%-style figure AND (b) cross-tab of designation vs PC-07
   performer category / Bottom share among labelled, on CY2025-or-later data -> KILL as duplicate;
   if only (a) or pre-PC-07 outcomes exist, SURVIVE with mandatory credit + search-bounded wording.
K7 Framing integrity: if the only surviving wording requires implying labelled hospitals are
   less safe (or unlabelled safer), or pooling Not Available into comparator -> KILL, do not ship.
   Adjusted ORs are reported only to show comparative claim is unsupported, never as effect.
K8 Reproducibility: script must rerun end-to-end from primary URLs, aggregates only in outputs
   (facility_id list of public CMS No hospitals is public provider data, not participant data;
   still keep facility-level lists unpublished; aggregates only).

## Pre-registered headline test
SURVIVE-descriptive iff K1-K8 pass and fresh numbers within rounding of D2
(97.7% pass; ~26% Bottom among labelled scored; ~96% of Bottom labelled).
Otherwise KILL / demote honestly with exact reason.
