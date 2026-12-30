#!/usr/bin/env bash
# Reproduce headline numbers from a fresh NHANES 2021-23 download.
# Scratch (raw data + regenerated outputs) lives outside the package and is
# deleted on exit. Prints MATCH/MISMATCH per headline; exits non-zero on
# any mismatch. No network writes, no publish, no credentials.
set -euo pipefail
cd "$(dirname "$0")"
SCRATCH="$(mktemp -d)"
trap 'rm -rf "$SCRATCH"' EXIT
python3 download_data.py "$SCRATCH/data"
python3 code/compute.py "$SCRATCH/data" "$SCRATCH/out"
python3 code/figure.py "$SCRATCH/out/aggregates.csv" "$SCRATCH/fig1.png"
# Regenerated aggregates must equal the committed aggregates row for row.
python3 - "$SCRATCH/out/aggregates.csv" results/aggregates.csv <<'PY'
import sys
import pandas as pd
new = pd.read_csv(sys.argv[1]).sort_values("quantity").reset_index(drop=True)
old = pd.read_csv(sys.argv[2]).sort_values("quantity").reset_index(drop=True)
if new.equals(old):
    print(f"MATCH aggregates.csv: {len(new)} rows identical to committed")
else:
    print("MISMATCH aggregates.csv vs committed")
    sys.exit(1)
PY
echo "REPRODUCE OK"
