# PLLR dedupe — pre-stated definitions & kill criterion (2026-12-29, before pulls)

## Definitions
- **Snapshot date:** 2026-12-29.
- **Numerator label:** openFDA drug/label doc, `openfda.product_type="HUMAN PRESCRIPTION DRUG"`,
  `effective_time` in [2024-01-01, 2026-12-29], phrase "Pregnancy Category" in the
  `pregnancy` OR `use_in_specific_populations` field (stricter than an anywhere-in-document rule).
- **Marketed product:** openFDA drug/ndc (FDA NDC Directory) record, Rx, `finished=true`,
  `marketing_start_date <= 2026-12-29`, `marketing_end_date` absent or > 2026-12-29,
  `listing_expiration_date >= 2026-12-29`. Directory presence = listed as marketed;
  it does not prove units sold.
- **Non-repackager:** NDC record `openfda.is_original_packager=true`. Cross-check vs label
  `openfda.original_packager_product_ndc` presence (repackaged marker) on matched set_ids.
- **Join:** label `set_id` = NDC `openfda.spl_set_id`. A product counts in numerator if its
  linked SPL is a numerator label.
- **Dedupe levels:** product_ndc; (generic_name, labeler_name); generic_name (normalized
  upper/strip); sensitivity: active-ingredient name set.
- **Denominator:** all marketed non-repackager Rx products/generics in NDC pull (any label
  effective date). Numerator-eff≥2024 / denominator-all is therefore a conservative floor
  share, labelled as such. Secondary doc-level rate uses label counts eff≥2024 split by
  repackager marker.

## Kill criterion (any one kills the headline claim)
1. < 100 unique generics with ≥1 marketed non-repackager numerator product, OR
2. numerator generics < 2% of denominator generics, OR
3. < 500 numerator products, OR
4. spot-check of 20 sampled numerator labels: < 18/20 show an actual letter assignment
   (Category A/B/C/D/X) in pregnancy context (vs historical/meta mention), OR
5. > 50% of numerator generics reachable only via unapproved/other marketing categories
   (then claim must be relabelled, not headlined as approved-drug persistence).

Claim discipline: no "first"; inconsistency/persistence ≠ fraud or proven noncompliance
(some labels may have exemptions, pending supplements, or SPL listing artifacts).
