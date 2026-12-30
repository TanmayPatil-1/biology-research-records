#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
# Preliminary record - see README.md.
# Clean install verified on Python 3.12.3 only; other Python
# versions are untested for this record; the pinned packages have
# no Python 3.13+ wheels, so the fresh-install gate accepts
# 3.9-3.12 for wheel availability, not as a verified-version claim.
# Python dependencies: if the pinned versions in requirements.txt are
# already installed, nothing is installed; otherwise they are installed
# into a .venv in scratch (PEP 668-safe: no system-wide pip install).
# Runs scripts 01 -> 02 -> 03. Regenerated in-package (full GLI run):
# 01 -> results/results_full_rd.csv, binned_3mo.csv, summary.json;
# 02 -> results/supplement_output.txt (captured stdout);
# 03 -> headline_jumps/fit_coefficients/fit_lines/binned_3mo_rerun.csv
# and both figures (03 reads results_full_rd.csv written by 01).
# results/table1_primary_rd.csv is provenance-only, not regenerated.
# A degraded no-GLI run leaves summary.json/supplement_output.txt as-is.
#
# GLI Global lookup tables: fetched automatically, not redistributed.
# Only the GLI-Global z-score / LLN / %-predicted rows need them; they are
# not redistributed in this package (GLI material stays under its own
# terms). code/fetch_gli.py downloads the pinned rspiro 0.5 source from
# CRAN (rspiro implements the Bowerman et al. 2023 GLI global equations,
# doi:10.1164/rccm.202205-0963OC; GPL >= 2), verifies its SHA-256, and
# extracts the GLI spline knots into the scratch directory (outside
# this package; see OPENBIOLOGY_SCRATCH below) - no manual download,
# no R installation. To use your own copy instead, point GLI_WORKBOOK
# at it and this script copies it into scratch (fetch is then skipped):
#   GLI_WORKBOOK=/path/to/gli_global_lookuptables.xlsx bash reproduce.sh
# If the fetch fails (offline, checksum mismatch), this script warns and
# still runs the full core analysis (exhalation time, FEV1/FVC, <=0.80
# share, quality-A/B strata, placebos, both figures), skipping just the
# GLI rows. A degraded run's results/results_full_rd.csv has no 'gli'
# section - do not commit degraded outputs over the committed full
# outputs. To hard-fail when the GLI tables cannot be obtained:
#   GLI_REQUIRED=1 bash reproduce.sh
#
# Exit-status contract (all OpenBiology records): exit 0 means FULL -
# every output this script claims to regenerate was regenerated in
# this run. A degraded (no-GLI) run still runs everything that can
# run, then prints a PARTIAL banner + REPRODUCE_STATUS=PARTIAL and
# exits 3, so it cannot be mistaken (by a person or a script) for a
# full reproduction: the GLI key numbers were not regenerated and
# summary.json/supplement_output.txt are stale committed copies.
# Exit 1 is a hard failure (incl. GLI_REQUIRED=1 stopping early).
# OPENBIOLOGY_ALLOW_PARTIAL=1 keeps the banner/status line but exits
# 0, for callers who knowingly want the core-only run.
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
elif [ -n "${NHANES_DATA_DIR:-}" ]; then
  OPENBIOLOGY_SCRATCH="$NHANES_DATA_DIR"; export OPENBIOLOGY_SCRATCH
else
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/spirometry-age11-cliff-scratch.XXXXXX")"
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
want = {"numpy": "1.26.4", "pandas": "2.1.4", "scipy": "1.11.4",
        "matplotlib": "3.8.4", "openpyxl": "3.1.2"}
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
if [ ! -s "$OPENBIOLOGY_SCRATCH/gli_global_lookuptables.xlsx" ] && [ -n "${GLI_WORKBOOK:-}" ]; then
  cp "$GLI_WORKBOOK" "$OPENBIOLOGY_SCRATCH/gli_global_lookuptables.xlsx"
  echo "Copied GLI workbook from GLI_WORKBOOK into scratch."
fi
if [ ! -s "$OPENBIOLOGY_SCRATCH/gli_global_lookuptables.xlsx" ]; then
  if ! "$PY" code/fetch_gli.py; then
    cat >&2 <<'EOF'
WARNING: automatic GLI fetch failed (see above) and
the GLI workbook is missing from scratch. It is not redistributed
here; obtain it under the GLI terms, e.g. via:
  ERS GLI Tools: https://www.ersnet.org/science-and-research/ongoing-clinical-research-collaborations/the-global-lung-function-initiative/gli-tools/
  rspiro (GLI global 2022 implementation): https://github.com/thlytras/rspiro
  Bowerman et al. 2023: https://doi.org/10.1164/rccm.202205-0963OC
Then re-run with
  GLI_WORKBOOK=/path/to/gli_global_lookuptables.xlsx bash reproduce.sh
Continuing WITHOUT it: core analysis (exhalation time, FEV1/FVC,
<=0.80 share, quality strata, placebos, figures) still runs; only the
GLI z-score / LLN rows are skipped. Do not commit degraded outputs
over the committed full outputs. This run will exit 3 (PARTIAL),
not 0. (GLI_REQUIRED=1 hard-fails instead, before the download.)
EOF
    if [ "${GLI_REQUIRED:-}" = "1" ]; then
      echo "GLI_REQUIRED=1 set: stopping before NHANES download." >&2
      exit 1
    fi
  fi
fi
"$PY" code/download_nhanes.py
"$PY" code/01_primary_and_robustness.py
"$PY" code/02_supplement_and_figure.py
"$PY" code/03_fit_lines_and_figures.py
# Full vs degraded is judged by what script 01 actually regenerated
# (a 'gli' section in results_full_rd.csv), not by whether a workbook
# file merely exists in scratch - a corrupt/wrong workbook degrades
# script 01 just as a missing one does.
if grep -q '^gli,' "${RESULTS_DIR:-results}/results_full_rd.csv" 2>/dev/null; then
  echo "Done (full, incl. GLI rows). Results in results/, figures in figures/."
  echo "REPRODUCE_STATUS=FULL"
else
  cat >&2 <<'EOF'
====================================================================
PARTIAL / DEGRADED REPRODUCTION - NOT A FULL REPRODUCTION
The core analysis ran, but the GLI z-score / LLN / %-predicted rows
(incl. the GLI-Global ratio z key number) were NOT regenerated, and
results/summary.json + results/supplement_output.txt were left as
the stale committed copies. Do not commit these outputs over the
committed full outputs, and do not cite the GLI numbers as
reproduced by this run. Fix the GLI fetch/workbook (see warning
above) and re-run for the full record.
REPRODUCE_STATUS=PARTIAL reason=gli_rows_not_regenerated
====================================================================
EOF
  if [ "${OPENBIOLOGY_ALLOW_PARTIAL:-}" = "1" ]; then
    echo "OPENBIOLOGY_ALLOW_PARTIAL=1 set: exiting 0 despite PARTIAL status." >&2
    exit 0
  fi
  exit 3
fi
