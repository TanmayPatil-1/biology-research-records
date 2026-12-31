#!/usr/bin/env bash
# Arithmetic check + owed-verification query printout for this draft record.
# This does NOT re-pull FDA/openFDA/DailyMed data and does not verify the
# hunt cells; see README "Verification status". No network access.
set -euo pipefail
cd "$(dirname "$0")"
python3 code/reproduce_counts.py
