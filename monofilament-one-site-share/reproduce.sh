#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
SCRATCH_DIR="${SCRATCH_DIR:-$(mktemp -d)}"; export SCRATCH_DIR
trap 'rm -rf "$SCRATCH_DIR"' EXIT
mkdir -p "$SCRATCH_DIR/data" "$SCRATCH_DIR/outputs"
python3 - <<'PY'
import urllib.request, os
scratch=os.environ['SCRATCH_DIR']
files=[(1999,'DEMO'),(1999,'LEXPN'),(1999,'DIQ'),(1999,'LAB10'),(2001,'DEMO_B'),(2001,'LEXPN_B'),(2001,'DIQ_B'),(2001,'L10_B'),(2003,'DEMO_C'),(2003,'LEXPN_C'),(2003,'DIQ_C'),(2003,'L10_C')]
for y,f in files:
    url=f'https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{y}/DataFiles/{f}.xpt'
    data=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=120).read()
    open(f'{scratch}/data/{f}.xpt','wb').write(data); print(f,len(data))
PY
export DATA_DIR="$SCRATCH_DIR/data" OUT_DIR="$SCRATCH_DIR/outputs" RESULTS_DIR="$SCRATCH_DIR/outputs" FIG_DIR="$SCRATCH_DIR/outputs"
python3 code/analysis.py > "$SCRATCH_DIR/outputs/analysis.log" 2>&1
python3 code/attacker.py > "$SCRATCH_DIR/outputs/attacker.log" 2>&1
python3 code/figure.py
python3 - <<'PY'
import csv, os, sys
rows=list(csv.DictReader(open(os.path.join(os.environ['SCRATCH_DIR'],'outputs','prevalence.csv'))))
r=[x for x in rows if x['group']=='pooled'][0]
checks=[('ge1_pct',13.15),('ge2_pct',6.20),('exact1_share_pos_pct',52.89)]
ok=True
for k,want in checks:
    got=float(r[k]); good=abs(got-want)<=0.05; ok&=good
    print(f"{k}: got {got:.2f}, README {want:.2f} -> {'MATCH' if good else 'MISMATCH'}")
sys.exit(0 if ok else 1)
PY
python3 - <<'PY'
import csv
rows=list(csv.DictReader(open("results/census_coded.csv")))
prim=[r for r in rows if r["in_primary_census"]=="yes"]
print(f"census coded rows={len(rows)} primary-query rows={len(prim)}")
assert len(rows)==38 and len(prim)==35
PY
echo "REPRODUCE_STATUS=FULL (prevalence/association headline + coded census counts; census search itself is not rerun)"
