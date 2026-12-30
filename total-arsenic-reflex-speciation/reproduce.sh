#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBIOLOGY_SCRATCH="${OPENBIOLOGY_SCRATCH:-$(mktemp -d)}"
mkdir -p "$OPENBIOLOGY_SCRATCH"
python3 download_data.py
python3 analysis/01_primary_analysis.py
echo "REPRODUCE_STATUS=FULL"
