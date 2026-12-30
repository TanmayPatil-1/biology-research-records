#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
# Census counts to stdout/cache only; shipped results/ are snapshot artifacts.
# Delete code/data/ first for a fresh pull (pull.py reuses cache if present).
python3 code/pull.py
python3 code/analyze.py
python3 code/stubcheck.py
echo "REPRODUCE_STATUS=CENSUS_COUNTS_HAND_VALIDATION_MANUAL"
