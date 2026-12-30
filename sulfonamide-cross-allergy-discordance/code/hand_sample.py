#!/usr/bin/env python3
"""Fresh hand-validation sample: 4 docs/generic x 15 = 60, seed-fixed random
from single-ingredient census docs. Emits coding sheet with every
sulfonamide/sulfa sentence in searched fields, WITHOUT parser verdict.
Hand labels are entered in hand_labels.csv by a human/agent reader, then
score_validation.py compares. Usage: hand_sample.py [seed] [per_generic] [tag]
"""
import json, gzip, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from census import SEARCH_FIELDS, SULFA, sentences, field_text, packager

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261230
per = int(sys.argv[2]) if len(sys.argv) > 2 else 4
tag = sys.argv[3] if len(sys.argv) > 3 else 'v1'

with gzip.open(f'{BASE}/scratch/single_ingredient_docs.json.gz', 'rt') as f:
    all_docs = json.load(f)
rng = random.Random(seed)
lines, index = [], []
for g, docs in all_docs.items():
    idx = list(range(len(docs))); rng.shuffle(idx)
    for j, i in enumerate(idx[:per]):
        d = docs[i]; sid = f'{tag}-{g.split()[0]}-{j}'
        index.append(dict(sample_id=sid, generic=g, doc_index=i))
        lines.append(f'\n=== {sid} generic={g} packager={packager(d)} eff={d.get("effective_time")}')
        found = 0
        for fld in SEARCH_FIELDS:
            txt = field_text(d, fld)
            for s in sentences(txt):
                if SULFA.search(s):
                    lines.append(f'[{fld}] {s[:600]}'); found += 1
        if not found:
            lines.append('[NO sulfonamide/sulfa sentence in searched fields]')
with open(f'{BASE}/scratch/hand_coding_sheet_{tag}.txt', 'w') as f:
    f.write('\n'.join(lines))
with open(f'{BASE}/scratch/hand_index_{tag}.json', 'w') as f:
    json.dump(index, f)
print(f'{len(index)} docs -> scratch/hand_coding_sheet_{tag}.txt')
