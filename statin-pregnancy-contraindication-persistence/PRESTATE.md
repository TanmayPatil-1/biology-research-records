# Prestate (definitions predeclared before the 2026-12-30 pulls)

Claims under test: 195/747 (26.1%) of single-ingredient statin label
documents list pregnancy in section 4 (Contraindications); residue is
mostly repackager inheritance; lovastatin immediate-release and
fluvastatin immediate-release templates never updated; no FDA deadline,
so pooled shares are never quoted as defiance.

Predeclared definitions:
- Census: openFDA drug/label single-ingredient documents, exact
  generic_name variants for the 7 statins in the FDA 2021 action;
  combinations separate; dedup by SPL set ID. Residue =
  pregnancy/pregnant in the contraindications field, cross-checked at
  document level. Updated = whole-label phrase "when pregnancy is
  recognized".
- Marketed (primary): label document has >=1 product NDC in the FDA NDC
  Directory finished-drug file with marketing start <= 2026-12-30, end
  date blank or > 2026-12-30, exclude flag != Y. Stricter variant adds
  listing certification through >= 2026-12-31. Orange Book variant:
  application has >=1 non-discontinued product. "Marketed" = currently
  listed for commercial distribution; listing is not dispensing volume
  and is not FDA-verified.
- Packager: primary structural classifier (declared original-packager
  source NDC differing from own product NDC = repackager/relabeler);
  name-marker proxy and labeler-vs-applicant as sensitivities.
- Formulation: NDC dosage-form name joined by product NDC, plus Orange
  Book form / reference-listed-drug status.

Flip thresholds declared in advance: the marketed-residue claim required
>=10 lovastatin residue documents or >=5 labelers currently listed
(actual: 55/55 documents, 19 labelers, 70/70 products); an updated
lovastatin template in >=10% of documents would have falsified the
formulation-orphaning mechanism (actual: 0/55 immediate-release).
