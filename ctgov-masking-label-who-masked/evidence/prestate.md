# Prestated definitions — masking label versus who-masked

Public copy of the definitions stated on 2026-12-30 before the
fresh census pull and uptake search, with internal working notes
removed. Status: Preliminary; produced with substantial AI
assistance directed by Tanmay Patil; a human second coder is
still owed.

## Question

ClinicalTrials.gov records a masking label (NONE / SINGLE /
DOUBLE / TRIPLE / QUADRUPLE) and, separately, who is masked.
The label's semantics are legitimate — it counts masked roles,
it does not name them. The question is what happens when the
label alone is read or republished as "single-blind" /
"double-blind" in the conventional participant sense.

## Uptake receipt definition (prestated, strict)

A cohort / meta-analysis / systematic review /
registry-characterisation paper that:

(a) classifies blinding/masking from the ClinicalTrials.gov
masking label alone (SINGLE/DOUBLE/TRIPLE/QUADRUPLE, or
relabelled single-/double-blind) without using the who-masked
field, and

(b) reports counts/shares whose participant-blinded
interpretation would materially change under the who-masked
field (material = at least 5 percentage points of its
denominator or at least 10% relative in the claimed blinded
count, estimable from census rates or the paper's own
denominator), and

(c) has quotable methods/results text.

Guides/textbook/glossary tables, label-only percentage tables
with no participant interpretation, and papers that do use the
who-masked field do not count as receipts; they are context and
counter-evidence respectively. Materiality estimated from
registry rates is a projection, not a recount of a paper's
trial list and not a receipt of a wrong participant count.

## Census and coding plan (prestated)

- Census spot-check: exact denominators for
  NONE/SINGLE/DOUBLE/TRIPLE/QUADRUPLE plus key who-masked
  cells; drift over 0.5% relative on headline cells would be
  flagged and rates re-derived.
- Second coder: re-derive the same systematic every-kth samples
  (n = 120/60/60) fresh; Coder A = lexicon/regex rules,
  Coder B = independent manual read of descriptions (AI,
  disclosed, same-agent limitation stated). Report agreement
  and Cohen's kappa per variable. A human coder remains owed;
  AI agreement does not substitute.
- Era/type breakdowns from the same census queries.
- Misclassification/fraud language barred throughout: the
  semantics are legitimate; only the label-only participant
  reading is at issue.
- Aggregates only in the shipped record; sampled
  titles/descriptions deleted after coding.
