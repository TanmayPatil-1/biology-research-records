#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
# Preliminary record - see README.md. Documents only.
#
# Runs code/reproduce.py (Python 3 standard library only; needs an
# internet connection for the public openFDA label API). It re-pulls
# the methylphenidate hydrochloride label census, applies the
# PI-bearing filter and exact-phrase search, writes only aggregate
# counts to results/summary_regenerated.json (raw label text is held
# in memory, never written into this package), and prints the
# regenerated counts next to the committed 2026-12-31 snapshot:
# 10/74 documents miss, 9/10 original-packager, 6/47 applications
# latest-per-application, 2/27 documents effective in 2026.
# The DailyMed rescue (0/10) is an archived snapshot aggregate; the
# script prints the miss list for a by-hand DailyMed re-check.
# Labels revise, so a later re-run may drift; drift is a note, not
# a failure.
set -euo pipefail
cd "$(dirname "$0")"
if ! command -v python3 >/dev/null 2>&1; then
  printf '%s\n' "ERROR: python3 not found on PATH; install Python 3 first, then re-run: bash reproduce.sh" >&2
  exit 1
fi
export PYTHONDONTWRITEBYTECODE=1
python3 code/reproduce.py
echo "REPRODUCE_STATUS=FULL"
