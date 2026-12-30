#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
# Preliminary record - see README.md.
# Downloads NHANES 1999-2018 DEMO+SMQ (20 files) and BRFSS 2022 LLCP2022
# from CDC into scratch OUTSIDE this package, runs code/01_analysis.py and
# code/02_figure.py (aggregate results/ + figures/ only), then self-checks
# headline values against the committed record; exits nonzero on mismatch.
# Needs Python 3 and internet. Runtime a few minutes (BRFSS zip ~64 MB).
set -euo pipefail
cd "$(dirname "$0")"
if ! command -v python3 >/dev/null 2>&1; then
  echo "ERROR: python3 not found; install Python 3.12.3 (verified version) first." >&2
  exit 1
fi
export PYTHONDONTWRITEBYTECODE=1
if [ -n "${OPENBIOLOGY_SCRATCH:-}" ]; then
  : # user-chosen scratch: keep it
else
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/lung-heaping-scratch.XXXXXX")"
  export OPENBIOLOGY_SCRATCH
  trap 'rm -rf "$OPENBIOLOGY_SCRATCH"' EXIT
fi
OPENBIOLOGY_SCRATCH="$(python3 -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$OPENBIOLOGY_SCRATCH")"
export OPENBIOLOGY_SCRATCH
case "$OPENBIOLOGY_SCRATCH" in
  "$PWD"|"$PWD"/*)
    echo "OPENBIOLOGY_SCRATCH must be outside this package folder: $OPENBIOLOGY_SCRATCH" >&2
    exit 1 ;;
  /*) : ;;
  *) echo "OPENBIOLOGY_SCRATCH must be an absolute path outside this package folder." >&2; exit 1 ;;
esac
mkdir -p "$OPENBIOLOGY_SCRATCH"
export MPLCONFIGDIR="$OPENBIOLOGY_SCRATCH/.mplconfig"
export PIP_CACHE_DIR="$OPENBIOLOGY_SCRATCH/.pipcache"
mkdir -p "$MPLCONFIGDIR" "$PIP_CACHE_DIR"
echo "Scratch (raw downloads, outside package): $OPENBIOLOGY_SCRATCH"

PY=python3
if python3 - <<'PYEOF' >/dev/null 2>&1
import importlib.metadata as m, sys
want = {"numpy": "1.26.4", "pandas": "2.1.4", "matplotlib": "3.8.4"}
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
    echo "error: pinned requirements need Python 3.9-3.12 for a wheel install (verified on 3.12.3);" >&2
    echo "       this python3 is $(python3 -V 2>&1)." >&2
    exit 1
  fi
  echo "Installing pinned requirements into a .venv in scratch..."
  if [ ! -x "$OPENBIOLOGY_SCRATCH/.venv/bin/python" ]; then
    python3 -m venv "$OPENBIOLOGY_SCRATCH/.venv"
  fi
  "$OPENBIOLOGY_SCRATCH/.venv/bin/python" -m pip install -r requirements.txt
  PY="$OPENBIOLOGY_SCRATCH/.venv/bin/python"
fi

"$PY" download_data.py
"$PY" code/01_analysis.py
"$PY" code/02_figure.py

echo
echo "Headline self-check against the committed record (modern-era primary):"
"$PY" - <<'PYEOF'
import csv, sys
rows = {(r["block"], r["estimand"]): r for r in csv.DictReader(open("results/lung_heaping_results.csv"))}
checks = [
    ("nhanes_2013_18_MODERN", "fragile_15_25py", 18.77),
    ("nhanes_2013_18_MODERN", "flip_either_pm5cig", 31.25),
    ("nhanes_2013_18_MODERN", "intensity_eq20", 28.01),
    ("nhanes_2013_18_MODERN", "exact15_share_of_eligible", 5.79),
    ("brfss_2022_MODERN", "fragile_15_25py", 21.9),
    ("brfss_2022_MODERN", "flip_either_pm5cig", 36.6),
    ("nhanes_pooled_1999_2018_APPENDIX", "fragile_15_25py", 17.28),
    ("nhanes_pooled_1999_2018_APPENDIX", "flip_either_pm5cig", 27.97),
    ("nhanes_pooled_1999_2018_APPENDIX", "intensity_eq20", 29.14),
    ("nhanes_quit5_30_pooled", "quit_eq15y", 8.5),
    ("acs_leg_2013_18", "excess15_pct_of_uspstf_eligible_UPPERBOUND", 4.0),
]
ok = True
for block, est, want in checks:
    got = float(rows[(block, est)]["pct"])
    good = abs(got - want) < 0.15
    ok &= good
    print(f"  {block} {est}: {got:.2f}% (README ~{want}%) {'ok' if good else 'MISMATCH'}")
if not ok:
    print("  MISMATCH vs committed record -- see README before citing.")
    sys.exit(1)
print("  MATCH. Flip shares are sensitivity to an illustrative +-5 cig/day")
print("  perturbation, not measured misclassification (see README).")
PYEOF
echo "Done. Regenerated: results/lung_heaping_results.csv, results/meta.json, figures/fig1_heap_on_cliff.png"
echo "REPRODUCE_STATUS=FULL"
