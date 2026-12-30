#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
# Downloads public NHANES files from CDC/NCHS into scratch OUTSIDE this
# package (raw data are not redistributed here), re-runs the analysis,
# figure, and headline-number asserts. Preliminary record - see README.md.
# Needs Python 3.12.3 (verified) and an internet connection. If python3
# lacks the exact pinned versions in requirements.txt, they are installed
# into a .venv in scratch (never bare pip: PEP 668 externally-managed
# Pythons). Set OPENBIOLOGY_SCRATCH=/path/with/room to choose scratch
# (kept after the run, downloads reusable); default is a fresh temp dir
# deleted on exit. Scratch must resolve outside this package folder.
set -euo pipefail
cd "$(dirname "$0")"
command -v python3 >/dev/null 2>&1 || {
  echo "ERROR: python3 not found; install Python 3.12.3 first." >&2; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
if [ -n "${OPENBIOLOGY_SCRATCH:-}" ]; then
  :
elif [ -n "${RECORD_SCRATCH:-}" ]; then
  OPENBIOLOGY_SCRATCH="$RECORD_SCRATCH"; export OPENBIOLOGY_SCRATCH
elif [ -n "${NHANES_DATA_DIR:-}" ]; then
  OPENBIOLOGY_SCRATCH="$NHANES_DATA_DIR"; export OPENBIOLOGY_SCRATCH
else
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/rdw-cutoff-transport-scratch.XXXXXX")"
  export OPENBIOLOGY_SCRATCH
  trap 'rm -rf "$OPENBIOLOGY_SCRATCH"' EXIT
fi
PACKAGE_DIR="$(python3 -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$PWD")"
OPENBIOLOGY_SCRATCH="$(python3 -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$OPENBIOLOGY_SCRATCH")"
export OPENBIOLOGY_SCRATCH
case "$OPENBIOLOGY_SCRATCH" in
  "$PACKAGE_DIR"|"$PACKAGE_DIR"/*)
    echo "OPENBIOLOGY_SCRATCH must be outside this package folder: $OPENBIOLOGY_SCRATCH" >&2
    exit 1 ;;
  /*) : ;;
  *)
    echo "OPENBIOLOGY_SCRATCH must be an absolute path outside this package folder: $OPENBIOLOGY_SCRATCH" >&2
    exit 1 ;;
esac
mkdir -p "$OPENBIOLOGY_SCRATCH"
export TMPDIR="$OPENBIOLOGY_SCRATCH"
export MPLCONFIGDIR="$OPENBIOLOGY_SCRATCH/.mplconfig"
export PIP_CACHE_DIR="$OPENBIOLOGY_SCRATCH/.pipcache"
mkdir -p "$MPLCONFIGDIR" "$PIP_CACHE_DIR"
echo "Scratch (raw downloads/intermediates, outside package): $OPENBIOLOGY_SCRATCH"
PY=python3
if python3 - <<'PYEOF' >/dev/null 2>&1
import importlib.metadata as m, sys
want = {"numpy": "1.26.4", "pandas": "2.1.4",
        "scipy": "1.11.4", "matplotlib": "3.8.4"}
try:
    ok = all(m.version(k).split("+")[0] == v for k, v in want.items())
    sys.exit(0 if ok else 1)
except m.PackageNotFoundError:
    sys.exit(1)
PYEOF
then
  echo "Pinned dependencies already present; skipping install."
else
  if ! python3 -c 'import sys; sys.exit(0 if (3, 9) <= sys.version_info[:2] <= (3, 12) else 1)'; then
    echo "error: pinned requirements need Python 3.9-3.12 for a wheel install" >&2
    echo "       (verified on 3.12.3); this python3 is $(python3 -V 2>&1)." >&2
    exit 1
  fi
  echo "Installing pinned requirements into a .venv in scratch..."
  if [ ! -x "$OPENBIOLOGY_SCRATCH/.venv/bin/python" ]; then
    python3 -m venv "$OPENBIOLOGY_SCRATCH/.venv" || {
      echo "error: could not create venv; on Debian/Ubuntu install python3-venv." >&2
      exit 1; }
  fi
  "$OPENBIOLOGY_SCRATCH/.venv/bin/python" -m pip install -r requirements.txt
  PY="$OPENBIOLOGY_SCRATCH/.venv/bin/python"
fi
"$PY" code/download_nhanes.py
"$PY" code/analysis.py
"$PY" code/make_figure.py
"$PY" code/check_results.py
echo "Done. Aggregate results in results/."
echo "REPRODUCE_STATUS=FULL"
