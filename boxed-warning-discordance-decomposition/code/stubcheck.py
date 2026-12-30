import json, collections, urllib.request, urllib.parse, time, os
D=os.path.join(os.path.dirname(__file__),'data')
elig=set(json.load(open(f'{D}/setids_eligible.json'))); boxed=set(json.load(open(f'{D}/setids_boxed.json')))
ndc=json.load(open(f'{D}/ndc_slim.json')); rows=json.load(open(f'{D}/discordant_units.json'))
units=collections.defaultdict(list)
for r in ndc:
    sid=next((s for s in (r.get('spl_set_id') or []) if s in elig),None)
    if not sid or r.get('marketing_end_date') or not r.get('active_ingredients') or not r.get('route') or not r.get('dosage_form'): continue
    r['_sid']=sid; r['_boxed']=sid in boxed
    units[(tuple(sorted(i['name'].upper() for i in r['active_ingredients'])),tuple(sorted(r['route'])),r['dosage_form'])].append(r)
non=set(); box=set()
for row in rows:
    v=units[(tuple(row['ingredients']),tuple(row['route']),row['form'])]
    for x in v: (box if x['_boxed'] else non).add(x['_sid'])
def facet_ids(ids,extra):
    found=set(); ids=sorted(ids)
    for i in range(0,len(ids),40):
        batch=ids[i:i+40]
        q='openfda.spl_set_id:('+' OR '.join(f'"{s}"' for s in batch)+')'+extra
        url="https://api.fda.gov/drug/label.json?search="+urllib.parse.quote(q)+"&count=openfda.spl_set_id.exact&limit=1000"
        try:
            with urllib.request.urlopen(url,timeout=90) as r: d=json.load(r)
            found.update(x['term'] for x in d['results'])
        except urllib.error.HTTPError as e:
            if e.code!=404: raise
        time.sleep(0.3)
    return found
has_ind=facet_ids(non,' AND _exists_:indications_and_usage')
has_warn=facet_ids(non,' AND (_exists_:warnings_and_cautions OR _exists_:warnings)')
print("nonboxed labels",len(non),"with indications",len(has_ind),"with warnings",len(has_warn),"stub (neither)",len(non-has_ind-has_warn))
json.dump(sorted(non-has_ind-has_warn),open(f'{D}/stub_nonboxed_setids.json','w'))
# recount discordant excluding stub nonboxed labels
stub=non-has_ind-has_warn
survive=[]
for row in rows:
    v=units[(tuple(row['ingredients']),tuple(row['route']),row['form'])]
    ns={x['_sid'] for x in v if not x['_boxed']}-stub
    if ns: survive.append(row)
print("discordant units after stub exclusion:",len(survive),"RLD-anchored among them:",sum(r['rld_anchored'] for r in survive))
for r in survive: print(r['ingredients'],r['route'],r['form'],r['boxed_labels'],r['boxed_cats'],r['nonboxed_labels'],r['nonboxed_cats'],'RLD' if r['rld_anchored'] else '')
json.dump(survive,open(f'{D}/discordant_after_stub.json','w'),indent=1)
