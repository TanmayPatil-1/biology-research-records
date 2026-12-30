# Data provenance — methyl-salicylate-burn-warning

Snapshot: hunt census, labels effective 2024–2026, original packager.
Numbers are carried into staging unchanged from the source package:
neither serious-burn nor heat language 122/332; serious-burn naming 13/332 whole-label, absent 318/332 (161 labelers,
top-labeler share 4.4% of absent set); heat prohibition 210/332;
salicylate allergy alert 70/332; 163 labelers; package NDC listed 332/332.
A warnings-field-only screen undercounts OTC documents; the whole-label
census governs and the screen figure is not quoted in this record.

## Sources

- openFDA drug/label endpoint; frame: OTC topical methyl salicylate,
  original packager, effective 2024–2026. Whole-label census including
  OTC Drug Facts fields (`user_safety_warnings`,
  `when_using_this_product`, warnings union).
- FDA Drug Safety Communication, 2012-09-13: serious burns from topical
  pain relievers containing menthol, methyl salicylate, or capsaicin
  (43 cases; severe mostly >3% menthol or >10% methyl salicylate).
  Tentative monograph does not require burn-warning language — absence
  is not noncompliance.
- Prior-art/context links from the source package:
  https://www.drugs.com/fda-consumer/topical-pain-relievers-may-cause-burns-227.html
  https://pmc.ncbi.nlm.nih.gov/articles/PMC8727320/

## Definitions

Unit: label document (SPL); documents ≠ products ≠ users. Headline =
serious-burn language anywhere in the whole label. Heat prohibition is a
conceded substitute that does not name the burn outcome and is never
pooled with or quoted as burn-warning coverage. Concentration stratum
(>10% methyl salicylate / >3% menthol) not yet computed — the headline
pools all concentrations. Listed NDC ≠ dispensing/sales.

## What is NOT redistributed

Raw SPL text, excerpts, and per-document absence lists are not in this
package. Committed data = aggregates only (`aggregates.csv`, `results/`).
Source data are FDA label documents via openFDA and are not relicensed here.

## Open verification (see README gates)

Concentration stratum, menthol/capsaicin companion frames, carton/DailyMed
relocation check (≥30), dedup by labeler/form, dermatology adjudication,
partition versus the benzoyl-peroxide record, independent rerun, and
claims audit remain owed before any Settled status.
