# code/

- `analysis.py` — main label/concordance/bounds analysis (expects
  pre-downloaded `data/*.xpt`, writes `tables/`; topical-inclusive
  steroid set).
- `analysis2.py` — systemic-drug sensitivities, age-standardisation,
  indication checks (supersedes `analysis.py` drug sets where they
  differ; consolidation of the two scripts owed, see README).
- `make_figure.py` — Figure 1 from committed aggregates only.
- `check_headlines.py` — asserts README headlines vs `results/headline.csv`.

No participant rows or identifiers in outputs; SEQN is used only as
a merge key inside the analysis scripts. Aggregates only out.
