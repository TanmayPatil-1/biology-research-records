# Preliminary: Old zone-diameter susceptibility-methods text persists in 179 systemic antimicrobial labels eight years after FDA's 2018 STIC-removal deadline

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 30, 2026.
Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil);
responsibility for the work is Tanmay Patil's. No first/discovery/priority claim. Status does not transfer or inherit through citation, grouping, or linking.

## In plain language

Since 2017, FDA has kept antimicrobial susceptibility breakpoints
("susceptibility test interpretive criteria", STIC) on a website it can update,
instead of in drug labels. Holders of approved systemic antibacterial and
antifungal drugs had until **December 13, 2018** to remove the breakpoint
information, associated test methods and quality-control standards from
labeling and replace it with a reference to [FDA's STIC page](https://www.fda.gov/STIC)
(FD&C Act §511A, added by the 21st Century Cures Act; FDA guidance Dec 2017).

In the December 29, 2026 openFDA label snapshot, among human prescription
labels carrying either the STIC reference statement or the old
zone-diameter susceptibility-methods text (labels listing at least one systemic route — oral, intravenous, intramuscular, or subcutaneous; markers searched in Clinical Pharmacology section text only, so markers elsewhere would be missed; retained subset is strictly systemic-route-only), **179 of 2,664 labels (6.7%) still
carry the old zone-diameter methods text, and only 1 of those 179 also carries
the STIC reference statement.** These are not untouched old labels: 174/179
(97.2%) have an effective date in 2019 or later and 121/179 (67.6%) in 2024 or
later. 176/179 (98.3%) match a finished product in FDA's NDC Directory with no
marketing end date. 150/179 (83.8%) carry an original-packager NDC different
from their own product NDC — the repackager/relabeler pattern.

That does not prove any listed breakpoint value is wrong today, or that any
patient was harmed. It shows a specific, dated labeling-removal requirement
that an identifiable slice of current, marketed-product labels — concentrated
in repackagers — still carries material the 2018 labeling change was meant to remove, eight years after the deadline; whether each label's holder/repackager is itself in breach is a legal determination this audit does not make. Readers of most of these labels (163/179 with a 'table' word marker; rendered tables spot-checked, URLs in Method) see retained breakpoint material instead of the STIC reference; 16/179 show methods text without a table marker. Sensitivity: searching markers in any label field gives 184/2,810 = 6.5% (5 retained labels have tables in Microbiology fields), and 28 variant-wording STIC labels missed from the denominator would give 6.65%; ~80 further methods-heading labels without zone text suggest 179 is a floor. Sampled retained ciprofloxacin/levofloxacin values are pre-2019 breakpoints differing from current FDA-recognized STIC; no count of obsolete values is claimed.

## Key numbers (2026-12-29 openFDA snapshot)

| Measure | Count |
|---|---:|
| Rx labels with STIC reference statement (systemic routes) | 2,486 |
| Rx labels with "zone diameter" methods text (systemic routes) | 179 |
| Either marker (systemic routes) | 2,664 |
| Retained-methods share of either-marker labels | 179/2,664 = 6.7% |
| Retained labels also carrying STIC reference | 1/179 |
| Retained, effective date ≥2019 / ≥2024 | 174/179 (97.2%) / 121/179 (67.6%) |
| Retained matching finished NDC product, no marketing end date | 176/179 (98.3%) |
| Retained with original-packager NDC ≠ own product NDC | 150/179 (83.8%) |
| Retained whose text contains the word 'table' (substring marker, not verified table) / "mcg/mL" / "zone diameter (mm)" | 163 / 167 / 98 of 179 |
| Unique applications / generics / manufacturers among retained | 85 / 33 / 42 |

Top retained generics (label-text generic strings; within-generic shares are hand-derived on a mixed-route basis — retained systemic vs STIC-reference all-route — and not in `summary.json`): amoxicillin 29 (29/(198+29)=12.8%), amoxicillin-clavulanate 16, cefdinir 16 (16/(55+16)=22.5%), ciprofloxacin HCl 13 (13/(38+13)=25.5%; combining ciprofloxacin salt forms gives 18.6%), sulfamethoxazole-trimethoprim 13, cefadroxil 12.
Top retained manufacturers: Proficient Rx LP 56, NuCare Pharmaceuticals
35+11 (two name spellings), A-S Medication Solutions 7, Bryant Ranch Prepack 7.

All-route sensitivity: 183 zone-diameter labels / 2,676 either-marker = 6.8%
(the 4 extra are respiratory-inhalation tobramycin, excluded as non-systemic).

## Method

- Source: openFDA drug label API (snapshot `last_updated` 2026-12-29),
  `https://api.fda.gov/drug/label.json`; NDC Directory bulk file
  `https://download.open.fda.gov/drug/ndc/drug-ndc-0001-of-0001.json.zip`
  joined on SPL id for finished/marketing-end-date status.
- Denominator is marker-defined, stated plainly: human prescription labels
  whose Clinical Pharmacology text contains either the exact FDA-recommended
  STIC reference sentence ("For specific information regarding susceptibility
  test interpretive criteria…") or "zone diameter". It is **not** all systemic
  antimicrobial labels; labels with neither marker (mostly non-antibacterial
  Microbiology subsections — PPIs, antivirals — in a spot check) are excluded,
  so 6.7% is retained-vs-replaced among marker-carrying labels, not a
  population noncompliance rate. Any systemic antimicrobial label with
  neither marker would be an additional, uncounted gap.
- "Zone diameter" is a specific marker for the removed material: FDA guidance
  lists "information on susceptibility test interpretive criteria and
  associated test methods and quality control standards… generally under the
  headings Susceptibility Test Methods and Quality Control" as what to
  remove. Spot-checked rendered DailyMed labels confirm numeric S/I/R MIC and zone-diameter tables are present ([doxycycline](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=e7a69d4c-8a7f-4641-821d-acf5d7be3d52), [amoxicillin](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=59a546ed-84b7-a54a-e053-2991aa0a3a0d)). Numerator pull is capped at 200 records in code; reproduction would need pagination if zone labels exceed 200.
- Repackager proxy: `original_packager_product_ndc` present and different
  from the label's own product NDC. A proxy, not a legal determination.

## Limits — read before citing

- Marker-defined denominator (above); do not quote 6.7% as "6.7% of
  antimicrobial labels are noncompliant."
- openFDA text extraction can miss or misplace sections; counts are of
  Structured Product Labels in the snapshot, and one application/generic can
  contribute many repackager labels (85 applications behind 179 labels).
- NDC Directory listing (finished, no marketing end date) is a marketed
  proxy, not proof of current distribution or sales.
- No claim that any retained breakpoint value differs from current
  FDA-recognized STIC for that drug/organism — that value-by-value check is
  the obvious next step and was not done here. No patient-harm claim.
- Effective date is the SPL effective time, not proof the susceptibility
  section was reviewed on that date.

## Reproduce

```bash
bash reproduce.sh   # re-queries openFDA + NDC bulk; counts will drift as labels update
```

Outputs: `results/summary.json`, `results/zone_diameter_labels.csv` (183 rows, all routes; filter respiratory-inhalation for the 179 systemic headline; no raw label text redistributed). Python 3 standard library only, no installs. Shipped results snapshot 2026-12-29; re-runs drift as labels update.

## Prior work (bounded novelty)

In bounded searches on 2026-12-30 (web/PubMed/PMC queries on STIC label removal, retained breakpoint tables, and label-currency audits), we found no prior audit counting post-2018 retained STIC/breakpoint material in current SPLs. Adjacent prior art: [laboratory use of obsolete breakpoints](https://pmc.ncbi.nlm.nih.gov/articles/PMC10595059/); pre-STIC label-currency audits (GAO-12-218, 2012; [Duke 2013 generic safety-label consistency](https://pubmed.ncbi.nlm.nih.gov/23042584/)). No first/discovery/priority claim.

## Sources

- [FDA STIC page and 2018 deadline](https://www.fda.gov/drugs/development-resources/fda-recognized-antimicrobial-susceptibility-test-interpretive-criteria)
- [FDA guidance (Dec 2017)](https://www.fda.gov/files/drugs/published/Systemic-Antibacterial-and-Antifungal-Drugs---Susceptibility-Test-Interpretive-Criteria-Labeling-for-NDAs-and-ANDAs.pdf)
- [Antibacterial STIC table](https://www.fda.gov/drugs/development-resources/antibacterial-susceptibility-test-interpretive-criteria)
- [Breakpoint-update context](https://pmc.ncbi.nlm.nih.gov/articles/PMC10595059/)
- [openFDA label API](https://api.fda.gov/drug/label.json)

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil): candidate generation, code, and drafting were AI-assisted; numbers were computed from public FDA/openFDA data by the included code, with an independent fresh rerun byte-identical on 2026-12-30. Responsibility is Tanmay Patil's.

## License

Code MIT ([`LICENSE-MIT`](LICENSE-MIT)); written notes and derived per-label flags/aggregate results CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)); FDA/openFDA source content not relicensed, under its own terms.

## How to cite

Patil, T. (2026). *Old zone-diameter susceptibility-methods text persists in 179 systemic antimicrobial labels eight years after FDA's 2018 STIC-removal deadline* [Preliminary, not peer-reviewed; AI-assisted]. Biology Research Records (cite the commit you read; quote 179/2,664 = 6.7% only with the marker-defined denominator).
