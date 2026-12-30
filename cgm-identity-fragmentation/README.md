# Searching MAUDE for continuous glucose monitors by one generic name misses 28% of reports — and capture collapses from 99.5% (2023 receipts) to 32.3% (2026 Jan–Nov receipts) as filer naming shifts (identity-fragmentation audit, QBJ)

**Status: Preliminary** — research record / working analysis, 2026-12-30. Not peer-reviewed. Not clinical guidance. **Reporting-system framing only:** this record measures how completely different *search strategies* retrieve reports in FDA's MAUDE database. It makes **no incidence, prevalence, risk, or comparative-safety claim** — MAUDE is a passive, manufacturer-dominated reporting system with no exposed-user denominator, and no number here may be read as how often anything happened to patients or which product is safer. Those qualifiers are inseparable from every number below.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the record is Tanmay Patil's. No first/discovery/priority claim beyond the bounded statement in "What is already known" below. Status does not transfer from any related record.

## In plain language

- **The question.** Researchers studying continuous glucose monitors (CGMs) in FDA's adverse-event database (MAUDE, via openFDA) have to find the relevant reports somehow. One natural way is to search the device *generic name* — e.g. exactly `CONTINUOUS GLUCOSE MONITOR`. Another is to use FDA's *product code* for integrated, factory-calibrated CGMs, **QBJ**. Do the two find the same reports?
- **The answer.** No. For reports *received* in 2023–2026 (openFDA snapshot last updated 2026-12-09), product code QBJ returns **1,617,364 reports**. The exact generic name `CONTINUOUS GLUCOSE MONITOR` captures only **1,161,286 of them (71.8%)** — **456,078 reports (28.2%) are missed**, because filers wrote the generic name other ways: title case (`Continuous Glucose Monitor`, 105,785 device entries), `…MONITORING SYSTEM` instead of `…MONITOR` (223,125 across cases), long forms (`Integrated Continuous Glucose Monitoring System, Factory Calibrated`, `Flash Glucose Monitoring System`), and even a misspelling (`CONTINUOS GLUCOSE MONITORING SYSTEM`, 13,123). A researcher must enumerate **9 exact strings** to reach 99.96% of what one product code returns (Table 2). Brand and manufacturer names split the same way, mostly by letter case (e.g. `FREESTYLE LIBRE 3` 79,235 vs `FreeStyle Libre 3` 55,182 device entries; `DEXCOM, INC.` 1,164,474 vs `Dexcom, Inc.` 105,823).
- **The time trap.** Exact-generic capture is not stable over time: **99.5% of QBJ reports received in 2023, 97.8% in 2024, 92.3% in 2025, and 32.3% in 2026** (Table 1). Title-case and long-form generic names appear at scale only in 2026 receipts, the manufacturer mix of receipts shifts, and 2026 receipts are heavily backfilled (42.6% describe events from before 2026). **2026 here is also a partial year**: the 2026-12-09 snapshot contains January–November 2026 receipts only (December 2026 = 0 reports in the snapshot). So the 2026 figure is a naming/backfill/partial-year artifact of the reporting system — **not** a change in device risk, and any time trend built on one generic string (or on receipt date alone) inherits this artifact wholesale.
- **One code is not the whole CGM universe either.** Adjacent product codes carry further CGM-like reports under different definitions (QLG 217,547; PQF 86,932; MDS 23,000; SAF/SBA/QHJ smaller — Table 3). "CGM = one generic string" undercounts; "CGM = QBJ alone" is a scope choice that must be stated and justified, not a synonym. Conversely, the exact generic name also pulls in 3,837 reports *outside* QBJ (mostly over-the-counter code SAF), so a generic-name search both misses QBJ variants and silently mixes in other device types.
- **What this does not show.** Nothing about how often CGMs malfunction or harm anyone, nothing comparing brands or manufacturers, and nothing causal. Report counts reflect who files, how they name devices, and when backlogs are submitted (99.6% of QBJ reports here are manufacturer reports). FDA/openFDA states the same limitation: incidence/prevalence cannot be determined from this system alone (https://open.fda.gov/apis/device/event). Brand/manufacturer counts are shown solely to measure name-string fragmentation, never as a ranking.

**Words used below.** *MAUDE* = FDA Manufacturer and User Facility Device Experience database. *openFDA* = FDA's public API over MAUDE. *QBJ* = FDA product code "Integrated Continuous Glucose Monitoring System, Factory Calibrated" (regulation 862.1355, class 2). *Exact search* = openFDA `.exact:"…"` matching, case- and punctuation-sensitive; a plain quoted search is token/phrase search and behaves differently (see METHODS.md). *Capture* = share of QBJ reports (or device entries, where stated) that a name-based strategy also returns. *Receipt year* = year FDA received the report (`date_received`), not the year the event occurred. *Device entry* = one element of a report's nested `device[]` list; for QBJ, device entries and reports nearly coincide (top-100 generic entries sum to 1,617,365 vs 1,617,364 reports).

## Key numbers (reporting-system counts only — not incidence, not safety)

Snapshot: openFDA `device/event.json`, `meta.last_updated` **2026-12-09**, queries run 2026-12-30; period `date_received` 2023-01-01–2026-12-31, with December 2026 empty in this snapshot (2026 = Jan–Nov receipts, partial year). Canonical values in `results/aggregates.json`; tables in `results/`.

### Table 1 — Exact generic-name capture of QBJ, by receipt year

| Receipt year | QBJ reports | …also exact generic `CONTINUOUS GLUCOSE MONITOR` | Capture | Qualifier |
|---|---:|---:|---:|---|
| 2023 | 273,564 | 272,304 | 99.5% | receipt year, not event year |
| 2024 | 347,120 | 339,446 | 97.8% | receipt year, not event year |
| 2025 | 379,891 | 350,510 | 92.3% | receipt year, not event year |
| 2026 | 616,789 | 199,026 | 32.3% | **Jan–Nov receipts only in snapshot (Dec = 0); partial year, heavily backfilled — naming/backfill artifact, not a trend or incidence change** |
| 2023–2026 | 1,617,364 | 1,161,286 | 71.8% (456,078 missed, 28.2%) | 3,837 exact-generic reports sit outside QBJ |

### Table 2 — Capture ladder: exact strings needed to approximate one product code (QBJ device entries)

| Strategy (cumulative) | Exact strings | Device entries | Share of QBJ entries |
|---|---:|---:|---:|
| Exact uppercase `CONTINUOUS GLUCOSE MONITOR` only | 1 | 1,161,286 | 71.8% |
| Case-insensitive MONITOR (+ title case) | 2 | 1,267,071 | 78.3% |
| + `MONITORING SYSTEM`, case-insensitive | 4 | 1,490,196 | 92.1% |
| + Integrated/Flash long forms, case-insensitive | 8 | 1,603,636 | 99.15% |
| + misspelling `CONTINUOS …` | 9 | 1,616,759 | 99.96% |

Denominator: top-100 generic-name device entries within QBJ (1,617,365; ≈ report count +1). Exact-uppercase is the strictest, least forgiving naive strategy: token/phrase search for the same words captures 1,267,092 QBJ *reports* (78.34%, plus 10,592 outside QBJ) — numerically near the ladder's 78.3% case-insensitive *device-entry* step but a different quantity; do not conflate them. Product-code retrieval is already standard practice in parts of this literature; the naive strategies here are demonstrated retrieval strategies, not accusations against named prior papers. Meanwhile openFDA's harmonized `device.openfda.device_name` is a single uniform string for all 1,617,364 QBJ entries — the fragmentation lives in filer free text, and product code / harmonized name is the rescue. Full variant, brand, and manufacturer distributions: `results/qbj_generic_exact.csv`, `results/qbj_brand_exact.csv`, `results/qbj_manufacturer_exact.csv`.

### Table 3 — Adjacent CGM-like product codes (scope-definition problem, not a sum to headline)

| Code | Reports (2023–2026 receipts) | Harmonized device name (openFDA) |
|---|---:|---|
| QBJ | 1,617,364 | Integrated Continuous Glucose Monitoring System, Factory Calibrated |
| QLG | 217,547 | Integrated CGM, Factory Calibrated, Not For Use With Automated Insulin Delivery Systems |
| PQF | 86,932 | Sensor, Glucose, Invasive, Non-Adjunctive |
| MDS | 23,000 | Sensor, Glucose, Invasive |
| SBA | 4,494 | Integrated CGM With Sensor Containing Dexamethasone Acetate (implantable) |
| SAF | 2,965 | Integrated CGM For Non-Intensive Glucose Monitoring, Over-The-Counter |
| QHJ | 2,406 | Sensor, Glucose, Implanted, Non-Adjunctive Use |

Definitions differ (adjunctive/non-adjunctive, OTC, implantable, AID-use), so these must not be summed into a single "CGM" headline without a pre-stated code list and rationale. For scale only: QLG+PQF+MDS = 327,479 reports; all six adjacent codes listed = 337,344. Detail: `results/table3_adjacent_codes.csv`.

![Figure 1](figures/figure1_capture.png)

**Figure 1.** Left: share of QBJ reports captured by the exact generic name `CONTINUOUS GLUCOSE MONITOR`, by receipt year — 99.5% (2023), 97.8% (2024), 92.3% (2025), 32.3% (2026, hatched: January–November receipts only in the 2026-12-09 snapshot, partial year and heavily backfilled; a naming/backfill artifact, not an incidence trend). Right: cumulative capture ladder over QBJ device entries, from 71.8% (one exact string) to 99.96% (nine exact strings including a misspelling). Reporting-system audit only; not incidence and not a safety comparison. (Alt text: `figures/figure1_alt.txt`.)

## Claim (exact)

> In the openFDA MAUDE snapshot last updated 2026-12-09, among 1,617,364 reports received in 2023–2026 under CGM product code QBJ (2026 = January–November receipts only, December empty in snapshot), an exact generic-name search for `CONTINUOUS GLUCOSE MONITOR` captures 1,161,286 (71.8%) and misses 456,078 (28.2%); nine enumerated exact strings are needed to reach 99.96% of QBJ device entries. Exact-generic capture by receipt year falls from 99.5% (2023) to 32.3% (2026 Jan–Nov, partial/backfilled) as filer naming shifts — a reporting-system artifact, **not** an incidence or safety finding. No rate, risk, or brand/manufacturer comparison is claimed; MAUDE has no exposed-user denominator.

## What is already known (so this is not claimed as new)

Prior CGM/diabetes MAUDE studies count events and causes; a bounded search (2026-12-30) found none quantifying generic/brand/code capture loss for CGM: a 2019 two-pump/two-CGM analysis (https://pubmed.ncbi.nlm.nih.gov/32880188), a 2022 four-CGM causes study noting non-uniform/blank brand names and some duplicates in passing without capture-loss quantification (https://pubmed.ncbi.nlm.nih.gov/37264590), a 2019–2024 diabetes-device analysis (https://pubmed.ncbi.nlm.nih.gov/40948456/), and a 2015 warning that cross-manufacturer report counts are not comparable (https://diabetesjournals.org/care/article/38/4/716/37581/Insulin-Pump-Risks-and-Benefits-A-Clinical). Identity fragmentation in MAUDE generally is known: a cardiovascular MAUDE→GUDID audit found 93.4% matching with fuzzy brand matching misattributing ~1/6 (https://sage.cnpereading.com/doi/10.1177/20552076261504493), and the PyMAUDE library paper documents brand/generic inconsistency and recommends case-insensitive multi-field search (https://www.cureus.com/articles/539082-pymaude-a-python-library-for-local-and-reproducible-analysis-of-the-us-food-and-drug-administrations-manufacturer-and-user-facility-device-exposure-maude-database). The bounded contribution claimed here is only the quantified capture-loss audit for CGM/QBJ identity, including the 2026 naming-shift collapse, contingent on a fuller literature check. "Identity fragmentation in MAUDE is newly discovered" is explicitly **not** claimed.

## Methods and limitations

See `METHODS.md` (exact definitions, query forms, report- vs device-entry counts, 2026 partial-year/backfill checks, independent rerun) and `LIMITATIONS.md` (read before citing). Headline limits: passive manufacturer-dominated reporting (99.6% manufacturer reports), no denominator, follow-up/duplicate structure not resolved at aggregate level (no deduped count claimed), 2026 partial year, snapshot drift on re-pull.

## Reproduce

`bash reproduce.sh` — one command, from this folder. Re-runs the aggregate openFDA queries (stdlib-only Python ≥3.9; no installs, no API key), writes fresh counts to a scratch directory outside the package (`OPENBIOLOGY_SCRATCH` or `/tmp`), and compares headline counts against frozen `results/aggregates.json`. Snapshot drift is reported as a warning (the database moved), not a failure. Exit 0 = queries ran; 1 = hard failure. Committed `results/` are never overwritten. Aggregates only: no report-level records are downloaded or redistributed.

## AI-use disclosure

This package was assembled by Muse AI agents directed by Tanmay Patil (OpenBiology hunt, 2026-12-30): a hunt worker produced the initial counts, and a second agent independently re-ran its own openFDA queries on 2026-12-30 and reproduced every headline number exactly (same 2026-12-09 snapshot) before packaging. "Independent" checks inside the programme are separate AI agents, not peer review. All numbers are script/query outputs traceable to `results/aggregates.json` (query URLs logged therein); no number was hand-typed into a result file. Independent checking is welcomed before any citation or policy use; status is Preliminary.

## How to cite

> Patil, T. (2026). *Searching MAUDE for continuous glucose monitors by one generic name misses 28% of reports — CGM identity-fragmentation audit (QBJ) (Preliminary).* OpenBiology research records. Status: Preliminary (openFDA snapshot 2026-12-09; 2026 = Jan–Nov receipts, partial/backfilled). Reporting-system audit only — carry the qualifiers "not incidence", "no denominator", and "2026 partial year" with any number.

## License

Code: MIT (`LICENSE-MIT`). Notes/figures/derived aggregates: CC BY 4.0 (`LICENSE-CC-BY-4.0`). Source data (MAUDE via openFDA, including device/brand/manufacturer name strings) are FDA source data, not relicensed by this package; raw records are not redistributed (see `data/README.txt`).
