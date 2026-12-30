#!/usr/bin/env bash
# Fresh public NHIS download -> results/aggregates.csv + Figure 1.
# Raw zips are read in memory / from scratch outside this tree; aggregates only ship.
set -euo pipefail
cd "$(dirname "$0")"
SCRATCH="${OPENBIOLOGY_SCRATCH:-$(mktemp -d)}"
mkdir -p "$SCRATCH" results figures
export OPENBIOLOGY_SCRATCH="$SCRATCH"
echo "Scratch (raw data, not shipped): $SCRATCH"
echo "Pull date (UTC): $(date -u +%Y-%m-%dT%H:%M:%SZ)"
python3 code/02_analysis.py
python3 code/03_figures.py
echo "REPRODUCE_STATUS=FULL"
