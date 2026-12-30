# Hand-validation codebook — n=30 stratified sample (2026-12-29 snapshot)

[Back to record README](README.md) · [Back to Biology Research Records — index of all records and their status labels](../README.md)

This file discloses exactly what was hand-coded for the pregnancy-registry
record, how the sample was drawn, who/what coded it, and what can and cannot
be reproduced from this package. The per-trial coded sheet is
[`results/hand_validation_n30_codes.csv`](results/hand_validation_n30_codes.csv)
(30 rows); its aggregates are
[`results/table15_hand_validation_publication.csv`](results/table15_hand_validation_publication.csv).
Run `python3 code/06_verify_hand_codes.py` to recompute the table-15 counts
from the coded sheet (no network, no dependencies beyond the standard library).

**Status: preliminary, single-coder, not independently adjudicated by a
human.** A blind AI second-coder replication of the n=30 registry coding
(2026-12-29) agreed 30/30 on event counts, verdicts, contamination, and
adverse/live-birth AE terms (κ=1.00) and 22/30 on denominator-verdict
labels (κ=0.56, disagreements definitional — the thresholds/reference
population for those labels are not stated in this codebook); its
abstract-level publication check could not validate the full-text
publication codes. A human second coder for this sample (and for the
contamination calls, publication check, and duplicate-pair adjudication)
is still owed before the record is treated as settled; see the PENDING
banner in [README.md](README.md).

## What was hand-coded, and what was not

Hand-coded (a coder read each sampled trial's full public ClinicalTrials.gov
record and, for the publication check, the located publication):

- participant-flow periods and every `pregnan*` reason-not-completed entry —
  the hand-true pregnancy-withdrawal count, whether the classifier's
  maximum-period count was exact, wish/attempt entries counted as
  pregnancies, sequential-period events the maximum-period rule missed, and
  overall/total periods that duplicate sub-periods;
- condition/intervention contamination (pregnancy as the enrolled population
  or treatment goal rather than an unintended in-trial event);
- the baseline female denominator (present / partial / missing-unlabelled /
  cohort-mix);
- **all** pregnancy/fetal adverse-event (AE) terms in the serious/other AE
  tables with affected counts — not only the classifier's term list — plus
  whether any live-birth AE term appeared and whether "congenital" hits were
  boilerplate/organ-system labels rather than fetal outcomes;
- publication check: whether a primary/longest-follow-up publication was
  found, the level checked (full text vs abstract only), and whether it
  reports a pregnancy count, any fetal outcome, or a live-birth count, or is
  silent / exclusion-or-contraception-mention only.

Not hand-coded: the cohort-wide counts (1,571 event trials; audited rate
7.20/1,000 women (cohort-mix average); adverse AE-term visibility 409/1,549 = 26.4% adjusted,
419/1,571 = 26.7% unadjusted; live-birth AE term 0/1,549 adjusted,
0/1,571 unadjusted) come from the committed scripts, not from this sample.
The sample's adverse-outcome share (13/30) is a validation estimate only and
is superseded by the population scan. The contraception classifier was not hand-validated in this n=30
sample; it was validated separately. History: the v1 keyword
classifier **failed** blinded validation (stratified n=100,
2026-12-29: contraception-required sensitivity 0.64 event / 0.74
non-event, specificity 1.00 in sample, exact tier agreement 67/100;
fresh n=199 replication: 0.707 / 0.783), and its keyword-hit rates
are superseded. The rebuilt v2 classifier then **passed** a fresh
held-out validation (n=199, disjoint from the n=100 tuning sample,
pre-registered thresholds, scored once; single blinded AI coder, not
human, no second coder — human second coder still owed):
contraception-required sensitivity 0.988 event / 0.999 non-event,
specificity 0.999 / 0.977, weighted exact tier agreement 0.973
(unweighted exact 191/199 = 0.960), κ_w 0.990; that set is now burned for tuning. Panel
required/tier percentages are therefore v2-validated eligibility-text
rates (42.5% vs 43.9%, sign of difference not established), with
dual-method (sensitivity 0.716 pooled) and male-partner (0.778
pooled) rows descriptive/cautioned; see the README panel validation
statement. Separately from this sample, the top-51 event
trials were hand-audited in full and all 1,571 trials were screened
(title/eligibility/condition/intervention/flow-group) for the
definite/probable contamination calls; the 22 definite-contamination NCT
identifiers and rationales are in `code/03_contamination_and_adverse_scan.py`.

## Sampling

- Frame: the 1,571 kept pregnancy reason-not-completed event trials on the
  2026-12-29 snapshot (unadjusted base; the sample predates the
  contamination-adjusted 1,549-trial visibility base, and 1 sampled trial is
  itself a definite-contamination IVF trial, excluded from the publication
  check denominator).
- Stratified random sample, 10 per maximum-period event-count stratum:
  S1 = 1 event (population N=899), S2 = 2–4 events (N=474),
  S3 = ≥5 events (N=198). Large-event trials were deliberately oversampled
  because event-weighted classifier error concentrates there.
- Draw: Python `random.Random(20261229).sample(pool, 10)` applied per
  stratum in the order S1, S2, S3, over the classified event-trial table in
  its snapshot row order. **Reproducibility limit:** the seed alone does not
  regenerate the sample from a fresh registry pull — the pool's row order and
  membership are snapshot-specific, and ClinicalTrials.gov changes daily.
  That is why the 30 sampled NCT identifiers are shipped in the coded sheet:
  they, not the seed, are the reproducible record of the sample.
- Weighting: inverse-probability weights are stratum N/10 (89.9 / 47.4 /
  19.8) and are shipped per row. Weighted percentages in table 15 weight the
  same 30 trials back to the 1,571-trial frame; unweighted proportions carry
  Wilson 95% intervals. At n=30 the intervals are wide — treat sample shares
  as validation checks, not population estimates.

## Coder and AI disclosure

Single coder, no human second adjudicator. (Blind AI replication
agreement statistics are in the status note above; two AI coders sharing
a codebook are not independent in the way a human adjudicator is.)
The coding was done by an AI agent (Muse, directed by Tanmay Patil,
2026-12-29) reading the public registry records and located publications;
see the AI-assistance disclosure in [README.md](README.md). Coder notes in
the sheet are short paraphrases written during coding, not verbatim registry
or publication text. Judgement calls (contamination, denominator verdict,
congenital-hit meaning, publication mention type) are therefore
single-coder AI judgements on public records and should be re-coded
independently before any citation or policy use.

## Publication-check method and limits

The primary results publication (plus longest follow-up where events occurred
in an extension) was located via registry references and Europe PMC search by
NCT identifier. Abstracts were checked for all located publications; open-access
full text was checked where available (13/24 located as first coded,
excluding the IVF trial; main texts of 4 of the 11 originally
abstract-only publications were searched on 2026-12-29, giving 17/24
main/full-text checks and 7/24 still abstract-level). Supplements
were only partly checked: 1/11 priority supplements retrieved
and searched on 2026-12-29 (STRATEGY-PI webappendix, no pregnancy
matches); 3 further supplements confirmed to exist but unretrieved
(REPLACE, AURORA 2, SLE-BRAVE-I; REPLACE appendix not retrieved or searched (publisher bot-wall as of 2026-12-29), not counted as silent or as a zero-hit finding); 7 abstract-only rows supplement
not-found (existence not established); supplements of the other 13 full-text rows inventoried 13/13 and supplement rows checked 9/13 on 2026-12-29 (8 text-searched: 6 via PMC OA files: CHORDS, EVOLVE-MS-1 interim, FUTURE 5, belimumab, deferiprone, e-cigarette, and ITCA 650 via publisher supplement, no pregnancy/fetal/live-birth matches, and SUPREME supplement searched, 1 pregnancy discontinuation (CORE, after Week 4, PASI90 fast responders, Fig S2), no outcome stated, other terms no hits; ravulizumab-301 appendix read in sections via PMC supplement file, pregnancy mention eligibility/contraception only, no pregnancy count or fetal/live-birth outcome statement in the sections read; no fetal/live-birth content in the searched/read material; FUTURE 5 supplementary CONSORT reports 1 placebo-arm pregnancy discontinuation), 4/13 no supplement in the retrieved PMC version, 0/13 confirmed but unretrieved. So "silent" means silent in the
searched material, not proven absent from every supplement. That recheck also found two pregnancy
discontinuation counts in CONSORT profiles (REPLACE main text only, STRATEGY-PI; REPLACE appendix not retrieved or searched (publisher bot-wall as of 2026-12-29), not counted as silent or as a zero-hit finding;
pregnancy-count reporting 9/24, including 1 found only in the FUTURE 5 supplementary CONSORT and 1 found only in the SUPREME supplement (1 pregnancy discontinuation, CORE after Week 4 among PASI90 fast responders, Fig S2, no outcome stated)) and one miscoded publication linkage,
now relinked in the coded sheet to the correct trial publications
(ASSURE, not AIM, abstract-level only; recheck attempted
2026-12-29, still abstract-only, supplement existence not established; and CHORDS, not the parallel CASTING paper miscoded for
it and mislabelled ENSEMBLE, a third trial — CHORDS main text reports
pregnancy discontinuation 10 (1.6%), no fetal/live-birth outcome, its
supplement searched 2026-12-29 via PMC OA files, no pregnancy/fetal/live-birth matches). The sole earlier partial fetal-outcome
statement was CASTING's, not the sampled CHORDS trial's, so any
fetal outcome is 0/24 and live-birth count 0/24 on searched material. PMIDs of the
checked publications are shipped in the coded sheet. No publication full text
or abstract text is redistributed here.

## Field definitions (`results/hand_validation_n30_codes.csv`)

One row per sampled trial. `Y`/`N` are yes/no; blank means not applicable or
none found.

Read each entry in full, with its labels and qualifiers, before quoting a number.

- **`nct_id`**
  - Definition: ClinicalTrials.gov identifier of the sampled trial (public ID; see redistribution note below).
- **`stratum`, `stratum_population_N`, `inverse_probability_weight`**
  - Definition: Event-count stratum (S1_1event / S2_2to4 / S3_5plus), its size in the 1,571-trial frame, and N/10.
- **`classifier_events_max_period`**
  - Definition: Script count: maximum single-period `pregnan*` reason-not-completed subjects.
- **`classifier_events_naive_sum`**
  - Definition: Script count: naive sum over all periods (double-counts overall/total periods).
- **`hand_true_pregnancy_withdrawals`**
  - Definition: Coder's count of true in-trial pregnancy withdrawals after reading all periods/reasons (wish/attempt and contamination entries excluded).
- **`event_verdict`**
  - Definition: EXACT, or the error type: UNDERCOUNT_SEQUENTIAL, OVERCOUNT_WISH, OVERCOUNT_WISH_AND_UNDERCOUNT_SEQUENTIAL, CONTAMINATED.
- **`contamination`**
  - Definition: NONE, or the target-population type (1 IVF/controlled-ovarian-stimulation trial in sample).
- **`wish_attempts_included_in_classifier`**
  - Definition: Wish/attempt/desire entries the classifier counted as pregnancies.
- **`sequential_events_missed_by_max_period`**
  - Definition: True events in sequential periods beyond the maximum period.
- **`overall_duplicate_period`**
  - Definition: Y if an overall/total period duplicates sub-periods (naive sum would double-count).
- **`female_denominator_classifier`**
  - Definition: Script-extracted baseline female count (blank = not extracted).
- **`female_denominator_hand_note`**
  - Definition: Coder's short note on the baseline sex measure.
- **`denominator_verdict`**
  - Definition: NONE (no problem found), PARTIAL_BASELINE_MINOR / PARTIAL_BASELINE / PARTIAL_BASELINE_MAJOR, MISSING_UNLABELED, or COHORT_MIX.
- **`artifact_strict_substring_DO_NOT_QUOTE`**
  - Definition: Whether the superseded strict substring search (live birth/miscarriage/stillbirth) hit. **Term-list artifact — do not quote** (see CHANGELOG.md); retained only to document the correction. All 30 are N.
- **`hand_adverse_fetal_outcome_ae_term`**
  - Definition: Y if any adverse fetal-outcome AE term (e.g. abortion spontaneous/induced, ectopic pregnancy, foetal death) with ≥1 affected participant appears in the AE tables, per coder reading.
- **`hand_adverse_fetal_detail`**
  - Definition: Coder's short list of those terms with affected counts. Affected participants cannot be linked to individual flow withdrawals.
- **`hand_live_birth_ae_term`**
  - Definition: Y if a live-birth AE term with ≥1 affected participant appears. All 30 are N. AE-term scope only — other registry fields were not coded for normal outcomes.
- **`congenital_term_meaning`**
  - Definition: For trials with a "congenital" hit: boilerplate/organ-system/participant-diagnosis meaning. All 7 hits were non-fetal.
- **`registry_coder_note`**
  - Definition: Short coder paraphrase note on the registry record.
- **`publication_found`, `publication_pmids`, `publication_level_checked`**
  - Definition: Located primary/longest-follow-up publication (Y/N), its PMID(s), and FULLTEXT / ABSTRACT / NONE.
- **`publication_reports_pregnancy_count`, `publication_pregnancy_count_value`**
  - Definition: Whether the checked text reports a pregnancy count, and the reported value as coded.
- **`publication_reports_fetal_outcome`**
  - Definition: N, PARTIAL_STATEMENT (outcome mentioned without counts by outcome), or PARTIAL_TARGET_OUTCOME (pregnancy is the trial's target outcome; the IVF trial).
- **`publication_live_birth_count`**
  - Definition: Y if a live-birth count is reported. All 30 are N.
- **`publication_mention_type`**
  - Definition: SILENT, EXCLUSION_ONLY, COUNT, COUNT_AND_OUTCOME_STATEMENT, TARGET_OUTCOME, or NO_PUBLICATION.
- **`publication_coder_note`**
  - Definition: Short coder paraphrase note on the publication check.

## Redistribution note (NCT/PMID identifiers)

No raw registry dump, no verbatim registry/publication text, and no
participant-level data are shipped. The coded sheet contains only derived
coder judgements plus public identifiers (NCT IDs of the 30 sampled trials,
PMIDs of checked publications) — the same identifier policy already used for
the 22 definite-contamination trials in `code/03_contamination_and_adverse_scan.py`,
extended to the validation sample so the hand coding can be checked trial by
trial against the public record. Anyone can re-fetch each record from
ClinicalTrials.gov by NCT ID under its Terms and Conditions
([ClinicalTrials.gov Terms and Conditions](https://clinicaltrials.gov/about-site/terms-conditions)); counts may have
drifted since the 2026-12-29 snapshot.

## Reproducibility limits, in one place

1. `reproduce.sh` does **not** regenerate the hand coding; it reruns the
   scripted cohort analyses on the live registry (counts will drift).
   `code/05_b3_source_tables.py` writes table 15 from hard-coded aggregate
   constants; `code/06_verify_hand_codes.py` verifies those aggregates
   against the shipped per-trial coded sheet.
2. The sample cannot be redrawn from the seed alone on a fresh pull (snapshot
   row order/membership); use the shipped NCT IDs.
3. Single AI coder, no human adjudication (blind AI replication:
   κ=1.00 on substantive registry fields, denominator-label κ=0.56);
   judgement fields may be wrong in ways a human second coder would
   catch.
4. Publication "silence" is bounded by searched-material availability;
   supplements/CONSORT appendices largely unchecked (1/11 priority
   supplements retrieved and searched, no pregnancy matches;
   3 confirmed-but-unretrieved (REPLACE appendix not retrieved or searched (publisher bot-wall as of 2026-12-29), not counted as silent or as a zero-hit finding); 7 abstract-only rows supplement
   not-found; supplements of the other 13 full-text rows inventoried 13/13 and supplement rows checked 9/13 on 2026-12-29 (8 text-searched: 6 via PMC OA files: CHORDS, EVOLVE-MS-1 interim, FUTURE 5, belimumab, deferiprone, e-cigarette, and ITCA 650 via publisher supplement, no pregnancy/fetal/live-birth matches, and SUPREME supplement searched, 1 pregnancy discontinuation (CORE, after Week 4, PASI90 fast responders, Fig S2), no outcome stated, other terms no hits; ravulizumab-301 appendix read in sections via PMC supplement file, pregnancy mention eligibility/contraception only, no pregnancy count or fetal/live-birth outcome statement in the sections read; no fetal/live-birth content in the searched/read material; FUTURE 5 supplementary CONSORT reports 1 placebo-arm pregnancy discontinuation), 4/13 no supplement in the retrieved PMC version, 0/13 confirmed but unretrieved;
   11/24 first abstract-only, 4 main texts since searched, 7/24
   still abstract-level incl. 1 abstract-level relinked row, ASSURE
   recheck attempted 2026-12-29, still abstract-only;
   1 further full-text row relinked, CHORDS).
5. AE affected counts are not linkable to flow withdrawals; the sample
   validates visibility coding, not person-level outcome accounting.
