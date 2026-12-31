#!/bin/sh
# One-command reproduce: public CMS files only (data.cms.gov).
# Downloads the four quarterly Provider of Services File - Clinical
# Laboratories CSVs (Q4 2025-Q3 2026; URLs in code/01_census.py), then
# range-downloads Q2/Q3 2026 again for the extra aggregates
# (code/02_extra_pull.py, raw files in a temp dir, deleted after).
# CMS bandwidth is slow (~0.35 MB/s per connection observed
# 2026-12-30); expect ~15+ minutes. Requires pandas (requirements.txt).
# Aggregates only are written; no row-level data are saved.
# Prints MATCH/DRIFT against the shipped results and exits 2 on DRIFT.
set -e
cd "$(dirname "$0")"
TMP=$(mktemp -d)
cp results/results.json "$TMP/results.shipped.json"
cp results/results-extra.json "$TMP/results-extra.shipped.json"
python3 -u code/01_census.py
python3 -u code/02_extra_pull.py
python3 code/03_make_figure.py
python3 - "$TMP" <<'PY'
import json, sys
tmp = sys.argv[1]
old = json.load(open(f"{tmp}/results.shipped.json"))
new = json.load(open("results/results.json"))
old.pop("generated", None); new.pop("generated", None)
old_x = json.load(open(f"{tmp}/results-extra.shipped.json"))
new_x = json.load(open("results/results-extra.json"))
q3 = new["quarters"][-1]["counts"]
print("Q3 2026 rebuilt:", {k: q3[k] for k in
      ("active", "expired", "expired_gt90d", "expired_gt365d",
       "expired_gt730d", "term_gt2y31d")})
if old == new and old_x == new_x:
    print("REPRODUCE_STATUS=MATCH (aggregates identical to shipped)")
else:
    print("REPRODUCE_STATUS=DRIFT (aggregates differ from shipped; "
          "CMS may have replaced a quarterly file)")
    sys.exit(2)
PY
rm -rf "$TMP"
