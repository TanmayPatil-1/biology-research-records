#!/usr/bin/env python3
"""Worker1 audit pass 2: corrected SDV regex (server phrase tokenizes hyphen,
so 'single dose vial' space form is in the claimed denominator), local audit
of the 191 server-residue docs, plural sensitivity, whole20/PDP relocation
re-derived from a candidate superset, server strata counts. Aggregates only."""
import csv, gzip, hashlib, json, re, time, urllib.error, urllib.parse, urllib.request
from collections import Counter
from pathlib import Path
exec(open(Path(__file__).parent / 'sdv_rerun.py').read().split("rows = []")[0].split('"""', 2)[2])

SDV2 = re.compile(r'\bsingle[-\s]dose vial\b')          # corrected local denom
SDV_HYPH = re.compile(r'\bsingle-dose vial\b')
SDV_SPACE = re.compile(r'\bsingle dose vial\b')

def classify2(doc):
    core, whole, pdp = field_text(doc, CORE), field_text(doc, WHOLE20), field_text(doc, [PDP])
    of = doc.get('openfda', {}) or {}
    hs = field_text(doc, ['how_supplied'])
    noncore_fields = {}
    for k, v in doc.items():
        if k in CORE or k in ('openfda', 'id', 'set_id', 'version', 'effective_time'):
            continue
        t = field_text(doc, [k])
        hits = [name for name, r in SUB_RE.items() if r.search(t)]
        if hits:
            noncore_fields[k] = hits
    return {
        'set_id': doc.get('set_id'), 'eff': str(doc.get('effective_time', ''))[:4],
        'original': bool(of.get('is_original_packager')),
        'generics': of.get('generic_name') or [], 'substances': of.get('substance_name') or [],
        'manufacturers': of.get('manufacturer_name') or [], 'applications': of.get('application_number') or [],
        'core_sdv2': bool(SDV2.search(core)), 'sdv_hyph': bool(SDV_HYPH.search(core)),
        'sdv_space': bool(SDV_SPACE.search(core)),
        'core_subs': [k for k, r in SUB_RE.items() if r.search(core)],
        'whole_sdv2': bool(SDV2.search(whole)),
        'whole_subs': [k for k, r in SUB_RE.items() if r.search(whole)],
        'pdp_discard': bool(re.search(r'\bdiscard\b', pdp)),
        'pdp_subs': [k for k, r in SUB_RE.items() if r.search(pdp)],
        'noncore_fields': noncore_fields,
        'mdv_core': bool(MDV_RE.search(core)), 'spu_core': bool(SPU_RE.search(core)),
        'mdv_hs': bool(MDV_RE.search(hs)), 'spu_hs': bool(SPU_RE.search(hs)),
        'sdv_hs': bool(SDV2.search(hs)),
        'other_pres_core': bool(OTHER_PRES_RE.search(core)),
        'broader_core': [k for k, p in BROADER.items() if re.search(p, core)],
        'discarding': bool(re.search(r'\bdiscarding\b', core)),
        'disposal_unused': bool(re.search(r'\bdisposal\b[^.]{0,60}\bunused\b|\bunused\b[^.]{0,60}\bdisposal\b', core)),
        'disposal_any': bool(re.search(r'\bdisposal\b', core)),
        'hs_hash': hashlib.sha256(hs.encode()).hexdigest()[:16] if hs else None,
    }

RX_EFF = 'openfda.product_type:"HUMAN PRESCRIPTION DRUG" AND effective_time:[20240101 TO 20261231]'
ORIG = RX_EFF + ' AND openfda.is_original_packager:true'
SUBS_PHRASES = ['discard', 'discarded', 'dispose', 'single-dose only', 'single dose only',
                'single use only', 'single-use only', 'do not reuse', 'for single use', 'one-time use']
sub_core = '(' + ' OR '.join(any_clause(CORE, p) for p in SUBS_PHRASES) + ')'
sdv_core = any_clause(CORE, 'single-dose vial')
rows = []
def emit(metric, stratum, num, den, claimed=''):
    pct = round(100 * num / den, 2) if den else ''
    rows.append({'metric': metric, 'stratum': stratum, 'numerator': num, 'denominator': den, 'pct': pct, 'claimed': claimed})
    print(f'{metric} | {stratum}: {num}/{den}' + (f' = {pct}%' if den else '') + (f'  [claimed {claimed}]' if claimed else ''), flush=True)

# 1) Local audit of server core-residue, original packager (claimed 191)
tot, docs = retrieve('residue-original', ORIG + ' AND ' + sdv_core + ' AND NOT ' + sub_core)
R = [classify2(d) for d in docs]
print(f'local SDV (hyph-or-space) in core: {sum(r["core_sdv2"] for r in R)}/{len(R)}; '
      f'hyphen form {sum(r["sdv_hyph"] for r in R)}, space-only {sum(r["sdv_space"] and not r["sdv_hyph"] for r in R)}, '
      f'neither {sum(not r["core_sdv2"] for r in R)}')
print(f'local claimed-subs in core (should be 0): {sum(bool(r["core_subs"]) for r in R)} '
      f'{Counter(s for r in R for s in r["core_subs"])}')
gen = Counter(g for r in R for g in r['generics']); top = gen.most_common(10)
print(f'generics={len(gen)} doc-sum={sum(gen.values())} top={top}')
emit('residue generic terms (local audit)', 'original', len(gen), len(gen), '91')
emit('top generic share (local audit)', 'original residue', top[0][1], len(R), '8/191 (4.2%)')
for yr in ['2024', '2025', '2026']:
    print(f'residue eff {yr}: {sum(r["eff"]==yr for r in R)}')
print(f'mixed MDV core={sum(r["mdv_core"] for r in R)}, SPU core={sum(r["spu_core"] for r in R)}, '
      f'MDV/SPU how_supplied={sum(r["mdv_hs"] or r["spu_hs"] for r in R)}, '
      f'other-presentation={sum(r["other_pres_core"] for r in R)}, SDV in how_supplied={sum(r["sdv_hs"] for r in R)}')
print(f'broader: {Counter(x for r in R for x in r["broader_core"])}; discarding={sum(r["discarding"] for r in R)}, '
      f'disposal_any={sum(r["disposal_any"] for r in R)}, disposal-near-unused={sum(r["disposal_unused"] for r in R)}')
nc = Counter(f for r in R for f in r['noncore_fields'])
print(f'non-core-field claimed-sub rescue: docs={sum(bool(r["noncore_fields"]) for r in R)}/{len(R)} by field={dict(nc)}')
emit('residue rescued by non-core fields (local audit)', 'original core residue',
     sum(bool(r['noncore_fields']) for r in R), len(R), '')
print(f'dedup: set_id={len(set(r["set_id"] for r in R))}, substances={len(set(s for r in R for s in r["substances"]))}, '
      f'manufacturers={len(set(m for r in R for m in r["manufacturers"]))}, '
      f'applications={len(set(a for r in R for a in r["applications"]))}, '
      f'(generic,mfr)={len(set((tuple(r["generics"]),tuple(r["manufacturers"])) for r in R))}, '
      f'how_supplied hashes={len(set(r["hs_hash"] for r in R if r["hs_hash"]))} of {sum(bool(r["hs_hash"]) for r in R)} with HS')
samp = sorted(R, key=lambda r: str(r['set_id']))[::max(1, len(R)//30)][:30]
print(f'hand sample n={len(samp)}: local-sub docs={sum(bool(r["core_subs"]) for r in samp)}, '
      f'broader docs={sum(bool(r["broader_core"]) for r in samp)}, noncore-rescue={sum(bool(r["noncore_fields"]) for r in samp)}, '
      f'mixed={sum(r["mdv_core"] or r["spu_core"] for r in samp)}')

# 2) Plural sensitivity: 'single-dose vials' core, no singular, original
tot, docs = retrieve('plural-only-original', ORIG + ' AND ' + any_clause(CORE, 'single-dose vials') +
                     ' AND NOT ' + sdv_core)
P = [classify2(d) for d in docs]
p_res = [r for r in P if not r['core_subs']]
emit('plural-only residue (sensitivity)', 'original', len(p_res), len(P), '')
emit('residue incl plural denom (sensitivity)', 'original', 191 + len(p_res), 1923 + len(P), '191/1923 core claim')

# 3) Whole20/PDP relocation from candidate superset: whole-SDV AND NOT core-subs
tot, docs = retrieve('wholeSDV-noCoreSubs-original', ORIG + ' AND ' + any_clause(WHOLE20, 'single-dose vial') +
                     ' AND NOT ' + sub_core)
W = [classify2(d) for d in docs]
w_res = [r for r in W if r['whole_sdv2'] and not r['whole_subs']]
w_pdp = [r for r in w_res if r['pdp_discard']]
print(f'candidate superset fetched={len(W)}, local whole-SDV={sum(r["whole_sdv2"] for r in W)}')
emit('whole20 residue (local, corrected)', 'original', len(w_res), len(w_res), '256')
emit('PDP discard rescues whole20 residue (local)', 'original', len(w_pdp), len(w_res), 'corrected 37/158 (23.4%); earlier 72/256 was query artifact')
emit('whole20 residue after PDP discard (local)', 'original', len(w_res) - len(w_pdp), 1474, '184/1474 implied')

# 4) Server strata counts (cross-check / denom strata not locally fetched)
def sc(label, search):
    time.sleep(0.35); t = fetch({'search': search, 'limit': 1})['meta']['results']['total']
    print(f'{label}: {t}', flush=True); return t
for yr in ['2024', '2025', '2026']:
    base = ORIG.replace('[20240101 TO 20261231]', f'[{yr}0101 TO {yr}1231]')
    d = sc(f'server denom eff {yr}', base + ' AND ' + sdv_core)
    r = sc(f'server residue eff {yr}', base + ' AND ' + sdv_core + ' AND NOT ' + sub_core)
    emit('genuine residue (server)', f'eff {yr}', r, d, {'2024':'59/360','2025':'56/533','2026':'76/1030'}[yr])
mdv_core_q = '(' + ' OR '.join(any_clause(CORE, p) for p in ['multiple-dose vial', 'multi-dose vial', 'single-patient-use']) + ')'
d_mix = sc('server denom mixed MDV/SPU core', ORIG + ' AND ' + sdv_core + ' AND ' + mdv_core_q)
r_mix = sc('server residue mixed MDV/SPU core', ORIG + ' AND ' + sdv_core + ' AND ' + mdv_core_q + ' AND NOT ' + sub_core)
emit('genuine residue (server)', 'mixed MDV/SPU core', r_mix, d_mix, '')
emit('genuine residue (server, derived)', 'SDV-only core', 191 - r_mix, 1923 - d_mix, '')
sc('server whole20 denom original', ORIG + ' AND ' + any_clause(WHOLE20, 'single-dose vial'))
sc('server core denom space-phrase (tokenization equiv)', ORIG + ' AND ' + any_clause(CORE, 'single dose vial'))
with open(Path(__file__).parent / 'aggregates2.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=['metric', 'stratum', 'numerator', 'denominator', 'pct', 'claimed'])
    w.writeheader(); w.writerows(rows)
print('wrote aggregates2.csv rows=', len(rows))
