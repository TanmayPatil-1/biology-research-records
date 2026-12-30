# PRESTATE — colchicine-label-pool

Kill criteria pre-stated before the tests were run (2026-12-30),
verdicts appended after each stage. Kills are reported, not deleted.

- K1: label/guideline ratio <1.5× under the strictest plausible
  "multiple risk factors" reading → KILL. Verdict: does not fire.
  Headline ≥3-of-5 ratio 3.34× the CAD pool; even the ≥4 strict
  sensitivity is 1.87×.
- K2: hsCRP split trivial (<10% or >90% of CAD pool below 2 mg/L) →
  KILL. Verdict: does not fire numerically (42.5% in 2017–Mar2020,
  49.3% in 2021–23, of CAD with hsCRP measured), but the hsCRP leg is
  demoted to a conditional sensitivity regardless: ACC 2025 does not
  state an hsCRP gate for colchicine (see GATES.md).
- K3: prior crossed label × guideline × trial census found → KILL.
  Verdict: not found in searches 2026-12-30 (see GATES.md); the CAD
  census leg is owned (JACC Advances 2025) and the qualitative
  label-broader-than-trials point is owned in reviews.
- K4: risk-factor-count sensitivity flips K1 → KILL. Verdict: does
  not fire; ≥4 / ≥3 / ≥2 readings (29.6M / 53.1M / 101.0M) all
  exceed the CAD pool. The ≥2 maximum reading is a labelled
  sensitivity only, never the headline.
- K5: trial-like cell n<100 → KILL. Verdict: does not fire (n=245).
- Label-definition check: if the FDA label or reviews define
  "multiple risk factors" (list, count, or risk floor), the ladder
  collapses to that reading and the record is re-scoped or killed.
  Verdict so far: no definition in the label (rev. 8/2024), original
  06/2023 label, approval letter, or summary/CDTL review — the phrase
  was applicant-proposed verbatim. Full FDA clinical review not yet
  read; that residual is a gate, and provenance wording stays bounded
  until it is read.
- Payer fork (pre-stated before the census): if ≥85% of codable payer
  documents restrict to secondary prevention (codable n≥20), the
  operationalisation leg dies and the record is killed or reduced to
  evidence-transport only. Verdict: does not fire. Census of 25
  codable documents: 11/25 (44.0%) secondary-only, 14/25 (56.0%)
  retain the multiple-risk-factor arm; all sensitivities keep the
  retained share at 45–59%. Convenience sample; documents are not
  covered lives.
- Single-estimand rule: one headline estimand only (≥3-of-5 stress
  test). Opposite-signed or maximum-reading numbers (≥2/101.0M,
  hsCRP) are labelled sensitivities; co-headlining them is a framing
  kill.
