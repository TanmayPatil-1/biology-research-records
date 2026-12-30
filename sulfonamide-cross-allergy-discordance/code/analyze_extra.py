#!/usr/bin/env python3
"""Post-process scratch docs: manufacturer-latest dedup, route/product strata,
template examples, SCAR-by-grade, claimed-vs-census. Aggregates + short
label-sentence template examples only."""
import json, gzip, os, sys, collections, re, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from census import parse_doc, packager, norm_template, CORE, GENERICS
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with gzip.open(f'{BASE}/scratch/single_ingredient_docs.json.gz','rt') as f:
    all_docs = json.load(f)

CLAIMED = {  # A9 W5 phrase-count, eff 2024-2026, phrase-search docs (combos incl.)
 'furosemide':(115,130),'bumetanide':(57,58),'torsemide':(0,25),
 'glimepiride':(59,61),'glyburide':(0,43),'chlorthalidone':(65,67),
 'acetazolamide':(51,55),'zonisamide':(27,28),'sumatriptan':(0,69),
 'sotalol hydrochloride':(0,40),'hydrochlorothiazide':(320,437),
 'indapamide':(12,12),'celecoxib':(0,128),'glipizide':(25,112),
 'dorzolamide hydrochloride':(3,29)}

out = []
for g, docs in all_docs.items():
    parsed = [(d, parse_doc(d)) for d in docs]
    orig = [(d,p) for d,p in parsed if packager(d)=='original']
    # manufacturer-latest dedup (W7 convention)
    bym = {}
    for d,p in orig:
        m = ';'.join(d.get('openfda',{}).get('manufacturer_name',['?'])).strip().lower()
        if m not in bym or str(d.get('effective_time','')) > str(bym[m][0].get('effective_time','')):
            bym[m] = (d,p)
    dedup = list(bym.values())
    def cnt(sub, grades): return sum(p['grade'] in grades for _,p in sub)
    routes = collections.Counter(';'.join(d.get('openfda',{}).get('route',['MISSING'])) for d,_ in orig)
    ptypes = collections.Counter(';'.join(d.get('openfda',{}).get('product_type',['MISSING'])) for d,_ in orig)
    scar_by_grade = collections.Counter(p['grade'] for _,p in orig if p['scar_context'])
    # top core hit-sentence templates (original)
    tmpl = collections.Counter(); example = {}
    for d,p in orig:
        seen = set()
        for f,s in p['hits']:
            if f not in CORE: continue
            t = norm_template(s,g)
            if t in seen: continue
            seen.add(t); tmpl[t] += 1; example.setdefault(t, s[:280])
    top = tmpl.most_common(3)
    out.append(dict(
        generic=g, drug_class=GENERICS[g][0],
        claimed_warn=CLAIMED[g][0], claimed_docs=CLAIMED[g][1],
        single_docs=len(docs), single_warn=cnt(parsed,('contraindication','warning')),
        orig_docs=len(orig), orig_contra=cnt(orig,('contraindication',)),
        orig_warning=cnt(orig,('warning',)), orig_mention=cnt(orig,('mention',)),
        orig_silent=cnt(orig,('silent',)),
        orig_scar_context=sum(p['scar_context'] for _,p in orig),
        orig_scar_elsewhere=sum(p['scar_elsewhere_core'] for _,p in orig),
        orig_cross=sum(p['cross_language'] for _,p in orig),
        dedup_mfr_latest_n=len(dedup),
        dedup_mfr_latest_warn=cnt(dedup,('contraindication','warning')),
        dedup_mfr_latest_contra=cnt(dedup,('contraindication',)),
        routes='; '.join(f'{k}:{v}' for k,v in routes.most_common()),
        product_types='; '.join(f'{k}:{v}' for k,v in ptypes.most_common()),
        scar_by_grade='; '.join(f'{k}:{v}' for k,v in sorted(scar_by_grade.items())),
        top_template_docs=top[0][1] if top else 0,
        top_template_example=example[top[0][0]] if top else '',
        n_core_sentence_templates=len(tmpl),
    ))
    print(out[-1]['generic'], 'single', out[-1]['single_warn'],'/',len(docs),
          'orig C/W/M/S', out[-1]['orig_contra'], out[-1]['orig_warning'],
          out[-1]['orig_mention'], out[-1]['orig_silent'],
          'dedup', out[-1]['dedup_mfr_latest_warn'],'/',len(dedup),
          'scar_ctx', out[-1]['orig_scar_context'], 'cross', out[-1]['orig_cross'],
          'templates', len(tmpl), 'top', out[-1]['top_template_docs'])
    if top: print('   TOP:', example[top[0][0]][:220])
with open(f'{BASE}/results/key_numbers.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
# class discordance summary (original docs)
for cls in sorted({r['drug_class'] for r in out}):
    sub = [r for r in out if r['drug_class']==cls]
    print(cls, [(r['generic'], f"{r['orig_contra']+r['orig_warning']}/{r['orig_docs']}") for r in sub])
print('DONE')
