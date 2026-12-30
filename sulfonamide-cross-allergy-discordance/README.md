
# Non-antibiotic sulfonamide cross-allergy warnings in US label documents: persistence and within-class discordance (Preliminary)

**Status: Preliminary** — research record / working analysis, 2026-12-30.
Not peer-reviewed. **Not clinical guidance** — do not use this record to
decide whether any patient with a sulfa allergy can receive any drug.
In particular, nothing here advises rechallenge after a severe
reaction (see the SCAR carve-out in Limits).

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil); responsibility for the work is Tanmay Patil's. This record makes
no first, discovery, or priority claim. Status does not transfer or
inherit through citation, grouping, or linking.

> **Verification:** deduped census with parser validated 100%/100%
> (fresh n=60); original all-packager ratios were barred by an
> independent attacker (17/30) and are not quoted. Preliminary =
> not peer-reviewed, allergist adjudication owed.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) · [Claim](#claim) ·
[Why cross-reactivity is questioned](#why-cross-reactivity-is-questioned) ·
[Methods](#methods) · [Limits — read before citing](#limits--read-before-citing) ·
[Words used](#words-used) · [Reproduce](#reproduce) ·
[AI-use disclosure](#ai-use-disclosure) · [License](#license) ·
[How to cite](#how-to-cite)

## In plain language

"Sulfa allergy" usually means allergy to a sulfonamide *antibiotic*
such as sulfamethoxazole. Many other, non-antibiotic medicines also
contain a sulfonamide chemical group — some water pills (diuretics),
some diabetes pills, and others. Modern evidence says allergy to the
antibiotic does not truly cross-react with these non-antibiotics,
because the chemical parts that trigger the antibiotic allergy are
absent from them.

We counted, in a deduped census (single-ingredient documents,
original-packager and manufacturer-latest strata, severity ladder),
how often current US label *documents* for 15 non-antibiotic
sulfonamides still warn against use after a sulfonamide allergy.
The pattern is inconsistent, including inside the same drug class:
loop diuretics furosemide (original-packager 24/33 warning-grade;
oral 10/10, silent documents are parenteral templates) and
bumetanide (22/23) warn, while torsemide warns in 0/5
original-packager documents (0/25 all documents, zero sulfa mention
at all). Among sulfonylureas, glimepiride is contraindication-grade
in 8/8 original-packager documents, glipizide is a mixed minority
template (4/14 original, 25/104 single-ingredient), and glyburide
is silent but thin (0/2 original, one application — do not quote a
glyburide rate). Celecoxib (31/31 original), hydrochlorothiazide
(16/16), chlorthalidone (14/15), acetazolamide (33/33) and
zonisamide (8/9) carry contraindication-grade wording, while
sumatriptan (0/29 original) and sotalol (0/8) are silent with zero
mention. This updates, and does not discover, label discordance
already quantified by Ghimire et al. (2013) and tabulated in a
December 2026 non-peer-reviewed label table (sulfa.org); the
contribution here is the deduped, denominator-explicit,
severity-graded census. An independent attacker scored the
original all-packager claim 17/30 and barred those ratios; this
record publishes only the deduped reframing that met the
attacker's flip conditions (deduped census, parser validated
100%/100% on a fresh n=60 hand sample, prior-art differentiation),
with allergist adjudication still owed in-record.

A warning on a label is **not** proof the drug is dangerous for
sulfa-allergic patients, and silence is **not** proof it is safe for
any individual — especially after a severe reaction such as
Stevens–Johnson syndrome, toxic epidermal necrolysis, or DRESS, where
specialist judgment governs. This is a census of label text, not a
study of patients or reactions.

## Key numbers

openFDA label documents effective 2024-01-01 to 2026-12-31,
15 generics, single-ingredient only (396/1,294 combination documents
excluded → 898 documents; original-packager 237, repackager 661).
Proximity parser (sulfonamide(s)/sulfa in the same sentence as
allerg*/hypersensitiv*/sensitiv*/contraindicat*/severe-reactions,
≤200 chars, interaction lists excluded); fresh hand validation
n=60: precision 100%, recall 100%, grade agreement 60/60 (coded
from extracted sentences in templated documents — a caveat, not
proof of perfection). Documents, not drugs, prescriptions, or
patients; quote original-packager / manufacturer-latest strata,
never pooled all-packager shares (repackager inflation barred the
original claim). Machine-readable copies:
`results/key_numbers.csv`, `results/aggregates.csv`,
`results/figure-data.csv`, `results/summary.json`. Qualifiers in
each row are inseparable from the number in that row.

| Generic (class; original-packager stratum unless stated) | Warning/contraindication documents |
|---|---:|
| Furosemide (loop diuretic; warning-grade; oral 10/10, silent = parenteral/SC templates) | 24/33 original; 23/29 manufacturer-latest; 113/128 single-ingredient |
| Bumetanide (loop diuretic; warning-grade) | 22/23 original; 21/22 manufacturer-latest |
| **Torsemide (loop diuretic; silent, zero sulfa mention)** | **0/5 original; 0/25 all documents** |
| Glimepiride (sulfonylurea; contraindication-grade) | 8/8 original; 59/59 single-ingredient |
| Glipizide (sulfonylurea; mixed minority template, contraindication-grade where present) | 4/14 original; 25/104 single-ingredient |
| Glyburide (sulfonylurea; silent but THIN — 1 application, never quote a rate) | 0/2 original; 0/24 single-ingredient (interaction mentions only) |
| Hydrochlorothiazide (thiazide; contraindication-grade) | 16/16 original; 108/108 single-ingredient |
| Chlorthalidone (thiazide-like; contraindication-grade) | 14/15 original; 56/57 single-ingredient |
| Indapamide (thiazide-like; original stratum n=1, thin) | 1/1 original; 11/11 single-ingredient |
| Acetazolamide (carbonic-anhydrase inhibitor; contraindication-grade, explicit "cross sensitivity" language 33/33 original, SCAR-context 33/33) | 33/33 original; 55/55 single-ingredient |
| Dorzolamide (ophthalmic CA inhibitor; warning-grade, SCAR-context 10/10) | 10/10 original |
| Zonisamide (contraindication-grade, SCAR-context in warn docs) | 8/9 original; 27/28 single-ingredient |
| Celecoxib (COX-2; contraindication-grade, pre-Strom legacy wording retained, SCAR-context only 1/31) | 31/31 original; 128/128 single-ingredient |
| Sumatriptan (triptan; silent, zero mention) | 0/29 original; 0/63 single-ingredient |
| Sotalol (beta-blocker; silent, zero mention) | 0/8 original; 0/40 single-ingredient |
| Mention-only grade across census | 0/898 — every parser hit is contraindication- or warning-grade |

Lexicon trap (methods-critical): the plural token "sulfonamides"
does not match the phrase "sulfonamide" in openFDA, and
allerg*/hypersensitiv* proximity alone misses acetazolamide's
"cross sensitivity … is possible" template entirely (0/29 in
attacker re-query; corrected parser 29/29). Any recount needs
singular+plural union plus cross-sensitivity/severe-reactions
templates. A glaucoma risk-factor sentence ("history of
sulfonamide or penicillin allergy") is not a cross-allergy warning
and is excluded by grade coding.

## Figure

![Bar chart: share of original-packager US label documents (effective 2024-2026, single-ingredient) carrying a sulfonamide-allergy warning or contraindication, by non-antibiotic sulfonamide generic. Furosemide 24 of 33, bumetanide 22 of 23, torsemide 0 of 5. Glimepiride 8 of 8, glipizide 4 of 14, glyburide 0 of 2 (thin). Hydrochlorothiazide 16 of 16, chlorthalidone 14 of 15, acetazolamide 33 of 33, dorzolamide 10 of 10, zonisamide 8 of 9, celecoxib 31 of 31. Sumatriptan 0 of 29, sotalol 0 of 8. Documents, not drugs or patients. A warning is not proof of danger and silence is not proof of safety, especially after severe reactions; allergist adjudication is still owed.](figures/fig1-sulfonamide-discordance.png)

Figure 1. Source `results/figure-data.csv` (deduped census, original-packager stratum).
Scope and caveats above are inseparable from the bars. Bar scale: full
width = 100%. Alt text also in `figures/fig1-alt.txt`.

## Claim

> In a deduped census of US label documents effective 2024–2026
> (15 non-antibiotic sulfonamide generics, single-ingredient,
> original-packager stratum), sulfonamide-allergy warnings persist
> inconsistently, including within class: loop diuretics
> furosemide 24/33 and bumetanide 22/23 warn (warning-grade) while
> torsemide 0/5 is silent with zero mention; sulfonylureas
> glimepiride 8/8 contraindication-grade, glipizide 4/14 mixed,
> glyburide 0/2 silent-but-thin; celecoxib 31/31,
> hydrochlorothiazide 16/16, acetazolamide 33/33
> contraindication-grade, while sumatriptan 0/29 and sotalol 0/8
> are silent — despite evidence (Strom et al., NEJM 2003: reaction
> 9.9% vs 1.6%, adjusted OR 2.8, but penicillin OR 3.9 in the same
> patients, i.e. non-specificity, not no-risk; Khan et al. 2019/2022
> parameter; Cline et al., CCJM 2025) against true cross-reactivity
> between sulfonamide antibiotics and non-antibiotic sulfonamides.
> Counts are of label documents, not drugs or patients; thin
> denominators (glyburide, indapamide, torsemide originals) are
> flagged and must not be quoted as rates. Presence of a warning
> is not proof of danger or regulatory error; absence is not proof
> of safety. Severe-reaction (SJS/TEN/DRESS/AGEP/organ injury)
> history is carved out: culprit/antimicrobial avoidance is
> lifelong per CCJM 2025, nonantimicrobial use after SCAR is
> neither endorsed nor banned here, and allergist adjudication is
> still owed. Not clinical guidance; no rechallenge advice.

Prior work and novelty: Ghimire et al. (J Clin Pharm Ther 2013,
PMID 23489131) already quantified monograph variability across six
countries including the US; Wulf & Matuszewski (2013), Khan et al.
(2019, 2022) and Cline et al. (CCJM 2025,
https://www.ccjm.org/content/92/3/147) establish the evidence and
note label warnings; a non-peer-reviewed December 2026 table
(sulfa.org, labels read 2026-12-24) already tabulates the same
qualitative discordance including glipizide 24/100. No peer-reviewed
SPL-wide document census with within-class document shares was found
in searches on 2026-12-30 (search-bounded). Novelty is claimed only
for the deduped, denominator-explicit, severity-graded
quantification as an update to Ghimire 2013 — never discovery of
discordance, never "first".

## Why cross-reactivity is questioned

Context only, attributed to its sources; not instructions for care.

- Antimicrobial sulfonamides carry N4 arylamine (and N1 ring)
  determinants implicated in hypersensitivity; non-antibiotic
  sulfonamides lack the N4 arylamine.
- Strom et al. (NEJM 2003) found reaction to a nonantibiotic
  sulfonamide in 9.9% with prior sulfonamide-antibiotic allergy vs
  1.6% without (adjusted OR 2.8), but penicillin reaction OR was
  3.9 in the same patients — association reflecting general
  predisposition, not cross-reactivity; never paraphrase as
  "no increased risk". Khan et al. (JACI Pract 2019; JACI 2022
  practice parameter) and Cline et al. (CCJM 2025) conclude
  non-antibiotic sulfonamides generally do not need to be avoided
  solely for sulfonamide-antibiotic allergy, with severe-reaction
  history handled individually (see SCAR carve-out).
- Celecoxib's contraindication is pre-Strom legacy wording
  (documented 2001, retained in 2016/2024 labels), not added
  despite the evidence. Sulfasalazine, darunavir/fosamprenavir
  (arylamine-bearing) and dapsone (a sulfone) are exceptions
  excluded from this census frame; zonisamide/acetazolamide carry
  own-drug SCAR risk independent of cross-reactivity.
- Labels appear to encode template inheritance varying by generic,
  not a uniform evidence-based rule — the descriptive pattern this
  census measures, not proof of error by any labeler.

## Methods

- Universe: openFDA drug/label, effective_time 2024-01-01 to
  2026-12-31, 15 generics, single-ingredient only (898 documents;
  original-packager 237, repackager 661, unknown 0). Exact queries
  and parser in `code/`.
- Parser: sulfonamide(s)/sulfa in the same sentence as
  allerg*/hypersensitiv*/sensitiv*/contraindicat*/severe-reactions
  (≤200 chars), interaction-list mentions excluded, grade coded
  contraindication vs warning vs mention vs silent; SCAR-context
  flagged where SJS/TEN wording sits in sulfonamide context.
- Validation: fresh hand sample n=60 (4/generic, seed 20261230),
  precision 100%, recall 100%, grade agreement 60/60, coded from
  extracted sentences in templated documents. An earlier
  allerg*/hypersensitiv*-only parser failed fresh validation
  (recall 87%, acetazolamide template missed) and was repaired
  before this census; both results are reported, not hidden.
- Dedup strata reported for every generic: all single-ingredient,
  original-packager, manufacturer-latest, application, route.
  All-packager pooled shares from the discovery lane are barred
  (repackager inflation).
- Aggregates only; no raw label text redistributed
  (`data/README.txt`).

## Limits — read before citing

- **Not clinical guidance; SCAR carve-out.** Nothing here estimates
  any patient's reaction risk or supports giving/withholding any
  drug. After a severe cutaneous adverse reaction (SJS/TEN/DRESS) or
  other severe reaction to any sulfonamide, decisions require
  specialist allergy evaluation; this record must never be quoted as
  advising rechallenge or as clearing any drug for such patients.
- **Allergist adjudication owed.** Whether each generic's warning is
  expected, obsolete, or appropriately cautious — separating
  SCAR-covering wording (acetazolamide/dorzolamide/zonisamide
  explicitly tie SJS/TEN to the sulfonamide class) from
  simple-allergy-history warnings (celecoxib SCAR-context 1/31;
  glimepiride/HCTZ/chlorthalidone/furosemide/bumetanide/glipizide
  0) — requires allergist review before any Settled promotion.
  Absence of SCAR-context wording is not proof of simple-allergy
  intent. No clinician was contacted for this Preliminary record.
- **Thin denominators.** Glyburide original-packager n=2 (one
  application), indapamide n=1, torsemide n=5: silence there is
  template-level description, not a rate. Marketed-status /
  DailyMed checks for thin strata are still owed.
- **Parser caveat.** Validation was coded from extracted sentences
  in templated documents; full-text second coding is still owed
  before Settled.
- Presence of a warning is template persistence, not proof of
  noncompliance, error, or danger; absence is not proof of safety
  and not a safety gap finding. No causal claim that label text
  causes withholding or harm is made from these data.
- Effective time is SPL submission date, not when text was written;
  a 2026-effective document may carry decades-old wording.
- No utilization/exposure weighting; document volume is not
  prescription volume.

## Words used

- **Sulfonamide antibiotic:** e.g. sulfamethoxazole; the usual referent
  of "sulfa allergy." **Non-antibiotic sulfonamide:** a drug with a
  sulfonamide group but no antibiotic activity (diuretics,
  sulfonylureas, celecoxib, sumatriptan, sotalol, etc.).
- **Cross-reactivity:** allergic reaction to one drug in a person
  allergic to a related drug. **SCAR:** severe cutaneous adverse
  reaction (SJS/TEN/DRESS).
- **SPL:** structured product label. **openFDA:** FDA's public API
  over label documents. **Whole label:** searched in every narrative
  section except composition (§11), not only warnings.
- **Silent:** no sulfonamide-allergy sentence found by the stated
  lexicon/hand-check — not a safety determination.
- **Effective time:** SPL submission date, not text-revision date.

## Reproduce

Python 3; census code standard library only, figure uses matplotlib
(see `requirements.txt`). Internet access to api.fda.gov (no key).
`bash reproduce.sh` is **PARTIAL**: it rebuilds Figure 1 from committed
aggregates and asserts headline arithmetic; the deduped census code
is vendored in `code/` (`census.py`, `analyze_extra.py`,
`hand_sample.py`, `score_validation.py`) for manual re-fetch into
scratch outside the package (raw label text never redistributed).
Counts will drift as openFDA updates.

```bash
bash reproduce.sh
```

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil), including candidate generation, prior-art searching,
census querying, validation context reading, and drafting. Separate
AI-agent audits (hand validation, attacker review) were applied and
are not external peer review; allergist adjudication is still owed.
Responsibility for the work is Tanmay Patil's. Preliminary status
reflects non-peer-reviewed status and open gates in Limits. See also
`AI_DISCLOSURE.md`.

## License

Code: MIT (`LICENSE-MIT`). Text, figures and derived aggregates:
CC BY 4.0 (`LICENSE-CC-BY-4.0`). Source data are FDA label documents
via openFDA; they are not relicensed here. Attribute openFDA/FDA as
source.

## How to cite

Patil, T. Non-antibiotic sulfonamide cross-allergy warnings in US
label documents: persistence and within-class discordance
(`sulfonamide-cross-allergy-discordance/`). Biology Research Records,
Preliminary record, 2026-12-30. Cite the repository URL, version, and
commit you read; no DOI assigned. Quote the claim with its
qualifiers: documents not drugs/patients, window, original-packager
stratum, thin-denominator flags, SCAR carve-out, allergist
adjudication owed, not clinical guidance.
