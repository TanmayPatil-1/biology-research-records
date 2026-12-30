#!/usr/bin/env bash
# One-command reproduction for benzodiazepine-boxed-harmonization-lag from this folder.
# Runs the independent fresh-download rerun (openFDA; aggregates only)
# and regenerates Figure 1 from aggregates.csv.
# Numbers: harmonized 414/496, residue 82/496 (41+41); original 121/126, repackager residue 77/370; top-4 62/82.
set -euo pipefail
cd "$(dirname "$0")"
command -v python3 >/dev/null || { echo "ERROR: python3 not found" >&2; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
python3 code/reproduce.py
python3 code/make_figure.py
echo "REPRODUCE_STATUS=OK (fresh-download rerun + figure; snapshot-dated counts may drift)"
