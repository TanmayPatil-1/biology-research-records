#!/bin/sh
# One-command reproduce for heart-stroke-atlas-county-rate-availability. Aggregate API queries + one public CSV,
# regenerated into scratch OUTSIDE this tree; committed results/ untouched.
# Honest status: FULL for the aggregate tables; literature search not regenerated.
set -eu
cd "$(dirname "$0")"
SCRATCH="${OPENBIOLOGY_SCRATCH:-/tmp/openbiology-heart-stroke-atlas-county-rate-availability}"
mkdir -p "$SCRATCH/results"
REPRODUCE_OUT_DIR="$SCRATCH/results" python3 code/reproduce.py > "$SCRATCH/run.log"
python3 - "$SCRATCH/results/sensitivity_50dc.csv" <<'PY'
import csv, sys
rows = {(r["cause"], r["geo"], r["group"]): int(r["available"]) for r in csv.DictReader(open(sys.argv[1]))}
assert rows[("heart","County","White")] == 3122 and rows[("heart","County","NHPI")] == 98
print("headline assertions passed: White 3122/3142, NHPI 98/3142")
PY
FIGURE_OUT="$SCRATCH/figure.png" python3 code/figures.py
echo "REPRODUCE_STATUS=FULL (aggregate tables regenerated in $SCRATCH; committed results/ untouched)"
