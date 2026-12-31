#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
# Scratch outside the package, on the same filesystem (system /tmp may be
# a small tmpfs); removed on exit. Override with BARI_SCRATCH if desired.
SCRATCH="${BARI_SCRATCH:-$PWD/../.bariatric-scratch-$$}"
mkdir -p "$SCRATCH"
trap 'rm -rf "$SCRATCH"' EXIT
python3 download_data.py "$SCRATCH"
python3 code/analysis.py "$SCRATCH"
python3 code/make_figure.py
python3 code/self_check.py
