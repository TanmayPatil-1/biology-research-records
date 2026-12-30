#!/usr/bin/env bash
# Reproduce from live ClinicalTrials.gov API v2 into scratch OUTSIDE the tree.
# Scratch: $OPENBIOLOGY_SCRATCH > $RECORD_SCRATCH > fresh mktemp -d (deleted
# on exit only when we created it). Refuses scratch inside the package tree.
# Headline counts are compared to the committed snapshot: MATCH/DRIFT is
# reported per headline, not failed (the registry is live and changes
# daily); REPRODUCE_STATUS=FULL means the rerun completed end to end.
# Network: ~330 paginated list requests (pageSize 1000, 0.3s delay) plus
# 30 single-record hand-check requests (0.4s delay). Runtime unverified
# end-to-end for this package build; expect minutes, not seconds.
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

# Analysis is Python 3 standard library only. Figure needs the pinned
# matplotlib; install into a scratch venv only if the exact pin is not
# already importable. Never bare pip into the system env.
PYTHON="python3"
if ! python3 -c "import matplotlib,sys; sys.exit(0 if matplotlib.__version__=='3.6.3' else 1)" 2>/dev/null; then
  python3 -m venv "$SCRATCH/.venv"
  "$SCRATCH/.venv/bin/pip" install --quiet -r requirements.txt
  PYTHON="$SCRATCH/.venv/bin/python"
fi

"$PYTHON" code/01_fetch_and_analyze.py "$SCRATCH" "$SCRATCH/results" \
  > "$SCRATCH/rerun.log" 2>&1
cat "$SCRATCH/rerun.log"
"$PYTHON" code/make_figures.py "$SCRATCH/results/summary.json" \
  "$SCRATCH/figures/fig1-removed-countries.png"

python3 - "$SCRATCH" "$PKG" <<'PY'
import json, pathlib, sys
scratch, pkg = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
old = json.load(open(pkg / "results" / "summary.json"))
new = json.load(open(scratch / "results" / "summary.json"))
def g(d, *keys):
    for k in keys:
        d = d[k]
    return d
checks = [
    ("primary interventional n", ("primary_2015_2022", "n_interventional")),
    ("ever-multicountry denominator", ("primary_2015_2022", "ever_multicountry", "denominator")),
    ("removed >=1 country n", ("primary_2015_2022", "ever_multicountry", "removed")),
    ("headline %", ("primary_2015_2022", "ever_multicountry", "pct")),
    ("ever country instances", ("primary_2015_2022", "country_trial_instances", "ever_instances")),
    ("removed country instances", ("primary_2015_2022", "country_trial_instances", "removed_instances")),
    ("country-instance %", ("primary_2015_2022", "country_trial_instances", "removed_pct_of_ever_instances")),
    ("ever-single-country removed n", ("primary_2015_2022", "ever_single_country_removed_n")),
    ("zero-current-country removed n", ("primary_2015_2022", "zero_current_countries_removed_n")),
    ("overlap removed/current n", ("primary_2015_2022", "overlap_removed_intersect_current_n")),
    ("name-change pair trials n", ("primary_2015_2022", "name_change_pair_any_n")),
    ("secondary 2010-2014 headline %", ("secondary_2010_2014", "ever_multicountry", "pct")),
    ("secondary 2023-2024 headline %", ("secondary_2023_2024", "ever_multicountry", "pct")),
    ("handcheck current match", ("handcheck_validation", "current_match")),
    ("handcheck removed match", ("handcheck_validation", "removed_match")),
]
for label, keys in checks:
    o, n = g(old, *keys), g(new, *keys)
    print(f"{label}: snapshot={o} rerun={n} "
          f"{'MATCH' if o == n else 'DRIFT (registry is live)'}")
PY
echo "REPRODUCE_STATUS=FULL"
