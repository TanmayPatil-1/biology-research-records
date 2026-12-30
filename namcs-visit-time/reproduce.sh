#!/usr/bin/env bash
# One-command reproduction: bash reproduce.sh
# Preliminary record - see README.md. Exit 0 = FULL (or MATCH/DRIFT printed for live sources).
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
if [ -z "${OPENBIOLOGY_SCRATCH:-}" ]; then
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/namcs-visit-time-scratch.XXXXXX")"
  export OPENBIOLOGY_SCRATCH
  trap 'rm -rf "$OPENBIOLOGY_SCRATCH"' EXIT
fi
mkdir -p "$OPENBIOLOGY_SCRATCH"
PY=python3
if [ -s requirements.txt ] && grep -qv '^#' requirements.txt; then
  if ! python3 -c "import numpy,pandas" >/dev/null 2>&1; then
    python3 -m venv "$OPENBIOLOGY_SCRATCH/.venv"
    "$OPENBIOLOGY_SCRATCH/.venv/bin/python" -m pip install -r requirements.txt
    PY="$OPENBIOLOGY_SCRATCH/.venv/bin/python"
  fi
fi
"$PY" code/reproduce.py
echo "REPRODUCE_STATUS=FULL"
