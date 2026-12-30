# Limitations — read before citing

Status: Preliminary. Reporting-system framing only. The qualifiers below are
inseparable from every number in this package; do not cite a number without
them.

1. **No incidence, prevalence, risk, or safety claim — ever, from these data.**
   MAUDE is passive and manufacturer-dominated (99.6% of QBJ reports here are
   manufacturer reports), with under-reporting, stimulated/backlog reporting,
   follow-ups and duplicates, and **no exposed-device/user denominator**.
   FDA/openFDA states incidence/prevalence cannot be determined from this
   system alone (https://open.fda.gov/apis/device/event). Report counts must
   not be converted to rates, ranked across brands/manufacturers, or read as
   "more reports = more dangerous". Brand/manufacturer counts appear solely
   to measure name-string fragmentation.
2. **2026 is a partial, backfilled year.** The frozen snapshot
   (`meta.last_updated` 2026-12-09) contains January–November 2026 receipts
   only (December 2026 = 0), and 42.6% of 2026 receipts describe pre-2026
   events. The 99.5% → 32.3% capture collapse is a naming/backfill/
   partial-year artifact of the reporting system, not a device-risk trend.
   Do not present 2026 volume or capture as a time trend without that
   qualifier; re-pull after December 2026 receipts land before any
   year-over-year statement.
3. **Receipt date ≠ event date.** All years are `date_received`. Backlog/bulk
   submission (spiky 2026 monthly receipts: 23k–94k/month) moves reports
   across receipt years wholesale. Event-date analyses would inherit
   different, also large, artifacts (missing/lagged event dates).
4. **No deduplication.** Aggregate API counts cannot resolve
   duplicates/supplements/follow-ups (`type_of_report` tags overlap:
   349,668 reports carry both Initial and Followup tags). No deduped count
   is claimed; counts are "reports/device entries captured by a strategy",
   nothing more. Bulk-file linkage (`mdr_report_key`/`report_number`) is
   required for any deduped estimand.
5. **QBJ ≠ "all CGMs", and one generic string ≠ QBJ.** Adjacent codes
   (QLG/PQF/MDS/SAF/SBA/QHJ) carry CGM-like reports under different
   definitions (AID-use, adjunctive status, OTC, implantable). Pooling them
   needs a pre-registered code list; this record claims no pooled total.
   Conversely the exact generic name includes 3,837 non-QBJ reports (mostly
   OTC SAF), so generic search mixes device types while missing QBJ
   variants.
6. **Exact vs phrase search.** Results are for openFDA `.exact` matching.
   Token/phrase search behaves differently (78.3% QBJ capture, plus non-QBJ
   noise) and other interfaces (MAUDE web search, bulk files, third-party
   tools) may normalize case/punctuation differently. Capture percentages
   are properties of *this* query semantics on *this* snapshot, not universal
   constants. Whether the 2026 naming shift originates with filers or with
   openFDA ingestion/restatement cannot be fully separated from aggregate
   counts alone.
7. **Top-100 truncation.** Generic/brand/manufacturer distributions are
   top-100 exact strings. Generic top-100 ≈ full QBJ total (+1 entry);
   brand top-100 leaves ~1,748 entries in a long tail of further variants,
   so brand fragmentation is, if anything, understated.
8. **Snapshot drift.** openFDA updates continuously; live re-pulls will
   differ, especially for 2026. Frozen counts are tied to the 2026-12-09
   snapshot as queried 2026-12-30. `reproduce.sh` reports drift as a warning.
9. **Novelty is bounded.** Identity fragmentation in MAUDE generally is
   documented prior art (cardiovascular GUDID audit; PyMAUDE). The claim here
   is only the quantified CGM/QBJ capture-loss audit incl. the 2026 collapse,
   based on a bounded literature search (2026-12-30), not a systematic
   review. If code+harmonized-name retrieval was already standard in prior
   CGM MAUDE work, capture loss is a cautionary crosswalk rather than a
   discovery — that check is stated, not completed.
10. **AI programme, Preliminary.** Counts were produced and independently
    re-run by separate AI agents directed by Tanmay Patil (exact match, same
    snapshot); that is not peer review or external validation. Independent
    checking is welcomed before citation or policy use.
