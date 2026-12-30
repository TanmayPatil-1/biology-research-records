#!/usr/bin/env bash
# One-command reproduction: bash reproduce.sh
# Downloads public CDC NHANES files to a temp scratch folder
# (deleted on exit; aggregates only), recomputes
# results/aggregates.csv, regenerates Figure 1, asserts headlines.
# Census is manual coding, NOT rerun here.
set -euo pipefail
cd "$(dirname "$0")"
python3 code/analysis.py --out results/aggregates.csv
python3 code/make_figure.py
python3 code/check_headlines.py
echo "REPRODUCE_STATUS=FULL"
