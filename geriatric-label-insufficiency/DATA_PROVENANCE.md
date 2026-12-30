# Data provenance

Snapshot: 2026-12-29 (America/New_York), pulled same day.

## Sources
- **openFDA drug/drugsfda API** (`https://api.fda.gov/drug/drugsfda.json`) —
  Drugs@FDA approval records. Query: submissions with
  `submission_class_code` "TYPE 1" or "TYPE 1/4", original (ORIG),
  approved (AP); earliest such submission per application; approval
  years 1998–2025 kept (996 applications). Ingredient sets from product
  active ingredients; dedupe to earliest approval per exact ingredient
  set (984).
- **openFDA drug/label API** (`https://api.fda.gov/drug/label.json`) — FDA
  Structured Product Labels as distributed via DailyMed. Queried by
  `openfda.application_number` in batches; one label per application
  (latest `effective_time`, preferring labels carrying `geriatric_use`
  or dosage sections). Fields retained locally: `geriatric_use`,
  `indications_and_usage` (truncated to 2000 chars),
  `dosage_and_administration`, `use_in_specific_populations`,
  `contraindications`, warnings, plus openFDA metadata. 832/984
  applications matched a label. Full label text is not redistributed
  in this package (see `data/README.txt`).
- **Drugs@FDA initial labels** (`https://www.accessdata.fda.gov/drugsatfda_docs/label/<year>/<app>s000lbl.pdf`
  and variants `s001lbl.pdf`, `lbl.pdf`, approval year ±1) — initial
  approval label PDFs for the at-approval sample. 139/150 retrieved;
  geriatric section extracted with `pdftotext -layout` and a structural
  numbered-heading extractor (table-of-contents windows rejected; no
  outcome-based candidate scoring). PDFs (~144 MB) are not
  redistributed; per-drug source URLs and flags are in
  `results/table6_at_approval_rows.csv`.

## Regulatory background and prior work
- FDA draft guidance (2020), *Geriatric Information in Human
  Prescription Drug and Biological Product Labeling*, urging reporting
  in 65–74 / 75–84 / 85+ subgroups:
  https://www.fda.gov/regulatory-information/search-fda-guidance-documents/geriatric-information-human-prescription-drug-and-biological-product-labeling-guidance-industry
- Prior audit, 2002–2011 approvals (~2/3 knowledge gap, expert-rated
  metric): https://pmc.ncbi.nlm.nih.gov/articles/PMC3828932/
- Prior audit, NMEs approved 2016–May 2019: 32% (26/82) insufficient
  (trade press):
  https://www.appliedclinicaltrialsonline.com/view/are-new-medicines-being-developed-meet-needs-ever-ageing-population
- Elderly under-representation in initial approval documents to 2018:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC6422639/
- No post-2020-guidance update of this census was found in the
  2026-12-29 search; no priority claim is made regardless.

## Definitions
- **Insufficiency statement (classifier-positive):** geriatric-use
  section matches the `INS65` regex in `code/02_analyze.py`
  (did-not-include-sufficient / insufficient numbers / not studied /
  no geriatric experience, tied to ≥65/elderly/geriatric). 75-only
  insufficiency does not count.
- **Semantic positive (holdout adjudication):** section states evidence
  in ≥65/elderly/geriatric patients is insufficient/limited/absent,
  including not-studied, no/limited experience, too-few, and
  not-established phrasings; any-indication positive counts. See
  `PRESTATE.md`.
- **Mention 75 / 85:** the numeral appears anywhere in the geriatric
  section (word-boundary match).
- **Low geriatric relevance / high burden / therapeutic area:**
  keyword rules in `code/03_relevance.py`, applied to indication
  (≤2000 chars) and label self-description; excluded labels are listed
  in `results/table4_low_relevance_excluded.csv`.

## Redistribution note
No raw bulk label text or label PDFs are included. Derived per-drug
flags and aggregate tables are in `results/` under CC BY 4.0; source
data remain under FDA/openFDA terms.
