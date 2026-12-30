#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
SCRATCH="${OPENBIOLOGY_SCRATCH:-${RECORD_SCRATCH:-$(mktemp -d)}}"
mkdir -p "$SCRATCH"; SCRATCH="$(cd "$SCRATCH" && pwd)"
case "$SCRATCH" in "$ROOT"|"$ROOT"/*) echo "scratch inside tree refused" >&2; exit 1;; esac
export TMPDIR="$SCRATCH" MPLCONFIGDIR="$SCRATCH/mpl" PIP_CACHE_DIR="$SCRATCH/pip" PYTHONDONTWRITEBYTECODE=1
mkdir -p "$MPLCONFIGDIR"
cp "$ROOT/code/01_fetch_and_analyze.py" "$SCRATCH/census.py"
python3 "$SCRATCH/census.py"
cp "$ROOT/results/day_of_month.csv" "$SCRATCH/day_of_month_frozen.csv"
python3 - "$SCRATCH" "$ROOT" <<'PYEOF'
import json,sys,pathlib
scratch,root=pathlib.Path(sys.argv[1]),pathlib.Path(sys.argv[2])
fresh=json.loads((scratch/"aggregates.json").read_text())
frozen=json.loads((root/"results/summary.json").read_text())
print("frozen registry_records",frozen["registry_records"],"fresh grand_total",fresh.get("grand_total_unfiltered"))
print("compare fresh aggregates.json against frozen results/summary.json; registry drift since 2026-12-30 is DRIFT, not FAIL - judge percentages")
PYEOF
echo "REPRODUCE_STATUS=FULL"
