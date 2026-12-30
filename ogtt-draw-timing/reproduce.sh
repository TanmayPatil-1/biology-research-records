#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
SCRATCH="$(mktemp -d)"; trap 'rm -rf "$SCRATCH"' EXIT
# NOTE: analyze.py/figure.py write aggregate results/ and figures/ in place (regenerated values overwrite committed copies).
python3 code/analyze.py "$SCRATCH"
python3 code/figure.py
echo REPRODUCE_STATUS=FULL
