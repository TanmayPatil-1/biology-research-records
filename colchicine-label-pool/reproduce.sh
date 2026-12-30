#!/usr/bin/env bash
# Regenerate NHANES aggregates + figure from fresh public downloads in
# scratch outside the package; print MATCH/MISMATCH vs packaged values.
# The payer census CSVs are a dated manual census, not regenerated here.
set -euo pipefail
cd "$(dirname "$0")"
SCRATCH="$(mktemp -d)"
trap 'rm -rf "$SCRATCH"' EXIT
mkdir -p "$SCRATCH/data" "$SCRATCH/out"
python3 download_data.py "$SCRATCH/data"
python3 code/compute.py --scratch "$SCRATCH/data" --out "$SCRATCH/out" > "$SCRATCH/log.txt"
python3 - "$SCRATCH/out/results/colchicine_pools.csv" results/colchicine_pools.csv <<'PY'
import csv, sys
def load(p):
    with open(p) as f:
        return {(r["cycle"], r["definition"]): r for r in csv.DictReader(f)}
new, old = load(sys.argv[1]), load(sys.argv[2])
ok = True
for k in sorted(old):
    if k not in new:
        print("MISMATCH missing", k); ok = False; continue
    for col in ["n", "millions", "se_millions", "pct_of_denom", "se_pp"]:
        a, b = new[k][col], old[k][col]
        if a == b:
            continue
        try:
            if abs(float(a) - float(b)) <= 0.01:
                continue
        except ValueError:
            pass
        print(f"MISMATCH {k} {col}: regenerated {a} vs packaged {b}"); ok = False
print("MATCH" if ok else "MISMATCH")
sys.exit(0 if ok else 1)
PY
cp "$SCRATCH/out/results/colchicine_pools.csv" results/colchicine_pools.csv
cp "$SCRATCH/out/figures/fig1_colchicine_pools.png" figures/fig1_colchicine_pools.png
echo "reproduce: MATCH (results + figure regenerated)"
