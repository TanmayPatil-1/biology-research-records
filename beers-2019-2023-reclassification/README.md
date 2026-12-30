# Beers Criteria 2019→2023 reclassification: how much is wording artefact?

**Status: Preliminary** — not peer reviewed, not clinical guidance.
AI-assisted analysis under human direction. This is a
measurement/reclassification audit: it is not evidence of inappropriate
prescribing, patient harm, error, or fraud by anyone; a criteria-wording
inconsistency with a prevalent-use count is a definitional artefact, not
misconduct. [Back to all records](../README.md)

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Headline results](#headline-results-definition-ladder) ·
[Exact claim](#exact-claim-qualifiers-inseparable) ·
[Terms](#terms) · [Methods in brief](#methods-in-brief) ·
[Novelty](#novelty-search-bounded-no-priority-claim) ·
[Pending before Settled](#pending-before-settled) ·
[Reproduction](#reproduction) · [How to cite](#how-to-cite) ·
[Licensing](#licensing)

## Plain-language summary

The American Geriatrics Society (AGS) Beers Criteria list medicines
potentially inappropriate for most adults 65+. Strictly, the 2023
revision added **no unconditional avoid-list drug (strictest delta
0.00 percentage points)**: every headline addition is conditional on
initiation, indication, duration, or barriers that a medication list
cannot see. Applying the 2023 Table-2 avoid list (excluding aspirin;
see below) instead of the 2019 list to the *same* 2021–2023 medication
lists of civilian non-institutionalized US adults 65+ newly flags
3.80 in every 100 of them under a naive prevalent-use count — but
about one-third of that (1.26pp) is artefact: the 2023 text says
avoid *starting* warfarin for nonvalvular atrial fibrillation / venous
thromboembolism (long-term continuation may be reasonable) and avoid
*long-term* rivaroxaban, yet the naive count flags everyone already
taking them. Counting warfarin only for starters and rivaroxaban only
for long-term users, newly flagged falls to 2.54pp (2.79pp if missing
start years are counted). The largest surviving component is
glipizide (1.79pp, an upper-bound proxy), newly captured when
sulfonylureas (a diabetes-drug class) were expanded in 2023, subject
to unobservable line-of-therapy and "substantial barriers"
exceptions. Nobody's prescribing changed in this calculation; the
label did. This is not evidence the newly flagged were harmed or
inappropriately prescribed. Preliminary, AI-assisted, not peer
reviewed, not clinical guidance.

## Headline results (definition ladder)

MEPS pooled 2021–2023, civilian non-institutionalized adults 65+
(n=16,142 person-years, average-annual population 58.40M). There is
no single-point delta: the magnitude is manufactured by definition
choice, and only the decomposition/artefact structure is stable.
pp = percentage points. People counts are average-annual 2021–2023.

| Definition | Newly flagged [95% CI] | People |
|---|---|---|
| Strictest unconditional | 0.00pp (by definition) | 0 |
| Glipizide only (upper-bound proxy) | +1.79pp [1.50–2.09] | 1.05M |
| Initiation-aware | +2.54pp [2.20–2.88] | 1.48M [1.25–1.71] |
| Initiation-aware, missing starts counted | +2.79pp [2.43–3.15] | 1.63M |
| Naive prevalent-use (the count being audited) | +3.80pp [3.38–4.22] | 2.22M [1.92–2.52] |
| Naive + prescribed-aspirin scenario | +4.84pp [4.35–5.34] | 2.83M |

Flagged share: 41.5% [40.2–42.7] under 2019 criteria → 45.3%
[44.0–46.5] under 2023 naive criteria; de-flagged 0.00pp (Table-8
decluttered drugs are kept in both years — the 2023 text says they
remain potentially inappropriate, so no clinical de-flagging by
design; the one genuine evidence-based de-flagging, apixaban renal
dosing in Table 6, is out of scope and unquantified here).

![Bar chart of the definition ladder: strictest unconditional 0.00pp; glipizide only 1.79pp; initiation-aware newly flagged 2.54pp; naive prevalent-use newly flagged 3.80pp; naive plus prescribed-aspirin scenario 4.84pp. MEPS pooled 2021-2023, civilian non-institutionalized adults 65+, average-annual counts. Preliminary, AI-assisted, not peer reviewed; naive count is not a prescribing-quality finding.](figures/decomposition.png)

*Figure: newly flagged share under five definitions (see table).
Preliminary, AI-assisted, not peer reviewed. The naive bar is the
misapplied-list count being audited, never a prescribing-quality
finding; the strictest unconditional delta is 0.00pp.*

## Exact claim (qualifiers inseparable)

Scope: **Table-2 avoid-list excluding aspirin** (Tables 3/5/6 out of
scope), prescription medications only, broad ingredient-presence
proxy double-coded against the published 2019/2023 tables
(indication/dose/route/duration exceptions mostly uncoded, so levels
are a proxy, not exact Table-2 prevalence), MEPS pooled 2021–2023,
civilian non-institutionalized adults ≥65 (n=16,142 person-years,
panels overlap; average-annual population 58.40M), applying 2023
criteria to 2021–23 medication lists (counterfactual, not a change
over time, not post-2023 non-compliance; 2021–22 initiations predate
the criteria). Aspirin is excluded from the headline scope because
it is an avoid-*initiating* primary-prevention item whose prevalent
use is mostly over-the-counter and invisible in prescription records
— the same reason a published US prevalence study excluded it;
aspirin appears only as a labelled scenario below.

- **Strictest unconditional delta: 0.00pp** — by definition, no 2023
  Table-2 addition is an unconditional avoid: glipizide (line of
  therapy + substantial barriers), warfarin (initiating + indication
  + barriers/contraindication), rivaroxaban (long-term + adherence
  exception), aspirin (initiating + primary prevention). The naive
  total below is therefore **not a prescribing-quality finding** and
  may never be quoted without this 0.00pp and the decomposition.
- **Naive total (being audited):** gross newly flagged **3.80pp
  [3.38–4.22], average-annual 2.22M [1.92–2.52]** (n=614); net delta
  is the same 3.80pp because de-flagged is 0.00pp under the
  keep-Table-8 coding. Decomposition (exclusive hierarchy, shares of
  3.80pp; rounding): glipizide **1.79pp (47%, n=280)**, warfarin
  **1.00pp (26%, n=175)**, rivaroxaban **1.01pp (27%, n=159)**;
  gliclazide and flurbiprofen (2023 additions) contribute 0.00pp
  (n=0). Non-exclusive incrementals: warfarin 1.04pp, rivaroxaban
  1.06pp.
- **Initiation-aware:** warfarin counted only if started in the
  survey year, rivaroxaban only if started before it; missing start
  year not counted in the primary variant (warfarin 13.6% and
  rivaroxaban 16.7% of users missing starts); indication, DOAC
  contraindication/barriers, and the once-daily-adherence exception
  are unobservable. Gross newly flagged **2.54pp [2.20–2.88],
  average-annual 1.48M [1.25–1.71]** (n=408); counting missing
  starts as qualifying gives 2.79pp — report the 2.54–2.79pp range,
  not a point. About 1.26pp (one-third, proxy-defined) of the naive
  delta is prevalent-vs-initiating artefact, about three-quarters of
  it prevalent warfarin (non-exclusive warfarin incremental 1.04pp →
  0.09pp incident-only, n=17 — small cell, interval unstable; median
  reported warfarin start year 2013.5). Components: glipizide 1.79pp
  + long-term rivaroxaban 0.66pp + incident warfarin 0.09pp −
  overlaps ≈ 2.54pp. The rivaroxaban proxy also excludes survey-year
  starters who will become long-term users, so the artefact share is
  proxy-defined, not exact.
- **Glipizide core is an upper bound:** 1.79pp/1.05M (MEPS) carries
  unobservable conditions — first/second-line or add-on use **and**
  no "substantial barriers" to safer agents; glipizide is also the
  preferred sulfonylurea if one is used. Flags may partly reclassify
  cost/formulary constraint; never use for subgroup/disparity claims
  without that caveat inseparable. (Companion NHANES audit, not
  reproduced by this package: glipizide incremental +2.21pp/1.12M,
  glipizide-only 2.11pp/1.07M — same operationalization, earlier
  era; consistency of pattern, not independent validation.)
- **Aspirin scenario-only, never headline:** avoid *initiating*
  primary prevention; consider deprescribing prevalent use. In MEPS,
  counting prevalent prescribed aspirin with a crude
  primary-prevention proxy (over-the-counter use missed, secondary
  prevention over-included) adds +1.04pp over the 2023 naive share
  (total 4.84pp over 2019). In the companion NHANES audit, counting
  prevalent primary-prevention-proxy aspirin adds a further 16.7pp
  over the 2023 prescription-avoid flagged share — a definitional
  scenario on a different dataset/base, **not addable to the MEPS
  3.80pp**.
- **Avoid-only endpoint:** an avoid+caution delta is **withdrawn** —
  the full Table 4 (with its age thresholds) was not built, so no
  such number is quoted. SGLT2-inhibitor any-use prevalence (a 2023
  caution class) is 3.21% for context only.
- **Baseline sensitivity (net delta):** 3.80pp broad proxy / 4.08pp
  with a crude PPI/NSAID duration qualification (began before survey
  year or missing = qualified; >8-week scheduled use unobserved).
  Deleting PPIs/NSAIDs from both lists gives 5.13pp — a deletion
  sensitivity, not a criteria definition, and not part of any range.
  A full dose/indication-qualified primary remains pending.
- **Forbidden language:** "newly inappropriate prescribing / newly
  at risk." The claim is reclassification by criteria revision with
  no prescribing change.

Companion NHANES 2017–Mar 2020 consistency check (same lists and
operationalization, earlier era, ≥65, n=2,411; not shipped or
reproduced by this package): 41.8% → 46.0%, gross newly flagged
+4.20pp/2.13M (n=126), glipizide incremental 2.21pp + prevalent
anticoagulant without glipizide 1.99pp. Because the drug lists are
shared, list errors are perfectly correlated across datasets; this
is an internal consistency check, not independent confirmation.

## Terms

- **Beers Criteria** — American Geriatrics Society list of medicines
  potentially inappropriate for most adults 65+; Table 2 is the
  avoid-in-most-older-adults list.
- **PIM** — potentially inappropriate medication (a drug on that list).
- **MEPS** — Medical Expenditure Panel Survey (Agency for Healthcare
  Research and Quality), a US survey of the civilian
  non-institutionalized population.
- **NHANES** — National Health and Nutrition Examination Survey.
- **pp** — percentage points. **Prevalent use** — already taking a
  drug; **initiation** — starting it. **De-flagged** — flagged under
  2019 criteria but not under 2023.
- **Taylor-linearized SE** — standard error by Taylor linearization,
  the standard method accounting for MEPS's clustered survey design;
  95% CIs are estimate ± 1.96×SE.
- **SGLT2i / PPI / NSAID / DOAC** — diabetes-drug / acid-suppressing /
  anti-inflammatory / direct oral anticoagulant classes. **OTC** —
  over the counter.

## Methods in brief

MEPS Household Component public-use files 2021–2023
([MEPS public-use files at AHRQ](https://meps.ahrq.gov/mepsweb/data_files/pufs/),
free, no registration; file IDs HC-229A/233, HC-239A/243,
HC-248A/251), downloaded fresh from AHRQ at reproduction; pooled
person weights divided by 3, Taylor-linearized SEs with MEPS
stratum/PSU design variables, domain age ≥65. Drugs matched by
word-boundary search on the generic-drug-name field (2.8% of all-age
prescription records unclassifiable). Drug lists double-coded
against the [2023 AGS Beers Criteria full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12478568/)
(Tables 2/4/8/9/10) and the
[2019 criteria](https://aging.rush.edu/wp-content/uploads/2021/06/Beers-Criteria-2019.pdf);
sliding-scale insulin is not ingredient-operationalisable and is out
of scope. Aggregates only; no participant data in this package.
NHANES companion numbers above are labelled as such and are not in
`results/results.json`.

## Novelty (search-bounded, no priority claim)

Searches on 2026-12-30 found no US nationally representative
2019→2023 reclassification, MEPS 2023-Beers full-criteria study, or
initiation-vs-prevalent quantification — a search-bounded negative,
not proof of priority; no "first" claim is made. Head-to-head
comparisons exist in
[Shanghai ischemic-stroke inpatients](https://pubmed.ncbi.nlm.nih.gov/40637921/)
(n=559, caution-inclusive, 38.82%→43.29%) and
[Lebanon psychiatric inpatients](https://link.springer.com/article/10.1186/s43045-024-00419-4)
(n=97, 97.9% avoid-flagged under both versions). Plain 2023 US
prevalence is already published
([Innes et al., JAMA Internal Medicine 2024](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/2820722),
NHANES ≥65, 44.6% Table-2 only excluding aspirin/warfarin/insulin —
not comparable to the 45.3% naive proxy here) and is not claimed.
The surviving contribution is the conditionality decomposition:
strict-unconditional zero, initiation-year artefact quantification,
and the definition ladder, in a US-national sample.

## Pending before Settled

Independent rerun from freshly downloaded MEPS data reproduced the
pre-fix headlines exactly, and the double-coding corrections above
were applied and rerun; still pending: a full
dose/indication-qualified baseline as primary, indication-exception
coding, shipping or retiring the NHANES companion arm, external
review, and a logged promotion. Status does not transfer through
citation, grouping, or linking. Corrections welcome via this
repository's issue tracker.

## Reproduction

`./reproduce.sh` — downloads the six MEPS public-use zips from AHRQ
into `data/` (not shipped; see `data/README.txt`), unzips, runs
`code/analyze_meps.py`, writes `results/results.json`, regenerates
the figure with `code/make_figure.py`, and asserts the headline
numbers. Requires python3, pandas, numpy, matplotlib (pinned in
`requirements.txt`), plus `curl` and `unzip`. Download is roughly
600 MB unzipped; the analysis takes a few minutes.

## How to cite

Patil, T. (2026). *Beers Criteria 2019→2023 reclassification: how
much is wording artefact?* [Preliminary, not peer-reviewed;
AI-assisted]. Biology Research Records,
https://github.com/TanmayPatil-1/biology-research-records
(`beers-2019-2023-reclassification/`), version and commit as read.
No DOI assigned. Quote numbers only with their definition-ladder
qualifiers.

## Licensing

Code MIT (`LICENSE-MIT`); text/figures/aggregates CC BY 4.0
(`LICENSE-CC-BY-4.0`). GitHub may not auto-detect the split license;
the two files govern. Source data (MEPS/AHRQ, NHANES/NCHS) under
their own terms, not relicensed.
