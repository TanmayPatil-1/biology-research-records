#!/usr/bin/env python3
"""PUBLISH-A15 WORKER2: independent fresh-download rerun, methyl salicylate OTC burn warning.

Frame (explicit, reconstructed from hunt screen.py/followup3.py):
  openFDA drug/label, effective_time 2024-01-01..2026-12-31,
  openfda.is_original_packager:true, product_type HUMAN OTC DRUG, route TOPICAL,
  substance_name "METHYL SALICYLATE".
Companions: same universe, substance MENTHOL / CAPSAICIN, reported all + no-methyl.
Aggregates only: no raw label text, brand, or labeler names saved.
Gates: concentration stratum (>10% methyl salicylate and/or >3% menthol, FDA
2012 DSC severe-case thresholds), menthol/capsaicin companions, DailyMed XML
relocation on >=30 strict-absent docs (+ all strict-positive controls),
labeler/template dedup, hand-precision tiers for every burn/blister-token doc.
"""
import json, urllib.parse, urllib.request, urllib.error, gzip, time, os, re, collections, hashlib, math
OUT = os.path.dirname(os.path.abspath(__file__))
U = 'effective_time:[20240101 TO 20261231] AND openfda.is_original_packager:true'
OTC_TOP = 'openfda.product_type:"HUMAN OTC DRUG" AND openfda.route:"TOPICAL"'

def fetch(search):
    docs, skip, total, last_upd = [], 0, None, None
    while total is None or skip < total:
        time.sleep(0.25)
        u = 'https://api.fda.gov/drug/label.json?' + urllib.parse.urlencode(
            {'search': search, 'limit': 100, 'skip': skip})
        req = urllib.request.Request(u, headers={'Accept-Encoding': 'gzip'})
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read()
            if r.headers.get('Content-Encoding') == 'gzip':
                raw = gzip.decompress(raw)
            d = json.loads(raw)
        docs += d['results']; total = d['meta']['results']['total']
        last_upd = d['meta'].get('last_updated')
        skip += 100
    return docs, total, last_upd

def text(d):
    return ' '.join(x for k, v in d.items() if k != 'openfda' and isinstance(v, list)
                    for x in v if isinstance(x, str)).lower()
def lab(d): return (d.get('openfda', {}).get('manufacturer_name') or ['?'])[0]
def subs(d): return d.get('openfda', {}).get('substance_name') or []

# ---- burn-language tiers (hand-validated on every burn/blister-token doc) ----
T1_PHRASES = ['serious burns', 'chemical burn', 'burns have been reported',
              'blistering or burning', 'serious burn']
def t1_strict(d):  # hunt definition, whole label
    t = text(d); return any(x in t for x in T1_PHRASES)
def t1_phrase_type(d):
    t = text(d)
    if re.search(r'(risk of serious burns|increase[sd]? the risk of serious burns)', t): return 'risk_of_serious_burns'
    if 'serious burns have been reported' in t or 'burns have been reported' in t: return 'cases_reported'
    if re.search(r'do not use on[^.]{0,90}serious burns', t): return 'preexisting_burn_contraindication_ONLY'
    if t1_strict(d): return 'other_strict_phrase'
    return None
def t1_true(d):  # product-caused serious-burn risk naming (excl. pre-existing-burn contraindication)
    return t1_strict(d) and t1_phrase_type(d) != 'preexisting_burn_contraindication_ONLY'
T2_PAT = re.compile(r'skin burn|may blister|blister skin|severe burning|'
                    r'skin injury[^.]{0,80}blister|signs of injury[^.]{0,80}blister|'
                    r'blistering occurs|blistering where|swelling,? or blistering|'
                    r'swelling and blistering|irritation, burning|burning, or redness')
def tier(d):
    t = text(d)
    if t1_true(d): return 'T1_serious_burn_risk'
    if t1_strict(d): return 'T1x_strict_phrase_preexisting_only'
    if T2_PAT.search(t): return 'T2_burn_blister_outcome_naming'
    if re.search(r'result in burns|resultin burns|splattering', t): return 'T2b_splatter_burns_only'
    if re.search(r'burn|blister', t): return 'T3_burning_sensation_or_preexisting_only'
    return 'none_no_burn_blister_token'
T2_SUBTYPES = {
    'skin_injury_blistering': r'(skin injury|signs of injury)[^.]{0,80}blister',
    'may_blister_skin': r'may blister|blister skin',
    'severe_burning': r'severe burning',
    'rash_list_blistering': r'swelling,? or blistering|swelling and blistering|blistering occurs|blistering where',
    'skin_burn_phrase': r'skin burn',
    'irritation_burning': r'irritation, burning|burning, or redness',
}
def heat(d):  # hunt definition
    t = text(d); return any(x in t for x in ['heating pad', 'apply heat', 'apply local heat', 'local heat'])
def heat_broad(d):
    t = text(d); return heat(d) or any(x in t for x in ['heat source', 'external heat', 'hot water bottle', 'heating pads'])
def allergy(d):  # hunt definition
    t = text(d); return any(x in t for x in ['allergic to salicylates', 'allergy alert',
        'prone to allergic reaction from aspirin', 'allergic reaction from aspirin or salicylates'])

# ---- strength parsing: active_ingredient + table + purpose (Drug Facts header) ----
def strength_source(d):
    s = ' '.join(d.get('active_ingredient', []) + d.get('active_ingredient_table', []) + d.get('purpose', []))
    s = re.sub(r'<[^>]+>', ' ', s)
    s = re.sub(r'(\d)\s+\.\s*(\d)', r'\1.\2', s)  # "2 .00%"
    return s
def parse_pct(d, pats):
    # tight gap only (optional USP / colon / hyphen): prevents cross-ingredient
    # capture e.g. "as Capsaicin Menthol 1.25%"; leading-decimal ".025%" handled.
    s = strength_source(d)
    for pat in pats:
        m = re.search(pat + r'(?:\s+usp)?(?:\s*\((?:nsaid|usp)\))?\s*[:\-–]?\s*\(?\s*(\d+(?:\.\d+)?|\.\d+)\s*%', s, re.I)
        if m: return float(m.group(1))
        m = re.search(r'(\d+(?:\.\d+)?|\.\d+)\s*%\s*' + pat, s, re.I)
        if m: return float(m.group(1))
    # generic_name fallback only when it itself carries a %
    g = ' '.join(d.get('openfda', {}).get('generic_name') or [])
    if '%' in g:
        for pat in pats:
            m = re.search(pat + r'[^0-9%]{0,15}?(\d+(?:\.\d+)?)\s*%', g, re.I)
            if m: return float(m.group(1))
    return None
MS_PATS = [r'methyl\s*salic\w*', r'methysalic\w*', r'myth\w*\s*salic\w*', r'methyl\s*salicate']
ME_PATS = [r'(?:l-)?menthol', r'\bmentol\b']
CAP_PATS = [r'capsaicin']
def ms(d): return parse_pct(d, MS_PATS)
def me(d): return parse_pct(d, ME_PATS)
def has_menthol_subst(d): return any('MENTHOL' in s for s in subs(d))
def stratum(d):
    """FDA 2012 severe-case thresholds: >10% methyl salicylate and/or >3% menthol."""
    if (ms(d) or 0) > 10 or (me(d) or 0) > 3: return 'high_either'
    if ms(d) is not None and ms(d) <= 10 and ((me(d) is not None and me(d) <= 3) or not has_menthol_subst(d)):
        return 'low_both'
    return 'indeterminate_unparsed'

def wilson(k, n):
    if n == 0: return None
    p, z = k / n, 1.96
    den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return [round(max(0, c - h), 4), round(min(1, c + h), 4)]

def summarize(docs):
    n = len(docs); absent = [d for d in docs if not t1_strict(d)]
    return {
        'N': n, 'labelers': len(set(lab(d) for d in docs)),
        'with_package_ndc': sum(1 for d in docs if d.get('openfda', {}).get('package_ndc')),
        'eff_years': dict(sorted(collections.Counter(str(d.get('effective_time', ''))[:4] for d in docs).items())),
        't1_strict_hunt': sum(t1_strict(d) for d in docs),
        't1_true_serious_burn_risk': sum(t1_true(d) for d in docs),
        'tiers': dict(collections.Counter(tier(d) for d in docs)),
        'heat_hunt': sum(heat(d) for d in docs), 'heat_broad': sum(heat_broad(d) for d in docs),
        'allergy_hunt': sum(allergy(d) for d in docs),
        'absent_strict_N': len(absent),
        'absent_strict_labelers': len(set(lab(d) for d in absent)),
        'absent_top_labeler_share': round(collections.Counter(lab(d) for d in absent).most_common(1)[0][1] / len(absent), 4) if absent else None,
        'absent_with_heat': sum(heat(d) for d in absent),
        'absent_no_heat': sum(not heat(d) for d in absent),
    }

R = {'frame_definition': 'openFDA drug/label; effective_time:[20240101 TO 20261231]; '
     'is_original_packager:true; HUMAN OTC DRUG; route TOPICAL; substance as named per frame',
     'hunt_claim': {'N': 332, 'labelers': 163, 'ndc': 332, 't1_strict': 14, 'heat': 210,
                    'allergy': 70, 'absent': 318, 'absent_labelers': 161, 'absent_top_share': 0.044}}

# ---- main methyl frame ----
docs, total, last_upd = fetch(f'{U} AND openfda.substance_name:"METHYL SALICYLATE" AND {OTC_TOP}')
R['openfda_last_updated'] = last_upd; R['methyl_api_total'] = total
R['methyl'] = summarize(docs)
R['methyl']['t1_true_rate'] = round(R['methyl']['t1_true_serious_burn_risk'] / len(docs), 4)
R['methyl']['t1_true_wilson95'] = wilson(R['methyl']['t1_true_serious_burn_risk'], len(docs))
R['methyl']['t1_phrase_types'] = dict(collections.Counter(
    t1_phrase_type(d) for d in docs if t1_strict(d)))
R['methyl']['t2_subtypes_overlapping'] = {
    k: sum(1 for d in docs if tier(d) == 'T2_burn_blister_outcome_naming' and re.search(p, text(d)))
    for k, p in T2_SUBTYPES.items()}
R['methyl']['frame_purity'] = {
    'substance_exact_METHYL_SALICYLATE': sum('METHYL SALICYLATE' in subs(d) for d in docs),
    'methyl_named_in_strength_source': sum(bool(re.search(r'me?thyl\s*salic|methysalic|myth\w*\s*salic', strength_source(d), re.I)) for d in docs),
    'distinct_set_id': len(set(d['set_id'] for d in docs)),
    'distinct_product_ndc': len(set((d.get('openfda', {}).get('product_ndc') or ['?'])[0] for d in docs)),
    'with_menthol_substance': sum(has_menthol_subst(d) for d in docs),
    'with_capsaicin_substance': sum(any('CAPSAICIN' in s or 'CAPSICUM' in s for s in subs(d)) for d in docs),
}
# parser coverage + unparsed reasons
def unparsed_reason(d):
    s = strength_source(d)
    if re.search(r'methyl\s*salic\w*[^%]{0,20}?\d+(?:\.\d+)?\s*mg', s, re.I): return 'mg_amount_no_percent_denominator'
    if not re.search(r'me?thyl\s*salic|methysalic', s, re.I): return 'methyl_not_named_in_active_or_purpose'
    return 'named_no_percent_strength'
R['methyl']['parser'] = {
    'ms_pct_parsed': sum(ms(d) is not None for d in docs),
    'ms_unparsed': sum(ms(d) is None for d in docs),
    'ms_unparsed_reasons': dict(collections.Counter(unparsed_reason(d) for d in docs if ms(d) is None)),
    'menthol_pct_parsed': sum(me(d) is not None for d in docs),
    'ms_pct_distribution': dict(sorted(collections.Counter(ms(d) for d in docs if ms(d) is not None).items())),
    'menthol_pct_distribution': dict(sorted(collections.Counter(me(d) for d in docs if me(d) is not None).items())),
}
# concentration strata (dose-triage gate)
def strat_block(sub):
    return {'N': len(sub), 'labelers': len(set(lab(d) for d in sub)),
            't1_strict': sum(t1_strict(d) for d in sub), 't1_true': sum(t1_true(d) for d in sub),
            't1_true_rate': round(sum(t1_true(d) for d in sub) / len(sub), 4) if sub else None,
            't1_true_wilson95': wilson(sum(t1_true(d) for d in sub), len(sub)),
            't1_or_t2': sum(tier(d) in ('T1_serious_burn_risk', 'T2_burn_blister_outcome_naming') for d in sub),
            'heat': sum(heat(d) for d in sub), 'allergy': sum(allergy(d) for d in sub),
            'with_package_ndc': sum(1 for d in sub if d.get('openfda', {}).get('package_ndc'))}
R['methyl_strata'] = {k: strat_block([d for d in docs if stratum(d) == k])
                      for k in ['high_either', 'low_both', 'indeterminate_unparsed']}
R['methyl_strata']['ms_gt10'] = strat_block([d for d in docs if (ms(d) or 0) > 10])
R['methyl_strata']['ms_le10_parsed'] = strat_block([d for d in docs if ms(d) is not None and ms(d) <= 10])
R['methyl_strata']['ms_unparsed'] = strat_block([d for d in docs if ms(d) is None])
R['methyl_strata']['me_gt3'] = strat_block([d for d in docs if (me(d) or 0) > 3])
R['methyl_strata']['me_le3_parsed'] = strat_block([d for d in docs if me(d) is not None and me(d) <= 3])
R['methyl_strata']['both_high'] = strat_block([d for d in docs if (ms(d) or 0) > 10 and (me(d) or 0) > 3])
R['methyl_strata']['ms_ge30'] = strat_block([d for d in docs if (ms(d) or 0) >= 30])
R['methyl_strata']['ms_eq10'] = strat_block([d for d in docs if ms(d) == 10])

# dedup: labeler + warning-template hash
WF = ['warnings', 'do_not_use', 'ask_doctor', 'stop_use', 'when_using',
      'user_safety_warnings', 'other_safety_information', 'ask_doctor_or_pharmacist']
def tmpl(d):
    s = ' '.join(x for f in WF for x in d.get(f, []) if isinstance(x, str)).lower()
    s = re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', s)).strip()
    return hashlib.sha256(s.encode()).hexdigest()[:12]
absent = [d for d in docs if not t1_strict(d)]
seen = {}
for d in docs: seen.setdefault(tmpl(d), d)
bylab = collections.defaultdict(list)
for d in docs: bylab[lab(d)].append(d)
R['methyl_dedup'] = {
    'distinct_warning_templates': len(seen),
    'largest_template_docs': collections.Counter(tmpl(d) for d in docs).most_common(1)[0][1],
    'absent_distinct_templates': len(set(tmpl(d) for d in absent)),
    'absent_largest_template_docs': collections.Counter(tmpl(d) for d in absent).most_common(1)[0][1],
    'absent_largest_template_share': round(collections.Counter(tmpl(d) for d in absent).most_common(1)[0][1] / len(absent), 4),
    'template_dedup_N': len(seen),
    'template_dedup_t1_strict': sum(t1_strict(d) for d in seen.values()),
    'template_dedup_t1_true': sum(t1_true(d) for d in seen.values()),
    'labelers_any_t1_true': sum(any(t1_true(d) for d in v) for v in bylab.values()),
    'labelers_all_absent_strict': sum(not any(t1_strict(d) for d in v) for v in bylab.values()),
    'labelers_mixed': sum(any(t1_strict(d) for d in v) and not all(t1_strict(d) for d in v) for v in bylab.values()),
    'top_labeler_docs_overall': collections.Counter(lab(d) for d in docs).most_common(1)[0][1],
}
# carton front panel (principal display panel) relocation check, whole frame
pdp = lambda d: ' '.join(d.get('package_label_principal_display_panel', [])).lower()
R['methyl_carton_pdp'] = {
    'pdp_field_present': sum(1 for d in docs if d.get('package_label_principal_display_panel')),
    'pdp_t1_strict': sum(any(x in pdp(d) for x in T1_PHRASES) for d in docs),
    'pdp_any_burn_token': sum('burn' in pdp(d) for d in docs),
    'pdp_heat': sum(any(x in pdp(d) for x in ['heating pad', 'apply heat', 'local heat']) for d in docs),
}

# ---- companion frames ----
for name, subst in [('menthol', 'MENTHOL'), ('capsaicin', 'CAPSAICIN')]:
    cdocs, ctotal, _ = fetch(f'{U} AND openfda.substance_name:"{subst}" AND {OTC_TOP}')
    excl = [d for d in cdocs if 'METHYL SALICYLATE' not in subs(d)]
    R[name + '_all'] = summarize(cdocs); R[name + '_all']['api_total'] = ctotal
    R[name + '_no_methyl'] = summarize(excl)
    if name == 'menthol':
        R['menthol_no_methyl_strata'] = {
            'me_gt3': strat_block([d for d in excl if (me(d) or 0) > 3]),
            'me_le3_parsed': strat_block([d for d in excl if me(d) is not None and me(d) <= 3]),
            'me_unparsed': strat_block([d for d in excl if me(d) is None]),
            'me_pct_parsed': sum(me(d) is not None for d in excl),
        }
    else:
        cap = lambda d: parse_pct(d, CAP_PATS)
        R['capsaicin_no_methyl_strata'] = {
            'cap_pct_parsed': sum(cap(d) is not None for d in excl),
            'cap_pct_distribution': dict(sorted(collections.Counter(cap(d) for d in excl if cap(d) is not None).items())),
            'cap_ge_0.1pct': strat_block([d for d in excl if (cap(d) or 0) >= 0.1]),
        }

# ---- DailyMed XML relocation: 40 strict-absent (stride by set_id) + all strict positives ----
def dailymed_text(set_id):
    time.sleep(0.3)
    url = f'https://dailymed.nlm.nih.gov/dailymed/services/v2/spls/{set_id}.xml'
    req = urllib.request.Request(url, headers={'User-Agent': 'research-rerun aggregates-only'})
    with urllib.request.urlopen(req, timeout=60) as r:
        xml = r.read().decode('utf-8', 'ignore')
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', xml)).lower()
absent_sorted = sorted(absent, key=lambda d: d['set_id'])
stride = max(1, len(absent_sorted) // 40)
sample = absent_sorted[::stride][:40]
dm = {'absent_sample_N': len(sample),
      'absent_sample_strata': dict(collections.Counter(stratum(d) for d in sample)),
      'absent_fetched_ok': 0, 'absent_t1_strict_in_dailymed': 0,
      'absent_any_burn_token_in_dailymed': 0, 'absent_errors': 0,
      'positive_controls_N': sum(t1_strict(d) for d in docs),
      'positive_fetched_ok': 0, 'positive_t1_recovered': 0, 'positive_errors': 0}
for d in sample:
    try:
        t = dailymed_text(d['set_id']); dm['absent_fetched_ok'] += 1
        dm['absent_t1_strict_in_dailymed'] += any(x in t for x in T1_PHRASES)
        dm['absent_any_burn_token_in_dailymed'] += ('burn' in t)
    except Exception:
        dm['absent_errors'] += 1
for d in docs:
    if not t1_strict(d): continue
    try:
        t = dailymed_text(d['set_id']); dm['positive_fetched_ok'] += 1
        dm['positive_t1_recovered'] += any(x in t for x in T1_PHRASES)
    except Exception:
        dm['positive_errors'] += 1
R['dailymed_relocation'] = dm

json.dump(R, open(os.path.join(OUT, 'aggregates.json'), 'w'), indent=1)
print(json.dumps({k: R[k] for k in ['openfda_last_updated', 'methyl_api_total', 'methyl',
      'methyl_strata', 'methyl_dedup', 'methyl_carton_pdp', 'dailymed_relocation']}, indent=1))
for k in ['menthol_all', 'menthol_no_methyl', 'menthol_no_methyl_strata',
          'capsaicin_all', 'capsaicin_no_methyl', 'capsaicin_no_methyl_strata']:
    print(k, json.dumps(R[k]))
print('DONE')
