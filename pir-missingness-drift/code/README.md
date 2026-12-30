# code/

- `analyze.py` — by-cycle missingness + strata (downloads public CDC
  files; currently writes scratch `data/all.pkl` inside the package
  tree — consolidation to out-of-package scratch owed, see README).
- `analyze2.py` — IPW/bounds + monthly-income rescue (reads the
  pickle above).
- `analyze3.py` — gradient bounds/composition (relative `data/` path;
  consolidation owed).
- `make_figure.py` — Figure 1 from committed aggregates only.
- `check_headlines.py` — asserts README headlines vs `results/headline.csv`.

No participant rows or identifiers in outputs; SEQN is used only as
a merge key inside the analysis scripts. Aggregates only out.
