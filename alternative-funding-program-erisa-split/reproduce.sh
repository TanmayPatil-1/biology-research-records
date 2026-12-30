#!/usr/bin/env bash
set -euo pipefail
PKG="$(cd "$(dirname "$0")" && pwd)"
SCRATCH="$(mktemp -d)"
trap 'rm -rf "$SCRATCH"' EXIT
python3 "$PKG/code/compute.py" "$SCRATCH"
diff -u "$PKG/results/aggregates.csv" "$SCRATCH/results/aggregates.csv"
diff -u "$PKG/figures/"*.svg "$SCRATCH/figures/"*.svg
echo "MATCH"
