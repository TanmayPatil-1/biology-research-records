#!/usr/bin/env python3
"""Deduped census: non-antibiotic sulfonamide cross-allergy label warnings.
openFDA drug/label, effective_time 2024-01-01..2026-12-31 (replicates A9 window;
includes any future-dated SPLs in source). Single-ingredient docs only
(substance_name exact-single, generic_name fallback). Aggregates only out.
"""
import urllib.request, urllib.parse, json, re, csv, os, gzip, hashlib, collections, time

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EFF = 'effective_time:[20240101 TO 20261231]'

# generic query -> (class, allowed single substances, allowed exact generic_names)
GENERICS = {
 'furosemide': ('loop diuretic', {'FUROSEMIDE'}, {'FUROSEMIDE'}),
 'bumetanide': ('loop diuretic', {'BUMETANIDE'}, {'BUMETANIDE'}),
 'torsemide': ('loop diuretic', {'TORSEMIDE'}, {'TORSEMIDE'}),
 'hydrochlorothiazide': ('thiazide diuretic', {'HYDROCHLOROTHIAZIDE'}, {'HYDROCHLOROTHIAZIDE'}),
 'chlorthalidone': ('thiazide-like diuretic', {'CHLORTHALIDONE'}, {'CHLORTHALIDONE'}),
 'indapamide': ('thiazide-like diuretic', {'INDAPAMIDE'}, {'INDAPAMIDE'}),
 'acetazolamide': ('carbonic anhydrase inhibitor', {'ACETAZOLAMIDE','ACETAZOLAMIDE SODIUM'},
                   {'ACETAZOLAMIDE','ACETAZOLAMIDE SODIUM','ACETAZOLAMIDE EXTENDED-RELEASE'}),
 'dorzolamide hydrochloride': ('carbonic anhydrase inhibitor (ophthalmic)',
                   {'DORZOLAMIDE HYDROCHLORIDE'}, {'DORZOLAMIDE HYDROCHLORIDE','DORZOLAMIDE HYDROCHLORIDE OPHTHALMIC'}),
 'zonisamide': ('antiepileptic sulfonamide', {'ZONISAMIDE'}, {'ZONISAMIDE'}),
 'celecoxib': ('COX-2 NSAID', {'CELECOXIB'}, {'CELECOXIB'}),
 'glimepiride': ('sulfonylurea', {'GLIMEPIRIDE'}, {'GLIMEPIRIDE'}),
 'glipizide': ('sulfonylurea', {'GLIPIZIDE'}, {'GLIPIZIDE'}),
 'glyburide': ('sulfonylurea', {'GLYBURIDE'}, {'GLYBURIDE'}),
 'sumatriptan': ('triptan', {'SUMATRIPTAN SUCCINATE','SUMATRIPTAN'},
                 {'SUMATRIPTAN','SUMATRIPTAN SUCCINATE'}),
 'sotalol hydrochloride': ('beta-blocker', {'SOTALOL HYDROCHLORIDE'},
                 {'SOTALOL HYDROCHLORIDE','SOTALOL HYDROCHLORIDE TABLETS AF','SOTALOL HYDROCHLORIDE TABLES AF'}),
}

CORE = ['boxed_warning','contraindications','warnings_and_cautions','warnings',
        'precautions','general_precautions']
PATIENT = ['information_for_patients','spl_medguide','spl_patient_package_insert',
           'patient_medication_information','spl_unclassified_section']
OTHER = ['adverse_reactions','drug_interactions','use_in_specific_populations',
         'laboratory_tests','dosage_and_administration','indications_and_usage',
         'overdosage','geriatric_use','pediatric_use','pregnancy','nursing_mothers',
         'recent_major_changes']
SEARCH_FIELDS = CORE + PATIENT + OTHER
# excluded: description (composition), clinical_pharmacology/mechanism (chemical class),
# *_table duplicates, spl_product_data_elements, package PDP, how_supplied/storage.

SULFA = re.compile(r'\bsulfonamides?\b|\bsulfa\b', re.I)
ALLERGY = re.compile(r'allerg\w*|hypersensitiv\w*|sensitiv\w*|sensitiz\w*|contraindicat\w*|anaphylax\w*', re.I)
REACTION = re.compile(r'(severe|fatal|adverse|allergic[- ]type)\s+reactions?\b|reactions?\s+(to|attributable to|common to)\b[^.]{0,60}\bsulfonamides?\b|\bsulfonamide reactions?\b', re.I)
NEGATED = re.compile(r'\b(no|not|never|without)\s+(known\s+|true\s+)?(cross[- ]?(reactiv\w*|sensitiv\w*|allerg\w*)|allerg\w*|hypersensitiv\w*)\b|\bdoes not cross\b', re.I)
SCAR = re.compile(r'stevens[- ]johnson|\bSJS\b|toxic epidermal|\bTEN\b|\bDRESS\b|severe cutaneous|exfoliative|erythema multiforme', re.I)
SEVERE_SYS = re.compile(r'fulminant hepatic|agranulocytosis|aplastic anemia|blood dyscrasia', re.I)
CROSS = re.compile(r'cross[- ]?(sensitivity|reactivity|allergy|hypersensitivity)', re.I)

def sentences(txt):
    txt = re.sub(r'\s+', ' ', txt)
    # split on sentence-final period/semicolon followed by space+capital or end; keep headings
    parts = re.split(r'(?<=[.;])\s+(?=[A-Z(0-9])', txt)
    return [p.strip() for p in parts if p.strip()]

def field_text(doc, f):
    v = doc.get(f)
    if not v: return ''
    return ' '.join(v) if isinstance(v, list) else str(v)

def parse_doc(doc):
    """Return dict: grade, hits [(field,sentence)], scar flags, any_mention, cross."""
    hits, any_mention, scar_ctx, scar_else, cross = [], False, False, False, False
    for f in SEARCH_FIELDS:
        txt = field_text(doc, f)
        if not txt: continue
        if SULFA.search(txt): any_mention = True
        if f in CORE and SCAR.search(txt): scar_else = True
        for s in sentences(txt):
            if not SULFA.search(s): continue
            if NEGATED.search(s): continue
            ok = bool(ALLERGY.search(s) or REACTION.search(s))
            if f == 'drug_interactions':
                ok = bool(re.search(r'allerg\w*|hypersensitiv\w*|contraindicat\w*', s, re.I))
            if not ok: continue
            # proximity guard: allergy term within 200 chars of a sulfa token
            sulfa_pos = [m.start() for m in SULFA.finditer(s)]
            alg_pos = [m.start() for m in ALLERGY.finditer(s)] + [m.start() for m in REACTION.finditer(s)]
            if alg_pos and min(abs(a-b) for a in alg_pos for b in sulfa_pos) > 200: continue
            hits.append((f, s))
            if CROSS.search(s): cross = True
            # SCAR in hit sentence or +-400 chars around it in field
            i = txt.find(s[:60])
            ctx = txt[max(0,i-400):i+len(s)+400] if i >= 0 else s
            if SCAR.search(ctx): scar_ctx = True
    fields_hit = {f for f,_ in hits}
    if any(f == 'contraindications' for f in fields_hit) or \
       any(re.search(r'contraindicat\w*', s, re.I) for f,s in hits if f in CORE+PATIENT):
        grade = 'contraindication'
    elif fields_hit & set(CORE):
        grade = 'warning'
    elif hits:
        grade = 'mention'
    else:
        grade = 'silent'
    return dict(grade=grade, hits=hits, any_mention=any_mention,
                scar_context=scar_ctx, scar_elsewhere_core=scar_else, cross_language=cross,
                patient_hit=bool(fields_hit & set(PATIENT)))

def packager(doc):
    o = doc.get('openfda', {})
    if o.get('is_original_packager') == [True]: return 'original'
    if o.get('original_packager_product_ndc'): return 'repackager'
    return 'unknown'

def single_ingredient(doc, subs, gens):
    o = doc.get('openfda', {})
    s = [x.upper() for x in o.get('substance_name', [])]
    if s: return len(s) == 1 and s[0] in subs
    g = [x.upper() for x in o.get('generic_name', [])]
    return any(x in gens for x in g)

def fetch(g):
    docs, skip, total = [], 0, None
    while total is None or skip < total:
        q = f'openfda.generic_name:"{g}" AND {EFF}'
        u = 'https://api.fda.gov/drug/label.json?' + urllib.parse.urlencode(
            {'search': q, 'limit': 1000, 'skip': skip})
        req = urllib.request.Request(u, headers={'Accept-Encoding': 'gzip'})
        for attempt in range(3):
            try:
                with urllib.request.urlopen(req, timeout=180) as r:
                    raw = r.read()
                    if r.headers.get('Content-Encoding') == 'gzip':
                        raw = gzip.decompress(raw)
                    d = json.loads(raw)
                break
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    return [], 0
                if attempt == 2: raise
                time.sleep(5 * (attempt + 1))
        docs += d['results']
        total = d['meta']['results']['total']
        skip += len(d['results'])
        if not d['results']: break
    return docs, total

def norm_template(s, generic):
    s = s.lower()
    s = re.sub(r'[^a-z ]', ' ', s)
    s = re.sub(r'\b(' + re.escape(generic.split()[0]) + r')\b', 'DRUG', s)
    return re.sub(r'\s+', ' ', s).strip()

def main():
    os.makedirs(f'{BASE}/results', exist_ok=True)
    os.makedirs(f'{BASE}/scratch', exist_ok=True)
    rows, all_docs = [], {}
    import concurrent.futures
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        fetched = dict(zip(GENERICS, ex.map(fetch, GENERICS)))
    for g, (cls, subs, gens) in GENERICS.items():
        docs, total = fetched[g]
        keep = [d for d in docs if single_ingredient(d, subs, gens)]
        all_docs[g] = keep
        print(g, 'phrase_total', total, 'fetched', len(docs), 'single', len(keep), flush=True)
        parsed = [(d, parse_doc(d)) for d in keep]
        def agg(sub):
            n = len(sub)
            c = collections.Counter(p['grade'] for _, p in sub)
            return dict(n=n, contraindication=c['contraindication'], warning=c['warning'],
                        mention=c['mention'], silent=c['silent'],
                        warn_or_contra=c['contraindication']+c['warning'],
                        any_sulfa_mention=sum(p['any_mention'] for _, p in sub),
                        scar_context=sum(p['scar_context'] for _, p in sub),
                        scar_elsewhere=sum(p['scar_elsewhere_core'] for _, p in sub),
                        cross_language=sum(p['cross_language'] for _, p in sub),
                        patient_hit=sum(p['patient_hit'] for _, p in sub))
        for stratum, sub in [('all', parsed),
                             ('original', [(d,p) for d,p in parsed if packager(d)=='original']),
                             ('repackager', [(d,p) for d,p in parsed if packager(d)=='repackager']),
                             ('unknown_packager', [(d,p) for d,p in parsed if packager(d)=='unknown'])]:
            r = dict(generic=g, drug_class=cls, stratum=stratum,
                     phrase_search_total=total, excluded_combo_or_other=total-len(keep))
            r.update(agg(sub)); rows.append(r)
        # dedup units among original-packager docs
        orig = [(d,p) for d,p in parsed if packager(d)=='original']
        for unit, keyfn in [('manufacturer', lambda d: ';'.join(d.get('openfda',{}).get('manufacturer_name',['?'])).strip().lower()),
                            ('application', lambda d: ';'.join(d.get('openfda',{}).get('application_number',['MISSING']))),
                            ('route', lambda d: ';'.join(d.get('openfda',{}).get('route',['MISSING'])))]:
            groups = collections.defaultdict(list)
            for d,p in orig: groups[keyfn(d)].append(p)
            warn_units = sum(1 for ps in groups.values()
                             if sum(p['grade'] in ('contraindication','warning') for p in ps) * 2 > len(ps))
            contra_units = sum(1 for ps in groups.values()
                               if sum(p['grade']=='contraindication' for p in ps) * 2 > len(ps))
            rows.append(dict(generic=g, drug_class=cls, stratum=f'original_dedup_{unit}',
                             phrase_search_total=total, excluded_combo_or_other=total-len(keep),
                             n=len(groups), contraindication=contra_units,
                             warning=warn_units-contra_units, mention='', silent=len(groups)-warn_units,
                             warn_or_contra=warn_units, any_sulfa_mention='', scar_context='',
                             scar_elsewhere='', cross_language='', patient_hit=''))
        # template dedup (original): distinct normalized hit-sentence sets + core-text hashes
        tmpl = collections.Counter()
        corehash = collections.Counter()
        for d,p in orig:
            sents = tuple(sorted({norm_template(s,g) for f,s in p['hits'] if f in CORE}))
            tmpl[sents] += 1
            core = ' '.join(norm_template(field_text(d,f), g) for f in
                            ['contraindications','warnings_and_cautions','warnings','precautions'])
            corehash[hashlib.sha1(core.encode()).hexdigest()] += 1
        warn_tmpl = {k:v for k,v in tmpl.items() if k}
        rows.append(dict(generic=g, drug_class=cls, stratum='original_templates',
                         phrase_search_total=total, excluded_combo_or_other=total-len(keep),
                         n=len(orig), contraindication='', warning='',
                         mention=len(warn_tmpl), silent=tmpl.get((),0),
                         warn_or_contra=sum(warn_tmpl.values()),
                         any_sulfa_mention=len(corehash),
                         scar_context=max(warn_tmpl.values()) if warn_tmpl else 0,
                         scar_elsewhere='', cross_language='', patient_hit=''))
        # era (original)
        for yr in ['2024','2025','2026']:
            sub = [(d,p) for d,p in orig if str(d.get('effective_time',''))[:4]==yr]
            r = dict(generic=g, drug_class=cls, stratum=f'original_eff{yr}',
                     phrase_search_total=total, excluded_combo_or_other=total-len(keep))
            r.update(agg(sub)); rows.append(r)
    with gzip.open(f'{BASE}/scratch/single_ingredient_docs.json.gz','wt') as f:
        json.dump(all_docs, f)
    cols = ['generic','drug_class','stratum','phrase_search_total','excluded_combo_or_other',
            'n','contraindication','warning','mention','silent','warn_or_contra',
            'any_sulfa_mention','scar_context','scar_elsewhere','cross_language','patient_hit']
    with open(f'{BASE}/results/aggregates.csv','w',newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    for r in rows:
        if r['stratum'] in ('all','original','repackager','original_dedup_manufacturer','original_templates'):
            print(r)
    print('DONE')

if __name__ == '__main__':
    main()
