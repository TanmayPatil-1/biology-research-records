#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
#
# What it does, end to end, with no other manual step:
#   1. Makes sure the Python packages in requirements.txt are importable
#      (installing them only if missing; falls back to a .venv in scratch on
#      systems that refuse system-wide pip installs).
#   2. Downloads the public-use NHANES .xpt files from CDC/NCHS into
#      scratch outside this package (raw participant-level data are NOT
#      redistributed here; see OPENBIOLOGY_SCRATCH below;
#      already-downloaded files in a kept scratch are skipped).
#   3. Reruns the falsification battery (code/01_...), which rewrites
#      results/falsification.csv, results/balance.csv, results/meta.json.
#   4. Reruns the post-hoc anti-TPO sensitivity/decomposition
#      (code/02_...), which rewrites results/tpo_decomposition.csv.
#   5. Reruns the PHQ-9 / calcium discriminant nulls (code/03_...),
#      which rewrites results/phq_calcium.csv.
#   6. Regenerates results/nulls_panel.csv (code/04_...) from the
#      falsification / balance / decomposition / phq_calcium tables
#      above -- every number in the summary panel is script-produced,
#      none is transcribed by hand. The script fails loudly if the
#      source tables no longer match the panel's verdict/reading text.
#   7. Regenerates figures/fig1_falsification_nulls.png from those CSVs.
#   8. Self-checks the regenerated headline cell (including its
#      verbatim appearance in nulls_panel.csv) against the committed
#      record and fails (nonzero exit) if it does not match.
#
# Needs: Python 3 and an internet connection (CDC/NCHS download, and
# pip only if the requirements are not already installed).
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
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/session-falsification-nulls-scratch.XXXXXX")"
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

"$PY" code/download_data.py
"$PY" code/01_falsification_battery.py
"$PY" code/02_sensitivity_tpo.py
"$PY" code/03_phq_calcium.py
"$PY" code/04_make_nulls_panel.py
"$PY" code/make_figure.py

echo
echo "Headline self-check against the committed record:"
"$PY" - <<'PYEOF'
import sys
import pandas as pd

f = pd.read_csv("results/falsification.csv").set_index("outcome")
panel = open("results/nulls_panel.csv", encoding="utf-8").read()
tpo = pd.read_csv("results/tpo_decomposition.csv")
row = f.loc["antiTPO_pos_gt9"]
eve, p = row.adj_eve_morn, row.adj_eve_morn_p
decomp = tpo.adj_eve_morn_pp.iloc[:3].tolist()
print(f"  Anti-TPO >9 IU/mL: adj eve {eve:.2f}pp p={p:.3f} "
      f"(committed: adj eve -2.28pp p=.040, exceeds +/-2.0pp bound)")
print(f"  Decomposition 2007-08 / 2009-10 / 2011-12: "
      f"{decomp[0]:+.2f} / {decomp[1]:+.2f} / {decomp[2]:+.2f} pp "
      f"(committed: -0.44 / -10.04 / +0.21)")
print(f"  Verdicts: " + ", ".join(
    f"{k}={v}" for k, v in f.outcome_verdict.items()))
ok = (abs(eve - (-2.2752)) < 0.01 and abs(p - 0.0399) < 0.002
      and decomp == [-0.44, -10.04, 0.21]
      and row.outcome_verdict == "MATERIAL"
      and "-2.28pp" in panel and "p=.040" in panel
      and "-0.44" in panel and "-10.04" in panel and "+0.21" in panel)
if not ok:
    print("  MISMATCH vs committed record -- see README before citing.")
    sys.exit(1)
print('  MATCH. Language rule: "no material selection detected in-cohort"'
      ' -- never "selection excluded".')
PYEOF
echo "Done. Regenerated: results/falsification.csv, results/balance.csv,"
echo "results/tpo_decomposition.csv, results/phq_calcium.csv,"
echo "results/nulls_panel.csv (from the tables above, code/04_...),"
echo "results/meta.json, figures/fig1_falsification_nulls.png"
echo "REPRODUCE_STATUS=FULL"
