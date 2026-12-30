#!/usr/bin/env bash
# One-command reproduction: bash reproduce.sh
# Preliminary record - see README.md. Exit 0 = FULL.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
if [ -z "${OPENBIOLOGY_SCRATCH:-}" ] && [ -z "${PAQ_SCRATCH:-}" ]; then
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/paq-domain-format-splice-scratch.XXXXXX")"
  export OPENBIOLOGY_SCRATCH
  trap 'rm -rf "$OPENBIOLOGY_SCRATCH"' EXIT
fi
SCRATCH="${OPENBIOLOGY_SCRATCH:-$PAQ_SCRATCH}"
mkdir -p "$SCRATCH" results figures
export MPLCONFIGDIR="$SCRATCH/.mplconfig" PIP_CACHE_DIR="$SCRATCH/.pipcache"
mkdir -p "$MPLCONFIGDIR" "$PIP_CACHE_DIR"
PY=python3
if ! python3 -c "import numpy,pandas,matplotlib" >/dev/null 2>&1; then
  python3 -m venv "$SCRATCH/.venv"
  "$SCRATCH/.venv/bin/python" -m pip install -r requirements.txt
  PY="$SCRATCH/.venv/bin/python"
fi
"$PY" code/reproduce.py
"$PY" code/make_figure.py
echo "REPRODUCE_STATUS=FULL"
