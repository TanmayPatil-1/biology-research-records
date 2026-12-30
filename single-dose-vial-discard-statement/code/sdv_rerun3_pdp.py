#!/usr/bin/env python3
"""Worker1 pass 3: PDP relocation corrected (candidate superset must not
exclude PDP, which is outside WHOLE20) + non-core rescue field detail."""
import csv, re
from collections import Counter
from pathlib import Path
exec(open(Path(__file__).parent / 'sdv_rerun2_audit.py').read().split("# 1) Local audit")[0])

CORE_NOPDP = [f for f in CORE if f != PDP]
sub_core_nopdp = '(' + ' OR '.join(any_clause(CORE_NOPDP, p) for p in SUBS_PHRASES) + ')'
rows = []
def emit(metric, stratum, num, den, claimed=''):
    pct = round(100 * num / den, 2) if den else ''
    rows.append({'metric': metric, 'stratum': stratum, 'numerator': num, 'denominator': den, 'pct': pct, 'claimed': claimed})
    print(f'{metric} | {stratum}: {num}/{den}' + (f' = {pct}%' if den else '') + (f'  [claimed {claimed}]' if claimed else ''), flush=True)

tot, docs = retrieve('wholeSDV-noCoreNoPDPsubs-original',
                     ORIG + ' AND ' + any_clause(WHOLE20, 'single-dose vial') + ' AND NOT ' + sub_core_nopdp)
W = [classify2(d) for d in docs]
w_res = [r for r in W if r['whole_sdv2'] and not r['whole_subs']]
w_pdp = [r for r in w_res if r['pdp_discard']]
w_pdp_any = [r for r in w_res if r['pdp_subs']]
print(f'candidate superset={len(W)} local whole-SDV={sum(r["whole_sdv2"] for r in W)}')
emit('whole20 residue (local corrected)', 'original', len(w_res), 1474, '256/1474')
emit('PDP discard rescues whole20 residue (local corrected)', 'original', len(w_pdp), len(w_res), 'corrected 37/158 (23.4%); earlier 72/256 was query artifact')
emit('PDP any-sub rescues whole20 residue (local corrected)', 'original', len(w_pdp_any), len(w_res), '')
emit('whole20 residue after PDP discard (local corrected)', 'original', len(w_res) - len(w_pdp), 1474, '184/1474 implied')

# Non-core rescue detail on the 191 residue docs: which sub, unused/SDV context?
tot, docs = retrieve('residue-original-again', ORIG + ' AND ' + sdv_core + ' AND NOT ' + sub_core)
detail = Counter(); docs_rescued = 0
for d in docs:
    hit = False
    for k, v in d.items():
        if k in CORE or k in ('openfda', 'id', 'set_id', 'version', 'effective_time'):
            continue
        t = field_text(d, [k])
        for name, r in SUB_RE.items():
            if r.search(t):
                hit = True
                ctx = 'unused-near' if re.search(r'\bunused\b[^.]{0,80}\b' + name.split()[0] + r'\b|\b' + name.split()[0] + r'\b[^.]{0,80}\bunused\b', t) else 'no-unused-near'
                detail[(k, name, ctx)] += 1
    docs_rescued += hit
print(f'non-core rescue docs={docs_rescued}/{len(docs)}')
for k, c in sorted(detail.items()):
    print(f'  {k}: {c}')
emit('residue rescued by non-core fields', 'original core residue', docs_rescued, len(docs), '')
with open(Path(__file__).parent / 'aggregates3.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=['metric', 'stratum', 'numerator', 'denominator', 'pct', 'claimed'])
    w.writeheader(); w.writerows(rows)
print('wrote aggregates3.csv rows=', len(rows))
