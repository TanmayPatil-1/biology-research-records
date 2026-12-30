#!/bin/sh
# One-command reproduction: fresh CDC/NCHS downloads into data/ (not shipped),
# analysis, aggregate results + figure, MATCH asserts. Aggregates only --
# delete data/*.xpt before any public staging; no raw microdata may ship.
set -eu
cd "$(dirname "$0")"
mkdir -p data results figures
python3 code/analyze.py
echo "REPRODUCE OK (MATCH asserts passed; see results/summary.json)"
