#!/usr/bin/env python3
"""Score parser vs hand labels (results/hand_labels_<tag>.csv:
sample_id,hand_grade in contraindication|warning|mention|silent).
Primary endpoint: warn-or-contraindication vs mention/silent.
Usage: score_validation.py [tag]"""
import json, gzip, os, sys, csv, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from census import parse_doc
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tag = sys.argv[1] if len(sys.argv) > 1 else 'v1'
with gzip.open(f'{BASE}/scratch/single_ingredient_docs.json.gz', 'rt') as f:
    all_docs = json.load(f)
with open(f'{BASE}/scratch/hand_index_{tag}.json') as f: index = json.load(f)
with open(f'{BASE}/results/hand_labels_{tag}.csv') as f:
    hand = {r['sample_id']: r['hand_grade'] for r in csv.DictReader(f)}
rows, conf = [], collections.Counter()
for e in index:
    doc = all_docs[e['generic']][e['doc_index']]
    p = parse_doc(doc)['grade']; h = hand[e['sample_id']]
    pw, hw = p in ('contraindication','warning'), h in ('contraindication','warning')
    conf[(hw, pw)] += 1
    rows.append(dict(sample_id=e['sample_id'], generic=e['generic'], hand=h, parser=p,
                     agree_warn=hw == pw, agree_grade=h == p))
tp, fp, fn, tn = conf[(True,True)], conf[(False,True)], conf[(True,False)], conf[(False,False)]
prec = tp/(tp+fp) if tp+fp else float('nan'); rec = tp/(tp+fn) if tp+fn else float('nan')
grade_agree = sum(r['agree_grade'] for r in rows)
out = dict(tag=tag, n=len(rows), tp=tp, fp=fp, fn=fn, tn=tn,
           precision=round(prec,4), recall=round(rec,4),
           grade_exact_agreement=f'{grade_agree}/{len(rows)}')
print(out)
for r in rows:
    if not r['agree_warn'] or not r['agree_grade']: print('DISAGREE', r)
with open(f'{BASE}/results/validation_{tag}.json','w') as f: json.dump(out, f, indent=1)
with open(f'{BASE}/results/validation_rows_{tag}.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
