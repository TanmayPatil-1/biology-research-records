#!/bin/bash
# Downloads public NHANES XPTs (DEMO/DR1TOT/BMX 2005-06..2021-23) to scratch
# outside results/, regenerates results/headline_results.csv, asserts headline.
# Requires python3, pandas, numpy (requirements.txt). CDC downloads can be slow.
set -e
cd "$(dirname "$0")"
export NHANES_SCRATCH="$(mktemp -d)"
trap 'rm -rf "$NHANES_SCRATCH"' EXIT
python3 code/analysis.py
