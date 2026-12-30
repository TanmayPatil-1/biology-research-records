# Data dictionary — wbc-session-labels/results/

Aggregate outputs only; no participant-level data. Units depend on
`outcome`: `leukocytosis` / `leukopenia` values are survey-weighted
percentages (%), and adjusted effects are percentage points (pp);
`wbc` values and effects are ×10⁹/L (written "k" in the README).

- `per_cycle.csv`, `nhblack_by_cycle.csv`: one row per cycle × outcome.
  `morn`/`aft`/`eve` = survey-weighted morning/afternoon/evening level
  (% or ×10⁹/L per above); `*_se` standard error; `*_n` people;
  `*_events` label events (blank for the WBC-mean outcome);
  `adj_aft`/`adj_eve` = adjusted afternoon/evening minus morning
  (pp or ×10⁹/L), with `*_se`, `*_p`, `*_lo`/`*_hi` (95% CI);
  `adj_eve_aft` = adjusted evening minus afternoon; `n_adj` = people
  in the adjusted model; `powered_eve` (NH Black file) flags whether
  the evening cell was considered powered.
- `pooled_sensitivities.csv`: same effect columns by `subset`
  (e.g. pooled all cycles, excluding one cycle); `aft`/`eve` here are
  the adjusted effects vs morning, not levels.
- `interactions.csv`: cycle × session joint tests (`chi2`, `df`, `p`);
  estimate columns are blank where not applicable.
- `results.json`: machine-readable bundle of the same outputs,
  including heterogeneity and the non-Hispanic Black subgroup rows
  (`cycle` = `pooled` / `excl_2013-14` for pooled rows).
