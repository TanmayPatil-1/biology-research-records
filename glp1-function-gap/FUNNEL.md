# Funnel definition (frozen pull 2026-12-29T22:26Z)

Source: ClinicalTrials.gov API v2, interventional studies, intervention query
`semaglutide` and `tirzepatide` separately, **no condition filter at query
stage**, deduped by NCT number. Machine-readable version:
`results/funnel.csv`; pull metadata: `results/pull_metadata.json`;
implementation: `code/01_rebuild_funnel.py`.

On a phone, this table may scroll sideways; read each row in full, with its labels and qualifiers, before quoting a number.

| Step | Criterion | Remaining |
|---|---|---:|
| 0 | Deduped NCTs, interventional, semaglutide/tirzepatide intervention query | 891 |
| 1 | Start date 2019-01-01 to 2026-12-29 | 757 |
| 2 | Adult population: minimumAge ≥18, or blank minimumAge with eligibility text / standard ages indicating ≥18 | 722 |
| 3 | Obesity population: condition list names obesity/overweight **or** title names obesity/overweight (BMI ≥27 eligibility alone is insufficient; sensitivity only) | 363 |
| 4 | Semaglutide/tirzepatide named in interventions | 315 |
| 5 | Phase 2/3 only (phases subset of {PHASE2, PHASE3}) | 153 |
| 6 | Enrollment ≥100 | 121 |
| 7 | Not withdrawn | 121 |
| 8 | Duration ≥52 weeks (proxy: maximum primary-outcome timeframe; else maximum primary/secondary timeframe; else start to primary completion) | **56** |

## Adjudication notes

- Eligibility-text age parsing (step 2) recovers STEP 9 (NCT05064735) and
  REDEFINE 1 (NCT05567796), both with blank minimumAge.
- Condition-or-title adjudication (step 3) recovers STEP-HFpEF DM
  (NCT04916470, condition list omits obesity) and BrightGene BGM0504 in
  type 2 diabetes with obesity (NCT07743983). Excluding NCT07743983 gives
  the n=55 sensitivity set (`results/included55_list.csv`), identical in
  every numerator.
- Broadening step 3 to BMI ≥27 eligibility alone gives n=62 (adds
  T2D/NASH/TAVR/menopause enrichment trials) and changes no zero; it is a
  sensitivity denominator only, since BMI enrichment is not an obesity
  trial.
- Outcome universe: all primary + secondary + other outcomes in the current
  registry record at pull date (1,211 rows in
  `results/outcomes_dual_extract.csv`). Handling rules for composites,
  peak VO2, activity, patient-reported instruments, and lean-mass terms are
  prespecified in the header of `code/02_dual_extract.py`.

## Per-step NCT lists (selection-replay aggregates)

Which records left at each step is shipped, as public registry
identifiers only (NCT numbers + derived reason codes; no titles,
conditions, eligibility text, contacts, or participant data):

- `results/funnel_records.csv` — one row per deduped NCT (891):
  `last_step_passed`, `excluded_at_step`, `exclusion_reason_code`,
  `exclusion_detail`, `included`. The 56 included rows are exactly
  `results/included56_list.csv`'s NCT set.
- `results/funnel_step_survivors.csv` — long-form per-step survivor
  lists (`step`, `nct`): 891 / 757 / 722 / 363 / 315 / 153 / 121 /
  121 / 56 rows for steps 0–8, nested by construction.
- `results/funnel_exclusion_counts.csv` — per-step entering /
  excluded / remaining counts, split by exclusion-reason code
  (e.g. step 3: 298 no obesity condition-or-title + 61 BMI ≥27
  eligibility only; step 8: 7 ≤12w, 16 12–26w, 23 26–40w, 19 40–52w).
- `results/funnel_exclusion_audit_sample.csv` — sampled exclusion
  audit: 54 excluded NCTs stratified by step (5/10/12/5/5/5/0/12 for
  steps 1–8; step 2 includes all 4 blank-minimumAge cases, step 3
  half BMI-only, step 8 half 40–52w near-misses; deterministic
  sha256-seeded selection, seed 20261229) plus the 4 adjudication
  recoveries above as included controls, each rechecked against the
  live ClinicalTrials.gov record with the step criteria recomputed
  from the registry fields. Agreement 54/54 excluded (live first
  failed step = frozen exclusion step in every case) and 4/4
  controls still pass all steps, checked 2026-12-30 UTC (hours after
  the frozen pull; later rechecks may drift as records update).
- `code/04_funnel_lists.py` regenerates the three list/count files
  from `trials_all_pulled.csv` (withheld frozen file, hash in
  `data/README.txt`, or a live regeneration via
  `code/01_rebuild_funnel.py`).

Boundary, unchanged in substance: these lists make the *selection*
auditable record-by-record and spot-checkable against the live
registry, but deriving the underlying flags (adult, obesity,
duration proxy) from raw API payloads still needs the withheld
all-pulled tables or a live re-pull, which will drift.
