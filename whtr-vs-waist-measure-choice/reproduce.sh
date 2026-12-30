#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
# Preliminary record - see README.md.
#
# What it does, end to end, with no other manual step:
#   1. Uses python3 as-is if numpy/pandas/matplotlib are importable;
#      otherwise installs pinned requirements.txt into a .venv in scratch
#      (a bare `pip install` fails on PEP 668 externally-managed Pythons).
#   2. Downloads fresh public NHANES XPT files (2017-Mar2020 P_* and
#      Aug2021-Aug2023 *_L: DEMO, BMX, GHB, BPXO) from CDC/NCHS into
#      scratch OUTSIDE this package (raw participant data is never
#      redistributed here). Public source: https://wwwn.cdc.gov/nchs/nhanes/
#   3. Runs code/analysis.py (results/*.csv + results.json, Taylor-
#      linearized design-based CIs) then code/make_figure.py.
#   4. Asserts regenerated headline numbers match the committed record
#      (code/check_headlines.py) and prints MATCH; exits nonzero otherwise.
#
# Needs: Python 3 and internet (CDC download; pip only if requirements
# are not already installed). Set NHANES_SCRATCH=/path to reuse downloads.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
if ! command -v python3 >/dev/null 2>&1; then
  echo "ERROR: python3 not found on PATH" >&2; exit 1
fi
PY=python3
if ! python3 -c "import numpy, pandas, matplotlib" >/dev/null 2>&1; then
  SCRATCH_VENV="${TMPDIR:-/tmp}/whtr-venv-$$"
  python3 -m venv "$SCRATCH_VENV"
  "$SCRATCH_VENV/bin/pip" install -q -r requirements.txt
  PY="$SCRATCH_VENV/bin/python"
fi
if [ -z "${NHANES_SCRATCH:-}" ]; then
  NHANES_SCRATCH="$(mktemp -d)"
  trap 'rm -rf "$NHANES_SCRATCH"' EXIT
fi
export NHANES_SCRATCH
mkdir -p "$NHANES_SCRATCH"
"$PY" code/analysis.py > "$NHANES_SCRATCH/analysis.log"
"$PY" code/make_figure.py
"$PY" code/check_headlines.py
echo "MATCH: headline numbers reproduced from fresh NHANES downloads."
