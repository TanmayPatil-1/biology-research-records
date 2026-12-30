#!/bin/bash
# Downloads public NHANES XPTs (DEMO/MCQ/SMQ 2007-08..2021-23, SPX 2007-12) to a temp dir,
# prints aggregates, writes results.json beside code/analysis.py. Requires python3, pandas, numpy.
# CDC downloads can be slow; allow ~10 min. No participant-level data are retained in this package.
set -e
cd "$(dirname "$0")"
python3 code/analysis.py
