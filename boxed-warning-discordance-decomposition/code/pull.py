import urllib.request, json, urllib.parse, time, os, itertools
OUT=os.path.join(os.path.dirname(__file__),'data'); os.makedirs(OUT,exist_ok=True)
def get(url):
    for i in range(5):
        try:
            with urllib.request.urlopen(url,timeout=90) as r: return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code==404: return None
            time.sleep(3*(i+1))
        except Exception:
            time.sleep(3*(i+1))
    raise RuntimeError(url)
def facet(search,field="openfda.spl_set_id.exact"):
    url="https://api.fda.gov/drug/label.json?search="+urllib.parse.quote(search)+"&count="+field+"&limit=1000"
    d=get(url); return d['results'] if d else []
BASE='openfda.product_type:"HUMAN PRESCRIPTION DRUG" AND openfda.is_original_packager:true AND effective_time:[20240101 TO 20261231]'
# 1) eligible + boxed set_ids via 2-hex-char token-prefix slicing
for name,extra in [("eligible",""),("boxed"," AND _exists_:boxed_warning")]:
    path=f"{OUT}/setids_{name}.json"
    if os.path.exists(path): print(name,"cached"); continue
    ids=set()
    def rec(prefix):
        r=facet(BASE+extra+f' AND openfda.spl_set_id:{prefix}*')
        time.sleep(0.12)
        if len(r)>=1000:
            for c in "0123456789abcdef": rec(prefix+c)
        else:
            ids.update(x['term'] for x in r)
    for a,b in itertools.product("0123456789abcdef",repeat=2):
        rec(a+b)
    json.dump(sorted(ids),open(path,"w"))
    print(name,len(ids),flush=True)
# 2) NDC products: Rx, original packager, finished, ANDA/NDA/BLA; slice ANDA by route
def pull_ndc(search,label):
    recs=[]; skip=0
    while True:
        url="https://api.fda.gov/drug/ndc.json?search="+urllib.parse.quote(search)+f"&limit=1000&skip={skip}"
        d=get(url)
        if not d: break
        recs+=d['results']; total=d['meta']['results']['total']
        print(label,skip,len(recs),"/",total,flush=True)
        skip+=1000
        if skip>=total: break
        time.sleep(0.2)
    return recs
NB='product_type:"HUMAN PRESCRIPTION DRUG" AND openfda.is_original_packager:true AND finished:true'
allrecs=[]
for cat,extra in [("NDA",""),("BLA",""),("ANDA-oral",' AND route:"ORAL"'),("ANDA-nonoral",' AND -route:"ORAL"')]:
    c=cat.split("-")[0]
    allrecs+=pull_ndc(NB+f' AND marketing_category:"{c}"'+extra,cat)
# keep slim fields
slim=[]
for r in allrecs:
    slim.append({k:r.get(k) for k in ["product_ndc","generic_name","brand_name","labeler_name","active_ingredients","listing_expiration_date","marketing_category","dosage_form","route","marketing_start_date","marketing_end_date","application_number"]}|{"spl_set_id":(r.get("openfda") or {}).get("spl_set_id")})
json.dump(slim,open(f"{OUT}/ndc_slim.json","w"))
print("NDC total slim",len(slim))
