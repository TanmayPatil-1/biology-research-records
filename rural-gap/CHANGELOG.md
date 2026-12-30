# Changelog — rural-gap leveling-down replication package

**Status: Preliminary, exploratory descriptive replication/extension
record** — not peer reviewed, not clinical guidance, not causal.
Entries record packaging, rerun, and audit evidence only; no entry
changes the status label and no promotion is logged. Nothing here has
been published, posted, or sent anywhere.

## 2026-12-30 — House package drafted + independent rerun (Team PUBLISH-G2, Worker 3)

- Package built to the house standard (README with plain-language
  summary, Preliminary/AI disclosure up top, core-vs-appendix partition,
  absolute-levels-first tables, Figure 1 with descriptive alt text,
  `DATA_PROVENANCE.md`, MIT + CC BY 4.0 licenses with scope headers,
  pinned `requirements.txt`, one-command `reproduce.sh` with
  exit-status contract, `.gitignore` raw-format block, `data/` holding
  only `.gitkeep`). Aggregates only; no county-level rows, no raw
  microdata in the tree.
- **Independent rerun:** `code/analysis.py` written independently of the
  originating draft script (within-state demeaning instead
  of dummy-variable OLS), fresh download of
  `analytic_data2025_v3.csv` (SHA-256
  `5a129b856489fe6646013d7fcf85397dd576f6d67a65f5db72738a1df29643de`,
  pinned/asserted). All headline numbers reproduced exactly at reported
  precision: YPLL ratio tertiles 1.62 → 1.45 → 1.35 (n = 1,433),
  life-expectancy gap −4.5 → −3.9 → −3.1 y (n = 1,267), state-FE
  log-ratio −0.162 (clustered p = 1.5×10⁻⁵), population weighting
  strengthens, White level slope +0.537 vs Black +0.278 (leveling
  down), within-state absolute-gap slope null (p = 0.57), selection
  45.8% of counties / 97.7% of Black population. Twelve assertions in
  the script enforce these values on every run.
- Additions over the originating package: 95% CIs on all regressions,
  leave-one-state-out FE range (−0.183 to −0.153), common-sample
  (n = 1,235) tertile check, life-expectancy >90 y exclusion
  sensitivity, state-FE + Black-pop-weighted life-expectancy gap,
  Connecticut %rural-missing accounting (8 counties), Figure 1
  (absolute levels lead), full prior-art section with Cohen et al.
  2024 verified against PubMed (urban Black–White ASMR difference
  65.1 vs rural 46.1 per 100,000, 2015–19).
- Framing locks: absolute levels lead everywhere; "rural equity"
  framing barred; ecological/selection caveats inseparable from the
  headline; killed as novel discovery, survivor only as
  replication/extension. Status remains **Preliminary**; no promotion
  logged, no publish step taken.
