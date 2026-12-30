#!/usr/bin/env bash
# Reproduce this record: download the 22 public BRFSS files (main files
# from a parquet mirror of the CDC XPTs; split-sample version files from
# a university mirror of the CDC annual-data tree — see
# DATA_PROVENANCE.md for canonical CDC URLs), verify SHA-256 against
# results/provenance.json, rerun the analysis, and regenerate the figure.
# Raw microdata goes to a temporary scratch directory OUTSIDE the
# package tree and is deleted on exit; only aggregates land in results/.
# Expected: ~1.6 GB of downloads; roughly 10-30 minutes depending on
# network and machine. Prints REPRODUCE_STATUS=FULL only when every
# step succeeds; otherwise exits non-zero.
set -euo pipefail
cd "$(dirname "$0")"
# Scratch lives outside the package tree (sibling by default; override
# with OPENBIOLOGY_SCRATCH). /tmp may be too small for the downloads.
SCRATCH="$(mktemp -d "${OPENBIOLOGY_SCRATCH:-$(dirname "$PWD")}/.brfss-scd-scratch.XXXXXX")"
trap 'rm -rf "$SCRATCH"' EXIT
export TMPDIR="$SCRATCH"
# Install pinned deps into the scratch dir (no venv/ensurepip needed,
# and no system packages are touched).
python3 -m pip install -q --target "$SCRATCH/pylibs" -r requirements.txt
export PYTHONPATH="$SCRATCH/pylibs${PYTHONPATH:+:$PYTHONPATH}"
export BRFSS_SCRATCH="$SCRATCH"
python3 code/00_download.py
python3 code/analysis.py results
python3 code/02_figure.py
echo "REPRODUCE_STATUS=FULL"
echo "Aggregates in results/, figure in figures/. Raw microdata deleted with scratch."
