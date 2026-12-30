#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
#
# Downloads the public NHANES files from CDC/NCHS into scratch outside this package
# (download_data.py; raw data are not redistributed here), reruns the
# discovery (2011-2018) and held-out replication (1999-2010, Aug 2021-
# Aug 2023) analyses, regenerates the figures, and self-checks the
# headline numbers against the committed record, exiting nonzero on
# mismatch. Outputs overwrite the committed copies in results/ and figures/.
# Public source: https://wwwn.cdc.gov/nchs/nhanes/
# Python packages: if the exact pinned versions in requirements.txt are
# already installed
# it uses your python3 as-is; if not, it installs them into a .venv in scratch
# (a bare `pip install` fails on PEP 668 externally-managed Pythons, e.g.
# Debian/Ubuntu system python3). Needs Python 3 and an internet connection.
set -euo pipefail
cd "$(dirname "$0")"
if ! command -v python3 >/dev/null 2>&1; then
  printf '%s\n' "ERROR: python3 not found on PATH; install Python 3.12.3 (the version verified for this record) first, then re-run: bash reproduce.sh" >&2
  exit 1
fi
# Raw downloads and trial/participant-level intermediates go to scratch
# OUTSIDE this package tree (never data/); only aggregate results/ and
# figures/ are written in-package. Default: a fresh temp directory,
# deleted on exit. Set OPENBIOLOGY_SCRATCH=/path/with/room to choose the
# location (e.g. if your temp directory is small or full); a directory
# you set yourself is kept after the run, so downloads can be reused.
export PYTHONDONTWRITEBYTECODE=1
if [ -n "${OPENBIOLOGY_SCRATCH:-}" ]; then
  : # user-chosen scratch: keep it
elif [ -n "${RECORD_SCRATCH:-}" ]; then
  OPENBIOLOGY_SCRATCH="$RECORD_SCRATCH"; export OPENBIOLOGY_SCRATCH
else
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/evening-hypokalemia-session-scratch.XXXXXX")"
  export OPENBIOLOGY_SCRATCH
  trap 'rm -rf "$OPENBIOLOGY_SCRATCH"' EXIT
fi
# Canonicalize so a parent-relative path that resolves back inside this
# package (e.g. ../<this-folder>/x) cannot bypass the outside-tree check.
OPENBIOLOGY_SCRATCH="$(python3 -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$OPENBIOLOGY_SCRATCH")"
export OPENBIOLOGY_SCRATCH
case "$OPENBIOLOGY_SCRATCH" in
  "$PWD"|"$PWD"/*)
    echo "OPENBIOLOGY_SCRATCH must be outside this package folder: $OPENBIOLOGY_SCRATCH" >&2
    exit 1 ;;
  /*|..|../*) : ;;  # absolute (outside, checked above) or parent-relative
  *)
    echo "OPENBIOLOGY_SCRATCH must be an absolute path outside this package folder: $OPENBIOLOGY_SCRATCH" >&2
    exit 1 ;;
esac
mkdir -p "$OPENBIOLOGY_SCRATCH"
# Temp/cache files also stay in scratch, out of the package tree.
export TMPDIR="$OPENBIOLOGY_SCRATCH"
export MPLCONFIGDIR="$OPENBIOLOGY_SCRATCH/.mplconfig"
export PIP_CACHE_DIR="$OPENBIOLOGY_SCRATCH/.pipcache"
mkdir -p "$MPLCONFIGDIR" "$PIP_CACHE_DIR"
echo "Scratch (raw downloads/intermediates, outside package): $OPENBIOLOGY_SCRATCH"
mkdir -p results figures


PY=python3
# Use python3 as-is only if it already has the exact pinned versions in
# requirements.txt; otherwise install the pins into a .venv in scratch
# (outside this package, so nothing is left in the tree). No bare
# `pip install` is ever attempted: it fails on PEP 668 externally-managed
# Pythons (e.g. Debian/Ubuntu system python3).
if python3 - <<'PYEOF' >/dev/null 2>&1
import importlib.metadata as m, sys
want = {"numpy": "1.26.4", "pandas": "2.1.4", "scipy": "1.11.4", "matplotlib": "3.8.4"}
try:
    # split("+") ignores distro suffixes such as pandas 2.1.4+dfsg.
    ok = all(m.version(k).split("+")[0] == v for k, v in want.items())
    sys.exit(0 if ok else 1)
except m.PackageNotFoundError:
    sys.exit(1)
PYEOF
then
  echo "Pinned dependencies already present; skipping install."
else
  # The pins have wheels for Python 3.9-3.12 only; a clean install is
  # verified on Python 3.12.3 only (other versions are untested for
  # this record). On 3.13+ pip would fall back to source builds and
  # fail. Say so plainly instead of leaving a long build error.
  # The 3.9-3.12 gate range is wheel availability, not a
  # verified-version claim.
  if ! python3 -c 'import sys; sys.exit(0 if (3, 9) <= sys.version_info[:2] <= (3, 12) else 1)'; then
    echo "error: pinned requirements need Python 3.9-3.12 for a wheel install (clean install verified on Python 3.12.3 only; other versions untested for this record);" >&2
    echo "       this python3 is $(python3 -V 2>&1). Re-run with Python 3.12.3 first on PATH." >&2
    exit 1
  fi
  echo "Installing pinned requirements into a .venv in scratch..."
  if [ ! -x "$OPENBIOLOGY_SCRATCH/.venv/bin/python" ]; then
    if ! python3 -m venv "$OPENBIOLOGY_SCRATCH/.venv"; then
      echo "error: could not create a virtual environment. On Debian/Ubuntu" >&2
      echo "       install the venv support first, e.g.:" >&2
      echo "         sudo apt install python3-venv" >&2
      echo "       (or the version-matched package, e.g. python3.12-venv)," >&2
      echo "       then re-run: bash reproduce.sh" >&2
      exit 1
    fi
  fi
  "$OPENBIOLOGY_SCRATCH/.venv/bin/python" -m pip install -r requirements.txt
  PY="$OPENBIOLOGY_SCRATCH/.venv/bin/python"
fi


"$PY" download_data.py
"$PY" analysis/01_discovery_2011_2018.py
"$PY" analysis/02_replication_1999_2010_2021_2023.py
"$PY" analysis/03_figures.py

echo
echo "Headline self-check against the committed record:"
"$PY" - <<'PYEOF'
import csv, sys
rows = {r["outcome"]: r for r in
        csv.DictReader(open("results/discovery_2011_2018.csv"))}
k = rows["K_lt_3.5"]
rep = {r["era"]: r for r in
       csv.DictReader(open("results/replication_primary.csv"))}
print(f"  Discovery 2011-2018 hypokalemia M/A/E = {float(k['morn']):.2f}% / "
      f"{float(k['aft']):.2f}% / {float(k['eve']):.2f}% (README: 3.49 / 4.95 / "
      f"6.90), adjusted evening {float(k['adj_eve']):+.2f} pp (README: +3.64)")
print(f"  Replication adjusted evening: 1999-2010 "
      f"{float(rep['1999-2010']['eve']):+.2f} pp (README: +2.90, PASS); "
      f"2021-2023 {float(rep['2021-2023']['aft_or_PM']):+.2f} pp non-morning "
      f"(README: +0.27, weak/attenuated, not confirmation)")
ok = (abs(float(k["morn"]) - 3.49) < 0.01 and abs(float(k["aft"]) - 4.95) < 0.01
      and abs(float(k["eve"]) - 6.90) < 0.01
      and abs(float(k["adj_eve"]) - 3.64) < 0.01
      and abs(float(rep["1999-2010"]["eve"]) - 2.90) < 0.01
      and abs(float(rep["2021-2023"]["aft_or_PM"]) - 0.27) < 0.01)
if not ok:
    print("  MISMATCH vs committed record -- see README before citing.")
    sys.exit(1)
print("  MATCH.")
PYEOF
echo "Done. Regenerated: results/discovery_* + replication_*, figures/fig1-fig2."
echo "REPRODUCE_STATUS=FULL"
