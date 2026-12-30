# PRESTATE — Worker 1 full census, cephalosporin "10%" cross-hypersensitivity
Written 2026-12-30 before fetching label text for classification. Denominator
audit counts (substance/generic name tallies only, no warning text read) were
run first to size the universe; A8 screen numbers were already known.

## Ingredient enumeration (source, not memory)
NLM RxClass, DailyMed EPC class "Cephalosporin Antibacterial"
(classId N0000175488, the nui carried in openFDA records):
https://rxnav.nlm.nih.gov/REST/rxclass/classMembers.json?classId=N0000175488&relaSource=DAILYMED
22 ingredients: cefaclor, cefadroxil, cefazolin, cefdinir, cefditoren,
cefepime, cefiderocol, cefixime, cefotaxime, cefotetan, cefoxitin,
cefpodoxime, cefprozil, ceftaroline, ceftazidime, ceftibuten, ceftizoxime,
ceftobiprole, ceftolozane, ceftriaxone, cefuroxime, cephalexin
(salt/anhydrous forms normalized to parent).
Completeness audit: every openFDA substance_name / generic_name beginning
CEF or CEPH in the universe must map to one of the 22 or be reported as
unmapped. Loracarbef (carbacephem, not in EPC class) checked separately.

## Universe (primary)
openFDA drug/label, snapshot 2026-12-30 (API last_updated recorded):
- openfda.product_type = "HUMAN PRESCRIPTION DRUG"
- effective_time in [20240101, 20261230] (floor consistent with prior
  label records in this repo; effective_time = SPL submission date)
- (openfda.substance_name:CEF* OR :CEPH*) UNION (openfda.generic_name:CEF*
  OR :CEPH*), deduplicated by document id; each doc mapped to canonical
  ingredient(s) via normalized substance_name (fallback generic_name).
- Stub screen: doc with no warnings / warnings_and_cautions /
  contraindications field AND <3000 chars total narrative text = stub,
  excluded from primary, counted and reported; sensitivity includes stubs.
Strata (all reported): original-packager (openfda.is_original_packager)
vs repackager/other; route; generation (conventional assignment, table in
code; cefiderocol/ceftobiprole/ceftaroline/ceftolozane = 5th/other);
brand-originator (NDA/BLA application) vs generic (ANDA) proxy.
Sensitivities: (i) no effective-date floor, count-query replication of A8
generic_name screen; (ii) stubs included; (iii) dedup unit
(ingredient x manufacturer); (iv) spl_product_data_elements included in
whole-label text.

## Classification (whole label = all narrative text fields except openfda
metadata, id/set_id/version/effective_time, spl_product_data_elements)
Mutually exclusive, in order:
1. numeric_10: a "10%" figure (incl. "up to 10%", "approximately/about
   10%", ranges ending at 10%, bare "10%", "ten percent") within 300 chars
   of penicillin / cross-hypersensitivity / cross-reactivity /
   hypersensitivity-allergy context. Subtypes recorded.
2. numeric_other: a different % figure in that context, no 10% figure.
3. warning_no_number: penicillin mentioned with hypersensitivity /
   allergy / allergic / cross-reactivity / caution / contraindication
   context, no numeric figure in context.
4. no_mention: none of the above.
Also recorded separately: "up to 10%" anywhere in label; "10%" anywhere;
section(s) carrying the figure (contraindications / warnings /
warnings_and_cautions / precautions / adverse_reactions / other).
Hand-validation: all numeric_other and no_mention docs, all hits in
ingredients with <50% hit rate, and a random sample (>=30) of numeric_10
docs in high-prevalence ingredients; snippets inspected, precision stated.

## Headlines (co-primary, docs != drugs)
- Ingredient level: of ingredients with >=1 doc in universe, how many have
  >=50% / 100% / 0% of docs carrying the 10% figure.
- Document level: pooled share, always with denominator and the
  cephalexin share of the denominator stated.
Barred: any pooled % without ingredient split; "X% of cephalosporins"
for a document share; implying absence of the number = absence of allergy
caution; implying presence = noncompliance/error by a named labeler
without hand-read.


## Amendments and audit gates applied before publication (coordinator, 2026-12-30)
Classifier amendments v1->v2 are documented in README Methods (allergy-specific
context; OCR-tolerant matching; stub rule). Independent rerun reproduced the
prior screening counts (cefazolin denominator corrected 6/6 -> 32/32 all-time
generic-name; 21/21 in-window ingredient-level). Hand validation: 36/36 sampled
positives correct (precision 100%, Wilson 95% CI 90.4-100%), 0/36 false
negatives in sample. Attacker gate: publish only if original-packager
dissimilar/unique-R1 share >=90% — observed 54/56 = 96.4%. Headline split by
R1 side-chain similarity; unqualified "debunked" barred for identical-R1
aminocephalosporins.
