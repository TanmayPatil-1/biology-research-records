#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 code/01_primary_analysis.py
echo "REPRODUCE_STATUS=FULL"
