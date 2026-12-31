# Changelog

[Back to record README](README.md) · [Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, not
peer-reviewed, not clinical guidance. Entries below record staging,
verification, and corrections only; no entry changes the status label,
and no promotion is logged. Dates are 2026-12-30 unless stated.

## 2026-12-30 — Staging package assembled and verified before publication

Package staged from the five-cell EUCAST/FDA discordant-band count:
*E. coli*/amikacin MIC 8, 1,134/28,531 (3.97%); *E. coli*/gentamicin
MIC 4, 799/78,136 (1.02%); *E. coli*/piperacillin-tazobactam MIC 16/4,
1,224/51,559 (2.37%); *K. pneumoniae*/piperacillin-tazobactam MIC 16/4,
1,046/21,147 (4.95%); *P. aeruginosa*/cefiderocol MIC 2, 26/2,679
(0.97%). Shares are of observations in collated EUCAST MIC histograms,
not US clinical isolate shares, resistance rates, or treatment effects.
Record remains **Preliminary**, not Settled: five post-hoc illustrative
cells, no all-combinations denominator, collated-histogram denominators,
and deliberate breakpoint differences.

Verification before publication: bin counts re-read bin-for-bin against
the live EUCAST MIC distribution pages (source pages dated 2026-12-31;
retrieved 2026-12-30 EST, re-verified 2026-12-31 UTC); breakpoint values
checked against EUCAST Clinical Breakpoint Tables v16.1 (valid from
2026-06-24) and the FDA STIC pages; arithmetic independently recomputed;
claims, novelty/prior-art, accessibility, and falsification audits
completed and their corrections incorporated below.

## 2026-12-30 — Corrections applied before staging

- **Current versions cited:** EUCAST v16.1 and FDA-recognized CLSI M100
  36th edition (2026) replace earlier-version citations; all five
  breakpoint values checked unchanged. FDA aminoglycoside recognition
  dated as of 2025-10-22 (rationale page published 2025-10-23).
- **Amikacin category qualified:** EUCAST systemic breakpoint is
  bracketed/ECOFF-based, so MIC 8 is wild-type (susceptible for
  urinary-origin infections), not an unqualified systemic S; the FDA
  aminoglycoside intermediate urine-concentration designation is stated.
- **ATU in the table:** piperacillin-tazobactam MIC 16 is EUCAST ATU 16
  in both piperacillin-tazobactam cells; cefiderocol has no MIC ATU.
- **FDA intermediate distinguished** from EUCAST "susceptible, increased
  exposure" next to the numbers.
- **"Observations," not "isolates,"** throughout: denominators are
  aggregated unweighted sums of source distributions with no cross-source
  deduplication.
- **Selection relabelled honestly:** five post-hoc illustrative cells,
  not an exhaustive or rule-complete set; other discordant combinations
  exist and are named in Methods. No pooled figure is published.
- **Wilson 95% intervals added** as a descriptive precision guide, with
  the small cefiderocol numerator (26/2,679) flagged.
- **Prior work fully cited,** including the cefiderocol pair already
  quantified in SIDERO-WT clinical isolates and the aggregate
  piperacillin-tazobactam MIC-16 share implied by earlier US data; the
  no-prior-quantification statement is bounded to a dated search and to
  species-split EUCAST-histogram shares.
- **Reproduction hardened:** the script checks that every numerator
  equals its discordant-MIC bin as well as that bins sum to denominators,
  labels the MIC bins, and prints no pooled figure.
