# Few US tianeptine reports in FAERS under a generic-name suspect query, with CAERS routing shown alongside

[Back to Biology Research Records — index of all records and their status labels](../README.md)

New here? Start with the [plain-language summary](#plain-language-summary), then read the
caveats in full before quoting any number.

**Status: Preliminary** — research record / working analysis, December 30, 2026. Not
peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.

<a id="contents"></a>

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Key numbers](#key-numbers) · [Claim](#claim) ·
[Why it matters](#why-it-matters) · [Methods](#methods) ·
[Caveats](#caveats--read-first) · [Prior work](#prior-work) ·
[Pending gates](#pending-gates) · [Reproduce](#reproduce) ·
[How to cite](#how-to-cite) ·
[Data provenance](#data-provenance-and-redistribution) ·
[AI-use disclosure](#ai-use-disclosure) · [License](#license) ·
[Repository layout](#repository-layout)

## Plain-language summary

Tianeptine is a drug sold in some countries as an antidepressant and
sold in the US in unapproved "gas station" products. FDA says it is
not approved in the US and is linked to serious harm; poison centers
reported about 350 tianeptine cases in 2024. This record counts how
many US reports appear in FDA's adverse-event systems under stated
queries. FAERS is the drug adverse-event system; CAERS is the
food/supplement adverse-event system, where supplement-like products
may be routed instead.

Under a generic-name suspect-drug query, FAERS held 54 US reports
ever in the snapshot checked, with 0 received in 2023 and 0 received
in 2024. Broadening the query to brand names still gives 0 in
2023/2024. CAERS held additional tianeptine-named reports, including
in 2024 — so part of the FAERS gap is routing between systems, and
the two systems together still sit well below the poison-center
count, descriptively. Reporting counts are not incidence and not
causality, and no formal capture ratio is computed.

**Words used below:** *FAERS* = FDA Adverse Event Reporting System;
*CAERS* = FDA CFSAN Adverse Event Reporting System (foods/supplements);
*NPDS* = National Poison Data System (poison centers); *suspect* =
the report lists the drug as suspect, not merely mentioned;
*received date* = when FDA received the report, not exposure date.

## Key numbers

openFDA snapshot last updated 2026-10-28, accessed 2026-12-30.
Machine-readable: [`results/tianeptine_counts.csv`](results/tianeptine_counts.csv).

| Query (stated exactly in Methods) | Count |
|---|---:|
| FAERS mention-level reports naming tianeptine, all countries | 818 |
| …of which occurrence country US | 76 |
| US suspect-drug reports, generic-name query, ever | 54 |
| …received in 2023 / received in 2024 | 0 / 0 |
| CAERS tianeptine-named reports, ever | 52 |
| NPDS poison-center cases, 2024 (FDA-cited, different definition) | ~350 |

- US suspect by received year: 2017:6, 2018:5, 2019:2, 2020:1,
  2021:26, 2022:5, 2023:0, 2024:0, 2025:7, 2026:2 (2026 partial;
  2025–26 may reflect stimulated reporting).
- 24 of the 26 reports received in 2021 arrived in March 2021 with
  homogeneous reactions — consistent with one series submission.
  Excluding 2021, the US suspect total is 28 ever. No trend claim is
  made across 2021.
- Broadening survives the zero: brand-only suspect queries
  (ZAZA/TIANAA/ZA ZA) bring the ever-total to 59 and active-substance
  search to 57 suspect; 2023 and 2024 remain 0 under every definition
  tried. US mention-level reports (not suspect-filtered) include
  2 received in 2023 — keep the word *suspect* attached to the zero.
- CAERS: tianeptine-named 52 ever, with reports in 2023 (10) and
  2024 (22) by creation date, plus NEPTUNE 4 and ZAZA 1 (overlaps not
  deduplicated). FAERS+CAERS in 2024 is therefore at most about 27
  reports vs ~350 NPDS cases — descriptive gap across differently
  defined systems, not a capture rate.
- Reporter type among the 54: other health professional 38,
  physician 9, consumer 6, missing 1. Brand mentions (mentions, not
  reports): STABLON 836, ZAZA 2. Occurrence country among 818:
  FR 76, US 76, EU 69, KR 62.

> **Do not quote this record as** incidence, causality, a capture
> ratio, or proof of total FDA invisibility. It is a query-bounded
> reporting-system count with CAERS routing shown.

## Claim

> In the openFDA snapshot updated 2026-10-28 (accessed 2026-12-30),
> FAERS held 54 US suspect-drug tianeptine reports ever under a
> generic-name query, 0 received in 2023 and 0 received in 2024;
> brand-broadened and active-substance queries also give 0 in
> 2023/2024. CAERS held 52 tianeptine-named reports ever including
> 22 created in 2024, so routing explains part of the FAERS gap.
> FDA cites ~350 NPDS poison-center cases in 2024 under a different
> case definition. No capture ratio is computed; reporting is not
> incidence or causality.

## Why it matters

For unapproved products, which FDA system a report lands in — and
under what name — determines whether safety signals are visible to
anyone querying one system by generic name. Brand-aware, cross-system
queries are the safeguard this record demonstrates.

## Methods

openFDA drug/event queries: mention-level
`patient.drug.medicinalproduct:TIANEPTINE`; US subset
`occurcountry:"US"`; suspect subset filtered at record level
(tianeptine-named drug with `drugcharacterization=1`), years by
`receivedate`, latest report version only. Brand queries for
STABLON/COAXIL/ZAZA/TIANAA/NEPTUNE/PEGASUS and active-substance
search as adversarial broadening. CAERS via openFDA food/event
`products.name_brand` queries, years by creation date. Person-level
deduplication is impossible in public openFDA (54 unique
safetyreportids; duplicate flag on 34). `code/reproduce.py` reruns
the queries and prints MATCH/DRIFT against the shipped snapshot
counts; live FAERS grows, so drift after 2026-10-28 is expected and
reported, not hidden.

## Caveats — read first

- Reporting ≠ incidence ≠ causality; no exposure denominator.
- NPDS, FAERS, and CAERS case definitions and date bases differ;
  no capture ratio.
- 2021 batch (26/54) likely one series; dedupe at person level
  impossible in public data.
- Brand-only reports without the generic name are missed by the
  headline query by construction; broadened counts given alongside.
- Snapshot-bound: counts are as of openFDA update 2026-10-28.

## Prior work

FDA consumer update: tianeptine not approved, NPDS cases 4 in 2013 to
about 350 in 2024, doses 1.3–250× prescription
(https://www.fda.gov/consumers/consumer-updates/tianeptine-products-linked-serious-harm-overdoses-death).
DEA proposed Schedule I placement in July 2026 (Federal Register
2026-13821, Docket DEA1596; no final rule found as of 2026-12-30).
Prior literature is case reports, systematic review, and NPDS series.
Novelty (search-bounded, 2026-12-30): searches for tianeptine FAERS
NPDS capture/brand-coding audits found no prior FAERS-vs-NPDS/CAERS
count audit of this form. Statement about those searches only.

## Pending gates

NPDS annual series pairing, CAERS brand-overlap dedupe, promotion
decision. Record remains Preliminary.

## Reproduce

`bash reproduce.sh` re-queries openFDA (drug/event + food/event)
with the exact filters above, prints counts and MATCH/DRIFT vs the
2026-10-28 snapshot, and `REPRODUCE_STATUS=FULL` for a completed run.
Drift is expected as FAERS updates; a 429 rate limit stops the run.

## How to cite

Patil, T. (2026). Few US tianeptine reports in FAERS under a
generic-name suspect query, with CAERS routing shown alongside.
Biology Research Records. Preliminary, not peer reviewed.
AI-assisted.
https://github.com/TanmayPatil-1/biology-research-records/tree/main/tianeptine-faers

## Data provenance and redistribution

Source: openFDA drug/event and food/event APIs (FAERS/CAERS public
data), snapshot updated 2026-10-28, accessed 2026-12-30. Aggregate
counts only; no report-level data redistributed.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. Independent
re-run, claims/novelty audit, accessibility pass, and adversarial
quote-mine were completed before publication (2026-12-30) and fixes
applied. Not peer reviewed.

## License

Code: MIT (`LICENSE-MIT`). Notes and aggregates: CC BY 4.0
(`LICENSE-CC-BY-4.0`). Source data remain under their providers' terms
and are not relicensed here; no participant-level source data are
redistributed in this record.

## Repository layout

- `README.md` — this record.
- `code/reproduce.py` — downloads public source data to scratch and
  recomputes every headline number.
- `reproduce.sh` — one-command reproduction.
- `requirements.txt` — pinned dependencies (or standard-library note).
- `results/` — aggregate summary tables shipped with the record.
- `data/README.txt` — source-data pointer; no raw data shipped.
- `CHANGELOG.md` — checks logged at publication.
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0`, `.gitignore`.
