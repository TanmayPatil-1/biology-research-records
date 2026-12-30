#!/usr/bin/env bash
# Reproduce from live ClinicalTrials.gov API v2 into scratch OUTSIDE the tree.
# Scratch: $OPENBIOLOGY_SCRATCH > $RECORD_SCRATCH > fresh mktemp -d (deleted
# on exit only when we created it). Refuses scratch inside the package tree.
# Census headline counts are compared (validation aggregates frozen, not regenerated).
# Headline counts are compared to the committed snapshot: MATCH/DRIFT is
# reported, not failed (the registry is live and grows/changes daily).
set -euo pipefail
cd "$(dirname "$0")"
PKG="$(pwd -P)"

CREATED_SCRATCH=0
if [ -n "${OPENBIOLOGY_SCRATCH:-}" ]; then
  SCRATCH="$OPENBIOLOGY_SCRATCH"
elif [ -n "${RECORD_SCRATCH:-}" ]; then
  SCRATCH="$RECORD_SCRATCH"
else
  SCRATCH="$(mktemp -d)"
  CREATED_SCRATCH=1
fi
mkdir -p "$SCRATCH"
SCRATCH="$(cd "$SCRATCH" && pwd -P)"
case "$SCRATCH/" in
  "$PKG"/*)
    echo "ERROR: scratch ($SCRATCH) is inside package tree ($PKG); refusing." >&2
    exit 1
    ;;
esac
cleanup() {
  if [ "$CREATED_SCRATCH" = "1" ]; then rm -rf "$SCRATCH"; fi
}
trap cleanup EXIT

export TMPDIR="$SCRATCH/tmp"
export MPLCONFIGDIR="$SCRATCH/mplconfig"
export PIP_CACHE_DIR="$SCRATCH/pip-cache"
export PYTHONDONTWRITEBYTECODE=1
mkdir -p "$TMPDIR" "$MPLCONFIGDIR" "$PIP_CACHE_DIR" \
         "$SCRATCH/results" "$SCRATCH/figures"

# Analysis is Python 3 standard library only (verified on Python 3.12.3).
# Figure needs the pinned matplotlib; install into a scratch venv only if the
# exact pin is not already importable. Never bare pip into the system env.
PYTHON="python3"
if ! python3 -c "import matplotlib,sys; sys.exit(0 if matplotlib.__version__=='3.6.3' else 1)" 2>/dev/null; then
  python3 -m venv "$SCRATCH/.venv"
  "$SCRATCH/.venv/bin/pip" install --quiet -r requirements.txt
  PYTHON="$SCRATCH/.venv/bin/python"
fi

"$PYTHON" code/01_fetch_and_analyze.py "$SCRATCH/results" \
  > "$SCRATCH/rerun.log" 2>&1
cat "$SCRATCH/rerun.log"
"$PYTHON" code/make_figures.py "$SCRATCH/results/summary.json" \
  "$SCRATCH/figures/fig1_dmc_field_validity.png"

python3 - "$SCRATCH" "$PKG" <<'PY'
import json, pathlib, sys
scratch, pkg = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
old = json.load(open(pkg / "results" / "summary.json"))
new = json.load(open(scratch / "results" / "aggregates.json"))
checks = [
    ("fetched A", old["cohorts"]["fetched_A"], new["fetched_A"]),
    ("fetched B", old["cohorts"]["fetched_B"], new["fetched_B"]),
    ("NCI P3 No", old["headline_field_validity"]["nci_lead_phase3_2015_24"]["no"],
     new["NIH_P3_by_institute"]["National Cancer Institute (NCI)"]["no"]),
    ("other-NIH P3 No", old["headline_field_validity"]["other_nih_phase3_2015_24"]["no"],
     new["otherNIH_P3_rep"]["no"]),
    ("DMC missing 2015-24", old["headline_field_validity"]["comparator_missing_2015_24"]["oversightHasDmc"]["missing"],
     new["comparator_missing_rep_all"]["oversightHasDmc"]["missing"]),
    ("HR-A n (replication stratum)", old["strata"]["HR-A_rep"]["n"], new["strata"]["HR-A_rep"]["n"]),
    ("HR-A residual No (raw, secondary)", old["secondary_residual"]["hra_excl_nih_network_raw"]["no"],
     new["strata"]["HR-A_excl_NIH_NETWORK"]["no"]),
    ("HR-A residual Missing", old["secondary_residual"]["hra_excl_nih_network_raw"]["missing"],
     new["strata"]["HR-A_excl_NIH_NETWORK"]["missing"]),
]
for label, o, n in checks:
    print(f"{label}: snapshot={o} rerun={n} "
          f"{'MATCH' if o == n else 'DRIFT (registry is live)'}")
PY
echo "REPRODUCE_STATUS=FULL"
