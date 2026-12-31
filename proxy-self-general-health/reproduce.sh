#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
SCRATCH_DIR="${SCRATCH_DIR:-$(mktemp -d)}"
export SCRATCH_DIR OUTPUTS_DIR="${OUTPUTS_DIR:-results}"
python3 -m venv "$SCRATCH_DIR/venv" 2>/dev/null || true
if [ -x "$SCRATCH_DIR/venv/bin/python" ]; then PY="$SCRATCH_DIR/venv/bin/python"; "$PY" -m pip install -q -r requirements.txt; else PY=python3; fi
"$PY" analysis/analysis.py
