# Methods — CGM identity fragmentation in MAUDE (QBJ)

Status: Preliminary, 2026-12-30. Reporting-system audit only; no incidence,
prevalence, risk, or comparative-safety estimand exists in this record.

## Source and snapshot

- API: `https://api.fda.gov/device/event.json` (MAUDE via openFDA), aggregate
  counts only. No narratives, contact fields, or report-level rows were stored
  or are redistributed.
- Frozen snapshot: `meta.last_updated` **2026-12-09**; queries run 2026-12-30.
  openFDA 404 (no matches) is treated as 0.
- Period: `date_received:[20230101 TO 20261231]` (receipt date, not event date),
  unless a year/month slice is stated.

## Definitions (exact)

- **QBJ**: `device.device_report_product_code:"QBJ"` — FDA product code
  "Integrated Continuous Glucose Monitoring System, Factory Calibrated",
  regulation 862.1355, class 2
  (https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpcd/classification.cfm?id=706).
- **Exact generic search**: `device.generic_name.exact:"CONTINUOUS GLUCOSE MONITOR"`
  — case- and punctuation-sensitive exact-string match. A plain
  `device.generic_name:"CONTINUOUS GLUCOSE MONITOR"` is token/phrase search,
  **not** exact: it returns 1,277,684 reports (∩QBJ 1,267,092 = 78.3% capture)
  and pulls in 10,592 reports outside QBJ. The two must not be conflated; an
  earlier internal "~21% missed" figure was the phrase search, corrected here
  to the exact-search 28.2% missed.
- **Capture**: (QBJ ∩ strategy) / QBJ. Report-level capture uses
  `meta.results.total`; the ladder (Table 2) uses device-entry counts from
  `count=device.generic_name.exact` within QBJ (nested `device[]` entries).
  For QBJ these nearly coincide: top-100 generic entries sum to 1,617,365 vs
  1,617,364 reports (+1). Brand top-100 entries sum to 1,615,617, leaving
  ~1,748 entries in the >100-variant tail; brand/manufacturer distributions
  are therefore top-100 truncations, stated wherever used.
- **Adjacent codes** (Table 3): same period, `device.device_report_product_code`
  ∈ {QLG, PQF, MDS, SAF, SBA, QHJ, PHV}, with harmonized
  `device.openfda.device_name.exact` and top filer generic reported. Code
  definitions differ; no pooled "CGM universe" total is claimed. A defensible
  pooled analysis would need a pre-registered code list with rationale, which
  this record does not assert.
- **Brand/manufacturer splits**: `count=device.brand_name.exact` /
  `device.manufacturer_d_name.exact` within QBJ, top 100. Shown solely to
  measure string fragmentation. Case splits dominate (e.g. `DEXCOM G7
  CONTINUOUS GLUCOSE MONITORING SYSTEM` 613,378 vs title-case 80,355;
  `FREESTYLE LIBRE 3` 79,235 vs `FreeStyle Libre 3` 55,182; `DEXCOM, INC.`
  1,164,474 vs `Dexcom, Inc.` 105,823; blank manufacturer 957). Plural splits
  are minor for CGM (largest top-100 pair: `DEXCOM G7 SENSOR` 431 /
  `SENSORS` 61) and are not imported from pump-device examples.

## 2026 partial-year and backfill checks (why 2026 is never a trend)

- Monthly QBJ receipts in the snapshot: 2026 Dec = **0** (Jan 83,731; Feb
  23,285; Mar 28,935; Apr 54,586; May 59,039; Jun 67,590; Jul 50,665; Aug
  94,347; Sep 83,997; Oct 39,368; Nov 31,246). 2026 is therefore
  **January–November receipts only** in this snapshot — a partial year — and
  monthly volume is spiky, consistent with bulk/backlog submission rather
  than steady incidence (which MAUDE cannot measure regardless).
- Event year of 2026 receipts: 2023 events 22,120; 2024 events 86,234; 2025
  events 154,477; 2026 events 353,486; 2019–2022 events 95; missing/other
  377. I.e. **42.6% of 2026 receipts describe pre-2026 events** (backfill).
- Naming shift timing: title-case generics appear at scale only in 2026
  receipts (`Continuous Glucose Monitor` 105,780 of its 105,785 QBJ entries;
  `Continuous Glucose Monitoring System` 92,566/92,608; title-case Integrated
  long form 51,247/51,446), and manufacturer-name mix shifts with them
  (Abbott-name entries ~1k in 2023 receipts → ~311k in 2026; Dexcom-name
  ~273k → ~305k; identity/mix description only, not a safety comparison).
  Whether the shift is filer naming vs an openFDA ingestion/restatement
  artifact cannot be fully separated from aggregate API counts; a bulk-file
  check against a second snapshot after December 2026 receipts land is the
  stated follow-up. Either way it is a reporting-system artifact.
- Consequently every 2026 number in this package carries the qualifier
  "Jan–Nov receipts only in the 2026-12-09 snapshot; partial year, heavily
  backfilled; not a trend/incidence", and Figure 1 hatches the 2026 bar.

## Reporting-system structure (framing only)

- Source: Manufacturer report 1,610,985 (99.6%), Voluntary 6,378, User
  Facility 1. This is a manufacturer-reporting corpus.
- `type_of_report` is a tag array, not mutually exclusive: Initial submission
  1,617,354; Followup tag 349,673 (21.6%); both tags on 349,668. Naively
  "dropping followups" would delete 349,668 initial reports. True
  duplicate/supplement resolution needs bulk `mdr_report_key`/`report_number`
  linkage; the aggregate API cannot dedupe and **no deduped count is claimed**.
- Summary reporting does not inflate this slice: `summary_report_flag` = N
  for all 1,617,364; `noe_summarized` = 1 for all.
- Event-type composition (reporting composition only, no risk reading):
  Malfunction 1,574,115; Injury 42,117; Death 239; Other 893. These
  numerators have no denominator and must not be converted to rates or
  compared across brands/manufacturers.

## Independent rerun

Initial counts: hunt worker, 2026-12-30. Independent rerun: a second agent
wrote its own openFDA queries (96 query URLs logged in
`results/aggregates.json`) and re-ran them 2026-12-30 against the same
2026-12-09 snapshot, reproducing every headline number exactly: QBJ
1,617,364; exact-generic ∩QBJ 1,161,286 (71.8%); missed 456,078 (28.2%);
yearly capture 99.5% / 97.8% / 92.3% / 32.3%; ladder to 99.96%; December
2026 receipts 0; adjacent-code totals; brand/manufacturer top splits.
"Independent" = separate AI agent in the same programme, not peer review.
`bash reproduce.sh` re-runs these queries live; drift vs the frozen snapshot
is a warning, not a failure.

## Reproduction

`bash reproduce.sh` (stdlib-only Python ≥3.9, no API key) → fresh aggregate
counts in scratch (`OPENBIOLOGY_SCRATCH` or `/tmp`) + headline comparison
against `results/aggregates.json`. Committed results are never overwritten.
