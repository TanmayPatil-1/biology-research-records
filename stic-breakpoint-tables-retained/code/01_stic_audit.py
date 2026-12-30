import urllib.request, urllib.parse, json, collections, re, csv, os, zipfile, io, time
BASE=os.environ.get("STIC_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.makedirs(f"{BASE}/results",exist_ok=True); os.makedirs(f"{BASE}/scratch",exist_ok=True)
def get(u):
    for a in range(3):
        try:
            with urllib.request.urlopen(u,timeout=90) as r: return json.load(r)
        except Exception as e:
            if a==2: raise
            time.sleep(2)
RX='openfda.product_type:"HUMAN PRESCRIPTION DRUG"'
STIC='clinical_pharmacology:"For specific information regarding susceptibility test interpretive criteria"'
ZONE='clinical_pharmacology:"zone diameter"'
def total(q):
    try: return get("https://api.fda.gov/drug/label.json?limit=1&search="+urllib.parse.quote(q))['meta']['results']['total']
    except urllib.error.HTTPError as e:
        if e.code==404: return 0
        raise
def count_by(q,field):
    u=f"https://api.fda.gov/drug/label.json?count={field}.exact&search="+urllib.parse.quote(q)
    try: return [(x['term'],x['count']) for x in get(u)['results']]
    except urllib.error.HTTPError as e:
        if e.code==404: return []
        raise
summary={}
summary['snapshot_last_updated']=get("https://api.fda.gov/drug/label.json?limit=1")['meta'].get('last_updated')
for name,q in [('stic_ref',f'{RX} AND {STIC}'),('zone',f'{RX} AND {ZONE}'),('both',f'{RX} AND {STIC} AND {ZONE}'),('either',f'{RX} AND ({STIC} OR {ZONE})')]:
    summary[name]=total(q); print(name,summary[name])
for name,q in [('stic_ref',f'{RX} AND {STIC}'),('zone',f'{RX} AND {ZONE}')]:
    for field in ['openfda.route','openfda.manufacturer_name','openfda.generic_name']:
        summary[f'{name}_by_{field}']=count_by(q,field)[:25]
        print(name,field,summary[f'{name}_by_{field}'][:10])
    # effective year bands
    bands={}
    for lo,hi in [(2000,2017),(2018,2018),(2019,2021),(2022,2023),(2024,2026)]:
        bands[f'{lo}-{hi}']=total(f'{q} AND effective_time:[{lo}0101 TO {hi}1231]')
    summary[f'{name}_effective_bands']=bands; print(name,bands)
# systemic routes subset (oral/IV/IM/SC) - label may have multiple routes; count via OR, numerator pull will classify exactly
SYS='(openfda.route:"ORAL" OR openfda.route:"INTRAVENOUS" OR openfda.route:"INTRAMUSCULAR" OR openfda.route:"SUBCUTANEOUS")'
for name,q in [('stic_ref_systemic',f'{RX} AND {STIC} AND {SYS}'),('zone_systemic',f'{RX} AND {ZONE} AND {SYS}'),('either_systemic',f'{RX} AND ({STIC} OR {ZONE}) AND {SYS}')]:
    summary[name]=total(q); print(name,summary[name])
# pull numerator records
rows=[]
for skip in (0,100):
    rows+=get(f"https://api.fda.gov/drug/label.json?limit=100&skip={skip}&search="+urllib.parse.quote(f'{RX} AND {ZONE}'))['results']
print('numerator pulled',len(rows))
# NDC bulk for marketed proxy
ndc_path=f"{BASE}/scratch/drug-ndc.json.zip"
if not os.path.exists(ndc_path):
    urllib.request.urlretrieve("https://download.open.fda.gov/drug/ndc/drug-ndc-0001-of-0001.json.zip",ndc_path)
with zipfile.ZipFile(ndc_path) as z:
    ndc=json.load(z.open(z.namelist()[0]))['results']
by_spl={}
for x in ndc:
    if x.get('spl_id'): by_spl.setdefault(x['spl_id'],[]).append(x)
print('ndc records',len(ndc),'spl ids',len(by_spl))
out=[]
for r in rows:
    o=r.get('openfda',{}); txt=' '.join(r.get('clinical_pharmacology',[])); low=txt.lower()
    matches=by_spl.get(r.get('id'),[])
    marketed=[m for m in matches if m.get('finished') and not m.get('marketing_end_date')]
    out.append({
      'set_id':r.get('set_id'),'spl_id':r.get('id'),'effective_time':r.get('effective_time'),
      'generic_name':';'.join(o.get('generic_name',[])),'brand_name':';'.join(o.get('brand_name',[])),
      'manufacturer_name':';'.join(o.get('manufacturer_name',[])),'application_number':';'.join(o.get('application_number',[])),
      'route':';'.join(o.get('route',[])),'product_ndc':';'.join(o.get('product_ndc',[])),
      'original_packager_product_ndc':';'.join(o.get('original_packager_product_ndc',[])),
      'has_stic_ref':'for specific information regarding susceptibility test interpretive criteria' in low,
      'has_table':'table' in low,'has_mcg_ml':'mcg/ml' in low,'has_zone_mm':'zone diameter (mm)' in low,
      'has_qc_heading':'quality control' in low,'has_susceptibility_methods':'susceptibility test methods' in low or 'susceptibility testing methods' in low,
      'ndc_matches':len(matches),'ndc_finished_no_end':len(marketed),
      'ndc_listing_expiration':';'.join(sorted(set(m.get('listing_expiration_date','') for m in matches))),
      'ndc_marketing_category':';'.join(sorted(set(m.get('marketing_category','') for m in matches))),
    })
with open(f"{BASE}/results/zone_diameter_labels.csv",'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
def agg(sub,label):
    return {'label':label,'n':len(sub),
      'effective_ge_2019':sum((x['effective_time'] or '')>='20190101' for x in sub),
      'effective_ge_2024':sum((x['effective_time'] or '')>='20240101' for x in sub),
      'has_stic_ref':sum(x['has_stic_ref'] for x in sub),'has_table':sum(x['has_table'] for x in sub),
      'has_mcg_ml':sum(x['has_mcg_ml'] for x in sub),'has_zone_mm':sum(x['has_zone_mm'] for x in sub),
      'ndc_finished_no_end':sum(x['ndc_finished_no_end']>0 for x in sub),'ndc_no_match':sum(x['ndc_matches']==0 for x in sub),
      'unique_applications':len(set(x['application_number'] for x in sub if x['application_number'])),
      'unique_generics':len(set(x['generic_name'] for x in sub)),
      'unique_manufacturers':len(set(x['manufacturer_name'] for x in sub)),
      'with_original_packager_ndc':sum(bool(x['original_packager_product_ndc']) for x in sub)}
sys_routes={'ORAL','INTRAVENOUS','INTRAMUSCULAR','SUBCUTANEOUS'}
systemic=[x for x in out if set(x['route'].split(';')) & sys_routes and not (set(x['route'].split(';'))-sys_routes)]
# strict systemic-only routes; also any-systemic
any_sys=[x for x in out if set(x['route'].split(';')) & sys_routes]
summary['numerator_all']=agg(out,'all zone')
summary['numerator_systemic_only']=agg(systemic,'systemic-only routes')
summary['numerator_any_systemic']=agg(any_sys,'any systemic route')
summary['numerator_manufacturers_top']=collections.Counter(x['manufacturer_name'] for x in out).most_common(15)
summary['numerator_generics_top']=collections.Counter(x['generic_name'] for x in out).most_common(15)
summary['numerator_routes']=collections.Counter(x['route'] for x in out).most_common()
summary['numerator_effective_years']=sorted(collections.Counter((x['effective_time'] or '')[:4] for x in out).items())
# repackager proxy: original_packager_product_ndc present and different from product_ndc
summary['repackager_proxy']=sum(bool(x['original_packager_product_ndc']) and x['original_packager_product_ndc'] not in x['product_ndc'] for x in out)
with open(f"{BASE}/results/summary.json",'w') as f: json.dump(summary,f,indent=2)
print(json.dumps(summary,indent=2)[:6000])
