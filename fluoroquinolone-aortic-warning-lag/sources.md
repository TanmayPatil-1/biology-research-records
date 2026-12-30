# Sources

Status: Preliminary, AI-assisted, not peer-reviewed. Census date
2026-12-30; openFDA vintage (last updated) 2026-12-29.

## Anchor / requirement

- FDA Drug Safety Communication, 2018-12-20: fluoroquinolones
  administered orally or intravenously may increase the risk of aortic
  aneurysm rupture or dissection; FDA requiring inclusion of the new
  risks in prescribing information and the patient Medication Guide for
  all fluoroquinolones. Summary:
  https://pharmacyservices.utah.edu/alerts/2018/12/fluoroquinolones-can-increase-risk-of-aortic-ruptures-or-tears
- FDA safety labeling change (SrLC) record, Cipro (NDA020780) SUPPL-46,
  2019-05-03, adding Warnings §5.9 "Risk of Aortic Aneurysm and
  Dissection":
  https://www.accessdata.fda.gov/scripts/cder/safetylabelingchanges/index.cfm?event=searchdetail.page&DrugNameID=351
- FDA SrLC record, moxifloxacin hydrochloride injection (NDA205572)
  SUPPL-6, 2019-05-03, adding Warnings §5.9:
  https://www.accessdata.fda.gov/scripts/cder/safetylabelingchanges/index.cfm?event=searchdetail.page&DrugNameID=343

## Data (public; aggregates only are stored in this package)

- openFDA drug label API — https://open.fda.gov/apis/drug/label/
  (endpoint https://api.fda.gov/drug/label.json; vintage last_updated
  2026-12-29). Substance frame: ciprofloxacin, levofloxacin,
  moxifloxacin, ofloxacin, gemifloxacin, delafloxacin; systemic routes
  (oral/intravenous) only.
- DailyMed SPL XML (National Library of Medicine) —
  https://dailymed.nlm.nih.gov/ (services v2,
  `/dailymed/services/v2/spls/{set_id}.xml`), used for the full-text
  rescue check on the latest absent document of each residue line
  (ANDA208682, ANDA076126, NDA205572 Hp Halden Pharma document):
  "aortic" / "aneurysm" / "dissection" counts 0/0/0 in each; 0/3 lines
  rescued.

## Residue listing status (listed ≠ shipped)

Active finished-product listings with no marketing-end date for both
all-absent applications (ANDA076126 18/18 products, 7 listing records
expiring 2026-12-31; ANDA208682 3/3, expiring 2027-12-31), checked in
openFDA NDC data. A listing is not proof of shipment or dispensing;
market share and dispensing volume are unknown. Drugs@FDA also lists
both ANDAs' products with prescription marketing status.

- ANDA076126 ciprofloxacin, Carlsbad Technology:
  https://ndclist.com/ndc/61442-224
- ANDA208682 moxifloxacin hydrochloride tablets, Novadoz:
  https://ndclist.com/ndc/72205-001

## Novelty check

No prior SPL-harmonization census of this warning was found; prior
literature addresses prescribing impact and toxicity review:

- Duke et al. 2013, consistency of safety labeling of bioequivalent
  medications (method/phenomenon prior art, not this warning):
  https://pubmed.ncbi.nlm.nih.gov/23042584/
- BMJ Open Quality 2024, impact of the FDA aortic warning on
  fluoroquinolone prescribing: https://bmjopenquality.bmj.com/content/13/3/e002925
- Expert Opinion on Drug Safety, review of fluoroquinolone
  neuropsychiatric/aortic reports:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC9830651/

No first, discovery, or priority claim is made.
