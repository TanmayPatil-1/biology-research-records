#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 code/01_query_openfda.py
python3 code/02_make_figure.py
echo "REPRODUCE_STATUS=FULL"
