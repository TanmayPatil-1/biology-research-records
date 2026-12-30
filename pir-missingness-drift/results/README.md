# results/

Aggregates only — no participant-level rows.

- `headline.csv` — tidy headline table (cycle, n, % missing, SE);
  every README/figure headline traces to a cell here.
- `by_cycle.csv` — full by-cycle aggregates (46 columns, wide;
  includes income-category distributions). Use `headline.csv` for
  the headline estimand.
- `strata.csv` — missingness by demographic/health strata
  (minimum cell n = 104).
- `ipw_bounds.json`, `bounds_composition.json` — IPW corrections,
  Manski bounds, composition checks quoted in the README.

2026-12-30 publish-lane corrections applied (see CHANGELOG). PIR 2003-04 headline regenerated from fresh DEMO_C (n=5,041, 5.89% SE 0.70); truncated 2003-04 strata rows removed. RA topical-inclusive steroid keys removed; systemic sensitivity retained.
