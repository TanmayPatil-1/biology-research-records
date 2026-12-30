#!/bin/sh
# Downloads the open Zenodo deposit to scratch OUTSIDE this package tree
# (${OPENBIOLOGY_SCRATCH:-~/.cache/openbiology}), verifies hashes, asserts
# headline aggregate counts, writes aggregates + figure in-tree.
# Exit 0 + REPRODUCE_STATUS=FULL only on full regeneration.
set -e
cd "$(dirname "$0")"
python3 code/analysis.py
python3 code/figures.py
