#!/bin/bash
# One command: download public NHANES files to scratch, recompute aggregates,
# regenerate figure, assert README headlines. Delete scratch afterwards;
# only aggregates are retained in this package. Requires python3 + requirements.txt.
set -e
cd "$(dirname "$0")"
export NHANES_SCRATCH="${NHANES_SCRATCH:-/tmp/nhanes-copd-collapse-scratch}"
export AGG_OUT="$PWD/results/aggregates.csv"
python3 code/recompute.py
python3 code/make_figure.py
python3 code/check_headlines.py
echo "Raw scratch in $NHANES_SCRATCH — delete it; only aggregates are retained."
