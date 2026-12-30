# Changelog

## 2026-12-30 — Preliminary record packaged (status: Preliminary)
- Package built from HUNT-D2 worker 3 CGM/QBJ audit (2026-12-30), after an
  independent rerun by a second agent with its own openFDA queries reproduced
  every headline number exactly on the same snapshot (`meta.last_updated`
  2026-12-09): QBJ 1,617,364 reports (receipts 2023–2026; 2026 = Jan–Nov
  only, Dec = 0 in snapshot); exact generic `CONTINUOUS GLUCOSE MONITOR`
  capture 71.8% (456,078 missed); ladder to 99.96% with 9 exact strings;
  yearly capture 99.5% (2023) → 32.3% (2026 Jan–Nov, partial/backfilled).
- Correction carried from hunt: an earlier "~21% missed" figure was
  token/phrase search (78.3% capture), not exact search (71.8%); both are
  defined and kept separate in METHODS.md.
- Reporting-system framing only: no incidence/prevalence/risk or
  brand/manufacturer safety claim anywhere; 2026 always qualified as
  partial-year/backfilled naming artifact, Figure 1 2026 bar hatched.
- Aggregates only; no report-level records redistributed. `bash reproduce.sh`
  re-queries openFDA live and warns (not fails) on snapshot drift.
- "Independent" programme checks are separate AI agents, not peer review.
