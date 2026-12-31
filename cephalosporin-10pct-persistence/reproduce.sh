#!/usr/bin/env bash
# Reproduce the cephalosporin "up to 10%" census from live APIs, in a scratch
# copy so committed snapshot results are never overwritten. Raw label
# documents go to scratch outside the package and are not committed.
# Live-API drift vs the 2026-12-30 snapshot will change counts; compare
# scratch results/summary.json against the committed snapshot.
set -euo pipefail
cd "$(dirname "$0")"
command -v python3 >/dev/null || { echo "ERROR: python3 not found" >&2; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/ceph-persistence-scratch.XXXXXX")"
trap 'rm -rf "$SCRATCH"' EXIT
cp -r code results figures "$SCRATCH"/
export CEPH_RAW="$SCRATCH/raw"
mkdir -p "$CEPH_RAW"
cd "$SCRATCH"
python3 code/census.py fetch
python3 code/census.py analyze
python3 code/validate_sample.py | tail -n 2
python3 code/03_make_figure.py
echo "REPRODUCE_STATUS=FULL (scratch rerun done; compare results/summary.json against committed 2026-12-30 snapshot, drift = API changed)"
