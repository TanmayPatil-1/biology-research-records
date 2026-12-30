# PRESTATE (public copy) — arm-title join deepen

Written 2026-12-30T17:53Z, before any pull, coding, or search
for this round. This public copy removes internal working
notes (unrelated held-topic lists and internal scoring);
the estimand, legs, and thresholds below are as pre-stated.
Aggregates + NCT IDs/codes only; sampled titles and ID lists
held in temporary scratch and deleted after coding.
Coder disclosure, pre-stated: fresh coding is by an AI coder
versus a deterministic rule coder. That is not human second
coding, and the human-coder gate is not claimed lifted.

Prior state entering this round: census 81,671 trials with
results, 80,410 with arms + flow groups, raw exact title-set
join 36.46%, normalized 60.53%, case-only +23.2pp, unjoined
exact+fuzzy@0.5 25,607 (31.85%), positional-wrong 2,097
(2.6% of arm+flow, 4.3% of set-exact). Earlier multi-category
coding was unreliable (kappa 0.257 AI-vs-rule), so category
shares were not quotable. Positional sample 30/30 material.
Known uptake: Scientific Data 2024 + PHUSE 2024 BioBERT
pipelines; Valency ivbench fuzzy matched 71.9% of treatment
arms.

## Estimand (unchanged)

No shared arm identifier links protocol armGroups to results
modules (groupIds are module-local). Measure the join cost of
naive parser routes only. Never sponsor error, inconsistency,
non-compliance, or quality. Qualifiers inseparable from every
number.

## New legs (pre-stated)

L1. Independent rerun, fresh ClinicalTrials.gov API v2
download, own code: headline cells (census, arm+flow,
raw/normalized exact, ladder, fuzzy@0.5 unjoined,
positional-wrong) + era x sponsor partition.

L2. Binary material-swap coding replacing the multi-category
taxonomy for the quotable claim. MATERIAL = positional pairing
(i-th protocol arm with i-th flow group) assigns at least one
arm to a flow group of different treatment/control/dose/
regimen/period identity, OR the mapping is not determinable
from titles alone. SAFE = positional pairing is
identity-correct despite wording differences, mapping
determinable from titles. Sample n=180 fresh (seed 20261232):
100 same-count mismatch + 50 set-exact-reordered (binary-coded,
n=150 for kappa) + 30 diff-count (regroup, count only,
excluded from kappa). Rule coder deterministic, written
before seeing sample titles, applied blind.

L3. Consequence: positional-join wrong-arm rate with explicit
denominators (per arm+flow trial, per set-exact trial, per arm
position) + sample-based extension to same-count mismatches
(MATERIAL share x 20,831, with CI) = total positional-fallback
exposure. Effect-direction flips: among two-arm
set-exact-reordered trials with numeric first-outcome values
for both groups, share where values differ (positional join
flips the sign of the difference by construction) + median
relative difference. Aggregates only.

L4. Uptake: targeted search for additional documented
programmatic arm joining or wrong published numbers beyond
the three known sources.

## Kill / cap criteria (pre-stated, before results)

K1. Replication: normalized exact >= 90%, or drift > 5pp
toward triviality vs 60.53%, kills the headline. Drift < 1pp
passes; 1–5pp requires a qualifier.

K2. Consequence floor: exact+fuzzy unjoined < 5% AND
positional-wrong < 0.5% caps the claim as trivial.

K3. Binary reliability: AI-vs-rule kappa >= 0.75 AND agreement
>= 90% on n >= 120 is a strong pass; kappa 0.6–0.75 is a
partial pass; kappa < 0.6 means the binary fix failed.
AI-vs-rule is not human inter-rater reliability; a human
second coder remains owed regardless.

K4. Materiality floor: MATERIAL share among same-count
mismatches < 10% AND positional sample < 80% material weakens
the consequence leg materially.

K5. Effect-flip floor: if < 50% of estimable two-arm
positional trials have differing outcome values, drop the
flip leg.

K6. Uptake: no new receipt and no peer-reviewed wrong number
caps the uptake claim at the prior level. A peer-reviewed
wrong published number would strengthen it.

K7. Novelty: a prior published census of the exact arm-title
join rate caps the novelty claim.

K8. Scope: unjoined/positional confined to one era/sponsor
cell covering < 5% of the universe caps the scope claim.
