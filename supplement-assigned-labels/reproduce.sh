#!/usr/bin/env bash
# One-command reproduction: download public NHANES files to scratch,
# rerun analysis there (committed results untouched), compare numerics.
# Downloads all five DSQ cycles; analysis asserts expected report counts.
set -euo pipefail
cd "$(dirname "$0")"
PKG="$(pwd)"
export OPENBIOLOGY_SCRATCH="${OPENBIOLOGY_SCRATCH:-$(mktemp -d)}"
mkdir -p "$OPENBIOLOGY_SCRATCH"
case "$(cd "$OPENBIOLOGY_SCRATCH" && pwd)" in
  "$PKG"|"$PKG"/*) echo "OPENBIOLOGY_SCRATCH must be outside the package" >&2; exit 1;;
esac
python3 scripts/download_data.py
mkdir -p "$OPENBIOLOGY_SCRATCH/work/scripts" "$OPENBIOLOGY_SCRATCH/work/results"
cp scripts/analysis.py "$OPENBIOLOGY_SCRATCH/work/scripts/"
ln -sfn "$OPENBIOLOGY_SCRATCH/data" "$OPENBIOLOGY_SCRATCH/work/data"
python3 "$OPENBIOLOGY_SCRATCH/work/scripts/analysis.py"
python3 - "$OPENBIOLOGY_SCRATCH/work/results/results.json" results/results.json <<'PY'
import json, sys
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2])); bad = []
def walk(x, y, path):
    if isinstance(y, dict):
        for k, v in y.items():
            if k not in x: bad.append(f"{path}.{k} missing")
            else: walk(x[k], v, f"{path}.{k}")
    elif isinstance(y, list):
        if len(x) != len(y): bad.append(f"{path}: length {len(x)} vs {len(y)}")
        else:
            for i, v in enumerate(y): walk(x[i], v, f"{path}[{i}]")
    elif isinstance(y, (int, float)) and not isinstance(y, bool):
        tol = 0.11 if abs(y) < 1000 else abs(y) * 1e-4
        if abs(x - y) > tol: bad.append(f"{path}: rerun {x} vs committed {y}")
    elif x != y:
        bad.append(f"{path}: rerun {x!r} vs committed {y!r}")
walk(a, b, "")
for line in bad[:50]: print("MISMATCH", line)
print("REPRODUCE_STATUS=FULL" if not bad else "REPRODUCE_STATUS=MISMATCH")
sys.exit(0 if not bad else 1)
PY
