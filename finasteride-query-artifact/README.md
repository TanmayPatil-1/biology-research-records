# Counting "topical finasteride" reports in openFDA the obvious way overstates them 12-fold — 749 naive hits vs 61 same-entry suspect+topical reports, 2019–2024 (query-precision audit)

**Status: Preliminary** — research record / working analysis, 2026-12-30. Not peer-reviewed. Not clinical guidance. **Reporting-system framing only:** this record measures how a *search query* behaves in FDA's FAERS database (via openFDA). It makes **no incidence, risk, prevalence, persistence, or comparative-safety claim** — FAERS is passive reporting with no exposed-user denominator, suspect-drug coding is a reporter's attribution (not causation), and no number here may be read as how often anything happened to patients or whether topical finasteride is safe or unsafe. Those qualifiers are inseparable from every number below.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the record is Tanmay Patil's. No first/discovery/priority claim beyond the bounded statement in "What is already known" below. Status does not transfer from any related record.

## In plain language

- **The question.** There is no FDA-approved topical finasteride; compounded versions drew an FDA alert on 2025-04-22 citing **32 FAERS cases from 2019–2024**. A researcher checking that number in openFDA would naturally search for reports mentioning finasteride with a topical route. Does that search count topical-finasteride reports?
- **The answer.** No — it mostly counts other drugs. For reports *received* in 2019–2024 (openFDA snapshot last updated 2026-10-28), the naive search `medicinalproduct:FINASTERIDE AND route:"061"` (061 = topical) returns **749 reports**. Checking each report's drug list entry by entry, only **61 (8.1%)** have a single drug entry that is finasteride *and* topical *and* coded suspect; **10 (1.3%)** have a topical finasteride entry coded non-suspect; and **678 (90.5%) have no topical finasteride entry at all** — the "topical" in those reports belongs to a different drug, most often topical minoxidil (220 reports) taken alongside oral finasteride (314 reports have an oral-route finasteride entry; in 541 finasteride is never the suspect drug). The naive count overstates same-entry suspect+topical reports **12.3-fold**. That 12.3× (same database, same years, query vs record check) is the honest contrast; 749 vs FDA's adjudicated 32 (23.4×) mixes a global naive query with adjudicated US compounded cases and must not be quoted as an overstatement factor.
- **Why it happens.** openFDA ANDs search terms across a report's nested drug list: finasteride can be on one entry and the topical route on another. Adding "suspect" to the search does not fix it (the count stays 749 — every report has *some* suspect drug). Finasteride + minoxidil is a classic co-prescribed pair, which makes this drug a worst case for the trap. A negative control confirms the diagnosis: application-site reactions appear in **0 of 66** record-filtered suspect-topical reports (broad routes) but **118 of 678 (17.4%)** contaminant reports — they mark the topical minoxidil, not topical finasteride.
- **Reconciliation, not recovery.** Filtering properly gives a ladder: **749 naive → 61 suspect+topical (same entry, route 061; 66 counting cutaneous/transdermal routes too) → 28 of the 61 with a US primary source**, next to FDA's adjudicated 32 and a published FAERS analysis's N=35 subset (Gupta et al. 2026). The residual gap is expected — FDA's adjudication, brand-name-only compounded products, and route-missing reports are invisible in public openFDA — so this is convergence of different cuts, not exact recovery of the 32. (Country trap: the `occurcountry` field would say only 2 of the 61 are US; it is missing in 31. `primarysourcecountry` gives 28.)
- **The post-alert "surge" is three different artifacts.** After the April 2025 alert, suspect+topical reports rose modestly in 2025 (13 received up to the alert day, 31 after; consumer-heavy, almost no duplicates) — the only slice that looks like genuine stimulated reporting, and it is small. The 2026 explosion in the naive count (569 in January–September receipts alone) is mostly **new contamination**: 368 of 569 (64.7%) have no topical finasteride entry, and the topical-route entries are now oral drugs route-miscoded by manufacturers (NUPLAZID 112 reports, JAKAFI 29, BRINSUPRI 21; topical minoxidil collapses to 14). And the 2026 record-filtered set itself (144 suspect+topical, broad routes) is **duplicate-inflated**: only 93–98 are unique by case fingerprint (age/sex + reaction set), because the same case is submitted by many manufacturers — one 73-year-old GB man's case appears as 17 near-identical reports (11.8% of the set) and would top any naive reaction ranking. A plausibility screen (alopecia indication or combination/topical product name, ≤5 drug entries) cuts 2026's 144 to 66, of which 14 are US-primary-source. **2026 is a partial year** (January–September receipts in this snapshot) on top of all that. No trend, surge, or safety reading survives these corrections, and none is claimed.
- **What this does not show.** Anything about whether compounded topical finasteride harms or helps anyone, how often, or how it compares with oral finasteride. Event counts in FAERS (including serious ones) are reporting composition, duplicate-inflated, and are never quoted here as case counts or signals.

**Words used below.** *FAERS* = FDA Adverse Event Reporting System. *openFDA* = FDA's public API over FAERS. *Naive / mention-level query* = search terms matched anywhere in a report's drug list, not necessarily on the same entry. *Same-entry* = name, route, and suspect role all on one drug entry. *Contaminant* = a naive-query hit with no topical finasteride entry at all. *Route codes* (ICH E2B): 061 topical, 003 cutaneous, 062 transdermal, 048 oral. *Suspect* = `drugcharacterization="1"`, the reporter's attribution. *Received date* = `receivedate`, when FDA received the report, not when the event occurred. *Fingerprint* = age (+sex) and reaction-term set used to spot duplicate submissions of one case. *Clean screen* = plausibility filter defined in METHODS.md.

## What is already known (so this is not claimed as new)

FDA's 2025-04-22 alert (32 cases, 2019–2024; no approved topical product) is the ground-truth anchor: https://www.fda.gov/drugs/human-drug-compounding/fda-alerts-health-care-providers-compounders-and-consumers-potential-risks-associated-compounded . Topical-vs-oral finasteride FAERS safety analysis already exists — Gupta et al., Int J Dermatol 2026;65:108–118 (FAERS quarterly files; topical finasteride 2019–2024 N=35 in a post-finasteride-syndrome subset, 33/35 US, 100% consumer): https://pmc.ncbi.nlm.nih.gov/articles/PMC12712763/ . Any "topical finasteride FAERS signals" claim would be a rediscovery and is not made. The defensible unit here is narrower and methodological: naive-query precision (749 vs 61), the reconciliation ladder toward FDA's 32 / Gupta's 35, and the decomposition of the post-alert counts into stimulated reporting vs manufacturer route-miscoding contamination vs multi-manufacturer duplicates. No record-level openFDA query-precision audit of this kind for compounded topical finasteride was found in 2025–2026 searches run 2026-12-30; that novelty statement is bounded to that search. No published naive 749-style count was found either — FDA and Gupta et al. did it right; this record measures the trap's magnitude and gives the correct recipe, it does not accuse any named analysis of falling in. Stimulated/notoriety reporting after alerts is established literature with mixed magnitude (Pariente et al. 2007, https://pubmed.ncbi.nlm.nih.gov/17867726/ ; Hoffman et al. 2014, https://pmc.ncbi.nlm.nih.gov/articles/PMC4206770/ — the latter cuts against assuming alert effects), and is not claimed as a discovery here. openFDA field reference: https://open.fda.gov/fields/drugevent_reference.pdf . The inflation ratio is denominator-dependent across ladder rungs (749/66 broad routes = 11.3×; 749/61 = 12.3×; 749/28 US-primary-source = 26.8×, different universe) — always quote it with its rung.

## Key numbers (reporting-system counts only — not incidence, not safety)

Snapshot: openFDA `drug/event.json`, `meta.last_updated` **2026-10-28**, queries run 2026-12-30 and independently re-run the same day with separately written code (headline numbers identical). Date basis `receivedate`; 2026 = January–September receipts (partial year). Canonical values in `results/results.json`; tables in `results/`.

### Table 1 — What the naive query actually returns, 2019–2024

Naive query: `patient.drug.medicinalproduct:FINASTERIDE AND patient.drug.drugadministrationroute:"061" AND receivedate:[20190101 TO 20241231]` → **749 reports**.

| Stratum (record-level check) | n | Share | Definition |
|---|---:|---:|---|
| Suspect topical finasteride, same entry | **61** | 8.1% | one entry: finasteride in `medicinalproduct` AND route 061 AND `drugcharacterization="1"` |
| Topical finasteride entry, non-suspect | 10 | 1.3% | finasteride entry with route 061, none suspect |
| **Contaminant** | **678** | **90.5%** | no finasteride entry with route 061 (route belongs to another drug) |

Naive/suspect+topical = **12.3×**. Broadening suspect routes to 061+003+062 gives 66 (the naive-061 query also *misses* 5 suspect cutaneous/transdermal reports). Other mention-level variants are equally trapped: active-substance-name version 851, openFDA generic-name version 817, broad topical routes 938, and adding a suspect mention leaves 749 unchanged. Contaminant anatomy (n=678): finasteride never suspect in 541; oral-route finasteride entry in 314; topical minoxidil entry in 220; then topical ketoconazole 33, diclofenac 30, clobetasol 23, FluMist 17 (substring name match on route-061 entries; see METHODS.md). Negative control: application-site reactions 0/66 suspect-broad vs 118/678 contaminant.

US ladder (different universes — reconciliation, not a precision ratio): 749 naive (global) → 61 suspect+topical same-entry (global; primary-source country US 28, GB 13, EU 10, IT 3, other/missing 7) → **28 US-primary-source**, vs FDA-adjudicated 32 US compounded cases and Gupta et al.'s N=35 subset. Of the 61: 55 male, 2 female, 4 sex missing; reporter consumer 48, physician 10, pharmacist 2, other health professional 1. Clean-screened broad suspect set: 51 of 66 (27 US-primary-source); fingerprint-unique 52–53 of 66.

### Table 2 — Naive count decomposed by year received (2026 partial)

| Year received | Naive 061 | Suspect+topical 061 | Non-suspect topical | Contaminant | Suspect, broad routes |
|---|---:|---:|---:|---:|---:|
| 2019 | 97 | 2 | 0 | 95 | 2 |
| 2020 | 130 | 6 | 3 | 121 | 6 |
| 2021 | 130 | 0 | 1 | 129 | 0 |
| 2022 | 121 | 13 | 1 | 107 | 13 |
| 2023 | 135 | 20 | 3 | 112 | 22 |
| 2024 | 136 | 20 | 2 | 114 | 23 |
| 2025 | 144 | 44 | 16 | 84 | 44 |
| 2026 (Jan–Sep receipts) | 569 | 143 | 58 | 368 | 144 |

2025 split at the alert (received ≤2025-04-22 vs after): naive 38 vs 106; suspect broad-routes 13 vs 31 (post-alert: 21/31 consumer reporter, fingerprint excess 1/31 — the cleanest slice). 2026: contaminant 368/569 (64.7%), finasteride non-suspect in 341/368, topical minoxidil only 14; top route-061 entry names in contaminant reports are NUPLAZID 112, JAKAFI 29, BRINSUPRI 21, acalabrutinib 11, dapagliflozin 7 (top senders Acadia 113, Incyte 29, Insmed 21). 2026 suspect-broad 144 → fingerprint-unique 93–98 (excess 46–51 depending on whether sex, often missing in duplicates, is in the fingerprint), largest near-duplicate case cluster 17 reports, clean-screened 66 (14 US-primary-source); primary-source country EU 61 / US 36 / GB 21; reporter consumer 65, physician 46, pharmacist 21, other 12. Completed-suicide reaction term appears in 12 of the 144 reports but only 8 fingerprint-unique — reporting composition only, never a case count. Eleven suspect-broad reports share receipt date 2026-09-15, all sender Organon (batch submission).

![Figure 1](figures/yearly_decomposition.png)

**Figure 1.** Naive openFDA query count (finasteride mention + route 061 anywhere in the report) by year received, decomposed at record level into contaminant (grey, no topical finasteride entry), non-suspect topical finasteride entry (light blue), and suspect+topical same-entry (dark blue). Totals labelled: 97, 130, 130, 121, 135, 136, 144, 569. 2026 is January–September receipts only in the 2026-10-28 snapshot (partial year), and its jump is mostly contaminant growth plus duplicate-inflated suspect reports — not an incidence trend. Counts are reports, not cases or patients. (Alt text: `figures/ALT_TEXT.md`.)

## Claim (exact)

> In openFDA (FAERS snapshot last updated 2026-10-28), the mention-level query finasteride + topical route (061) returns 749 reports received 2019–2024, of which 61 (8.1%) have a same-entry suspect+topical finasteride drug entry and 678 (90.5%) have no topical finasteride entry at all — a 12.3× query inflation driven mainly by oral finasteride co-reported with topical minoxidil. The filtered ladder (749 → 61 → 28 US-primary-source) reconciles toward FDA's adjudicated 32 cases (2019–2024) and Gupta et al.'s N=35 subset without exactly recovering either. Post-alert counts decompose into a small, plausibly stimulated 2025 rise (31 suspect+topical reports after 2025-04-22, fingerprint excess 1), a 2026 naive-count explosion that is 64.7% manufacturer route-miscoding contamination, and a 2026 filtered set (144) that is roughly one-third multi-manufacturer duplicate submissions (93–98 fingerprint-unique; largest case cluster ×17). No incidence, risk, causality, persistence, or comparative-safety claim is made; topical-vs-oral FAERS safety is prior work (Gupta et al. 2026).

## Correct query recipe (the artifact)

1. **Never** use mention-level `medicinalproduct:X AND route:R` (or +characterization) as a count — openFDA ANDs across `patient.drug[]` entries. Use it only as a retrieval superset: `FINASTERIDE AND (route:"061" OR route:"003" OR route:"062")`, paginate all records.
2. **Record-filter same-entry:** a drug entry with finasteride in `medicinalproduct` AND `drugcharacterization="1"` AND route in {061, 003, 062}. Report route-061-only (61) and broad (66) separately.
3. **Country:** use `primarysourcecountry`; report `occurcountry` missingness; never equate `occurcountry=US` with US cases (2 vs 28 here).
4. **Plausibility screen:** alopecia indication on the finasteride entry OR combination/topical product name (minoxidil, %, solution/spray), and ≤5 drug entries. Report screened and unscreened side by side (2026: 144 → 66).
5. **Dedup by case fingerprint** (age + reaction set, with/without sex), because `safetyreportid`/`companynumb` do not identify multi-manufacturer duplicates. Report fingerprint-unique as the case estimate (2026: 93–98 of 144).
6. **Stratify before trending:** by period relative to the alert, reporter qualification, primary-source country, and sender organization; a surge concentrated in one sender or one fingerprint cluster is a batch, not a signal.
7. State received-date basis, snapshot `last_updated`, partial-year status, and that brand-name-only / route-missing compounded reports are missed (sensitivity bound, not a census). No incidence or causality language.

## Limits — read before citing

Full list in LIMITATIONS.md. Headlines: reporting-system counts only, no denominator, no safety claim in either direction; record-filtered ≠ verified topical use (route miscoding, combination products, non-US licensed products remain); brand-only and route-missing cases are missed, so filtered counts are a floor with contamination; fingerprint dedup is approximate in both directions; 2026 is a partial year and will change as the snapshot updates; reaction-term counts are duplicate-inflated composition, never case counts; novelty is search-bounded, not "first".

## Reproduce

`bash reproduce.sh` — re-runs the frozen count queries plus the record-level classification against live openFDA (stdlib-only Python ≥3.9, no installs, no API key), writes fresh aggregates to scratch (`OPENBIOLOGY_SCRATCH` or `/tmp`; the ~1,671-report pull is ~170 MB JSON and can take several minutes, pages are cached), and compares headline 2019–2024 numbers against `results/results.json`. Snapshot drift is a **warning**, not a failure; committed `results/` are never overwritten. Exit 0 = ran, 1 = hard failure. Figure: `python3 code/02_make_figure.py` regenerates `figures/yearly_decomposition.png` from `results/results.json`.

## AI-use disclosure

This package was assembled by Muse AI agents directed by Tanmay Patil (OpenBiology hunt programme, 2026-12-30): an initial audit agent, an attacker agent that killed the 23× framing and the safety framing, and a packaging agent that independently re-ran every number from live openFDA with separately written queries and code before freezing this package (two hunt numbers were corrected in that re-run: contaminant 678/90.5%, not 677/90.4%; fingerprint-unique reported as a 93–98 range, not a point 96 — see CHANGELOG.md). "Independent" checks inside the programme are separate agents, not peer review. All numbers are script/query outputs traceable to `results/results.json` and DATA_PROVENANCE.md. Independent checking is welcomed before any citation; status is Preliminary.

## How to cite

> Patil, T. (2026). *Counting "topical finasteride" reports in openFDA the obvious way overstates them 12-fold — 749 naive hits vs 61 same-entry suspect+topical reports, 2019–2024 (query-precision audit).* OpenBiology research records. Status: Preliminary (openFDA snapshot 2026-10-28). Carry the qualifiers "reports, not cases or incidence" and "12.3× is query-vs-record-check, not vs FDA's adjudicated 32" with any number.

## License

Code: MIT (`LICENSE-MIT`). Notes/figures/derived aggregates: CC BY 4.0 (`LICENSE-CC-BY-4.0`). Source data are public FDA/FAERS data via openFDA, not relicensed by this package; no case-level data are redistributed (see `data/README.txt`).
