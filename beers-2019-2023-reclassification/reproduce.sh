#!/bin/sh
# Reproduce Beers 2019->2023 MEPS analysis. Downloads public MEPS PUFs from AHRQ.
set -eu
cd "$(dirname "$0")"
mkdir -p data results figures
for puf in h229a h233 h239a h243 h248a h251; do
  if [ ! -f "data/${puf}.dta" ]; then
    echo "Downloading $puf ..."
    curl -fsSL "https://meps.ahrq.gov/mepsweb/data_files/pufs/${puf}/${puf}dta.zip" -o "data/${puf}dta.zip"
    (cd data && unzip -o -q "${puf}dta.zip")
  fi
done
python3 code/analyze_meps.py > /dev/null
python3 code/make_figure.py
python3 - <<'PY'
import json
p=json.load(open("results/results.json"))["pooled"]
checks={"pim2019":41.474,"pim2023":45.273,"newly":3.799,"newly_init":2.539,
"newly_init_misscounted":2.786,"excl_glipizide":1.793,"deflagged":0.0}
for k,v in checks.items():
    assert abs(p[k]["pct"]-v)<0.01,(k,p[k]["pct"],v)
print("MATCH headline asserts",checks)
PY
echo "Wrote results/results.json and figures/decomposition.png"
