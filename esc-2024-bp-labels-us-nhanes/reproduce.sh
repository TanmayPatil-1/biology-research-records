#!/bin/sh
# One-command reproduce for esc-2024-bp-labels-us-nhanes. Downloads public NHANES files to scratch
# OUTSIDE this tree, regenerates aggregates there, asserts headlines,
# redraws the figure to scratch, never overwrites committed results/.
# Honest status: FULL for the aggregate table; literature search not regenerated.
set -eu
cd "$(dirname "$0")"
SCRATCH="${OPENBIOLOGY_SCRATCH:-/tmp/openbiology-esc-2024-bp-labels-us-nhanes}"
mkdir -p "$SCRATCH/dl"
base21=https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles
base17=https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles
for f in DEMO_L BPXO_L BPQ_L MCQ_L DIQ_L GHB_L BIOPRO_L ALB_CR_L; do
  curl -fsSL -o "$SCRATCH/dl/$f.xpt" "$base21/$f.xpt"; done
for f in P_DEMO P_BPXO; do curl -fsSL -o "$SCRATCH/dl/$f.xpt" "$base17/$f.xpt"; done
python3 code/reproduce.py "$SCRATCH/dl" "$SCRATCH/aggregates.csv"
python3 - "$SCRATCH/aggregates.csv" <<'PY'
import csv, sys
rows = {(r["section"], r["measure"]): float(r["pct"]) for r in csv.DictReader(open(sys.argv[1])) if r["pct"]}
assert abs(rows[("headline","ESC elevated")] - 57.24) < 0.005
print("headline assertions passed: 57.24 elevated")
PY
FIGURE_OUT="$SCRATCH/figure.png" python3 code/figures.py
echo "REPRODUCE_STATUS=FULL (aggregate table regenerated in $SCRATCH; committed results/ untouched)"
