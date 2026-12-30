# Persistence of the "up to 10%" penicillin cross-hypersensitivity figure in US cephalosporin label documents (Preliminary)

**Status: Preliminary** — research record / working analysis, 2026-12-30.
Not peer-reviewed. **Not clinical guidance** — do not use this record to
decide whether any patient can receive any antibiotic.

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil); responsibility for the work is Tanmay Patil's. This record makes
no first, discovery, or priority claim. Status does not transfer or
inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) · [Claim](#claim) ·
[Why the number is questioned](#why-the-number-is-questioned) ·
[Methods](#methods) · [Limits — read before citing](#limits--read-before-citing) ·
[Words used](#words-used) · [Reproduce](#reproduce) ·
[AI-use disclosure](#ai-use-disclosure) · [License](#license) ·
[How to cite](#how-to-cite)

## In plain language

Cephalosporins and penicillins are related antibiotic families. For
decades, drug labels repeated a sentence saying cross-hypersensitivity
"may occur in up to 10% of patients with a history of penicillin
allergy." Modern evidence puts average clinical cross-reactivity much
lower — roughly 1–2% overall — and shows it depends mainly on whether
the two drugs share a similar chemical side chain (the R1 side chain),
not on the family name alone.

We counted how often current US label *documents* still print that
sentence. Among 388 prescription cephalosporin label documents
(structured product labels, SPLs) effective 2024-01-01 to 2026-12-30,
312 (80.4%) carry the "up to 10%" figure — but that pooled share hides
the real pattern, which is all-or-nothing by ingredient: 9 of 19
ingredients carry it in 100% of their documents, 2 are split, and 8
carry it in 0% while still cautioning about penicillin/beta-lactam
hypersensitivity without any number. No document states a different
numeric figure, and none is silent on hypersensitivity.

The split is not explained by side-chain risk. Agents whose R1 side
chain is dissimilar to penicillins — where the 10% figure is most
clearly inflated — carry it almost universally (119/121 documents;
54/56 among original-packager documents), while other dissimilar
agents (cefuroxime, ceftriaxone) carry it in 0% of in-window
documents. Whether a label prints the number tracks which ingredient
template it inherited, not the molecule's cross-reactivity profile.
Keeping the number is **not** proof of regulatory error or unsafe
labeling, and dropping it while keeping the caution is **not** a
safety gap. This is a census of label text, not a study of patients,
reactions, prescribing, or outcomes.

## Key numbers

Snapshot 2026-12-30 (openFDA `meta.last_updated` 2026-12-29); SPLs
effective 2024-01-01 to 2026-12-30; 390 fetched, 2 stubs excluded,
388 primary. Documents, not drugs, prescriptions, or patients —
cephalexin alone is 140/388 documents (36.1%) and 140/312
figure-carrying documents (44.9%), so never quote the pooled 80.4%
without the ingredient split. Machine-readable copies:
`results/key_numbers.csv`, `results/per_ingredient.csv`,
`results/figure-data.csv`, `results/summary.json`.

| Stratum | Documents carrying "up to 10%" |
|---|---:|
| All ingredients pooled (quote only with split below) | 312/388 (80.4%) |
| Identical-R1 aminocephalosporins: cephalexin 140/140, cefadroxil 36/36, cefprozil 12/12, cefaclor 2/2 | 190/190 (100%) |
| Dissimilar/unique-R1 carriers: cefazolin 21/21, cefdinir 59/59, cefpodoxime 16/16, cefixime 9/9, cefepime 9/10, ceftazidime 5/6 | 119/121 (98.3%) |
| Dissimilar/unique-R1, original-packager documents only | 54/56 (96.4%) |
| Cefotetan (R1 not classified here) | 3/3 (100%) |
| Zero in window, caution retained: cefuroxime 0/37, ceftriaxone 0/23, cefoxitin 0/5, cefotaxime 0/3, ceftaroline 0/3, cefiderocol 0/1, ceftobiprole 0/1, ceftolozane 0/1 | 0/74 (0%) |
| Caution without any number (all ingredients) | 76/388 (19.6%) |
| Alternative numeric figure in context | 0/388 |
| No hypersensitivity mention | 0/388 |
| Original-packager stratum | 98/136 (72.1%) |
| Repackager/unflagged stratum | 214/252 (84.9%) |
| Ingredients at 100% / partial / 0% (of 19 with documents) | 9 / 2 / 8 |

The two partial ingredients split on modern combination brands:
cefepime's sole non-carrier is cefepime/zidebactam and ceftazidime's
is ceftazidime/avibactam — the single-agent template carries the
figure, the newer combination label drops the number and keeps the
caution. The same 9/2/8 ingredient split holds in the
original-packager stratum alone, so the pattern is not a repackager
artifact; repackagers amplify the pooled share because they republish
high-volume oral generics. Deduped to ingredient × manufacturer
units, 125/166 units carry the figure in all their documents, and
documents within a unit never disagree. Top labeler is 45/312
figure-carrying documents (14.4%); no single labeler dominates.

Every figure-carrying document uses exactly "up to 10%" (329
occurrences in 312 documents; Highlights plus warnings repeats). No
"approximately 10%", no ranges, no spelled-out form was found.

## Figure

![Bar chart: share of US cephalosporin label documents carrying the phrase 'up to 10%' for penicillin cross-hypersensitivity, by ingredient, SPLs effective 2024-01-01 to 2026-12-30. Identical-R1 aminocephalosporins (grey): cephalexin 140/140, cefadroxil 36/36, cefprozil 12/12, cefaclor 2/2, all 100%. Dissimilar/unique-R1 carriers (red): cefazolin 21/21, cefdinir 59/59, cefpodoxime 16/16, cefixime 9/9, all 100%; cefepime 9/10 (90%), ceftazidime 5/6 (83%). Cefotetan (orange) 3/3. Caution without number (blue), all 0%: cefuroxime 0/37, ceftriaxone 0/23, cefoxitin 0/5, cefotaxime 0/3, ceftaroline 0/3, cefiderocol 0/1, ceftobiprole 0/1, ceftolozane 0/1. Documents, not drugs or patients. Presence of the figure is not proof of regulatory error; absence of the number with caution retained is not a safety gap.](figures/fig1-10pct-persistence.png)

Figure 1. Source `results/figure-data.csv`. Scope and caveats above
are inseparable from the bars. Bar scale: full width = 100%. Alt
text also in `figures/fig1-alt.txt`.

## Claim

> In a census of 388 current US prescription cephalosporin label
> documents (SPLs effective 2024-01-01 to 2026-12-30, openFDA snapshot
> 2026-12-30), 312 (80.4%) state that cross-hypersensitivity "may
> occur in up to 10% of patients with a history of penicillin
> allergy," but the figure is a property of ingredient templates, not
> of cephalosporin labels in general: 9 of 19 ingredients carry it in
> 100% of documents, 2 are partial, and 8 carry it in 0% while
> retaining hypersensitivity caution without a number; no document
> states an alternative figure. The figure persists almost
> universally for dissimilar/unique-R1 agents (119/121 documents,
> 54/56 original-packager) where modern evidence puts
> cross-reactivity at roughly 1–2% or lower, and universally for
> identical-R1 aminocephalosporins (190/190), where the defensible
> critique is the undifferentiated "history of" framing rather than
> the number alone. Counts are of label documents, not drugs,
> prescriptions, or patients; presence is not proof of regulatory
> error or noncompliance, and absence of the number with caution
> retained is not a safety gap. Not clinical guidance.

Prior work and novelty: the allergy science is not novel, and neither
is noticing that labels still say 10% — qualitative assertions include
a 2021 statement that the FDA label for *all* cephalosporins warns of
10% cross-reactivity (Chaudhry et al., JAMA Surgery 2021,
https://pmc.ncbi.nlm.nih.gov/articles/PMC7970387/), which this census
shows is false as stated for current documents. In web searches on
2026-12-30, we found no published ingredient-level census of current
US SPL documents quantifying the figure's presence/absence with
denominators. Novelty is claimed only for that quantification and its
stratification, with the usual absence-of-evidence caveat; no
"first ever" claim is made. This record differs from this repo's
other label-language censuses (geriatric insufficiency, QT/torsade
monitoring, mandated excipient warnings, tall-man lettering, PLLR
persistence) in estimand: a numeric, falsifiable figure contradicted
by current guideline-era evidence, not absence of expected language.

## Why the number is questioned

Context only, attributed to its sources; not instructions for care.

- Origin: early estimates around 8% from 1960s–70s studies of
  first-generation agents, rounded to "up to 10%" on package inserts,
  based on unverified allergy histories, small selective series,
  background cephalosporin allergy not separated from
  cross-reactivity, similar-side-chain agents, and early preparations
  with trace contamination (direction of contamination accounts
  varies; stated generically here). Macy (J Allergy Clin Immunol
  Pract 2021, https://pubmed.ncbi.nlm.nih.gov/34303019/) traces the
  warning to late-1970s editorials with no supporting
  population-based challenge data.
- Modern average: Shenoy et al. (JAMA 2019,
  https://jamanetwork.com/journals/jama/article-abstract/2720732)
  put cross-reactivity at about 2%; Campagna et al. (2012,
  https://pubmed.ncbi.nlm.nih.gov/21742459/) at ~1% for
  first-generation/similar-R1 agents and negligible for dissimilar
  side chains.
- Side chain, not generation: Picard et al. (2019,
  https://pubmed.ncbi.nlm.nih.gov/31170539/), in *proven* penicillin
  allergy, found cross-reactivity 16.45% for identical-R1
  aminocephalosporins, 5.60% intermediate similarity, and 2.11% low
  similarity, irrespective of generation. Cefazolin (unique R1) dual
  allergy frequency is ~0.7% meta-analytically (Chaudhry et al.
  2021, above). So "up to 10%" is clearly inflated for
  dissimilar-R1 agents and as a statement about unverified *history*
  populations, but not demonstrably inflated for
  cephalexin/cefadroxil/cefprozil/cefaclor in proven aminopenicillin
  allergy — which is why this record splits those strata and never
  calls the figure simply "debunked" for them. The label sentence is
  addressed to "history of penicillin allergy," gives no side-chain
  distinction, and that mismatch is the critique there.
- Guidelines: Khan et al. (AAAAI/ACAAI Drug Allergy Practice
  Parameter, J Allergy Clin Immunol 2022;150:1333–1393) recommend
  any cephalosporin without testing for unverified nonanaphylactic
  penicillin history, and a structurally dissimilar-R1 cephalosporin
  without testing after penicillin anaphylaxis. CDC notes ~10% of
  the US population reports penicillin allergy while <1% are truly
  allergic (https://www.cdc.gov/patient-safety/stories/antibiotic-stewardship-and-allergy-labels.html).
- FDA: this audit found no FDA statement requiring removal of the
  sentence and no endorsed replacement figure. The text sits in
  FDA-approved labeling; generic labels generally must match the
  reference listed drug, a plausible mechanism for document-level
  persistence, stated here as hypothesis, not proven cause per
  document. There is therefore no noncompliance framing in this
  record.

## Methods

Pre-stated in `PRESTATE.md` before label text was fetched for
classification (amendments appended there and below).

- Ingredient enumeration from source: NLM RxClass DailyMed
  Established Pharmacologic Class "Cephalosporin Antibacterial"
  (classId N0000175488) — 22 ingredients; 19 have documents in
  window; cefditoren, ceftibuten, ceftizoxime have none. Loracarbef
  (carbacephem, outside the class) has 0 in-window documents.
- Capture at ingredient level, not generic-name exact match and not
  pharmacologic-class field (which captures only 83 documents):
  openFDA drug/label, human prescription, effective_time
  2024-01-01 to 2026-12-30, (substance_name CEF*/CEPH*) UNION
  (generic_name CEF*/CEPH*), deduplicated by document id. Exact
  queries in `results/summary.json` and `code/census.py`. Every
  captured document mapped to an enumerated ingredient (0 unmapped,
  0 multi-cephalosporin); combination products are included.
  Effective_time is SPL submission date, not content-revision date —
  a 2026-effective document may carry decades-old text, and visibly
  does (old-format warnings). The date floor matters: ceftriaxone
  is 0/23 in window but 2/35 all-time substance-level, both carriers
  predate 2024; older unharmonised cefuroxime axetil SPLs
  (effective 2010–2020) also carry the figure. Quote the floor with
  every zero.
- Stub screen: 2/390 fetched documents excluded (no
  warnings/contraindications and no indications; a
  Dear-Health-Care-Provider-letter SPL and a PDP-only SPL).
  Including stubs: 312/390 (80.0%).
- Classification, whole label (all narrative fields except openFDA
  metadata and composition listing; including composition changes 0
  categories), mutually exclusive: (1) "10%" figure in
  penicillin-allergy/cross-hypersensitivity context (±300 chars),
  variants searched including approximately/about, ranges,
  spelled-out; (2) different numeric figure in that context;
  (3) hypersensitivity caution without a number; (4) no mention.
  Amendments after validation, transparently: allergy-specific
  context required (a "penicillin anywhere" rule manufactured a fake
  numeric-other cell from penicillin-binding-protein percentages in
  cefuroxime), OCR-tolerant matching, broadened stub rule. No
  figure-carrying document changed cell. Figure location: warnings
  148 documents, warnings_and_cautions 164.
- Validation: census hand-read of 45 documents (30 figure-carrying,
  all verbatim figure sentence; 15 caution-without-number, all
  genuine caution), plus an independent stratified hand validation
  of 36 positive and 36 negative documents: precision 36/36 = 100%
  (Wilson 95% CI 90.4–100%), 0/36 false negatives in sample, no
  relocation of the number to contraindications/precautions/
  MedGuide/PPI. Independent rerun with separate code reproduced the
  prior screening counts exactly except cefazolin, whose denominator
  corrected from a narrow 6/6 cut to 32/32 all-time generic-name
  (21/21 in-window ingredient-level); direction unchanged.
- Stratifications in `results/by_*.csv`: packager, application type
  (ANDA 303/372 vs NDA 9/16), route (oral 274/310; IV 16/36,
  confounded by ingredient — oral cefuroxime axetil 0/36 is the
  cleanest within-route contrast), generation (1st 197/197; 3rd
  89/116 spanning 100% to 0% — generation does not explain the
  split), effective year (2024 82.5%, 2025 80.2%, 2026 79.3% of
  submission cohorts; not a trend), manufacturer concentration.
  Generation is our conventional assignment, descriptive only; R1
  similarity is the primary axis (cefazolin is the first-generation
  counterexample: unique R1, strong critique).

## Limits — read before citing

- **Not clinical guidance.** Nothing here estimates any patient's
  reaction risk or supports giving/withholding any antibiotic.
  Decisions require individual history (reaction type, severity,
  timing), current labeling, and clinician/allergy evaluation;
  severe delayed reactions (SJS/TEN/DRESS) are outside routine
  challenge pathways. Guideline summaries above are context,
  attributed to their issuers.
- Do not quote any count without "documents, not drugs," the
  effective-date window and snapshot, and the 9/2/8 ingredient
  split. "80% of cephalosporins carry the warning" is a barred
  paraphrase.
- Presence of "up to 10%" is template persistence, not proof of
  noncompliance, error, or unsafe labeling by any labeler; absence
  of the number is not a safety gap and not evidence a label is
  "safer" — all 76 non-carriers retain hypersensitivity caution.
  Never write that cefuroxime/ceftriaxone labels lack
  penicillin-allergy warnings, and quote the 2024 floor with their
  zeros (older documents carry the figure).
- No utilization/exposure weighting; document volume (repackagers,
  cephalexin generics) inflates pooled shares relative to any
  clinical-exposure share. No causal claim that label text causes
  avoidance or harm is made from these data; any such pathway in
  the literature concerns allergy labels/alerts generally.
- openFDA is a mirror of DailyMed SPLs; original-packager and
  application fields are openFDA harmonization. SPL text may differ
  from the approved prescribing-information PDF and carton labeling;
  PDF/carton spot-checks and a human second coder remain open gates
  before any Settled promotion.
- The ~1–2% and subgroup figures are literature context, not
  measured here; cite the primary literature, not this record, for
  reaction risk. Per-ingredient "overstatement multiples" are barred
  (side-chain pairs differ; this census measures text, not risk).

## Words used

- **Cephalosporin / penicillin:** related beta-lactam antibiotic
  families. **Cross-hypersensitivity:** allergic reaction to one
  drug in a person allergic to a related drug.
- **R1 side chain:** the variable chemical arm that mainly
  determines cross-reactivity; identical-R1 aminocephalosporins
  (cephalexin, cefadroxil, cefprozil, cefaclor) share it with
  ampicillin/amoxicillin.
- **SPL:** structured product label, the machine-readable US label
  document. **openFDA:** FDA's public API over label documents.
- **Original-packager:** manufacturer/packager of record, not a
  repackager (openFDA harmonization flag). **Stub:** SPL fragment
  with no warnings/indications content, excluded and counted.
- **Whole label:** searched in every narrative section, not only
  warnings. **Effective time:** SPL submission date in openFDA, not
  when the text was written or revised.

## Reproduce

Python 3; census code standard library only, figure uses matplotlib
(see `requirements.txt`). Internet access to api.fda.gov and
rxnav.nlm.nih.gov (no key). `bash reproduce.sh` runs in a scratch
copy, re-fetches raw documents into scratch outside the package
(never redistributed, see `data/README.txt`), reclassifies, prints
hand-validation snippets, and rebuilds Figure 1. Counts will drift
as openFDA updates; compare scratch `results/summary.json` against
the committed 2026-12-30 snapshot.

```bash
bash reproduce.sh
```

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil), including candidate generation, prior-art searching,
census querying, validation context reading, and drafting. Separate
AI-agent audits (independent rerun, claims/novelty, accessibility,
attacker at 20/30 fix-then-publish, hand validation) were applied
before publication and are not external peer review. Responsibility
for the work is Tanmay Patil's. Preliminary status reflects
non-peer-reviewed status and open gates in Limits.

## License

Code: MIT (`LICENSE-MIT`). Text, figures and derived aggregates:
CC BY 4.0 (`LICENSE-CC-BY-4.0`). Source data are FDA label documents
via openFDA; they are not relicensed here. Attribute openFDA/FDA as
source.

## How to cite

Patil, T. Persistence of the "up to 10%" penicillin
cross-hypersensitivity figure in US cephalosporin label documents
(`cephalosporin-10pct-persistence/`). Biology Research Records,
Preliminary record, 2026-12-30. Cite the repository URL, version, and
commit you read; no DOI assigned. Quote the claim with its
qualifiers: documents not drugs, window/snapshot, ingredient split,
presence ≠ regulatory error, absence-with-caution ≠ safety gap, not
clinical guidance.
