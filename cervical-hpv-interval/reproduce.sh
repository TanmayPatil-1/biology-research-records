#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
# Full recompute from public NHANES files (scratch: /tmp/hpv),
# then verify packaged aggregates + regenerate Figure 1.
python3 code/compute.py
python3 code/make_figure.py
