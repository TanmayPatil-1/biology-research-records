#!/usr/bin/env bash
# Reproduce headline results from fresh public NHANES downloads.
# Raw XPTs go to a scratch directory OUTSIDE this package (default:
# ~/.cache/pfas-nasem-tiers-data, override with PFAS_DATA_DIR).
# Only aggregate results/ and figures/ inside the package are written.
set -euo pipefail
cd "$(dirname "$0")"
DATA_DIR="${PFAS_DATA_DIR:-$HOME/.cache/pfas-nasem-tiers-data}"
python3 code/download_data.py --data-dir "$DATA_DIR"
python3 code/analysis.py --data-dir "$DATA_DIR" --out-dir results --figures-dir figures
echo "Done. Headline assertions passed; see results/headline.csv"
