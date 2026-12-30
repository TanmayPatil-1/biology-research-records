#!/usr/bin/env bash
# One-command reproduction. Preliminary record - see README.md.
# Exit-status contract: exit 0 = FULL (every aggregate table and figure
# regenerated, all assertions passed, REPRODUCE_STATUS=FULL printed).
# Any failure (download, hash mismatch, assertion) exits non-zero and
# prints no FULL status; there is no partial mode for this record.
set -euo pipefail
cd "$(dirname "$0")"
if ! command -v python3 >/dev/null 2>&1; then
  echo "ERROR: python3 not found; install Python 3.12.3 (verified version) first." >&2
  exit 1
fi
export PYTHONDONTWRITEBYTECODE=1
# Raw CHR download goes to scratch OUTSIDE this package tree; only
# aggregate results/ and figures/ are written in-package.
if [ -n "${OPENBIOLOGY_SCRATCH:-}" ]; then
  : # user-chosen scratch: kept after the run, downloads can be reused
elif [ -n "${RECORD_SCRATCH:-}" ]; then
  OPENBIOLOGY_SCRATCH="$RECORD_SCRATCH"; export OPENBIOLOGY_SCRATCH
else
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/rural-gap-scratch.XXXXXX")"
  export OPENBIOLOGY_SCRATCH
  trap 'rm -rf "$OPENBIOLOGY_SCRATCH"' EXIT
fi
OPENBIOLOGY_SCRATCH="$(python3 -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$OPENBIOLOGY_SCRATCH")"
export OPENBIOLOGY_SCRATCH
case "$OPENBIOLOGY_SCRATCH" in
  "$PWD"|"$PWD"/*)
    echo "OPENBIOLOGY_SCRATCH must be outside this package folder: $OPENBIOLOGY_SCRATCH" >&2
    exit 1 ;;
  /*) : ;;
  *) echo "OPENBIOLOGY_SCRATCH must be an absolute path outside this package folder" >&2; exit 1 ;;
esac
mkdir -p "$OPENBIOLOGY_SCRATCH"
export TMPDIR="$OPENBIOLOGY_SCRATCH"
export MPLCONFIGDIR="$OPENBIOLOGY_SCRATCH/.mplconfig"
export PIP_CACHE_DIR="$OPENBIOLOGY_SCRATCH/.pipcache"
mkdir -p "$MPLCONFIGDIR" "$PIP_CACHE_DIR"
echo "Scratch (raw download, outside package): $OPENBIOLOGY_SCRATCH"
# Use system python3 only if it has the exact pinned versions; otherwise
# install requirements.txt into a .venv in scratch (no bare pip install:
# PEP 668 externally-managed Pythons reject it).
PY=python3
if python3 - <<'PYEOF' >/dev/null 2>&1
import importlib.metadata as m, sys
want = {"numpy": "1.26.4", "pandas": "2.1.4", "scipy": "1.11.4"}  # numeric pins exact;
    # matplotlib only draws the figure, any installed version is accepted here
    # (requirements.txt pins 3.8.4 for a clean install)
try:
    ok = all(m.version(k).split("+")[0] == v for k, v in want.items()) and bool(m.version("matplotlib"))
    sys.exit(0 if ok else 1)
except m.PackageNotFoundError:
    sys.exit(1)
PYEOF
then
  echo "Pinned dependencies already present; skipping install."
else
  if ! python3 -c 'import sys; sys.exit(0 if (3, 9) <= sys.version_info[:2] <= (3, 12) else 1)'; then
    echo "error: pinned requirements need Python 3.9-3.12 for a wheel install (verified on 3.12.3 only); this python3 is $(python3 -V 2>&1)." >&2
    exit 1
  fi
  echo "Installing pinned requirements into a .venv in scratch..."
  if [ ! -x "$OPENBIOLOGY_SCRATCH/.venv/bin/python" ]; then
    python3 -m venv "$OPENBIOLOGY_SCRATCH/.venv" || {
      echo "error: could not create venv (e.g. sudo apt install python3-venv), then re-run." >&2; exit 1; }
  fi
  "$OPENBIOLOGY_SCRATCH/.venv/bin/python" -m pip install -r requirements.txt
  PY="$OPENBIOLOGY_SCRATCH/.venv/bin/python"
fi
# Downloads the open CHR 2025 analytic CSV (no account) to scratch,
# verifies its SHA-256, recomputes every table/figure, runs assertions.
"$PY" code/analysis.py
echo "Done. Aggregates in results/, figures in figures/."
