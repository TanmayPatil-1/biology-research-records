#!/bin/sh
# One-command reproduction. Downloads FDA NDC Directory + Orange Book bulk
# files to /tmp (never into this record), queries the openFDA label API,
# writes aggregates only to results/, regenerates the figure.
# Snapshot note: shipped numbers are the 2026-12-30 snapshot
# (openFDA last_updated 2026-12-29; NDC Directory 2026-12-30;
# Orange Book EOBZIP_2026_11). All three sources update, so a later rerun
# is expected to drift; the check at the end prints MATCH or DRIFT rather
# than failing. Set SNAPSHOT_DATE=YYYYMMDD to re-anchor "marketed".
set -eu
cd "$(dirname "$0")"
export STATIN_TMP="${STATIN_TMP:-/tmp/statin-pregnancy}"
mkdir -p "$STATIN_TMP" results figures
python3 - <<'PY'
import io, os, urllib.request, zipfile
tmp = os.environ["STATIN_TMP"]
jobs = [("https://www.accessdata.fda.gov/cder/ndctext.zip",
         {"product.txt", "package.txt"}),
        ("https://www.fda.gov/media/76860/download", {"products.txt"})]
for url, want in jobs:
    print("Downloading", url)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 research"})
    data = urllib.request.urlopen(req, timeout=300).read()
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        for name in z.namelist():
            base = os.path.basename(name).lower()
            if base in want:
                open(os.path.join(tmp, base), "wb").write(z.read(name))
                print(" extracted", base)
PY
python3 code/census.py > "$STATIN_TMP/census.log"
python3 code/supplement.py > "$STATIN_TMP/supplement.log"
python3 code/make_figure.py
python3 - <<'PY'
import json
a = json.load(open("results/aggregates.json"))["doc_total"]
s = json.load(open("results/supplement.json"))
shipped = {"docs": 747, "residue": 195, "residue_marketed": 195,
           "products": 1146, "residue_products": 244}
got = {"docs": a["n"], "residue": a["residue"], "residue_marketed": a["residue_m1"],
       "products": s["ndc_product_totals"]["products_m1"],
       "residue_products": s["ndc_product_totals"]["residue"]}
print("shipped (2026-12-30):", shipped)
print("rerun:               ", got)
print("MATCH" if got == shipped else
      "DRIFT (expected after 2026-12-30; sources update daily/monthly)")
PY
echo "Wrote results/{aggregates,supplement}.json, results/*.csv, figures/decomposition.png"
echo "Raw downloads and row-level joins stayed in $STATIN_TMP"
