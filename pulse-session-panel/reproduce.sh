#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
# Makes sure the pinned Python packages in requirements.txt are available
# (installing them if needed), downloads the public NHANES files from
# CDC/NCHS into scratch outside this package (raw data are not
# redistributed here; see OPENBIOLOGY_SCRATCH below), then re-runs
# the analysis, which rewrites results/*.csv, results/summary.json, and
# the figure and prints the headline table.
# Needs Python 3 (clean install verified on Python 3.12.3 only;
# other Python versions are untested for this record) and an
# internet connection.
set -euo pipefail
cd "$(dirname "$0")"
if ! command -v python3 >/dev/null 2>&1; then
  printf '%s\n' "ERROR: python3 not found on PATH; install Python 3.12.3 (the version verified for this record) first, then re-run: bash reproduce.sh" >&2
  exit 1
fi
# Raw downloads and participant-level intermediates go to scratch OUTSIDE
# this package tree (never data/); only aggregate results/ and figures/
# are written in-package. Default: a fresh temp directory, deleted on
# exit. Set OPENBIOLOGY_SCRATCH=/path/with/room to choose the location
# (e.g. if your temp directory is small or full); a directory you set
# yourself is kept after the run, so downloaded files can be reused.
export PYTHONDONTWRITEBYTECODE=1
if [ -n "${OPENBIOLOGY_SCRATCH:-}" ]; then
  : # user-chosen scratch: keep it
elif [ -n "${RECORD_SCRATCH:-}" ]; then
  OPENBIOLOGY_SCRATCH="$RECORD_SCRATCH"; export OPENBIOLOGY_SCRATCH
else
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/pulse-session-panel-scratch.XXXXXX")"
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

"$PY" code/download_nhanes.py
"$PY" code/analysis.py
echo
echo "Headline self-check against the committed record:"
"$PY" - <<'PYEOF'
import csv
import sys

# Adjusted attended PM (afternoon+evening) minus morning contrasts
# only, at the precision printed in the README, read from the
# results/table2_adjusted_contrasts.csv that code/analysis.py just
# regenerated. Session = attended, not assigned; >=90 bpm is a
# threshold label at one visit, not a diagnosis (see README).
with open("results/table2_adjusted_contrasts.csv") as f:
    rows = {(r["outcome"], r["contrast"]): r for r in csv.DictReader(f)}

pm = "PM (aft+eve) vs morning"
try:
    pulse = rows[("Pulse (bpm)", pm)]
    pulse90 = rows[("Pulse >=90 bpm (%)", pm)]
except KeyError as exc:
    print(f"  MISMATCH: headline row missing in "
          f"results/table2_adjusted_contrasts.csv ({exc!r}) "
          f"-- see README before citing.")
    sys.exit(1)

checks = [
    ("Adjusted PM-AM pulse (bpm)", float(pulse["adj_est"]), 1.88),
    ("Adjusted PM-AM pulse 95% CI lo (bpm)", float(pulse["ci_lo"]), 1.46),
    ("Adjusted PM-AM pulse 95% CI hi (bpm)", float(pulse["ci_hi"]), 2.30),
    ("Adjusted PM-AM pulse >=90 bpm (pp)",
     float(pulse90["adj_est"]), 2.76),
    ("Adjusted PM-AM pulse >=90 bpm 95% CI lo (pp)",
     float(pulse90["ci_lo"]), 1.79),
    ("Adjusted PM-AM pulse >=90 bpm 95% CI hi (pp)",
     float(pulse90["ci_hi"]), 3.73),
]
for label, value, expected in checks:
    print(f"  {label}: {value:+.2f} (README: {expected:+.2f})")
print(f"  n: pulse {pulse['n']}, >=90 bpm {pulse90['n']} "
      f"(README: 20592 both)")

ok = (all(round(value, 2) == expected for _, value, expected in checks)
      and int(pulse["n"]) == 20592 and int(pulse90["n"]) == 20592)
if not ok:
    print("  MISMATCH vs committed record -- see README before citing.")
    sys.exit(1)
print("  MATCH. Session = attended, not assigned; >=90 bpm is a "
      "one-visit threshold label, not a diagnosis (see README).")
PYEOF
echo "REPRODUCE_STATUS=FULL"
