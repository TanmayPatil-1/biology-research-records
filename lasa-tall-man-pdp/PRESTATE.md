# PRESTATE — Worker 4/7 TEAM HUNT-A5, LASA / tall-man lettering (written before any openFDA count)

No publish/contact/spend. Held material untouched.
Inseparable qualifiers: **label documents ≠ drugs/products; absence of tall-man
lettering (TML) in SPL text ≠ regulatory error, noncompliance, or absence on
carton/container labels** (SPL = content of labeling = prescribing information +
patient labeling; carton/immediate-container labels are explicitly not in SPL).

## Primary sources established before counting
- FDA Name Differentiation Project (2001–): FDA "will request the manufacturer
  **voluntarily** revise their labels and labeling to use TML" for listed
  **established names**; list = 23 rows / 43 distinct established names
  (2 singletons: hydromorphone, mitoxantrone; methylprednisolone/
  methyltestosterone in 2 rows). No CFR mandate; no surface specified beyond
  "labels and labeling".
  https://www.fda.gov/drugs/medication-errors-related-cder-regulated-drug-products/fda-name-differentiation-project
- FDA guidance *Safety Considerations for Container Labels and Carton Labeling
  Design* (May 2022), §IV.B: TML discussed as "Tall man lettering **on approved
  container labels and carton labeling**" — the named expected surface is
  carton/container, which SPL does not carry.
  https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/FDA/Safety-Considerations-for-Container-Labels-and-Carton-Labeling-Design.pdf
- FDA SPL guidance: "Content of labeling refers to all text, tables, and figures
  associated with prescribing information. **It does not include carton and
  immediate container labels**"; container/carton labels "should not be submitted
  … using the SPL standard."
  https://akaprod-www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/FDA/Indexing-Structured-Product-Labeling.pdf
  https://www.fda.gov/media/77810/download
- ISMP list (2023): Table 1 = FDA list; Table 2 = ISMP-only additions, "**not an
  official list approved by FDA** … intended for voluntary use by healthcare
  practitioners, drug information vendors, and medication technology vendors.
  Any product label changes by manufacturers require FDA approval."
  → ISMP-only names carry **no manufacturer-label expectation**; they cannot be
  a headline denominator. Contrast stratum only, if time permits.
  https://online.ecri.org/hubfs/ISMP/Resources/ISMP_Look-Alike_Tallman_Letters.pdf

## Question that can legitimately be asked of SPL
Not compliance. Only a descriptive surface census: *when the established name
appears in SPL prescribing-information text, how often is it rendered in FDA
TML form vs plain/Title/ALL-CAPS?* This survives only if SPL is demonstrably a
surface where TML sometimes appears (presence materially >0); near-total
absence proves SPL is simply not the TML surface and the "absence" is
structural/definition-manufactured.

## Denominator
openFDA drug/label, `openfda.product_type:"HUMAN PRESCRIPTION DRUG"`,
`openfda.is_original_packager:true` (repackagers excluded),
`effective_time:[20240101 TO 20261230]`, per FDA-listed established name:
`openfda.substance_name:"<name>"` (salt forms included as substance tokens).
Unit = label document (set_id); a document matching 2 listed names counts in
both name strata and once in the pooled denominator, flagged.
Strata: single-substance vs combination (substance_name count >1 or generic
name contains a second active); brand product (brand_name token ≠ listed name)
vs generic product (brand_name ≈ listed name); effective year 2024/2025/2026
(note: effective_time = SPL version date, all postdate TML requests → no
pre/post contrast; era is descriptive only).
Stub screen: no `indications_and_usage` field → stub, excluded from genuine
residue, reported separately. Discontinued names (acetohexamide, tolazamide,
tolbutamide, chlorpropamide, sulfisoxazole…) expected denominator ≈0, reported.

## Presence tiers (case-SENSITIVE; whole-label relocation built in)
Scan every list-valued SPL text field (all sections incl. patient info,
medguide, spl_product_data_elements). `openfda.*` harmonized fields
(brand_name/generic_name/substance_name) are NOT a TML surface (harmonized,
expected ALL-CAPS) — case there recorded only as a parser check.
- T1 exact: FDA recommended TML form as a whole token (e.g. `HYDROmorphone`,
  `predniSONE`, `rOPINIRole`), anywhere in SPL text.
- T2 variant: name token (case-insensitive match) that is neither all-lower,
  all-upper, nor Titlecase, with ≥2 uppercase letters (non-FDA mixed-case
  rendering).
- Absent: name token occurs in SPL text but never T1/T2. Sub-flag caps-only
  (every occurrence ALL-CAPS — headings/titles erase differentiation equally)
  vs plain/Title occurrences present.
- Name-absent: listed name never occurs as token in SPL text (denominator
  integrity flag; e.g. substance present but text uses brand only) — excluded
  from genuine absence, reported.
Relocation: T1/T2 in ANY section = present (no section is privileged; the
proprietary/established-name title block is not a separate openFDA field, so
spl_product_data_elements presence reported as its own sub-flag).

## Controls
- Case-preservation (parser validity): mixed-case tokens must exist somewhere
  in fetched SPL text (e.g. brand-name tokens with internal capitals, units,
  acronyms in mixed context); if SPL text were case-normalized by openFDA,
  T1/T2 = 0 structurally → KILL. Also record case of openfda.generic_name.
- Specificity: 3 non-listed established names (metformin, lisinopril,
  atorvastatin), same universe, first 100 docs each: T2-style mixed-case rate
  must be ≪ denominator T1+T2 rate; comparable → T2 is typographic noise.
- Hand-validation ≥90%: read name-token contexts for all T1/T2-present docs if
  ≤30 else random 30 (seed 20261230), plus random 30 absent docs; classify
  genuine / artifact (e.g. TML form referring to the *confused-with* drug in a
  warning, name token is a different word, stub).
- Concentration: per-name table; substance denominator + max share of residue.

## Kill criteria (pre-stated)
- K0 (framing, already triggered by primary sources): any compliance /
  regulatory-error / "manufacturers ignore FDA" framing is KILLED regardless of
  counts — voluntary request + carton/container surface + SPL excludes that
  surface. Only the descriptive SPL-surface census may proceed.
- K1: pooled denominator <100 docs or <10 listed names with ≥1 doc → KILL standalone.
- K2 (symmetric — too much absence kills): T1+T2 presence <1% of denominator
  (absence >99%) → SPL is not a TML surface; absence is structural → KILL.
  Presence 1–<5% → WOUNDED taxonomy only. Presence ≥5% required to SURVIVE.
- K3: absence residue <10 docs or <5 names → KILL (null census).
- K4: >10% of hand-validated sample = artifacts, or specificity control
  comparable, or case-preservation unproven → parser invalid, KILL.
- K5: >80% of absence residue from one listed name → anecdote, KILL standalone.
- K6: generic-substitute collapse analog — if >85% of absence residue is
  brand products where a proprietary name (not the established name) is the
  product identity on the surface, or caps-only rendering, the residue is
  explained by surface convention → WOUNDED at best, no headline absence rate.
- SURVIVE (descriptive census only, Preliminary-ready) requires: presence
  5–95%, absence ≥10 docs AND ≥5 names, K1/K3/K4/K5 pass, K6 not triggered,
  hand-validation ≥90%. Anything else = WOUNDED or KILL per above.
- ISMP-only names: never headline (no manufacturer expectation); contrast only.

## Amendment 1 (after first scan's field distribution, before PDP-stratified counts; kill criteria unchanged)
First scan: presence 313/570, and 637/775 sampled present contexts sit in
`package_label_principal_display_panel` — SPL carries a Principal Display
Panel section transcribing carton/container PDP text, even though carton/
container label documents are not submitted in SPL. K0 framing kill stands
(voluntary; PDP transcription completeness unknown; absence ≠ error), but the
surface question is sharper than prestated: PDP is (part of) the expected
surface, transcribed. Conservative repair, direction = shrink residue:
primary genuine-absence residue = docs WITH a PDP field where the listed name
occurs in PDP text but no T1/T2 anywhere in the label. Report also: PDP-field
coverage, name-in-PDP coverage, TML in PDP vs PI-body vs SPDE, and absence
among PDP-covered docs. Denominator undercapture check: substance_name vs
generic_name API totals per name. ISMP-only contrast stratum (10 names verified
in ISMP Table 2 / literature table, absent from FDA list): ceFAZolin,
clonazePAM, ALPRAZolam, amLODIPine, ARIPiprazole, DOCEtaxel, PACLitaxel,
valACYclovir, valGANciclovir, oxyCODONE — descriptive only, never headline.
