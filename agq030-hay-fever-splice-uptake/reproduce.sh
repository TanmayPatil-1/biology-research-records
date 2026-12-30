#!/usr/bin/env bash
# One-command reproduction: bash reproduce.sh
# Downloads the public CDC NHANES files to a temporary scratch folder
# (deleted on exit; nothing participant-level is kept or redistributed),
# recomputes results/aggregates.csv, regenerates Figure 1, and asserts
# the headline values. The literature census is manual coding and is
# NOT rerun here (see README, Methods).
# Requires: bash, python3 with pandas and numpy (requirements.txt).
set -euo pipefail
cd "$(dirname "$0")"
python3 code/analysis.py
python3 code/make_figure.py
python3 code/check_headlines.py
echo "REPRODUCE_STATUS=FULL"
