# Data provenance — lactose-galactose-warning

Snapshot: 2026-12-30 census pull; openFDA meta.last_updated
2026-12-29 (confirmed at census and independent re-run).

## Sources
- openFDA drug/label endpoint; frame and lexicon frozen in
  PRESTATE.md; exact definitions in code/02_analyze.py
  (authoritative).
- DailyMed spot-check: 12 warning-absent documents retrieved via
  DailyMed public API, galactose 0/12. Carton images beyond SPL
  text not checked.
- European anchor (primary): EMA excipients-labelling page
  https://www.ema.europa.eu/en/human-regulatory-overview/marketing-authorisation/product-information-requirements/excipients-labelling
  and annex lactose row (EMA/CHMP/302620/2017 Rev. 2)
  https://www.ema.europa.eu/en/documents/scientific-guideline/annex-european-commission-guideline-excipients-labelling-package-leaflet-medicinal-products-human-use-sante-2017-11668-revision-2_en.pdf
  Leaflet zero-threshold sugar-intolerance sentence and SmPC-proposal
  should-not-take sentence (total lactase deficiency, not Lapp) are
  distinct texts; annex amount row is at 5 g/dose only. Draft
  zero-threshold amount text EMA/CHMP/186428/2016 remains draft:
  https://www.ema.europa.eu/en/scientific-guidelines/lactose
- US mandate search (search-bounded 2026-12-30): specific-ingredient
  rules are tartrazine/phenylalanine/sulfites (21 CFR 201.20-201.22);
  no lactose/galactose analogue found. Narrow exception: OTC
  antacid monograph M001 >5 g/day lactose milk-allergy statement.
- Prior subset work: JAAD Reviews 2026
  https://www.jaadreviews.org/article/S2950-1989(26)00052-8/fulltext ;
  J Am Pharm Assoc 2025 https://pubmed.ncbi.nlm.nih.gov/40645451/ ;
  Cureus 2026 declared-inactive-ingredients census
  https://www.cureus.com/articles/521072-declared-inactive-ingredients-in-us-oral-drug-listings-a-reproducible-census-of-prevalence-labeling-coverage-and-within-name-variation.pdf

## Exclusion cascade (census)
Rx oral original-packager lactose-in-description documents 2,880
pre-exclusion → 16 lactulose-active excluded (all warning-present)
→ denominator 2,864. Naive warning numerator 54/2,880; headline
38/2,864 (1.3%). OTC denominator 2,063 via inactive-ingredient
field (oral sensitivity 2,003). All-packager Rx lactulose-excluded
62/10,306 (0.6%); repackager/non-original 24/7,442 (0.3%).

## Definitions
Headline numerator: "galactose" in warnings, contraindications or
precautions (EMA-exact phrases identical count). Relocation rung:
whole label excl. composition fields, incl. patient Medication
Guide / package-insert fields; patient sections and principal
display panel reported separately. Amount: strict syntactic
number-plus-unit attachment to lactose, hand-adjudicated
(18/2,864; classifier 23/2,864 upper bound; screen phrase search
37/2,864 was an artifact, never quote). Dedup units: document;
generic × manufacturer × form-set; generic; substance set.

## What is NOT redistributed
Raw SPL text, excerpts, per-document absence lists — scratch only,
outside the package. Committed data = aggregates in results/ only.
