#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
SCRATCH="${RECORD_SCRATCH:-$(mktemp -d)}"
mkdir -p "$SCRATCH"; SCRATCH="$(cd "$SCRATCH" && pwd)"
case "$SCRATCH" in "$ROOT"|"$ROOT"/*) echo "scratch inside tree refused" >&2; exit 1;; esac
export TMPDIR="$SCRATCH" MPLCONFIGDIR="$SCRATCH/mpl" PIP_CACHE_DIR="$SCRATCH/pip" PYTHONDONTWRITEBYTECODE=1
mkdir -p "$MPLCONFIGDIR"
cp "$ROOT/code/01_fetch_and_analyze.py" "$SCRATCH/census.py"
cp "$ROOT/code/02_followup.py" "$SCRATCH/followup.py"
(cd "$SCRATCH" && python3 census.py && python3 followup.py)
echo "frozen headline in $ROOT/results/summary.json; compare $SCRATCH/aggregates*.json (drift = DRIFT not FAIL)"
echo "REPRODUCE_STATUS=LIVE_FETCH (differences from the frozen snapshot are drift, not failure)"
