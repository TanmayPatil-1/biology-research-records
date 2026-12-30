#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
# Downloads openFDA bulk to scratch (or reuses $OPENBIOLOGY_LABELS_RX /
# $OPENBIOLOGY_SCRATCH/labels_rx.jsonl.gz), re-runs classifier v2 census,
# asserts headline counts exactly. Exit 0=FULL, 2=snapshot drift, 1=failure.
# Committed results/ are never overwritten. Raw label text stays in scratch.
set -u
cd "$(dirname "$0")"
python3 code/02_census.py
