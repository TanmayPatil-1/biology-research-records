#!/usr/bin/env bash
# One-command reproduction check for this draft record.
# Default: offline arithmetic + census consistency (no network).
# With --live: also re-query the public openFDA API and print current
# IV-frame cells next to the frozen 2026-12-31 cells (new snapshot).
set -euo pipefail
cd "$(dirname "$0")"
python3 code/reproduce_counts.py "$@"
