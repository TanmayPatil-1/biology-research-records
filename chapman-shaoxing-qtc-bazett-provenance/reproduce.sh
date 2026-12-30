#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
#
# 1. Uses python3 as-is if numpy/pandas/openpyxl/matplotlib are importable
#    (exact pins are in requirements.txt for a clean install); otherwise
#    installs requirements.txt into a .venv in scratch, outside this
#    package. No bare `pip install` is attempted (PEP 668).
# 2. Downloads the three public figshare metadata workbooks (about 1 MB,
#    no waveforms) into scratch OUTSIDE this package and verifies their
#    md5 hashes. Raw workbooks are NOT redistributed here.
# 3. Runs the audit (aggregate results/ only; no row-level file is
#    written) and the figure script.
# 4. Self-checks headline numbers against this record; exits nonzero on
#    mismatch.
#
# Needs: Python 3 and an internet connection (figshare download, and pip
# only if requirements are not already importable).
# Manual source if the download fails:
#   https://doi.org/10.6084/m9.figshare.c.4560497
#   Diagnostics.xlsx          https://ndownloader.figshare.com/files/15653771
#   AttributesDictionary.xlsx https://ndownloader.figshare.com/files/15653762
#   ConditionNames.xlsx       https://ndownloader.figshare.com/files/15651293
# Put all three in a folder outside this package and re-run with
# OPENBIOLOGY_SCRATCH=/that/folder bash reproduce.sh
set -euo pipefail
cd "$(dirname "$0")"
command -v python3 >/dev/null 2>&1 || {
  echo "ERROR: python3 not found on PATH; install Python 3.12.3 first." >&2; exit 1; }

export PYTHONDONTWRITEBYTECODE=1
if [ -n "${OPENBIOLOGY_SCRATCH:-}" ]; then
  : # user-chosen scratch: keep it
elif [ -n "${RECORD_SCRATCH:-}" ]; then
  OPENBIOLOGY_SCRATCH="$RECORD_SCRATCH"; export OPENBIOLOGY_SCRATCH
else
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/chapman-qtc-scratch.XXXXXX")"
  export OPENBIOLOGY_SCRATCH
  trap 'rm -rf "$OPENBIOLOGY_SCRATCH"' EXIT
fi
OPENBIOLOGY_SCRATCH="$(python3 -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$OPENBIOLOGY_SCRATCH")"
export OPENBIOLOGY_SCRATCH
case "$OPENBIOLOGY_SCRATCH" in
  "$PWD"|"$PWD"/*)
    echo "OPENBIOLOGY_SCRATCH must be outside this package folder: $OPENBIOLOGY_SCRATCH" >&2
    exit 1 ;;
esac
mkdir -p "$OPENBIOLOGY_SCRATCH"
export TMPDIR="$OPENBIOLOGY_SCRATCH"
export MPLCONFIGDIR="$OPENBIOLOGY_SCRATCH/.mplconfig"
export PIP_CACHE_DIR="$OPENBIOLOGY_SCRATCH/.pipcache"
mkdir -p "$MPLCONFIGDIR" "$PIP_CACHE_DIR"
echo "Scratch (raw downloads/intermediates, outside package): $OPENBIOLOGY_SCRATCH"

PY=python3
if python3 -c 'import numpy, pandas, openpyxl, matplotlib' >/dev/null 2>&1; then
  echo "Dependencies importable; using python3 as-is (pins in requirements.txt)."
else
  echo "Installing pinned requirements into a .venv in scratch..."
  [ -x "$OPENBIOLOGY_SCRATCH/.venv/bin/python" ] || \
    python3 -m venv "$OPENBIOLOGY_SCRATCH/.venv"
  "$OPENBIOLOGY_SCRATCH/.venv/bin/python" -m pip install -r requirements.txt
  PY="$OPENBIOLOGY_SCRATCH/.venv/bin/python"
fi

"$PY" code/download_figshare.py
"$PY" code/01_qtc_audit.py
"$PY" code/make_figure.py

echo
echo "Headline self-check against the committed record:"
"$PY" - <<'PYEOF'
import json, sys
s = json.load(open("results/summary.json"))
print(f"  n={s['n_records']:,}  Bazett within 2 ms: {s['bazett']['pct_within_2ms']:.1f}% "
      f"(max |err| {s['bazett']['max_abs_ms']:.2f} ms, bias {s['bazett']['bias_ms']:.2f} ms)")
print(f"  Prolonged: shipped {s['shipped']['prolonged_n']:,} ({s['shipped']['prolonged_pct']:.1f}%) "
      f"vs Fridericia {s['fridericia']['prolonged_n']:,} ({s['fridericia']['prolonged_pct']:.1f}%)")
ok = (s["n_records"] == 10646
      and s["bazett"]["pct_within_2ms"] == 100.0
      and abs(s["bazett"]["max_abs_ms"] - 1.78) < 0.01
      and s["shipped"]["prolonged_n"] == 2275
      and s["fridericia"]["prolonged_n"] == 910
      and s["shipped_vs_fridericia_prolonged"]["shipped_only"] == 1483
      and s["shipped_vs_fridericia_prolonged"]["fridericia_only"] == 118)
if not ok:
    print("  MISMATCH vs committed record -- see README before citing.")
    sys.exit(1)
print("  MATCH.")
PYEOF
echo "Done. Regenerated: results/summary.json, results/table1-table3 CSVs,"
echo "figures/fig1_prolonged_by_rate.{png,pdf}."
echo "REPRODUCE_STATUS=FULL"
