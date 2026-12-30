# Gate evidence — ctgov-outcome-tier-not-posted (Preliminary)

Status: Preliminary. This file logs staging and gate
evidence only; it does not promote the record.

## Staging (2026-12-30)

- Built from an explicit allowlist (see repository layout
  in README.md); no working tree was swept.
- Aggregates only: no row-level registry data, trial
  identifiers, or free text in the package.
- Numbers carried unchanged from the frozen package
  (snapshot 2026-12-30); `results/tables.csv` is the
  canonical 73-row aggregate table.
- Slug `ctgov-outcome-tier-not-posted` checked against
  the live repository root listing at staging time:
  no collision (see staging report for head SHA and
  keyword scan). Re-check at landing minute; the
  repository is dynamic.
- Figure alt text (`figures/figure1_alt.txt` and the
  README image alt) lists every plotted value, checked
  against `results/tables.csv` / `results/summary.json`.

## Pending gates (not yet evidenced here)

- Independent human second coder, n >= 100
  (pass 2 shipped is a prestated rule coder, kappa 0.886).
- Independent rerun from shipped code, MATCH/DRIFT logged.
- Claims and accessibility audit verdict.
- Freeze-window refresh before any status change.
- Root index / manifest merge is a landing-lane step,
  done last, and is not part of this staged package.

## Kill triggers (prestated, none fired at snapshot)

- Human recoding: >=60% of stale shells documented
  not-yet-due / not-collected (observed 3/160 = 1.9%).
- A prior reporting-status-by-tier census surfaces.
- Stale, no-anticipated-date leg below 1,000 (observed 3,984).
