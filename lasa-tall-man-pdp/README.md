# Tall-man lettering presence in principal-display-panel text: FDA-list label documents, ISMP-only contrast (Preliminary)

**Status: Preliminary** — research record / working analysis, 2026-12-30.
Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil);
responsibility for the work is Tanmay Patil's. This record makes no first,
discovery, or priority claim. Status does not transfer or inherit through
citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) · [Key numbers](#key-numbers) ·
[Figure](#figure) · [Claim](#claim) · [Limits — read before citing](#limits--read-before-citing) ·
[Words used](#words-used) · [Reproduce](#reproduce) · [AI-use disclosure](#ai-use-disclosure) ·
[License](#license) · [How to cite](#how-to-cite)

## In plain language

Tall-man lettering mixes capital and lower-case letters inside a drug name
(for example `hydrOXYzine` vs `hydrALAZINE`) so look-alike names are easier
to tell apart. FDA's Name Differentiation Project *voluntarily* requests that
manufacturers use tall-man forms for 43 established names on labels and
labeling; it is not a mandate.

We counted one scoped universe only: **570 US human prescription label
documents flagged original-packager, effective 2024-01-01 to 2026-12-30**
(openFDA snapshot 2026-12-30; documents, not drugs or patients). In that
universe, tall-man-style mixed-case rendering (exact FDA form or a variant
such as `PredniSONE`) appears somewhere in 313/570 documents (54.9%) and in
principal-display-panel (PDP) text in 293/515 documents whose PDP contains
the listed name (56.9%; 293/570 = 51.4% unconditional). The exact FDA form
alone is 202/515 in PDP (39.2%); variant-only forms are 91/515.

For 10 prestated names on ISMP's practitioner list but *not* FDA's list, it
appears in 0/253 documents in the same scoped universe. That contrast is
descriptive and scoped: excluded strata are much lower (see sensitivities),
so do not read 56.9% as "manufacturers use tall-man lettering 57% of the
time." Absence is not noncompliance or error: the FDA request is voluntary,
PDP transcription can break tokens, and bold/color/size differentiation is
invisible in label text.

"Genuine absence" below means: listed name occurs in PDP text, no tall-man
rendering anywhere in the label, and the document is not a stub.

## Key numbers

All rates are the scoped universe above unless a row says otherwise.
Derived splits and sensitivities: `results/derived_aggregates.json`.

| Stage | Count |
|---|---:|
| FDA-list denominator (38/43 names with documents) | 570 docs |
| Tall-man-style present anywhere | 313/570 (54.9%) = exact form 219 + variant-only 94 |
| PDP field present (presence ≠ complete transcription) | 570/570 |
| Listed name occurs in PDP text | 515/570 (90.4%) |
| Tall-man-style in PDP text | 293/515 (56.9%) = exact 202 + variant-only 91; unconditional 293/570 (51.4%) |
| Genuine absence (prestate definition) | 203 docs / 31 names (39.4% of name-in-PDP) |
| Genuine after spaced-token + silver-sulfadiazine repairs | 197 docs (203 − 3 spaced − 3 contaminant); spaced repair alone: PDP 296/515 (57.5%) |
| ISMP-only contrast, prestated 10 names | 0/253 anywhere; 0/213 name-in-PDP |
| ISMP-only expanded sensitivity, 25 names | 2/813 present (0.25%) |
| Clean specificity controls (lisinopril/atorvastatin) | 0/53 mixed-case |
| Metformin (ISMP Table 2, not a clean control) | 0/100 capped in package; 0/127 full rescan |
| Era present anywhere (descriptive only) | 2024 59/104; 2025 98/168; 2026 156/298 |

Mutually exclusive partition (present anywhere / name-in-PDP / tall-man in
PDP / genuine): single-substance generic 491 docs (303 / 450 / 283 / 149);
single-substance brand 50 (9 / 42 / 9 / 33); combination generic 22
(1 / 19 / 1 / 17); combination brand 7 (0 / 4 / 0 / 4). Single-generic
remainder: 450 − 283 − 149 = 18 documents present outside PDP and/or stub.

Excluded-strata sensitivities (same names, outside the scoped universe):
excluded-packager-flag Rx documents present 457/1,366 (33.5%), PDP
312/951 (32.8%); combined Rx PDP 605/1,466 (41.3%); OTC original-packager
0/977 present; pre-2024 original-packager Rx 67/100 present. The
original-packager field is true-or-absent, so "excluded" means unflagged,
not proven repackager. Generic-name denominator sensitivity: PDP 303/526
(57.6%). Stubs: 8/570 in denominators, excluded only from genuine absence;
non-stub PDP 291/507 (57.4%).

Validation: AI-agent context reading (not independent human review).
Original sample (seed 20261230): present 30/30, genuine-absent 28/30, with
spaced-token and silver-sulfadiazine artifacts. Independent fresh sample
(seed 7772026): present 30/30, genuine-absent 29/30. Independent rerun from
fresh openFDA fetch reproduced every headline and per-name count exactly.

Zero-document FDA names: acetohexamide, chlorpropamide, sulfisoxazole,
tolazamide, tolbutamide. Per-name table: `results/summary_pdp.json`.
Naive whole-label absence (257/570, 45.1%) overstates the PDP-genuine
residue (203 prestate; 197 after repairs).

## Figure

![Preliminary bar chart, scoped universe human Rx original-packager-flagged effective 2024-01-01 to 2026-12-30: tall-man-style rendering present anywhere in 313/570 FDA-list label documents (54.9%), in PDP text in 293/515 whose PDP contains the name (56.9%), and in 0/253 ISMP-only documents; documents not drugs, voluntary FDA request, absence is not noncompliance.](figures/fig1-tml-presence.svg)

Figure 1. Source: `results/summary_pdp.json`, openFDA snapshot 2026-12-30.
Scope, voluntary-request and transcription caveats are inseparable from
the bars. Bar scale: full width = 100%.

## Claim

> Among 570 original-packager-flagged US human prescription label documents
> effective 2024-01-01 to 2026-12-30 for 38 FDA Name Differentiation Project
> names (openFDA snapshot 2026-12-30), tall-man-style mixed-case rendering
> appears in PDP text in 293/515 documents whose PDP contains the listed
> name (56.9%; exact FDA form 202/515, variant-only 91/515), with a
> genuine-absence residue of 203 documents / 31 names by the prestate
> definition (197 after spaced-token and contaminant repairs), while 10
> prestated ISMP-only names show 0/253 in the same scoped universe — a
> descriptive census of a voluntary FDA request in a high-presence slice,
> not proof of noncompliance, regulatory error, or unsafe labeling, and not
> an all-manufacturer adoption rate (combined Rx PDP rate 41.3%; OTC 0/977).

Prior work: Chermak & Lambert 2009 package-label typography census
(J Am Pharm Assoc 49(3):399–406, PMID 19443320); ISMP practitioner surveys
(2008 survey reported 2012, https://pmc.ncbi.nlm.nih.gov/articles/PMC3351881/).
No FDA-list PDP presence census or FDA-vs-ISMP manufacturer contrast was
found in searches on 2026-12-30; search-bounded, grey literature is a blind
spot, no priority claim. Primary sources: FDA Name Differentiation Project
(https://www.fda.gov/drugs/medication-errors-related-cder-regulated-drug-products/fda-name-differentiation-project,
43 names, voluntary revision, accessed 2026-12-30); FDA Safety
Considerations for Container Labels and Carton Labeling Design to Minimize
Medication Errors, May 2022 (nonbinding; names container/carton labeling
generally, not the PDP specifically); ISMP List of Tall Man Letters (2023),
Table 2 not FDA-approved.

## Limits — read before citing

- Do not quote absence as noncompliance: FDA revision is voluntary.
- Do not quote 56.9% without its scope (human Rx, original-packager-flagged,
  effective 2024-01-01 to 2026-12-30, name-in-PDP denominator). Excluded
  strata are lower; see sensitivities above.
- Do not use an ISMP denominator for manufacturer absence: 0/253 would
  manufacture a ~100% apparent-absence headline for names carrying no
  manufacturer expectation.
- Documents ≠ drugs; substance denominator is 38 names. Quote the partition
  strata with any headline rate; brand/combination expectation is weakest.
- The SPL PDP section transcribes carton/container label text and can
  concatenate multiple panels; field presence ≠ complete or faithful
  transcription (placeholder text occurs). Transcription may break tokens
  (spaced repair measured: +3 PDP-present). Differentiation by bold, color,
  font size/weight, spacing or hyphenation is invisible or missed in text.
  SPL excludes carton label documents while carrying this transcribed
  section.
- Exact-form vs variant: headline includes variant-only renderings; exact
  FDA form in PDP is 202/515 (39.2%).
- Denominator discrepancy: generic-name query returns 12 more documents
  (methylprednisolone +6, risperidone +5, prednisolone +1); sensitivity
  PDP 303/526, so the headline moves <1pp.
- Two FDA-list names live mostly OTC (diphenhydramine, dimenhydrinate),
  where presence in the OTC sensitivity scan was 0/977; the Rx scope must
  stay attached.
- Era counts are descriptive only; effective_time is the SPL version date,
  all postdate the FDA requests, no pre/post contrast.
- Owed before Settled: PDP-vs-carton-image spot-check on genuine-absent
  exemplars (transcription completeness). Independent rerun and claims
  audit were completed 2026-12-30 before publish.

## Words used

- **PDP**: principal display panel; here, the SPL package-label/PDP section
  transcribing carton/container label text.
- **SPL**: structured product label. **ISMP**: Institute for Safe
  Medication Practices. **OTC**: over-the-counter.
- **Exact form / variant**: exact FDA tall-man form vs another mixed-case
  rendering with at least two capitals (often Title+tall-man, e.g.
  `PredniSONE`).
- **Genuine absence / stub**: defined in plain language above; a stub is a
  near-empty label document excluded from the genuine-absence residue only.

## Reproduce

Python 3, standard library only (`requirements.txt`), internet access to
api.fda.gov (no key). Counts will drift as openFDA updates; compare against
the 2026-12-30 snapshot in `results/`. The script runs in a scratch copy
and never overwrites committed results; row-level files are regenerated
locally and not shipped.

```bash
bash reproduce.sh
```

Validation samples are AI-agent context reading recorded in
`results/validation_pdp.json` and `results/derived_aggregates.json`, not
automated by the script. Methods and eligibility: `PRESTATE.md`;
provenance: `DATA_PROVENANCE.md`.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil), including candidate generation, prior-art searching, querying,
validation context reading, and drafting. Independent rerun, claims,
novelty, accessibility, hand-validation and attacker audits were completed
by separate AI agents on 2026-12-30 and their fixes applied before publish.
Responsibility for the work is Tanmay Patil's. Preliminary status reflects
the owed carton-image spot-check and non-peer-reviewed status.

## License

Code: MIT (`LICENSE-MIT`). Text, figures and derived aggregates: CC BY 4.0
(`LICENSE-CC-BY-4.0`). Source data are FDA label documents via openFDA;
they are not relicensed here. Attribute openFDA/FDA as source.

## How to cite

Patil, T. Tall-man lettering presence in principal-display-panel text
(`lasa-tall-man-pdp/`). Biology Research Records, Preliminary record,
2026-12-30. Cite the repository URL, version, and commit you read; no DOI
assigned. Quote the claim with its qualifiers: scoped universe, voluntary
FDA request, documents not drugs, PDP transcription caveat.
