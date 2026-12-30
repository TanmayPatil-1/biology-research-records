#!/usr/bin/env bash
# Reproduce from live ClinicalTrials.gov API v2 into scratch OUTSIDE the tree.
# Scratch: $OPENBIOLOGY_SCRATCH > $RECORD_SCRATCH > fresh mktemp -d (deleted
# on exit only when we created it). Refuses scratch inside the package tree.
# Headline counts are compared to the committed snapshot: MATCH/DRIFT is
# reported per headline, not failed (the registry is live and changes
# daily); REPRODUCE_STATUS=FULL means the rerun completed end to end.
# Network: paginated list requests (pageSize 1000) for tens of thousands
# of records. Expect minutes, not seconds; end-to-end runtime of this
# packaged script was not timed during staging.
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

# Census is Python 3 standard library only. Figure needs the pinned
# matplotlib; install into a scratch venv only if that exact pin is not
# already importable. Never bare pip into the system env.
PYTHON="python3"
if ! python3 -c "import matplotlib,sys; sys.exit(0 if matplotlib.__version__=='3.6.3' else 1)" 2>/dev/null; then
  python3 -m venv "$SCRATCH/.venv"
  "$SCRATCH/.venv/bin/pip" install --quiet -r requirements.txt
  PYTHON="$SCRATCH/.venv/bin/python"
fi

python3 code/01_fetch_and_analyze.py --out "$SCRATCH/results/summary.json"
"$PYTHON" code/make_figures.py "$SCRATCH/results/summary.json" \
  "$SCRATCH/figures/fig1-multicenter-title-locations.png"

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
    ("headline denominator (broad, completed 2020-2025)",
     ("multi_broad", "completed2020_2025", "n")),
    ("headline flagged <=1 location",
     ("multi_broad", "completed2020_2025", "le1")),
    ("headline exactly 1 location",
     ("multi_broad", "completed2020_2025", "exactly1")),
    ("headline zero locations",
     ("multi_broad", "completed2020_2025", "zero")),
    ("plain spelling denominator",
     ("multi_plain_only", "completed2020_2025", "n")),
    ("plain spelling flagged",
     ("multi_plain_only", "completed2020_2025", "le1")),
    ("hyphen spelling denominator",
     ("multi_hyphen_only", "completed2020_2025", "n")),
    ("hyphen spelling flagged",
     ("multi_hyphen_only", "completed2020_2025", "le1")),
    ("completed 2015-2019 denominator",
     ("multi_broad", "completed_by_era", "2015-2019", "n")),
    ("completed 2015-2019 flagged",
     ("multi_broad", "completed_by_era", "2015-2019", "flagged")),
    ("posted results denominator",
     ("multi_broad", "completed2020_2025", "by_has_results", "True", "n")),
    ("posted results flagged",
     ("multi_broad", "completed2020_2025", "by_has_results", "True", "flagged")),
    ("no posted results denominator",
     ("multi_broad", "completed2020_2025", "by_has_results", "False", "n")),
    ("no posted results flagged",
     ("multi_broad", "completed2020_2025", "by_has_results", "False", "flagged")),
    ("reverse single-center denominator",
     ("single_reverse", "completed2020_2025", "n")),
    ("reverse single-center >=2 locations",
     ("single_reverse", "completed2020_2025", "ge2")),
    ("observational denominator",
     ("observational_completed2020_2025_multi_broad", "n")),
    ("observational flagged",
     ("observational_completed2020_2025_multi_broad", "le1")),
    ("summary-only denominator",
     ("summary_only_completed2020_2025", "n")),
    ("summary-only flagged",
     ("summary_only_completed2020_2025", "le1")),
    ("completed population 2020-2025",
     ("population_completed_2020_2025", "n")),
]
for label, keys in checks:
    o, n = g(old, *keys), g(new, *keys)
    status = "MATCH" if o == n else "DRIFT"
    print(f"{status} {label}: snapshot={o} rerun={n}")
PY

echo "REPRODUCE_STATUS=FULL"
