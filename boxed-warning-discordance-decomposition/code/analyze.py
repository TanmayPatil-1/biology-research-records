import json, collections, os
D=os.path.join(os.path.dirname(__file__),'data')
elig=set(json.load(open(f'{D}/setids_eligible.json'))); boxed=set(json.load(open(f'{D}/setids_boxed.json')))
ndc=json.load(open(f'{D}/ndc_slim.json'))
print("NDC pulled",len(ndc))
kept=[]; drops=collections.Counter()
for r in ndc:
    sids=r.get('spl_set_id') or []
    sid=next((s for s in sids if s in elig),None)
    if not sid: drops['set_id not eligible label (old/repackager/no join)']+=1; continue
    if r.get('marketing_end_date'): drops['marketing_end_date']+=1; continue
    if (r.get('listing_expiration_date') or '0')<'20261230': drops['listing expired']+=1; continue
    if not r.get('active_ingredients') or not r.get('route') or not r.get('dosage_form'): drops['missing ingredient/route/form']+=1; continue
    r['_sid']=sid; r['_boxed']=sid in boxed; kept.append(r)
print("kept products",len(kept),"drops",dict(drops))
print("distinct labels kept",len({r['_sid'] for r in kept}),"boxed labels",len({r['_sid'] for r in kept if r['_boxed']}))
def key(r,form=True):
    ings=tuple(sorted(i['name'].upper() for i in r['active_ingredients']))
    return (ings,tuple(sorted(r['route'])),r['dosage_form'] if form else None)
for form in [False,True]:
    units=collections.defaultdict(list)
    for r in kept: units[key(r,form)].append(r)
    multi={k:v for k,v in units.items() if len({x['_sid'] for x in v})>=2}
    withboxed={k:v for k,v in multi.items() if any(x['_boxed'] for x in v)}
    disc={k:v for k,v in withboxed.items() if any(not x['_boxed'] for x in v)}
    print(f"\nform={form}: units {len(units)} multi-label {len(multi)} multi+>=1boxed {len(withboxed)} discordant {len(disc)} ({len(disc)/max(len(withboxed),1):.1%} of multi-boxed)")
    if form:
        rows=[]
        for k,v in disc.items():
            bs={x['_sid'] for x in v if x['_boxed']}; ns={x['_sid'] for x in v if not x['_boxed']}
            bcats={x['marketing_category'] for x in v if x['_boxed']}; ncats={x['marketing_category'] for x in v if not x['_boxed']}
            rows.append(dict(ingredients=k[0],route=k[1],form=k[2],boxed_labels=len(bs),nonboxed_labels=len(ns),
                boxed_cats=sorted(bcats),nonboxed_cats=sorted(ncats),
                rld_anchored=bool(bcats&{'NDA','BLA'}) and 'ANDA' in ncats,
                reverse='ANDA' in bcats and bool(ncats&{'NDA','BLA'}),
                examples=[{kk:x.get(kk) for kk in ['brand_name','generic_name','labeler_name','marketing_category','application_number','product_ndc','_sid','_boxed']} for x in v[:6]]))
        rows.sort(key=lambda x:-(min(x['boxed_labels'],x['nonboxed_labels'])*100+x['nonboxed_labels']))
        json.dump(rows,open(f'{D}/discordant_units.json','w'),indent=1)
        print("RLD-anchored (boxed NDA/BLA + nonboxed ANDA):",sum(r['rld_anchored'] for r in rows))
        print("reverse:",sum(r['reverse'] for r in rows))
        for r in rows[:40]:
            print(r['ingredients'],r['route'],r['form'],"boxedL",r['boxed_labels'],r['boxed_cats'],"nonL",r['nonboxed_labels'],r['nonboxed_cats'],"RLD" if r['rld_anchored'] else "")
