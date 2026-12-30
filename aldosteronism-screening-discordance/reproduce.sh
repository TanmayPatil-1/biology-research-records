#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
# Preliminary record - see README.md. Scratch (raw NHANES files) stays
# OUTSIDE the package: set OPENBIOLOGY_SCRATCH to a workspace dir, or a
# temp dir is created and deleted on exit.
set -euo pipefail
cd "$(dirname "$0")"
command -v python3 >/dev/null || { echo "python3 required" >&2; exit 1; }
PKG="$(pwd)"
if [ -n "${OPENBIOLOGY_SCRATCH:-}" ]; then
  SCRATCH="$OPENBIOLOGY_SCRATCH"; mkdir -p "$SCRATCH"
else
  SCRATCH="$(mktemp -d)"; trap 'rm -rf "$SCRATCH"' EXIT
fi
case "$(cd "$SCRATCH" && pwd)" in
  "$PKG"|"$PKG"/*) echo "refusing scratch inside package" >&2; exit 1;;
esac
python3 download_data.py "$SCRATCH/data"
python3 code/01_analysis.py "$SCRATCH/data" results/
python3 code/02_make_figures.py
python3 - <<'PY'
import json, pandas as pd, sys
r = pd.read_csv("results/results.csv")
meta = json.load(open("results/meta.json"))
expected_counts = {"P_DEMO":15560,"P_BPQ":10195,"P_BPXO":11656,
                   "P_BIOPRO":10409,"P_RXQ_RX":32962,"P_SLQ":10195}
ok = meta["files"] == expected_counts
# headline: diagnosed-only discordant % by variant (README table)
expected = {("htndiag","combo_classes"):60.3, ("htndiag","osa_occ"):51.1,
            ("htndiag","stage2_or_med_osaocc"):13.3,
            ("htndiag","class1_only_combo_osaocc"):71.6,
            ("htn130","combo_classes"):61.0, ("htn130","osa_occ"):52.9,
            ("htn140","combo_classes"):49.4, ("htn140","osa_occ"):41.9}
for (h,v), exp in expected.items():
    row = r[(r.estimand=="endocrine_only_discordant_share") &
            (r.htn_def==h) & (r.variant==v)]
    got = round(100*float(row.estimate.iloc[0]),1) if len(row) else None
    print(h, v, "got", got, "expected", exp)
    ok = ok and got == exp
print("MATCH" if ok else "MISMATCH")
sys.exit(0 if ok else 1)
PY
echo "REPRODUCE_STATUS=FULL"
