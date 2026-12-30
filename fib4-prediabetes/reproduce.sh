#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
# Preliminary record - see README.md.
#
# What it does, end to end, with no other manual step:
#   1. Makes sure numpy/pandas/matplotlib are importable. If they already
#      are, it uses your python3 as-is; if not, it installs the pinned
#      requirements.txt into a .venv in scratch (a bare `pip install` fails on
#      PEP 668 externally-managed Pythons, e.g. Debian/Ubuntu system
#      python3). Note requirements.txt pins matplotlib 3.8.4 (3.6.3, used
#      for the committed figures, has no Python 3.12 wheel); matplotlib
#      only draws figures and does not affect any number in results/.
#   2. Downloads the public NHANES 2017-March 2020 P_*.xpt files from
#      CDC/NCHS into scratch outside this package (, not redistributed here; files
#      already present are skipped). Public source:
#      https://wwwn.cdc.gov/nchs/nhanes/
#   3. Runs code/analysis.py (results/*.csv + results.json; B=2000
#      cluster bootstrap, seed 20261229) then code/make_figures.py
#      (figures/fig1-fig2). Outputs overwrite the committed copies.
#   4. Self-checks the regenerated headline numbers against the committed
#      record and exits nonzero if they do not match. Bootstrap CI
#      endpoints may move in the third decimal (RNG stream); point
#      estimates must match.
#
# Needs: Python 3 and an internet connection (CDC download, and pip only
# if the requirements are not already installed). Runtime is a few
# minutes, dominated by the bootstrap.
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
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/fib4-prediabetes-scratch.XXXXXX")"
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
want = {"numpy": "1.26.4", "pandas": "2.1.4", "matplotlib": "3.8.4"}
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

"$PY" code/download_nhanes.py
"$PY" code/analysis.py
"$PY" code/make_figures.py

echo
echo "Headline self-check against the committed record:"
"$PY" - <<'PYEOF'
import json
import sys

def _reject_constant(x):
    raise ValueError(f"non-strict JSON constant in results.json: {x}")

with open("results/results.json") as f:
    _res = json.load(f, parse_constant=_reject_constant)
    p = _res["Prediabetes"]
bands = {b["band"]: b for b in p["band_yield"]}
print(f"  Prediabetes n={p['n']:,}, LSM>=8 events={p['lsm8_events']} "
      f"(README: 1,911 / 196)")
print(f"  FIB-4 AUC for LSM>=8: {p['FIB4_auc_lsm8_w']:.3f} (README: 0.522); "
      f"SAFE {p['SAFE_auc_lsm8_w']:.3f} (README: 0.655)")
print(f"  LSM>=8 prevalence rule-out {100*bands['<1.30']['obs_lsm8_w']:.1f}% vs "
      f"intermediate {100*bands['1.30-2.67']['obs_lsm8_w']:.1f}% "
      f"(README: 9.9% vs 10.0%)")
print(f"  FIB-4>=1.3 flagged {100*p['flag13']['frac_flagged_w']:.1f}%, "
      f"sensitivity {100*p['flag13']['sens_w']:.1f}%, "
      f"PPV {100*p['flag13']['ppv_w']:.1f}% (README: 31.9% / 35.0% / 11.4%)")

_paired = _res["prediabetes_paired_safe_minus_fib4"]
print(f"  Paired SAFE-FIB4 AUC difference (complete-case "
      f"n={_paired['n_complete_case']:,}): "
      f"{_paired['auc_difference_safe_minus_fib4']:+.3f} "
      f"(95% CI {_paired['ci_lo']:.3f}-{_paired['ci_hi']:.3f}; "
      f"README: +0.137, 0.105-0.167)")
_tg = [r for r in _res["ada_prioritized_subgroup"]
       if r["group"] == "ada_prioritized_incl_triglyceride_sensitivity"][0]
print(f"  ADA-prioritized incl. triglyceride CMRF (sensitivity): "
      f"n={_tg['n']:,}, FIB-4 AUC {_tg['FIB4_auc_w']:.3f} "
      f"(README: 1,830 / 0.520)")

ok = (p["n"] == 1911 and p["lsm8_events"] == 196
      and abs(_paired["auc_difference_safe_minus_fib4"] - 0.137) < 0.001
      and abs(_paired["ci_lo"] - 0.105) < 0.001
      and abs(_paired["ci_hi"] - 0.167) < 0.001
      and _tg["n"] == 1830 and abs(_tg["FIB4_auc_w"] - 0.520) < 0.001
      and abs(p["FIB4_auc_lsm8_w"] - 0.5215) < 0.001
      and abs(bands["<1.30"]["obs_lsm8_w"] - 0.0991) < 0.001
      and abs(bands["1.30-2.67"]["obs_lsm8_w"] - 0.0999) < 0.001
      and abs(p["flag13"]["frac_flagged_w"] - 0.3193) < 0.001
      and abs(p["flag13"]["sens_w"] - 0.3499) < 0.001)
if not ok:
    print("  MISMATCH vs committed record -- see README before citing.")
    sys.exit(1)
print("  MATCH. No 'first'/priority claim is made (see README novelty status).")
PYEOF
echo "Done. Regenerated: results/*.csv, results/results.json, figures/fig1-fig2 PNGs."
echo "REPRODUCE_STATUS=FULL"
