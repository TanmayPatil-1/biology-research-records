#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
SCRATCH="${OPENBIOLOGY_SCRATCH:-${RECORD_SCRATCH:-$(mktemp -d "${TMPDIR:-/tmp}/ckd-scratch.XXXXXX")}}"
SCRATCH="$(python3 -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$SCRATCH")"
case "$SCRATCH" in "$PWD"|"$PWD"/*) echo "ERROR: scratch must be outside package" >&2; exit 1;; esac
mkdir -p "$SCRATCH/data" "$SCRATCH/results"
PY=python3
if ! python3 -c 'import pandas,numpy' 2>/dev/null; then
  python3 -m venv "$SCRATCH/.venv"; "$SCRATCH/.venv/bin/python" -m pip install -r requirements.txt; PY="$SCRATCH/.venv/bin/python"
fi
CKD_SCRATCH="$SCRATCH" "$PY" code/download_nhanes.py
CKD_SCRATCH="$SCRATCH" "$PY" code/analyze_pooled.py --out "$SCRATCH/results/results_pooled.json"
echo "Outputs in $SCRATCH/results (shipped results/ not overwritten)"
echo "REPRODUCE_STATUS=FULL"
