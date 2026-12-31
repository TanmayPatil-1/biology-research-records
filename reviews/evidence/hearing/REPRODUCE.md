# Reproduce the audit

The data folder contains published cells and aggregate sufficient statistics. The package contains no participant, PSU or stratum records. Only the two optional online commands require network access. The source register includes public URLs and SHA-256 digests for the survey, article, documentation and search responses.

## Offline

Run from the package directory using Python 3.11 or later.

```bash
python verify.py
```

This standard-library check profiles the intercept by bisection, independently checks the sign of nine fits, evaluates every rounding corner of the eight printed rates, and checks the weighted level, domain counts and paired standard errors. It uses the same aggregate inputs as the main calculation.

To rebuild every results table and the chart, use the versions in [requirements.txt](requirements.txt), tested with Python 3.12.14.

```bash
python -m pip install -r requirements.txt
python analyze.py
python figure.py
python verify.py
```

## Optional primary-source replay

```bash
python extract.py --refresh --out replay
python analyze.py --data replay --out replay_results
python crosscheck.py --refresh
```

The first command downloads the article and 29 public NHANES files, about 78 MB. It checks every digest and reads participants in memory. The third command independently computes the outcome and eligibility masks using per-ear sums, calculates paired variance from PSU totals and refits the primary model using an individual-score root solver. It downloads a subset of the same sources. Both also accept `--inputs /path/to/source-directory` instead of `--refresh` for the case-sensitive filenames in [sources.csv](sources.csv). No credential is needed. Changed source bytes stop the replay. Scripts do not contact authors or submit anything.

## Reading the exports

- [paper.csv](data/paper.csv) and [paper_context.json](data/paper_context.json) are extracted from Tables 2–4 of [Mo et al. 2024](https://doi.org/10.1186/s12889-024-18426-9), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The script normalizes whitespace, parses numbers and renames domains. Blank fields reflect omitted table quantities. Start 0 means pooled.
- [cycles.csv](data/cycles.csv) contains sample-weight checks and paired covariance summaries. [moments.csv](data/moments.csv) contains domain totals with weighted numerator Y, denominator W and their three design covariance terms. Start 2020 denotes the separate, overlapping 2017–March 2020 release. All other starts are two-year cycles.
- [agreement.csv](results/agreement.csv) compares reconstructed cells with the paper, including normal and full-design t intervals. [weights.csv](results/weights.csv) changes age, outcome or weight choices. [trends.csv](results/trends.csv) includes both pooled and within-band results. Only the printed coding targets the Table 3 scores.
- In [selection.csv](results/selection.csv), 7 and 4 denote the frequencies required in **both** ears. `drop8` removes only 8 kHz. `only666` accepts code 666 at unused frequencies while keeping other validity checks. `exam` restricts to CDC status complete. `repeat` uses the second 1 kHz reading in the outcome. Percentages are weighted and counts are unweighted.

The scripts are two computational checks by one AI-assisted workflow. They do not constitute independent human verification. All source and output checks are dated 31 December 2026 UTC.
