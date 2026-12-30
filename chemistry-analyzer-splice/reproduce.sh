#!/usr/bin/env bash
# One-command reproduction. Downloads public NHANES files to scratch OUTSIDE
# the package, regenerates the aggregate results CSV and Figure 1, and asserts
# the headline values. The literature uptake census is manual (see README
# Methods) and is not rerun; its tallies are asserted from the census CSV.
# Requires: python3 with pandas, numpy, matplotlib.
set -euo pipefail
cd "$(dirname "$0")"

SCRATCH="$(mktemp -d)"
trap 'rm -rf "$SCRATCH"' EXIT

python3 code/analysis.py --scratch "$SCRATCH" \
  --out results/chemistry-analyzer-splice_results.csv

python3 - <<'PY'
import csv, collections, sys
rows = list(csv.DictReader(open("results/uptake_census.csv")))
primary = [r for r in rows if r["in_primary_denominator"] == "yes"]
tally = collections.Counter(r["coding"] for r in primary)
expected = {"adjusted": 1, "acknowledged_only": 4, "naive_splice": 15}
ok = len(primary) == 20 and all(tally.get(k, 0) == v for k, v in expected.items())
print("census tally:", dict(tally), "primary n =", len(primary),
      "MATCH" if ok else "MISMATCH")
sys.exit(0 if ok else 1)
PY

python3 code/make_figure.py \
  --results results/chemistry-analyzer-splice_results.csv \
  --census results/uptake_census.csv \
  --out figures/fig1_chemistry-analyzer-splice.png

echo "REPRODUCE_STATUS=FULL"
