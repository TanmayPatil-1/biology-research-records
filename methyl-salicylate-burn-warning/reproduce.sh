#!/usr/bin/env bash
# One-command reproduction for methyl-salicylate-burn-warning from this folder.
# Runs the independent fresh-download rerun (openFDA; aggregates only)
# and regenerates Figure 1 from aggregates.csv.
# Numbers: neither-language 122/332, serious-burn naming 13/332; heat 210/332; allergy 70/332; NDC-listed 332/332.
set -euo pipefail
cd "$(dirname "$0")"
command -v python3 >/dev/null || { echo "ERROR: python3 not found" >&2; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
python3 code/reproduce.py
python3 code/make_figure.py
echo "REPRODUCE_STATUS=OK (fresh-download rerun + figure; snapshot-dated counts may drift)"
