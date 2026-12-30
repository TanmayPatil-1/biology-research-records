#!/usr/bin/env bash
# One-command reproduction, from this folder:  ./reproduce.sh
#
# Re-fetches the live ClinicalTrials.gov API v2 census and reruns
# code/01_fetch_and_analyze.py in a scratch directory OUTSIDE this
# package tree, so the shipped results/ are never overwritten. It then
# compares the headline counts with the shipped results/summary.json
# (MATCH/DRIFT; the registry grows daily, so small drift after the
# 2026-12-30 snapshot is expected and does not fail the run) and
# rebuilds Figure 1 in scratch with code/make_figures.py.
#
# Needs Python 3 and an internet connection. The analysis uses the
# Python 3 standard library only; the figure needs matplotlib (pinned
# in requirements.txt). If the pinned matplotlib is not already
# installed, it is installed into a .venv in scratch (a bare
# `pip install` fails on PEP 668 externally-managed Pythons).
# Set OPENBIOLOGY_SCRATCH=/path/with/room to choose the scratch
# location; a directory you set yourself is kept after the run.
set -euo pipefail
cd "$(dirname "$0")"
if ! command -v python3 >/dev/null 2>&1; then
  printf '%s\n' "ERROR: python3 not found on PATH; install Python 3 first, then re-run: ./reproduce.sh" >&2
  exit 1
fi
export PYTHONDONTWRITEBYTECODE=1
SCRATCH="${OPENBIOLOGY_SCRATCH:-${RECORD_SCRATCH:-$(mktemp -d "${TMPDIR:-/tmp}/certain-agreements-scratch.XXXXXX")}}"
# Canonicalize so a path that resolves back inside this package cannot
# bypass the outside-tree check.
SCRATCH="$(python3 -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$SCRATCH")"
case "$SCRATCH" in
  "$PWD"|"$PWD"/*)
    echo "ERROR: scratch must be outside this package folder: $SCRATCH" >&2
    exit 1 ;;
esac
mkdir -p "$SCRATCH"
echo "Scratch (rerun outputs, outside package): $SCRATCH"
mkdir -p "$SCRATCH/pkg/code" "$SCRATCH/pkg/results" "$SCRATCH/pkg/figures"
cp code/01_fetch_and_analyze.py code/make_figures.py "$SCRATCH/pkg/code/"
cp results/summary.json "$SCRATCH/summary_snapshot.json"

# Figure dependency: use python3 as-is if it has the pinned matplotlib,
# otherwise install the pin into a .venv in scratch.
PY=python3
if python3 -c 'import importlib.metadata as m,sys; sys.exit(0 if m.version("matplotlib").split("+")[0]=="3.8.4" else 1)' >/dev/null 2>&1; then
  echo "Pinned matplotlib already present; skipping install."
else
  # matplotlib 3.8.4 wheels cover Python 3.9-3.12; on other versions pip
  # would fall back to a source build. Say so plainly instead.
  if ! python3 -c 'import sys; sys.exit(0 if (3,9) <= sys.version_info[:2] <= (3,12) else 1)'; then
    echo "error: pinned matplotlib needs Python 3.9-3.12 for a wheel install; this python3 is $(python3 -V 2>&1)." >&2
    echo "       Re-run with a Python in that range first on PATH." >&2
    exit 1
  fi
  echo "Installing pinned requirements into a .venv in scratch..."
  if [ ! -x "$SCRATCH/.venv/bin/python" ]; then
    python3 -m venv "$SCRATCH/.venv" || {
      echo "error: could not create a virtual environment. On Debian/Ubuntu install python3-venv, then re-run." >&2
      exit 1
    }
  fi
  "$SCRATCH/.venv/bin/python" -m pip install -r requirements.txt
  PY="$SCRATCH/.venv/bin/python"
fi

python3 "$SCRATCH/pkg/code/01_fetch_and_analyze.py" > "$SCRATCH/rerun.log"
python3 - "$SCRATCH" <<'PYEOF'
import json,sys,pathlib
s=pathlib.Path(sys.argv[1])
old=json.load(open(s/"summary_snapshot.json")); new=json.load(open(s/"pkg/results/summary.json"))
for k in ["denominator_nonemployee_pi_restrictive_known","restrictive_n","restrictive_pct","other_pct_of_restrictions"]:
    print(k,"snapshot",old[k],"rerun",new[k],"MATCH" if old[k]==new[k] else "DRIFT (registry grows daily)")
PYEOF
"$PY" "$SCRATCH/pkg/code/make_figures.py"
echo "Regenerated in scratch: pkg/results/ (summary + CSVs + hand-check sample), pkg/figures/fig1_by_sponsor.png; full log: $SCRATCH/rerun.log"
echo "REPRODUCE_STATUS=FULL"
