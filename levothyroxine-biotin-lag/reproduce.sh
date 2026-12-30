#!/usr/bin/env bash
# One-command reproduction for levothyroxine-biotin-lag from this folder.
# Re-runs the openFDA aggregate counts (no raw label text saved) and
# regenerates Figure 1 from the committed results/summary.json.
# Live counts drift as openFDA updates; compare against the committed
# snapshot (meta.last_updated 2026-12-29) in README/results:
# oral 6/17 present, 11/17 absent; Synthroid 1/1; generics 5/11;
# other brands 0/5; IV 2/12 (never pooled with oral).
set -euo pipefail
cd "$(dirname "$0")"
command -v python3 >/dev/null || { echo "ERROR: python3 not found" >&2; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
python3 code/reproduce.py
python3 code/make_figure.py
echo "Compare live counts above against the committed snapshot in README/results; drift = source data changed."
echo "REPRODUCE_STATUS=OK (aggregate counts + figure; gates in README remain open)"
