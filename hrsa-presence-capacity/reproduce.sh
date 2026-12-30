#!/usr/bin/env bash
# One-command reproduction: download public HRSA/UDS/CHR files to scratch,
# rerun both scripts there (committed results untouched), compare tables.
# Register is live: committed snapshot warehouse date 2026-12-29; later
# snapshots drift and will mismatch (01_verify_sites.py prints the date).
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
cp scripts/01_verify_sites.py scripts/02_uds_capacity.py "$OPENBIOLOGY_SCRATCH/work/scripts/"
ln -sfn "$OPENBIOLOGY_SCRATCH/data" "$OPENBIOLOGY_SCRATCH/work/data"
python3 "$OPENBIOLOGY_SCRATCH/work/scripts/01_verify_sites.py"
python3 "$OPENBIOLOGY_SCRATCH/work/scripts/02_uds_capacity.py"
python3 - "$OPENBIOLOGY_SCRATCH/work/results" results <<'PY'
import csv, math, sys
from pathlib import Path
new, old = Path(sys.argv[1]), Path(sys.argv[2]); bad = []
for name in ["tier_sensitivity.csv", "thin_presence_sensitivity.csv",
             "county_capacity_v2.csv", "uds_org_capacity.csv"]:
    a = list(csv.reader(open(new / name))); b = list(csv.reader(open(old / name)))
    if len(a) != len(b) or a[0] != b[0]:
        bad.append(f"{name}: shape/header {len(a)}x{len(a[0])} vs {len(b)}x{len(b[0])}"); continue
    for i, (ra, rb) in enumerate(zip(a[1:], b[1:]), 2):
        for j, (x, y) in enumerate(zip(ra, rb)):
            try:
                fx, fy = float(x), float(y)
                if math.isnan(fx) and math.isnan(fy): continue
                if abs(fx - fy) > max(1e-6, abs(fy) * 1e-6):
                    bad.append(f"{name}:{i} col{j}: rerun {x} vs committed {y}")
            except ValueError:
                if x != y: bad.append(f"{name}:{i} col{j}: rerun {x!r} vs committed {y!r}")
for line in bad[:50]: print("MISMATCH", line)
print("REPRODUCE_STATUS=FULL" if not bad else "REPRODUCE_STATUS=MISMATCH (check register warehouse date for drift)")
sys.exit(0 if not bad else 1)
PY
