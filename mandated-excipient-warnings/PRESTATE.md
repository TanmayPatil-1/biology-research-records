# PRESTATE — Worker 4/7 TEAM HUNT-A4 (written before any openFDA count for top 2)

Lane: excipient/allergen + administration-error label language. No publish/outreach/spend.
Qualifiers inseparable in every claim: **label documents ≠ drugs/products; absence of
language in checked SPL sections ≠ proof of regulatory error** (carton/container labeling,
relocation to sections outside the checked set, and stub SPLs can all manufacture absence).

## Top 2 (chosen on mandate strength, not on expected residue)

1. **SULFITE-WARN** — 21 CFR 201.22: any Rx drug with sulfite added as inactive
   ingredient, regardless of amount, must bear the allergic-type-reaction warning in
   Warnings (epinephrine-for-allergic-emergency variant wording also counts present).
2. **TARTRAZINE-WARN** — 21 CFR 201.20(b)/74.1705(c)(3): Rx drugs containing
   FD&C Yellow No. 5 (tartrazine) administered orally/nasally/vaginally/rectally or
   for use in area of eye must bear allergic-type-reaction warning in Precautions.
   The mere declaration "contains FD&C Yellow No. 5 (tartrazine) as a color additive"
   is NOT the warning.

## Denominator (both)
openFDA drug/label, `openfda.product_type:"HUMAN PRESCRIPTION DRUG"`,
`openfda.is_original_packager:true`, `effective_time:[20240101 TO 20261230]`,
excipient named in `inactive_ingredient` field. Exclude docs where the excipient
species is itself an active substance_name. Tartrazine additionally restricted to
in-scope routes (ORAL/NASAL/VAGINAL/RECTAL/OPHTHALMIC); out-of-scope routes counted
separately as a scope control. Unit = label document; substance-set counts reported
alongside (documents ≠ drugs).

## Presence tiers
- Tier 1 (expanded): excipient stem (sulfit- / tartrazine|yellow no. 5) anywhere in
  warnings / warnings_and_cautions / precautions / boxed_warning fields.
- Tier 2 (strict mandated semantics): excipient stem within 400 chars of
  allergic|asthma|hypersensitiv|sensitiv in those fields.
- Relocation check on absence residue: excipient+allergy language in ANY other
  section (patient info, medguide, description, etc.) = relocated, not absent.
- Stub check: no indications_and_usage field = stub SPL, excluded from genuine residue.

## Controls
- Positive: epinephrine-injection sulfite docs (mandated variant wording) — Tier-2
  recovery must be ≥90% or parser is invalid.
- Specificity: sulfite-allergy Tier-2 language rate in Rx original-packager ≥2024
  docs WITHOUT sulfite in inactive_ingredient (sampled count via API total) should
  be ≪ denominator rate; if comparable, denominator definition is broken.
- Hand-validation: every genuine-residue doc if ≤30, else random 30 (seed fixed),
  read full section inventory + excipient context; classify genuine / relocated /
  stub / out-of-scope / ingredient false-positive (e.g. "does not contain").

## Kill criteria (pre-stated, both angles)
- K1: denominator <100 docs or <10 substance-sets → KILL standalone.
- K2: genuine absence (post relocation+stub exclusion) <2% AND (<10 docs or
  <3 substance-sets) → KILL (null compliance census; report as killed, not a finding).
- K3: >50% of hand-validated absence sample = artifacts → KILL headline.
- K4: positive-control Tier-2 recovery <90% → parser invalid, KILL/repair before claim.
- K5: >80% of genuine residue in one substance-set → anecdote, KILL standalone.
- SURVIVE (Preliminary-ready) requires: genuine absence ≥3% AND ≥10 docs AND
  ≥5 substance-sets AND K3/K4 pass. Between K2 and SURVIVE = WOUNDED lead only.

## Amendment 1 (before any valid count; first run was denominator-broken)
`inactive_ingredient` is ~empty in openFDA (sulfite 0 docs; tartrazine 7) — that run
is discarded as a parser failure, not a null. Denominator rebuilt from composition
fields: excipient named in `description` (§11) OR `spl_product_data_elements` OR
`inactive_ingredient`. Composition fields excluded from relocation check. All kill
criteria, tiers, controls unchanged.

## Amendment 2 (hand-validation-driven repair, kill criteria unchanged)
Hand-reading all 15 sulfite genuine-absence docs: 5 tobramycin = "contains no
preservative or sodium bisulfite" negation false-positives; 4 Obagi kits = sulfite
in cosmetic/SPF kit components, no route. Repair: (a) denominator-wide negation
filter (doc excluded if every composition mention is negated: no/not/does-not-
contain/free within 60 chars before stem); (b) sensitivity excluding route-missing
docs. Tartrazine genuine 17/17 composition-confirmed on hand read.
