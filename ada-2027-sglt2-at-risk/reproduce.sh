#!/usr/bin/env bash
# One-command reproduction. Downloads public NHANES files from CDC/NCHS
# into a scratch directory OUTSIDE this package, reruns the analysis,
# and compares every numeric field against results/results.json.
# Exit 0 = match (percentages within 0.2 pp, millions within 0.05M,
# counts exact); exit 1 = mismatch or failure.
set -u
cd "$(dirname "$0")"
PKG="$(pwd)"
if [ -n "${NHANES_SCRATCH:-}" ]; then
  SCRATCH="$NHANES_SCRATCH"; mkdir -p "$SCRATCH"
else
  SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/ada-sglt2-nhanes.XXXXXX")"
  trap 'rm -rf "$SCRATCH"' EXIT
fi
case "$(cd "$SCRATCH" && pwd)" in
  "$PKG"|"$PKG"/*) echo "NHANES_SCRATCH must be outside the package" >&2; exit 1;;
esac
NHANES_SCRATCH="$SCRATCH" RESULTS_OUT="$SCRATCH/results.json" \
  python3 code/analyze.py || exit 1
python3 - "$SCRATCH/results.json" results/results.json <<'PY'
import json, sys
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
bad = []
def walk(x, y, path):
    if isinstance(y, dict):
        for k, v in y.items():
            if k == "label":
                continue
            if k not in x:
                bad.append(f"{path}.{k} missing")
            else:
                walk(x[k], v, f"{path}.{k}")
    elif isinstance(y, (int, float)) and not isinstance(y, bool):
        tol = 0.2 if path.endswith((".pct", ".lo", ".hi", ".se_pp",
                                    "_pct")) else 0.05
        if isinstance(y, int):
            tol = 0
        if abs(x - y) > tol:
            bad.append(f"{path}: rerun {x} vs committed {y}")
walk(a, b, "")
for line in bad:
    print("MISMATCH", line)
print("MATCH" if not bad else "MISMATCH")
sys.exit(0 if not bad else 1)
PY
