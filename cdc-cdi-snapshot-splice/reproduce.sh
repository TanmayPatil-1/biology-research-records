#!/bin/bash
# One command: bash reproduce.sh
# Runs aggregate-only Socrata queries against the live CDC table and prints
# JSON. Compare with results/results.json (snapshot retrieved 2026-12-30);
# CDC refreshes the table, so a later run may differ.
set -euo pipefail
cd "$(dirname "$0")"
python3 code/reproduce.py
python3 code/02_make_figure.py
echo "Done. Compare the JSON above with results/results.json."
