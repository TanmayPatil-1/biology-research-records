#!/usr/bin/env bash
# Reproduce the falls-increased-risk-pool record from public source data.
# Downloads BRFSS 2023 + 2020 from CDC into scratch space
# OUTSIDE this package, rebuilds aggregate results/ + figures/, and
# self-checks the headline against the committed values, printing
# MATCH/MISMATCH and exiting non-zero on mismatch. Raw microdata are
# never written into the package and the scratch directory is removed
# on exit. Override the scratch location with FALLS_SCRATCH (must be
# outside the package; on this VM /tmp may be a small tmpfs, so the
# default is a sibling directory on the same filesystem).
set -euo pipefail
cd "$(dirname "$0")"
SCRATCH="${FALLS_SCRATCH:-$PWD/../.falls-scratch-$$}"
SCRATCH="$(realpath -m "$SCRATCH")"
case "$SCRATCH" in
  "$PWD"|"$PWD"/*)
    echo "FALLS_SCRATCH must be outside the package: $SCRATCH" >&2
    exit 2
    ;;
esac
mkdir -p "$SCRATCH"
trap 'rm -rf "$SCRATCH"' EXIT
python3 download_data.py "$SCRATCH"
python3 code/analysis.py "$SCRATCH"
python3 code/make_figure.py
python3 code/self_check.py
echo "REPRODUCE: MATCH (headline regenerated from fresh CDC download)"
