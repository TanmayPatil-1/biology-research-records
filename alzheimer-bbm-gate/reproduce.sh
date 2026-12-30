#!/usr/bin/env bash
# Regenerate aggregates + figure from the packaged census/inputs CSVs into
# scratch OUTSIDE the package; print MATCH/MISMATCH vs packaged aggregates.
# The census is a dated manual record of public documents; no public-data
# download applies (source documents are linked, not redistributed).
set -euo pipefail
cd "$(dirname "$0")"
SCRATCH="$(mktemp -d 2>/dev/null || mktemp -d ../.reproduce-scratch.XXXXXX)"
trap 'rm -rf "$SCRATCH"' EXIT
python3 code/compute.py --out "$SCRATCH"
python3 - "$SCRATCH/aggregates.csv" results/aggregates.csv <<'PY'
import csv,sys
def load(p):
    with open(p) as f: return {r["metric"]:r for r in csv.DictReader(f)}
new,old=load(sys.argv[1]),load(sys.argv[2]); ok=True
for k in sorted(old):
    if k not in new: print("MISMATCH missing",k); ok=False; continue
    for c in ["numerator","denominator","share_pct"]:
        if abs(float(new[k][c])-float(old[k][c]))>0.051:
            print(f"MISMATCH {k} {c}: regenerated {new[k][c]} vs packaged {old[k][c]}"); ok=False
print("MATCH" if ok else "MISMATCH"); sys.exit(0 if ok else 1)
PY
cp "$SCRATCH/aggregates.csv" results/aggregates.csv
cp "$SCRATCH"/fig1_*.png figures/
echo "reproduce: MATCH (aggregates + figure regenerated from packaged CSVs)"
