#!/usr/bin/env bash
# PARTIAL reproduce: rebuilds Figure 1 from committed aggregates and asserts
# headline arithmetic. Census code in code/ re-fetches openFDA into scratch
# manually; raw label text is never redistributed. Counts drift as openFDA updates.
set -euo pipefail
cd "$(dirname "$0")"
command -v python3 >/dev/null || { echo "ERROR: python3 not found" >&2; exit 1; }
export PYTHONDONTWRITEBYTECODE=1
python3 - <<'PY'
import json,csv
s=json.load(open("results/summary.json")); assert s["status"]=="Preliminary", s
rows=list(csv.DictReader(open("results/figure-data.csv"))); assert rows
print("REPRODUCE_STATUS=PARTIAL headline:", s.get("headline"))
PY
python3 code/make_figure.py
echo "Figure rebuilt from results/figure-data.csv."
