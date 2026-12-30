#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 code/01_reproduce.py
echo "REPRODUCE_STATUS=AGGREGATES_ONLY"
echo "Full re-derivation from public CDC data: python3 code/01_reproduce.py --download"
