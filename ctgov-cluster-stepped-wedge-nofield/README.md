# Cluster-randomized and stepped-wedge trials have no structured design value on ClinicalTrials.gov (Preliminary)

**Status: Preliminary** — research record / working analysis,
snapshot 2026-12-30. Not peer-reviewed. **Not clinical guidance.**
Preliminary means the checks and gates for this repository's
"Settled" label are not all met and logged for this record;
Settled, where other records carry it, is a repository checking
label and is **not peer review** either. Numbers here may change
as the registry updates.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's.
This record makes no first, discovery, or priority claim — the
absence of a registry code for cluster trials was named in print
in 2017 (see Sources). What is new here is the measured partition
of where the design is named in registry text, a quantified
recall floor, and hand-checked precision by text source.
Status does not transfer or inherit through citation, grouping,
or linking.

> **Read this first — qualifiers are inseparable from every number.**
> The counts are a **phrase cohort**: trials whose registry text
> contains cluster-randomized or stepped-wedge phrases. That is a
> floor, **not a true census** — true recall is unknown, because
> some trials name the design only in a protocol or publication,
> or use other words. The absence is by data-set design (the WHO
> registry data set has no unit-of-randomization item), **not
> sponsor non-compliance**. Hand coding was by a **single AI
> coder**; a human second coder is an open gate. Detailed-
> description-only records are dirtier (88.0% hand precision,
> cluster-only n=100; pooled with an independent AI
> replication 139 of 160 = 86.9%) and must carry that
> discount.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Claim](#claim) ·
[What this does not show](#what-this-does-not-show) ·
[Hand checks](#hand-checks) · [Methods](#methods) ·
[Words used](#words-used) · [Reproduce](#reproduce) ·
[Open gates](#open-gates-before-any-settled-consideration) ·
[Sources](#sources) · [AI-use disclosure](#ai-use-disclosure) ·
[License](#license) · [How to cite](#how-to-cite)

## In plain language

Most trials randomize individual patients. A **cluster-randomized
trial** instead randomizes groups — clinics, schools, villages —
so everyone in a group gets the same arm. A **stepped-wedge trial**
rolls an intervention out to groups in a randomized order, so
every group eventually receives it. These designs need different
statistics and are usually reviewed separately, so researchers
need to be able to find them in the trial registry.

On ClinicalTrials.gov there is no structured value to select
for either design (allocation, model, masking and purpose
fields exist; none of their values encodes cluster or
stepped-wedge, so the design is named only in free text,
including the design-model description field).
The structured design fields record allocation (randomized or
not), model (parallel, crossover, and so on), masking, and
purpose — none of their values means "cluster" or "stepped
wedge". The design is named only in free text, and it is
scattered: searching titles and summaries finds only part of the
phrase cohort, and even adding the detailed description misses
about 1 in 11 cluster phrase records and about 1 in 5
stepped-wedge phrase records that some other text field names.
The single biggest missed source is the design-model description,
a field a title-and-summary workflow never sees.

## Key numbers

Snapshot 2026-12-30, ClinicalTrials.gov API v2, interventional
trials only (471,652). "anyN" is the union of the 11 text sources listed in
Methods (four further sources were probed separately —
condition, arm label, intervention name, central contact —
with increments beyond any4 of at most 2 records each; they
are not included in anyN; the all-15-probed union is
5,019 cluster / 1,144 stepped-wedge); "any4" is brief title + official title + brief summary
+ detailed description. Machine-readable copies:
`results/key_numbers.csv` and `results/results.csv`; full
aggregates in `results/aggregates.json` and
`results/hand_aggregates.json`. The qualifier in each row is
part of the number in that row.

| Measure (qualifier inseparable) | Value |
|---|---|
| Cluster-randomized phrase cohort, anyN (11 text sources) — a floor, not a census | 5,017 records |
| Stepped-wedge phrase cohort, anyN — a floor, not a census | 1,143 records |
| Brief title names the design, cluster — share of anyN | 180 (3.6%) |
| Brief title names the design, stepped-wedge — share of anyN | 27 (2.4%) |
| Either title (brief or official), cluster / stepped-wedge | 35.8% / 22.8% of anyN |
| Brief summary, cluster / stepped-wedge | 44.1% / 36.5% of anyN |
| Keyword field, cluster / stepped-wedge | 326 (6.5%) / 83 (7.3%) of anyN |
| any4 (titles + summary + detailed), cluster — misses 471 anyN records | 4,546 (90.6% of anyN) |
| any4, stepped-wedge — misses 213 anyN records | 930 (81.4% of anyN) |
| Largest missed source beyond any4 (in recipe order): design-model description, cluster / stepped-wedge; hand precision 98.3% (59 of 60 cluster model-only records, single AI coder; pooled with independent AI replication 99 of 100) / no separate stepped-wedge precision (pooled stepped-wedge detailed-or-model stratum 92.0%, 92 of 100 across two AI codings) | +417 / +188 records |
| Naive default search `"cluster randomized"` (interventional) vs anyN — one US-spelling phrase, default-field semantics | 2,889 (57.6% of anyN) |
| Naive default search `"stepped wedge"` (interventional) vs anyN | 670 (58.6% of anyN) |
| Stepped-wedge any4 records not coded Randomized allocation (including allocation-missing) — invisible to a Randomized filter | 178 of 930 (19.1%) |
| Largest allocation×model cell, stepped-wedge any4 — no canonical cell | Randomized+Crossover, 247 of 930 (26.6%) |

No figure is included in this record; the table above is the
complete text version of the results.

Cumulative recipe (share of anyN found as sources are added):
titles+summary 3,197 cluster / 560 stepped-wedge → +detailed
4,546 / 930 → +model description 4,963 / 1,118 → +keyword, arm,
intervention, eligibility, and outcome text 5,017 / 1,143.

## Claim

> On ClinicalTrials.gov (snapshot 2026-12-30, interventional
> trials only), no structured allocation, model, masking, or
> purpose value encodes cluster-randomized or stepped-wedge
> design; the WHO Trial Registration Data Set v1.3.1, item 15
> (study design: allocation, masking, assignment, purpose —
> no unit-of-randomization item), accessed 2026-12-30.
> Design identity lives only in free text, scattered so that
> no title, brief-summary, or keyword source captures even
> half the phrase cohort (brief title 3.6% / 2.4%, either
> title 35.8% / 22.8%, brief summary 44.1% / 36.5%, keyword
> field 6.5% / 7.3% of anyN; detailed description alone
> reaches 56.3% / 58.3% and design-model description
> 32.0% / 63.9%). anyN is 5,017 cluster / 1,143
> stepped-wedge phrase records — a floor, not a census, and
> capture shares are of the anyN phrase cohort, not of all
> true cluster/stepped-wedge trials, whose total is unknown.
> A brief-title + official-title + brief-summary +
> detailed-description search (any4) misses 9.4% / 18.6% of
> anyN, with the design-model description the largest missed
> source beyond any4 in recipe order. This is a data-set
> design absence, not sponsor non-compliance, and the
> missing-code problem itself was named in 2017; the
> contribution here is the partition, recall floor, and
> per-source hand precision.

## What this does not show

- **anyN is not the true number of cluster/stepped-wedge
  trials.** Trials naming the design only in protocols or
  publications, or with other synonyms, are missed; recall
  against a publication gold set is an open gate. Bare "cluster"
  and "group-randomized" were not counted in the phrase cohort.
- **Not sponsor non-compliance.** There is no structured value
  to select; WHO Trial Registration Data Set v1.3.1, item 15
  defines study design without a unit-of-randomization item.
- **No modern victim cohort.** Keyword-only registry
  identification and a 2016 diabetes undercount are
  documented; no post-2017 cohort with a documented
  ClinicalTrials.gov missed-count was found in searches on
  2026-12-30. The 2017 diabetes figure (39 of 86) counts the
  word "cluster" anywhere in a registration across registries
  in 2016; it is not a ClinicalTrials.gov BriefTitle-only
  undercount, and no BriefTitle-only victim cohort was found.
  Bare "cluster" was not counted in the phrase cohort and its
  precision was not measured; it is known to retrieve
  non-design uses (e.g. "cluster of risk factors", "cluster
  sampling"). CONSORT title items apply to publication
  titles, not registry brief titles.
- **Detailed text is contaminated.** Detailed-only precision
  88.0% is cluster-only, n=100 systematic NCT-sorted sample
  (not random), single AI coder (background and
  reference-list mentions); pooled with an independent AI
  replication it is 139 of 160 (86.9%). Do not transfer
  summary precision to that stratum.
- **Hand coding is single-coder AI.** A crude rule coder agreed
  85–90% (kappa 0.46 / −0.03 / 0.36 by stratum) and is weak
  evidence, not leaned on.
- Relation to `ctgov-design-field-census` (Settled): that
  record measures internal incoherence of existing design
  values (records coded both randomized and single-group
  listing two or more arms); this record measures a missing
  value (no unit-of-randomization item) and where the design
  is named in text instead. Different mechanism; cross-linked
  to avoid duplicate-census reading. Cluster and
  stepped-wedge anyN overlap in 661 records; either-design
  anyN is 5,499 records, not the sum 6,160.

## Hand checks

Systematic NCT-sorted samples, single AI coder, strict-true
coding; aggregates in `results/hand_aggregates.json`.

| Stratum (qualifier inseparable) | Hand precision |
|---|---|
| Cluster, detailed-description-only (pool 1,349) — 9 false positives: prior/background trial 4, future-trial mention 3, reference list 1, explicitly not cluster 1; 3 ambiguous | 88 of 100 (88.0%, 95% CI 80.2–93.0) |
| Cluster, model-description-only beyond any4 (pool 417) — cleanest stratum | 59 of 60 (98.3%, 95% CI 91.1–99.7) |
| Stepped-wedge, detailed-or-model-only, no title/summary (pool 558) — quote pooled ~92%, not 95% | 57 of 60 (95.0%) first coding; 35 of 40 (87.5%) independent AI replication; pooled 92 of 100 (92.0%) |

Precision-adjusted estimate (labelled estimate, not a census;
assumes unvalidated strata at 95–99% precision; not a
confidence interval): cluster anyN 5,017 → about
4,665–4,816 truly self-described; stepped-wedge 1,143 →
about 1,056–1,109.

Allocation×model within any4, cluster: Randomized 4,363
(Parallel 3,578; Crossover 343; Factorial 137; Sequential 182;
Single Group 120), Non-randomized 72, NA 111. Stepped-wedge:
Randomized 752 (Parallel 219; Crossover 247; Sequential 232;
Single Group 37; Factorial 15), Non-randomized 75, NA 102.
No single structured value isolates either design, and the
allocation×model cross-tabulation within any4 shows no
canonical cell (largest stepped-wedge cell
Randomized+Crossover, 247 of 930 any4 records). Missing-value
note: allocation×model cells fall short of any4 totals by
3 cluster / 2 stepped-wedge records (missing allocation or
model); masking and purpose cuts likewise exclude missing
values.

## Methods

- Source: ClinicalTrials.gov API v2 `studies` endpoint,
  `countTotal=true`, `filter.advanced` Essie field queries,
  snapshot 2026-12-30, interventional only (471,652).
- Phrase sets: "cluster randomized", "cluster randomised",
  "cluster-randomized", "cluster-randomised"; "stepped wedge",
  "stepped-wedge". Searched in 11 text sources for anyN (brief
  title, official title, brief summary, detailed description,
  design-model description, keyword, arm description,
  intervention description, eligibility, primary outcome measure,
  primary outcome description).
- Structured-value inventory: allocation (RANDOMIZED,
  NON_RANDOMIZED, NA), model (PARALLEL, CROSSOVER, FACTORIAL,
  SEQUENTIAL, SINGLE_GROUP), masking, and purpose value pools
  are in `results/aggregates.json`; none encodes cluster or
  stepped-wedge.
- Same-query cells replicated earlier waves exactly (cluster
  any4 4,546; stepped-wedge any4 930; zero drift).
- Aggregates only; no participant-level data. Hand-coding
  record dumps were not retained.

## Words used

- **Cluster-randomized trial (CRCT):** groups (clinics, schools)
  are randomized, not individuals.
- **Stepped-wedge trial (SW):** groups cross from control to
  intervention in a randomized order over time.
- **Unit of randomization:** what gets randomized — a person or
  a group. The registry data set has no item for it.
- **Phrase cohort:** records whose text contains the searched
  phrases. A floor, not a census.
- **any4 / anyN:** any4 = brief title + official title +
  brief summary + detailed description; anyN = union of the
  11 text sources listed in Methods (four further probed
  sources excluded; see Key numbers).
- **Precision:** of hand-checked records in a stratum, the share
  that truly are the design.
- **Preliminary / Settled:** this repository's checking labels.
  Neither means peer-reviewed. See the status note at the top.

## Reproduce

One command, Python 3 standard library only; it queries the live
ClinicalTrials.gov API, so counts will drift from the
2026-12-30 snapshot as the registry updates:

```bash
python3 reproduce.py
```

It prints each cohort's aggregates and writes `aggregates.json`
next to the script (the frozen snapshot copy is
`results/aggregates.json`). It does not reproduce the hand
coding (single AI coder; results frozen in
`results/hand_aggregates.json`).

## Open gates before any Settled consideration

1. Human second coder, n≥100, including the detailed-only
   stratum (current: single AI coder).
2. Modern recall check against a publication gold set, beyond
   the 2016 diabetes study.
3. Wording lock: brief-vs-official title distinction kept,
   anyN never called a census, detailed-only false-positive
   discount applied wherever that stratum is quoted.

## Sources

- ClinicalTrials.gov API v2 (public data, U.S. National Library
  of Medicine): https://clinicaltrials.gov/api/v2/studies ·
  API documentation: https://clinicaltrials.gov/data-api/api
- WHO Trial Registration Data Set v1.3.1, item 15 (study
  design: allocation, masking, assignment, purpose — no
  unit-of-randomization item), accessed 2026-12-30:
  https://www.who.int/clinical-trials-registry-platform/network/who-data-set
- Grayling et al., Trials 2017 — stepped-wedge review searching
  registries with 20 keyword phrases:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC5251280/
- Diabetes cluster-trial review, Trials 2017 — 39/86 registered
  trials included "cluster"; registries "do not currently
  include a code for CRCT":
  https://ktisis.cut.ac.cy/bitstream/20.500.14279/29114/1/Kambanaros.pdf
- CONSORT stepped-wedge extension (Hemming et al., BMJ 2018)
  item 1a, design identification in the title:
  https://www.bmj.com/content/363/bmj.k1614
- MEDLINE cluster-trial hedge (2010):
  https://pubmed.ncbi.nlm.nih.gov/20158899/

## AI-use disclosure

This record was assembled by Muse AI agents directed by
Tanmay Patil on 2026-12-30: census queries, aggregation,
literature search, single-coder hand validation, and
accessibility packaging. No human second coder has reviewed the
hand codes. AI-agent checking within this programme is not
external peer review. See also `AI_DISCLOSURE.md`.

## License

Code (`reproduce.py`): MIT — see `LICENSE-MIT`.
Written notes and derived aggregate results (`results/`):
Creative Commons Attribution 4.0 International (CC BY 4.0) —
see `LICENSE-CC-BY-4.0`. ClinicalTrials.gov data are public
(U.S. National Library of Medicine); reuse with attribution to
ClinicalTrials.gov. Literature links are citations only and are
not relicensed here.

## How to cite

Patil, T. Cluster-randomized and stepped-wedge trials have no
structured design value on ClinicalTrials.gov
(`ctgov-cluster-stepped-wedge-nofield/`). Biology Research
Records, Preliminary record, 2026-12-30. Cite the repository
URL, version, and commit you read; no DOI assigned. Quote any
number only with its qualifiers: phrase cohort floor, not a
census; interventional only; snapshot 2026-12-30; absence by
data-set design, not sponsor non-compliance; hand coding single
AI coder; detailed-only precision 88.0% cluster-only (pooled 86.9%).
