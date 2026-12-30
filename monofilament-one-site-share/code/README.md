# Code

- `analysis.py` — prevalence / association / missingness / site-level
  estimates (env `DATA_DIR`, `OUT_DIR`). Eligible = age ≥40 and
  MEC-examined (`RIDSTATR==2`).
- `attacker.py` — sensitivity/falsification checks: age-standardised cycle
  prevalence, left–right asymmetry, symptom gradient and adjusted symptom
  ORs, diabetes-category PRs, exactly-1-share sensitivities (cell-IPW,
  left-excess artifact bound, missingness tipping point, first-trial-only
  rule). Writes `attacker_checks.csv` to `OUT_DIR`. Run from package root;
  it execs the top of `analysis.py`.
- `figure.py` — Figure 1 from `results/prevalence.csv`
  (env `RESULTS_DIR`, `FIG_DIR`).
- `census.py` — archival provenance only, not standalone-runnable: it reads
  a saved Europe PMC response (`scratch/europepmc_q1.json`, not shipped),
  fetches PMC full texts, and writes a regex first-pass coding
  (`census_raw.csv`, not shipped). The shipped
  [`results/census_coded.csv`](../results/census_coded.csv) is the final
  manually reviewed coding. Manual coding decisions visible in that file's
  `note` column include: 1 bilateral-worded "≥1 on each foot" primary,
  1 implied ≥1 as the insensate component of a lower-extremity-disease
  composite, 1 count (worse foot) primary, 1 0-vs-4–6 contrast, 1 not
  codable, 1 missing-as-negative coding, and 3 foundational records added
  outside the primary query (flagged `no-foundational`). The census search
  itself is not rerun by `reproduce.sh`.
