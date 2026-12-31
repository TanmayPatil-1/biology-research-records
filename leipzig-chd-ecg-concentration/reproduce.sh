#!/usr/bin/env bash
# Offline reproduction from bundled aggregates (stdlib Python 3 only).
# To regenerate aggregates from PhysioNet first: python3 code/00_fetch_parse.py
set -euo pipefail
cd "$(dirname "$0")"
python3 code/01_primary_analysis.py
echo REPRODUCE_STATUS=FULL
