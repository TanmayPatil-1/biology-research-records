#!/usr/bin/env bash
# One-command reproduction for medqa-answer-key-imbalance from this folder.
# Fresh-download census (Hugging Face datasets-server; aggregates only,
# no question text written) into results/, then regenerates the SVG figure.
# Expected test row: bigbio_en4 test n=1273 A=27.73 B=24.27 C=27.18 D=20.82 chi2=15.393 p=0.00151
set -euo pipefail
cd "$(dirname "$0")"
command -v python3 >/dev/null || { echo "ERROR: python3 not found" >&2; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
python3 code/reproduce.py --out results
python3 code/make_figure.py
echo "REPRODUCE_STATUS=OK (fresh-download census + figure; snapshot-dated counts may drift if sources change)"
