#!/usr/bin/env python3
"""Worker1 TEAM PUBLISH-A9-DUO: independent SDV discard census rerun.

Independence design: openFDA server phrase search is used ONLY to retrieve
candidate documents (SDV phrase in the claimed field sets). Every headline
classification (denominator membership, residue, era, packager, presentation
mix, dedup) is then re-derived locally by regex over the fetched label text.
A small set of server count queries is run afterwards purely as a cross-check
to distinguish local-regex vs server-tokenization discrepancies.
Aggregates only are written; no raw label text is saved.
"""
import csv, gzip, hashlib, json, re, time, urllib.error, urllib.parse, urllib.request
from collections import Counter, defaultdict
from pathlib import Path

OUT = Path(__file__).parent
CORE = ['dosage_and_administration', 'how_supplied', 'storage_and_handling', 'description',
        'warnings_and_cautions', 'warnings', 'precautions', 'boxed_warning', 'spl_medguide',
        'package_label_principal_display_panel']
WHOLE20 = ['boxed_warning', 'indications_and_usage', 'dosage_and_administration', 'contraindications',
           'warnings_and_cautions', 'warnings', 'precautions', 'adverse_reactions', 'drug_interactions',
           'use_in_specific_populations', 'pregnancy', 'pediatric_use', 'geriatric_use', 'description',
           'how_supplied', 'storage_and_handling', 'spl_medguide', 'spl_patient_package_insert',
           'information_for_patients', 'patient_counseling_information']
PDP = 'package_label_principal_display_panel'

def norm(txt):
    txt = txt.lower()
    txt = re.sub(r'[\u2010-\u2015\u2212]', '-', txt)
    txt = re.sub(r'\s+', ' ', txt)
    return txt

def field_text(doc, fields):
    parts = []
    for f in fields:
        v = doc.get(f) or []
        if isinstance(v, str):
            v = [v]
        parts.extend(v)
    return norm(' \n '.join(parts))

# Claimed repaired lexicon, as local regexes (word-bounded: predispose != dispose)
SUB_PATTERNS = {
    'discard': r'\bdiscard\b', 'discarded': r'\bdiscarded\b', 'dispose': r'\bdispose\b',
    'single-dose only': r'\bsingle[-\s]dose only\b', 'single use only': r'\bsingle[-\s]use only\b',
    'do not reuse': r'\bdo not reuse\b', 'for single use': r'\bfor single use\b',
    'one-time use': r'\bone[-\s]time use\b',
}
SUB_RE = {k: re.compile(v) for k, v in SUB_PATTERNS.items()}
SDV_RE = re.compile(r'\bsingle-dose vial\b')
SDV_VARIANTS = {
    'single-dose vial (exact)': r'\bsingle-dose vial\b',
    'single dose vial (space)': r'\bsingle dose vial\b',
    'single-dose vials (plural)': r'\bsingle-dose vials\b',
    'single dose vials (plural)': r'\bsingle dose vials\b',
    'single-dose container': r'\bsingle-dose container\b',
}
# Broader instruction-ish phrases NOT in claimed lexicon (sensitivity only)
BROADER = {
    'discarding/disposal': r'\b(discarding|disposal)\b',
    'do not re-use': r'\bdo not re-use\b',
    'single-dose use': r'\bsingle-dose use\b',
    'for single-dose': r'\bfor single-dose\b',
    'single use (bare, not only/for)': r'\bsingle[-\s]use\b',
    'unused portion': r'\bunused portion\b',
    'throw away': r'\bthrow away\b',
    'do not save/store unused': r'\bdo not (save|store)\b[^.]{0,40}\bunused\b',
    'remaining portion/contents': r'\bremaining (portion|contents|solution)\b',
    'waste (any)': r'\bwaste\b',
}
MDV_RE = re.compile(r'\b(multiple|multi)[-\s]dose vials?\b')
SPU_RE = re.compile(r'\bsingle[-\s]patient[-\s]use\b')
OTHER_PRES_RE = re.compile(r'\b(ampules?|ampoules?|prefilled syringes?|single-dose syringes?|'
                           r'single-dose containers?|single-dose packs?|cartridges?)\b')

def fetch(params):
    url = 'https://api.fda.gov/drug/label.json?' + urllib.parse.urlencode(params)
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={'Accept-Encoding': 'gzip'})
            with urllib.request.urlopen(req, timeout=90) as r:
                raw = r.read()
                if r.headers.get('Content-Encoding') == 'gzip':
                    raw = gzip.decompress(raw)
                return json.loads(raw)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return {'meta': {'results': {'total': 0}}, 'results': []}
            print('HTTP', e.code, flush=True); time.sleep(3 * (attempt + 1))
        except Exception as e:
            print('ERR', type(e).__name__, flush=True); time.sleep(3 * (attempt + 1))
    raise RuntimeError('fetch failed: ' + url[:200])

def any_clause(fields, phrase):
    return '(' + ' OR '.join(f'{f}:"{phrase}"' for f in fields) + ')'

def retrieve(label, search):
    docs, skip, total = [], 0, None
    while total is None or skip < total:
        time.sleep(0.35)
        d = fetch({'search': search, 'limit': 100, 'skip': skip})
        total = d['meta']['results']['total']
        docs.extend(d.get('results', []))
        skip += 100
        if not d.get('results'):
            break
    ids = [x.get('id') for x in docs]
    print(f'{label}: server_total={total} fetched={len(docs)} unique_ids={len(set(ids))}', flush=True)
    return total, docs

def classify(doc):
    core = field_text(doc, CORE)
    whole = field_text(doc, WHOLE20)
    pdp = field_text(doc, [PDP])
    allf = field_text(doc, [k for k in doc.keys() if k not in ('openfda', 'id', 'set_id', 'version', 'effective_time')])
    of = doc.get('openfda', {}) or {}
    hs = field_text(doc, ['how_supplied'])
    return {
        'id': doc.get('id'), 'set_id': doc.get('set_id'),
        'eff': str(doc.get('effective_time', ''))[:4],
        'original': bool(of.get('is_original_packager')),
        'generics': of.get('generic_name') or [],
        'substances': of.get('substance_name') or [],
        'manufacturers': of.get('manufacturer_name') or [],
        'applications': of.get('application_number') or [],
        'core_sdv': bool(SDV_RE.search(core)),
        'core_subs': [k for k, r in SUB_RE.items() if r.search(core)],
        'whole_sdv': bool(SDV_RE.search(whole)),
        'whole_subs': [k for k, r in SUB_RE.items() if r.search(whole)],
        'pdp_discard': bool(re.search(r'\bdiscard\b', pdp)),
        'pdp_subs': [k for k, r in SUB_RE.items() if r.search(pdp)],
        'allfield_subs': [k for k, r in SUB_RE.items() if r.search(allf)],
        'variants_core': [k for k, p in SDV_VARIANTS.items() if re.search(p, core)],
        'mdv_core': bool(MDV_RE.search(core)), 'spu_core': bool(SPU_RE.search(core)),
        'mdv_hs': bool(MDV_RE.search(hs)), 'spu_hs': bool(SPU_RE.search(hs)),
        'sdv_hs': bool(SDV_RE.search(hs)),
        'other_pres_core': bool(OTHER_PRES_RE.search(core)),
        'broader_core': [k for k, p in BROADER.items() if re.search(p, core)],
        'hs_hash': hashlib.sha256(hs.encode()).hexdigest()[:16] if hs else None,
        'core_hash': hashlib.sha256(core.encode()).hexdigest()[:16],
    }

rows = []  # aggregates CSV rows
def emit(metric, stratum, num, den, claimed=''):
    pct = round(100 * num / den, 2) if den else ''
    rows.append({'metric': metric, 'stratum': stratum, 'numerator': num, 'denominator': den,
                 'pct': pct, 'claimed': claimed})
    print(f'{metric} | {stratum}: {num}/{den}' + (f' = {pct}%' if den else '') +
          (f'  [claimed {claimed}]' if claimed else ''), flush=True)

RX_EFF = 'openfda.product_type:"HUMAN PRESCRIPTION DRUG" AND effective_time:[20240101 TO 20261231]'
ORIG = RX_EFF + ' AND openfda.is_original_packager:true'

# --- Fetch A: repackager-inclusive, SDV phrase in CORE (superset of headline) ---
totA, docsA = retrieve('A core-SDV incl repackagers', RX_EFF + ' AND ' + any_clause(CORE, 'single-dose vial'))
A = [classify(d) for d in docsA]
# --- Fetch B: original-packager, SDV phrase in WHOLE20 (PDP-relocation base) ---
totB, docsB = retrieve('B whole20-SDV original', ORIG + ' AND ' + any_clause(WHOLE20, 'single-dose vial'))
B = [classify(d) for d in docsB]
meta_note = f'server totals A={totA} B={totB}'

def denom(recs, original=None):
    return [r for r in recs if r['core_sdv'] and (original is None or r['original'] == original)]
def residue(recs):
    return [r for r in recs if not r['core_subs']]

print('\n== HEADLINE (local classification) ==')
d_orig, d_all = denom(A, True), denom(A)
r_orig, r_all = residue(d_orig), residue(d_all)
emit('denominator core-SDV', 'original-packager', len(d_orig), len(d_orig), '1923 docs')
emit('genuine residue', 'original-packager', len(r_orig), len(d_orig), '191/1923 (9.9%)')
emit('denominator core-SDV', 'repackager-inclusive', len(d_all), len(d_all), '2247 docs')
emit('genuine residue', 'repackager-inclusive', len(r_all), len(d_all), '270/2247 (12.0%)')
d_rep = [r for r in d_all if not r['original']]
emit('genuine residue', 'repackager-only (derived)', len(residue(d_rep)), len(d_rep), '79/324 implied')
emit('discard/discarded/dispose present', 'original denom', len([r for r in d_orig if set(r['core_subs']) & {'discard','discarded','dispose'}]), len(d_orig), '1729/1923')

print('\n== server-matched but local-exact-SDV absent (tokenization variants) ==')
missA = [r for r in A if not r['core_sdv']]
print(f'A fetched {len(A)}, local core-SDV {len(d_all)}, server-only matches {len(missA)}; '
      f'variant counts among server-only: {Counter(v for r in missA for v in r["variants_core"])}')
print(f'variant counts among all A core text: {Counter(v for r in A for v in r["variants_core"])}')
missB = [r for r in B if not r['whole_sdv']]
print(f'B fetched {len(B)}, local whole-SDV {len(B)-len(missB)}, server-only {len(missB)}')

print('\n== GENERICS / DEDUP (original residue) ==')
gen_res = Counter(g for r in r_orig for g in r['generics'])
gen_den = Counter(g for r in d_orig for g in r['generics'])
top = gen_res.most_common(10)
print(f'residue generic terms={len(gen_res)} doc-sum={sum(gen_res.values())} top={top}')
print(f'top share of residue docs={top[0][1]}/{len(r_orig)}={100*top[0][1]/len(r_orig):.2f}% [claimed 4.2%]; '
      f'of doc-sum={100*top[0][1]/sum(gen_res.values()):.2f}%')
emit('residue generic terms', 'original', len(gen_res), len(gen_res), '91')
emit('top generic share', 'original residue', top[0][1], len(r_orig), '8/191 (4.2%)')
print(f'denom generic terms={len(gen_den)} doc-sum={sum(gen_den.values())}')
all_res_generics = [g for g in gen_den if gen_res.get(g, 0) == gen_den[g]]
print(f'generic units with >=1 residue doc: {len(gen_res)}/{len(gen_den)}; '
      f'generic units where ALL denom docs are residue: {len(all_res_generics)}')
for label, key in [('substance terms', 'substances'), ('manufacturer terms', 'manufacturers'),
                   ('application numbers', 'applications')]:
    c = Counter(x for r in r_orig for x in r[key])
    print(f'residue {label}: {len(c)} unique, doc-sum={sum(c.values())}, top={c.most_common(3)}')
print(f'residue unique set_id={len(set(r["set_id"] for r in r_orig))}/{len(r_orig)}; '
      f'unique (generic-tuple,manufacturer-tuple)={len(set((tuple(r["generics"]),tuple(r["manufacturers"])) for r in r_orig))}; '
      f'unique how_supplied-text hashes={len(set(r["hs_hash"] for r in r_orig if r["hs_hash"]))} '
      f'(docs with how_supplied={sum(1 for r in r_orig if r["hs_hash"])})')
print(f'denom unique set_id={len(set(r["set_id"] for r in d_orig))}/{len(d_orig)}; '
      f'unique how_supplied hashes={len(set(r["hs_hash"] for r in d_orig if r["hs_hash"]))}')
emit('generic units all-residue', 'original', len(all_res_generics), len(gen_den), '')
emit('generic units any-residue', 'original', len(gen_res), len(gen_den), '')

print('\n== ERA (original) ==')
for yr in ['2024', '2025', '2026']:
    dy = [r for r in d_orig if r['eff'] == yr]
    emit('genuine residue', f'eff {yr}', len(residue(dy)), len(dy),
         {'2024': '59/360 (16.4%)', '2025': '56/533 (10.5%)', '2026': '76/1030 (7.4%)'}[yr])

print('\n== PRESENTATION MIX (original; MDV/SPU terms) ==')
for basis in ['core', 'hs']:
    for name, pred in [('SDV-only (no MDV/SPU)', lambda r, b=basis: not r[f'mdv_{b}'] and not r[f'spu_{b}']),
                       ('mixed MDV/SPU', lambda r, b=basis: r[f'mdv_{b}'] or r[f'spu_{b}'])]:
        ds = [r for r in d_orig if pred(r)]
        emit('genuine residue', f'{name} [{basis} basis]', len(residue(ds)), len(ds), '')
print(f'residue with MDV core={sum(r["mdv_core"] for r in r_orig)}, SPU core={sum(r["spu_core"] for r in r_orig)}, '
      f'other-presentation core={sum(r["other_pres_core"] for r in r_orig)}; '
      f'denom MDV core={sum(r["mdv_core"] for r in d_orig)}, SPU core={sum(r["spu_core"] for r in d_orig)}')
print(f'SDV phrase in how_supplied: residue {sum(r["sdv_hs"] for r in r_orig)}/{len(r_orig)}, '
      f'denom {sum(r["sdv_hs"] for r in d_orig)}/{len(d_orig)}')

print('\n== PDP RELOCATION (fetch B, whole20 base, original) ==')
b_den = [r for r in B if r['whole_sdv']]
b_res = [r for r in b_den if not r['whole_subs']]
b_pdp = [r for r in b_res if r['pdp_discard']]
b_pdp_any = [r for r in b_res if r['pdp_subs']]
emit('whole20 denominator', 'original', len(b_den), len(b_den), '1474 docs')
emit('whole20 residue (no subs)', 'original', len(b_res), len(b_res), '256')
emit('PDP discard rescues whole20 residue', 'original', len(b_pdp), len(b_res), 'corrected 37/158 (23.4%); earlier 72/256 was query artifact')
emit('PDP any-sub rescues whole20 residue', 'original', len(b_pdp_any), len(b_res), '')
emit('whole20 residue after PDP discard', 'original', len(b_res) - len(b_pdp), len(b_den), '184/1474 implied')

print('\n== SENSITIVITY: residue docs vs broader lexicon / non-core fields (original core residue) ==')
bc = Counter(x for r in r_orig for x in r['broader_core'])
print(f'broader-phrase counts in core among {len(r_orig)} residue: {dict(bc)}')
print(f'residue with any broader phrase: {sum(1 for r in r_orig if r["broader_core"])}')
noncore_rescue = [r for r in r_orig if r['allfield_subs']]
print(f'residue with claimed-sub in ANY label field (non-core relocation): {len(noncore_rescue)}')
emit('residue rescued by non-core fields', 'original core residue', len(noncore_rescue), len(r_orig), '')
# deterministic hand sample: every k-th residue doc sorted by set_id, n=30
samp = sorted(r_orig, key=lambda r: str(r['set_id']))[::max(1, len(r_orig) // 30)][:30]
print(f'hand sample n={len(samp)}: broader-phrase docs={sum(1 for r in samp if r["broader_core"])}, '
      f'any-field-sub docs={sum(1 for r in samp if r["allfield_subs"])}, '
      f'mixed MDV/SPU core={sum(1 for r in samp if r["mdv_core"] or r["spu_core"])}')

print('\n== SERVER COUNT CROSS-CHECKS (their method, sanity only) ==')
def server_count(label, search):
    time.sleep(0.35)
    t = fetch({'search': search, 'limit': 1})['meta']['results']['total']
    print(f'{label}: {t}', flush=True); return t
sub_clause = '(' + ' OR '.join(any_clause(CORE, p) for p in
             ['discard', 'discarded', 'dispose', 'single-dose only', 'single dose only',
              'single use only', 'single-use only', 'do not reuse', 'for single use', 'one-time use']) + ')'
server_count('server core denom original', ORIG + ' AND ' + any_clause(CORE, 'single-dose vial'))
server_count('server core residue original', ORIG + ' AND ' + any_clause(CORE, 'single-dose vial') + ' AND NOT ' + sub_clause)
server_count('server core denom incl repack', RX_EFF + ' AND ' + any_clause(CORE, 'single-dose vial'))
server_count('server core residue incl repack', RX_EFF + ' AND ' + any_clause(CORE, 'single-dose vial') + ' AND NOT ' + sub_clause)
server_count('server plural-only denom original (single-dose vials, not singular)',
             ORIG + ' AND ' + any_clause(CORE, 'single-dose vials') + ' AND NOT ' + any_clause(CORE, 'single-dose vial'))
print(meta_note)
with open(OUT / 'aggregates.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=['metric', 'stratum', 'numerator', 'denominator', 'pct', 'claimed'])
    w.writeheader(); w.writerows(rows)
print('wrote aggregates.csv rows=', len(rows))
