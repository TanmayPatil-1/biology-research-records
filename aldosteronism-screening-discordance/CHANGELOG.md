# Changelog — aldosteronism-screening-discordance package

**Status: Preliminary** — digital research record, not peer-reviewed,
not clinical guidance. Entries record reproduction evidence,
claims-audit evidence, and corrections only; no entry changes the
status label, and **no promotion is logged** unless an entry below
explicitly logs one. "Independent" means a separate team within the
same AI-assisted programme; it does not mean external peer review.
A future "Settled" label would likewise not mean peer review or
clinical guidance.

## 2026-12-30 — Package created (Preliminary)

- Initial package. Independent rerun: pending.
  Claims audit: pending. Owed gates: see `GATES.md`.
  Status remains **Preliminary**; no promotion is logged.

<!-- Correction entries: date, what changed, wording-only vs number,
old -> new value, which claims touched, status unchanged. Never
silently edit a published number. -->

## 2026-12-30 — Accessibility audit (wording only)

- README rewritten for plain language: jargon defined, headline
  numbers moved into a table (same values, traced to
  ../worker3-new-angles-a/REPORT.md), guideline/data links added,
  missing figure/reproduction stated explicitly. No number changed.
  Status remains **Preliminary — NOT publish-ready**; no promotion
  is logged.

## 2026-12-30 — Independent rerun + gates applied (numbers corrected, Preliminary)

- Fresh NHANES download (6 files incl. P_SLQ), own analysis code
  (`code/01_analysis.py`), design-based Taylor CIs (df=25),
  combination pills split into drug classes, OSA symptom-proxy
  sensitivities, stage2-or-medicated sensitivity, figure + alt text,
  one-command `reproduce.sh` with headline MATCH check.
- Number corrections vs cheap test: expanded antihypertensive list
  61.9%→61.8% (≥130/80, drug-row count); combo-pill class-splitting
  61.8/50.5/61.6% → 61.0/49.4/60.3%. OSA proxy (witnessed apnea
  ≥3 nights/wk; P_SLQ has no diagnosed-OSA item) → 52.9/41.9/51.1%.
  Pre-stated kill K1 (<35% diagnosed-only after OSA+combo) NOT
  triggered (51.1%). Stage2-or-medicated reading 13.3–15.3%
  diagnosed-only co-headlined as range lower bound; headline is now
  a bounded range with diagnosed-only leading, per attacker wound.
- Status remains **Preliminary**; no promotion is logged.

## 2026-12-30 — Accessibility audit (wording only, worker 4/7)

- Plain-language one-paragraph lead added before the headline;
  confidence intervals and Taylor linearization glossed; the
  7-column results table split into two narrower tables for
  mobile reading (same values). No number changed. Status
  remains **Preliminary**; no promotion is logged.
