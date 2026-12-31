#!/usr/bin/env bash
# One-command reproduction for polysorbate-vaccine-own-naming from this folder.
# Runs in a scratch copy so committed snapshot results are never
# overwritten. Raw label documents go to scratch outside the package
# and are not committed (see data/README.txt).
# Live census re-fetch runs by default; figure regenerates from
# committed results/summary.json.
set -euo pipefail
cd "$(dirname "$0")"
command -v python3 >/dev/null || { echo "ERROR: python3 not found" >&2; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/polysorbate-vaccine-own-naming-scratch.XXXXXX")"
trap 'rm -rf "$SCRATCH"' EXIT
cp -r code results figures "$SCRATCH"/
export OPENBIOLOGY_SCRATCH="$SCRATCH/raw"
mkdir -p "$OPENBIOLOGY_SCRATCH"
cd "$SCRATCH"
python3 code/01_fetch.py
python3 code/02_analyze.py
python3 code/03_make_figure.py
echo "Compare live census counts above against the committed snapshot in README/results; drift = source data changed."
echo "REPRODUCE_STATUS=PARTIAL (live census classifier counts; committed amount is hand-checked, see README)"
