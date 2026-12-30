# Data dictionary — htn-session-screening/results/

Aggregate outputs only; no participant-level data.

- `htn_session_results.csv`: one row per `block` (era/device/stratum,
  e.g. `mercury1118_untreated`, `paired1718_untreated`,
  `osc2123_untreated`) × `outcome` (`htn130`/`htn140` = measured BP
  ≥130/80 / ≥140/90 mmHg at one visit, in %; `ohtn*` = same on the
  oscillometric device; `sbp`/`dbp`/`osbp`/`odbp` = mean systolic /
  diastolic BP in mmHg; `d_*` = within-person oscillometric-minus-
  mercury difference).
  `sess0`/`sess1`/`sess2` = morning/afternoon/evening: `*_est`
  survey-weighted level (% or mmHg per outcome), `*_se` standard
  error, `*_n` people with BP measured. In Aug 2021–Aug 2023 blocks
  only `sess0` (morning) and `sess1` (afternoon/evening combined)
  exist; `sess2` columns are blank.
  `sess1`/`sess2` (no suffix) = adjusted afternoon/evening minus
  morning (percentage points for label outcomes, mmHg for means),
  with `*_lo`/`*_hi` (95% CI) and `*_p`. `eve_aft` = adjusted
  evening minus afternoon. `n` = people in the adjusted model.
- `meta.json`: sample counts by era/session/stratum and mean BP
  reading counts by cycle × session (keys `0.0`/`1.0`/`2.0` =
  morning/afternoon/evening).
- `htn_heldout_falsification.csv`: one row per `block` × `outcome`
  from `analysis/03_heldout_falsification.py`, all adults.
  Blocks: `heldout_2007_10_all` and per-cycle
  `heldout_2007-08_all` / `heldout_2009-10_all` (mercury),
  `heldout_2021_23_all` (oscillometric, `sess1` = afternoon/evening
  combined vs morning, no `sess2`), and
  `falsification_2011_18_all` (outcomes `diagnosed` = ever told
  they had hypertension, `med` = now taking BP medication,
  `height_cm` = measured height in cm). `htn130` = measured BP
  ≥130/80 mmHg at one visit; `bp_sy` = mean systolic BP.
  `units` = `pp` (percentage points) for label outcomes, `mmHg` /
  `cm` for means. `n_attended` = adults in the sample;
  `sess0/1/2_crude_pct` and `sess0/1/2_n` = survey-weighted crude
  % and people with the outcome measured, by session
  (morning/afternoon/evening); `n_model` = people in the adjusted
  model; `sess1_adj` / `sess2_adj` = adjusted afternoon / evening
  minus morning in `units`, with `*_se`, `*_lo`/`*_hi` (95% CI),
  and `*_p`.
