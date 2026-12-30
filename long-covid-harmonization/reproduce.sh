#!/usr/bin/env bash
# One-command reproduction. Preliminary record - see README.md.
# Downloads open CDC/NCHS public-use files (~180 MB) to scratch OUTSIDE
# this package; only aggregate results/ and figures/ are written in-tree.
# Participant-level files never enter the package tree.
set -euo pipefail
cd "$(dirname "$0")"
command -v python3 >/dev/null 2>&1 || { echo "ERROR: python3 not found; install Python 3.12.3 (verified version) first" >&2; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
if [ -n "${OPENBIOLOGY_SCRATCH:-}" ]; then
  : # user-chosen scratch: kept after the run, downloads reusable
else
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/long-covid-harmonization-scratch.XXXXXX")"
  export OPENBIOLOGY_SCRATCH
  trap 'rm -rf "$OPENBIOLOGY_SCRATCH"' EXIT
fi
OPENBIOLOGY_SCRATCH="$(python3 -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$OPENBIOLOGY_SCRATCH")"
export OPENBIOLOGY_SCRATCH
case "$OPENBIOLOGY_SCRATCH" in
  "$PWD"|"$PWD"/*) echo "OPENBIOLOGY_SCRATCH must be outside this package folder: $OPENBIOLOGY_SCRATCH" >&2; exit 1 ;;
  /*) : ;;
  *) echo "OPENBIOLOGY_SCRATCH must be an absolute path outside this package folder" >&2; exit 1 ;;
esac
mkdir -p "$OPENBIOLOGY_SCRATCH"
export TMPDIR="$OPENBIOLOGY_SCRATCH" MPLCONFIGDIR="$OPENBIOLOGY_SCRATCH/.mplconfig" PIP_CACHE_DIR="$OPENBIOLOGY_SCRATCH/.pipcache"
mkdir -p "$MPLCONFIGDIR" "$PIP_CACHE_DIR"
echo "Scratch (raw downloads/intermediates, outside package): $OPENBIOLOGY_SCRATCH"
# Use system python3 only if exact pins present; else install into .venv in scratch.
PY=python3
if python3 - <<'PYEOF' >/dev/null 2>&1
import importlib.metadata as m, sys
want = {"numpy": "1.26.4", "pandas": "2.1.4", "matplotlib": "3.8.4"}
try: sys.exit(0 if all(m.version(k).split("+")[0] == v for k, v in want.items()) else 1)
except m.PackageNotFoundError: sys.exit(1)
PYEOF
then echo "Pinned dependencies already present; skipping install."
else
  python3 -c 'import sys; sys.exit(0 if (3,9) <= sys.version_info[:2] <= (3,12) else 1)' || {
    echo "error: pinned requirements need Python 3.9-3.12 for wheels (clean install verified on 3.12.3 only); this is $(python3 -V 2>&1)" >&2; exit 1; }
  echo "Installing pinned requirements into a .venv in scratch..."
  [ -x "$OPENBIOLOGY_SCRATCH/.venv/bin/python" ] || python3 -m venv "$OPENBIOLOGY_SCRATCH/.venv" || {
    echo "error: venv creation failed; on Debian/Ubuntu install python3-venv, then re-run" >&2; exit 1; }
  "$OPENBIOLOGY_SCRATCH/.venv/bin/python" -m pip install -r requirements.txt
  PY="$OPENBIOLOGY_SCRATCH/.venv/bin/python"
fi
# Exit-status contract: exit 0 = FULL (all four source files downloaded,
# every result/figure regenerated, core-claim asserts passed).
# Any download/analysis/assert failure exits non-zero; there is no
# partial mode for this record.
"$PY" code/download_data.py
"$PY" code/extract_brfss.py
"$PY" code/analysis.py
"$PY" code/postprocess.py
"$PY" code/missingness.py
"$PY" code/figures.py
"$PY" code/verify_claims.py
echo "Done. Aggregate results in results/, figure in figures/."
echo "REPRODUCE_STATUS=FULL"
