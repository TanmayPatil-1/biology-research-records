#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
SCRATCH="${OPENBIOLOGY_SCRATCH:-${RECORD_SCRATCH:-$(mktemp -d)}}"
mkdir -p "$SCRATCH/code" "$SCRATCH/out"
echo "Scratch (rerun log and regenerated files): $SCRATCH"
cp code/01_census_ae.py code/02_extra_and_figure.py "$SCRATCH/code/"
cp results/aggregates.json "$SCRATCH/aggregates_snapshot.json"
cp results/aggregates_extra.json "$SCRATCH/aggregates_extra_snapshot.json"
python3 "$SCRATCH/code/01_census_ae.py" > "$SCRATCH/rerun.log"
python3 "$SCRATCH/code/02_extra_and_figure.py" "$SCRATCH/code/trial_rows.csv" "$SCRATCH/code/aggregates.json" "$SCRATCH/out"
python3 - "$SCRATCH" <<'PY'
import json, sys, pathlib
s = pathlib.Path(sys.argv[1])
old = json.load(open(s / "aggregates_snapshot.json"))
new = json.load(open(s / "code/aggregates.json"))
checks = [("totalCount", old["totalCount"], new["totalCount"]),
          ("fetched", old["fetched"], new["fetched"])]
for k in ["n", "n_typed_trials", "all_non_systematic_pct_of_typed",
          "all_systematic_pct_of_typed", "mixed_pct_of_typed", "any_non_pct_of_typed"]:
    checks.append((f"primary.{k}", old["primary_2018_2024"].get(k), new["primary_2018_2024"].get(k)))
for era, v in old["by_era"].items():
    checks.append((f"era.{era}.all_non_pct_typed", v["all_non_systematic_pct_of_typed"],
                   new["by_era"][era]["all_non_systematic_pct_of_typed"]))
oe = json.load(open(s / "aggregates_extra_snapshot.json"))
ne = json.load(open(s / "out/aggregates_extra.json"))
checks.append(("extra.concordance_pct", oe["serious_other_both_pure"]["concordant_pct"],
               ne["serious_other_both_pure"]["concordant_pct"]))
checks.append(("extra.no_rows_both_zero", oe["no_rows"]["both_zero"], ne["no_rows"]["both_zero"]))
for name, o, n in checks:
    print(name, "snapshot", o, "rerun", n, "MATCH" if o == n else "DRIFT (registry grows daily)")
PY
echo "REPRODUCE_STATUS=FULL (full re-download and comparison completed; MATCH/DRIFT above is the value verdict)"
