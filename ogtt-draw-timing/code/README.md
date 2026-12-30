# Code

- `analyze.py` — downloads public CDC XPTs (OGTT/DEMO/GLU/BMX, 2007–2016) to a scratch dir (argv 1; a fresh temp dir if omitted), computes the timing distribution (n=9,331), stepwise/base/strata-FE slopes and standardised prevalences (n=9,265), and writes aggregate tables to `../results/`. Asserts headline values and prints `HEADLINE_MATCH`.
- `figure.py` — renders `../figures/ogtt_timing.png` from `../results/by_timing_bin.csv` and `../results/by_cycle.csv`. Whiskers are 95% confidence intervals (1.96×SE).

Run both via `bash reproduce.sh` from the package root (see the main README). Rerunning overwrites `results/` and `figures/` in place.
