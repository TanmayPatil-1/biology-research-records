#!/usr/bin/env bash
# One-command reproduction. Core Settled; exploratory appendix Preliminary - see README.md.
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
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/single-reading-abi-scratch.XXXXXX")"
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
# Dependencies: use system python3 if numpy/pandas/scipy/matplotlib are
# already importable; otherwise install requirements.txt into a local
# .venv in scratch (a bare `pip install` fails on PEP 668 externally-managed
# Pythons, e.g. Debian/Ubuntu system python3).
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
# Downloads NHANES XPTs AND the three NCHS 2019 public-use linked-mortality
# .dat files from public CDC/NCHS URLs (no account; mortality files are
# fixed-width-validated - see code/download_nhanes.py and
# DATA_PROVENANCE.md). If a mortality file is still missing after the
# download step, this script does not stop: it warns, reproduces
# everything that does not need it into _no_mortality-suffixed outputs,
# and leaves the committed full results and mortality figure untouched.
# Exit-status contract (all OpenBiology records): exit 0 means FULL -
# every output this script claims to regenerate was regenerated in
# this run. A no-mortality run is PARTIAL: it runs everything that
# can run, then prints a PARTIAL banner + REPRODUCE_STATUS=PARTIAL
# and exits 3, so it cannot be mistaken (by a person or a script)
# for a full reproduction - the mortality numbers/figure were not
# regenerated and the committed full results on disk are stale.
# Exit 1 is a hard failure. OPENBIOLOGY_ALLOW_PARTIAL=1 keeps the
# banner/status line but exits 0, for callers who knowingly want
# the non-mortality run only.
"$PY" code/download_nhanes.py
MISSING_MORT=""
for f in NHANES_1999_2000_MORT_2019_PUBLIC.dat NHANES_2001_2002_MORT_2019_PUBLIC.dat NHANES_2003_2004_MORT_2019_PUBLIC.dat; do
  [ -s "$OPENBIOLOGY_SCRATCH/data_cycle2/$f" ] || MISSING_MORT="$MISSING_MORT $f"
done
if [ -n "$MISSING_MORT" ]; then
  echo "WARNING: NCHS linked-mortality files missing from $OPENBIOLOGY_SCRATCH/data_cycle2/:$MISSING_MORT"
  echo "Continuing without them: non-mortality results will be reproduced into"
  echo "_no_mortality-suffixed outputs; committed full results and the mortality"
  echo "figure stay untouched, and mortality numbers will NOT be regenerated."
  echo "Manual fallback: https://ftp.cdc.gov/pub/Health_Statistics/NCHS/datalinkage/linked_mortality/"
  echo "Place the files in a scratch data_cycle2/ folder and re-run with OPENBIOLOGY_SCRATCH set to that scratch folder, for the full record."
  echo "This run will exit 3 (PARTIAL), not 0."
fi
"$PY" code/analysis_cycle2.py
"$PY" code/analysis_appendix_robustness.py
"$PY" code/addendum_donut_RD.py
"$PY" code/figures_cycle2.py
# figures_cycle2.py also writes legacy unweighted fig1/fig2 PNGs; they are
# superseded by the 300-dpi CI figures below and are not part of the record.
rm -f figures/fig1_RD_age60.png figures/fig2_decomposition.png
"$PY" code/rerun_abi_variant_cis.py  # variant CIs + 300-dpi Fig1/Fig2; run last, supersedes legacy fig1/fig2
if [ -n "$MISSING_MORT" ]; then
  cat >&2 <<EOF
====================================================================
PARTIAL REPRODUCTION - NOT A FULL REPRODUCTION
Non-mortality results were reproduced (mortality-bearing outputs
under _no_mortality-suffixed names), but the mortality section and
mortality figure were NOT regenerated because NCHS mortality files
are missing:$MISSING_MORT
The committed full results/figure on disk are stale copies - do not
cite the mortality numbers as reproduced by this run. Place the
files in <scratch>/data_cycle2/ and re-run for the full record.
REPRODUCE_STATUS=PARTIAL reason=mortality_not_regenerated
====================================================================
EOF
  if [ "${OPENBIOLOGY_ALLOW_PARTIAL:-}" = "1" ]; then
    echo "OPENBIOLOGY_ALLOW_PARTIAL=1 set: exiting 0 despite PARTIAL status." >&2
    exit 0
  fi
  exit 3
else
  echo "Done. Results in results/, figures in figures/."
  echo "REPRODUCE_STATUS=FULL"
fi
