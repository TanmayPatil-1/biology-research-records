#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
# Preliminary record - see README.md.
#
# What it does, end to end, with no other manual step:
#   1. Makes sure numpy/pandas/scipy/matplotlib are importable. If they
#      already are, it uses your python3 as-is; if not, it installs
#      requirements.txt into a .venv in scratch (a bare `pip install` fails on
#      PEP 668 externally-managed Pythons, e.g. Debian/Ubuntu system
#      python3).
#   2. Downloads the 36 public NHANES .xpt files from CDC/NCHS into
#      scratch outside this package (not redistributed here; files already present are
#      skipped). Public source: https://wwwn.cdc.gov/nchs/nhanes/
#   3. Runs analysis/01_htn_session.py (results/htn_session_results.csv,
#      results/meta.json), analysis/02_make_figures.py (figures/fig1-fig2),
#      analysis/03_heldout_falsification.py
#      (results/htn_heldout_falsification.csv). Outputs overwrite the
#      committed copies. Aggregate outputs only; no participant-level
#      data are written.
#   4. Self-checks the regenerated headline contrasts against the
#      committed record and exits nonzero if they do not match.
#
# Needs: Python 3 and an internet connection (CDC download, and pip only
# if the requirements are not already installed). Runtime is a few
# minutes.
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
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/htn-session-screening-scratch.XXXXXX")"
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
"$PY" analysis/01_htn_session.py
"$PY" analysis/02_make_figures.py
"$PY" analysis/03_heldout_falsification.py

echo
echo "Headline self-check against the committed record:"
"$PY" - <<'PYEOF'
import csv
import sys

with open("results/htn_session_results.csv") as f:
    rows = {(r["block"], r["outcome"]): r for r in csv.DictReader(f)}
r = rows[("mercury1118_untreated", "htn130")]
aft, eve = float(r["sess1"]), float(r["sess2"])
print(f"  Untreated 2011-18 mercury >=130/80, adjusted vs morning: "
      f"afternoon {aft:+.2f} pp, evening {eve:+.2f} pp "
      f"(README: +2.87 / +6.49 pp)")

with open("results/htn_heldout_falsification.csv") as f:
    held = {(r["block"], r["outcome"]): r for r in csv.DictReader(f)}
h1 = float(held[("heldout_2007_10_all", "htn130")]["sess2_adj"])
h2 = float(held[("heldout_2021_23_all", "htn130")]["sess1_adj"])
print(f"  Held-out 2007-10 all-adult evening: {h1:+.2f} pp (README: +12.95 pp)")
if h2 is not None:
    print(f"  2021-23 all-adult non-morning: {h2:+.2f} pp (README: +3.19 pp)")

ok = abs(aft - 2.87) < 0.05 and abs(eve - 6.49) < 0.05 and abs(h1 - 12.95) < 0.05
if h2 is not None:
    ok = ok and abs(h2 - 3.19) < 0.05
if not ok:
    print("  MISMATCH vs committed record -- see README before citing.")
    sys.exit(1)
print("  MATCH. Session = attended, not assigned (see README).")
PYEOF
echo "Done. Regenerated: results/htn_session_results.csv, results/meta.json,"
echo "results/htn_heldout_falsification.csv, figures/fig1-fig2 PNGs."
echo "REPRODUCE_STATUS=FULL"
