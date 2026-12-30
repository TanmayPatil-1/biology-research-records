#!/usr/bin/env bash
# Fresh-download NHANES 2017-Mar 2020 XPTs to scratch OUTSIDE the package,
# recompute aggregates/substrata/means, assert headline values and full
# MATCH vs committed results. Exits non-zero on any mismatch.
# No network writes, no publish, no credentials.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/lsss-reproduce.XXXXXX")"
trap 'rm -rf "$SCRATCH"' EXIT
python3 "$ROOT/download_data.py" "$SCRATCH/data"
python3 "$ROOT/code/analyze.py" "$SCRATCH/data" "$SCRATCH/out" > "$SCRATCH/log.txt"
cat "$SCRATCH/log.txt"
python3 - "$SCRATCH" "$ROOT" <<'PY'
import pandas as pd, sys
scratch, root = sys.argv[1], sys.argv[2]
ok = True
for name, keys in [("aggregates", ["panel", "rung"]),
                   ("substrata", ["stratum", "measure"]),
                   ("means", ["stratum", "variable"])]:
    new = pd.read_csv(f"{scratch}/out_{name}.csv")
    pkg = pd.read_csv(f"{root}/results/{name}.csv")
    cols = [c for c in pkg.columns if c not in keys]
    m = new.merge(pkg, on=keys, suffixes=("_new", "_pkg"))
    assert len(m) == len(pkg), (name, len(m), len(pkg))
    worst = max((m[c + "_new"] - m[c + "_pkg"]).abs().max() for c in cols)
    print(f"{name}: MATCH {len(m)}/{len(pkg)} rows, max diff {worst}")
    ok &= worst <= 0.011
agg = pd.read_csv(f"{scratch}/out_aggregates.csv")
def get(panel, rung, col):
    return float(agg[(agg.panel == panel) & (agg.rung == rung)].iloc[0][col])
headlines = [
    ("combined HTN denominator (M)", get("combined130_creatinine_base", "denominator", "millions"), 114.71),
    ("monitor band combined (%)", get("combined130_creatinine_base", "monitor_band_ACEi_ARB_within_L3", "pct"), 27.87),
    ("monitor band combined SE (pp)", get("combined130_creatinine_base", "monitor_band_ACEi_ARB_within_L3", "se_pp"), 0.95),
    ("monitor band combined (M)", get("combined130_creatinine_base", "monitor_band_ACEi_ARB_within_L3", "millions"), 31.97),
    ("monitor band combined SE (M)", get("combined130_creatinine_base", "monitor_band_ACEi_ARB_within_L3", "se_m"), 1.87),
    ("monitor band diagnosed/medicated (M)", get("diag_med_creatinine_base", "monitor_band_ACEi_ARB_within_L3", "millions"), 30.92),
    ("monitor band exam-only (M)", get("exam_only_undiagnosed", "monitor_band_ACEi_ARB_within_L3", "millions"), 1.05),
]
for label, got, want in headlines:
    match = abs(got - want) <= 0.011
    ok &= match
    print(f"headline {label}: {got} vs {want} {'MATCH' if match else 'MISMATCH'}")
for panel, want in [("combined130_creatinine_base", 1.493),
                    ("diag_med_creatinine_base", 2.123),
                    ("exam_only_undiagnosed", 1.028)]:
    ratio = (get(panel, "L3_+ksparing_ksupp_narrow_eligible", "millions")
             / get(panel, "residual_L3_no_ACEi_ARB", "millions"))
    match = abs(ratio - want) <= 0.002
    ok &= match
    print(f"ratio {panel}: {ratio:.3f}x vs {want}x {'MATCH' if match else 'MISMATCH'}")
sys.exit(0 if ok else 1)
PY
echo "REPRODUCE: MATCH"
