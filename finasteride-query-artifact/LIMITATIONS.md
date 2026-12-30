# Limitations — read before citing

- **Reporting-system quantities only.** Every number is a count of FAERS
  reports retrieved/classified a particular way. FAERS is passive,
  voluntary/manufacturer reporting with no exposed-user denominator.
  Nothing here is incidence, risk, prevalence, persistence rate, or
  evidence that topical finasteride caused any event. Suspect
  characterization is a reporter's attribution, not causation.
- **Record-filtered ≠ verified topical use.** Same-entry suspect+topical
  coding can still be route miscoding (the clean screen and fingerprint
  dedup exist because of this), combination products, or non-US licensed
  topical products rather than US compounded ones. Filtered counts are a
  floor with contamination, not a census.
- **Sensitivity bound.** The finasteride substring on `medicinalproduct`
  misses brand-name-only compounded products that never write
  "finasteride", and route-missing true cases are unrecoverable from
  public openFDA. The public data cannot exactly reproduce FDA's
  adjudicated 32 (adjudication criteria, event- vs received-date,
  brand-only and route-missing reports are invisible); 28 US-primary-source
  suspect-topical reports vs FDA's 32 is reconciliation, not recovery.
- **Do not mix universes.** 749 (global mention-level) vs 61 (global
  same-entry suspect+topical) is the query-precision contrast (12.3×).
  749 vs FDA's 32 (23.4×) compares a global naive query to adjudicated US
  compounded cases and must not be quoted as an overstatement factor.
- **Duplicates.** Multi-manufacturer submissions of one case inflate
  report counts, especially 2026. Fingerprint dedup is approximate:
  it can false-merge distinct patients with identical age/sex/reaction
  set, and false-split one case whose reaction set was coded differently
  by different senders. Quote fingerprint-unique alongside raw reports.
- **Partial year and snapshot drift.** 2026 = January–September receipts
  in the 2026-10-28 snapshot. Later openFDA updates will change 2026
  totals (and can revise earlier years). Received date ≠ event date;
  batch submissions cluster on receipt dates.
- **Country fields.** `primarysourcecountry` is the primary source's
  country, not necessarily where the event occurred; `occurcountry` is
  mostly missing. Neither supports US-vs-elsewhere risk comparisons.
- **Event composition is not a signal.** Reaction-term counts (including
  completed suicide) are reporting composition, duplicate-inflated, and
  must never be quoted as case counts or safety signals. Topical-vs-oral
  FAERS safety has prior published work (Gupta et al. 2026); this record
  claims no safety finding in either direction.
- **Novelty is search-bounded.** No record-level openFDA query-precision
  audit / FDA-32 reconciliation / post-alert duplicate decomposition for
  compounded topical finasteride was found in 2025–2026 searches run
  2026-12-30. That is a bounded statement, not a "first" claim.
- **AI programme.** Produced by Muse AI agents directed by Tanmay Patil;
  the "independent" re-run is a separate agent with separately written
  code on the same snapshot, not peer review. Status: Preliminary.
