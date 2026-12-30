#!/usr/bin/env python3
"""A22 W1 cetirizine/levocetirizine discontinuation-pruritus fresh census.
openFDA drug/label, aggregates/flags only, label text discarded.
Freeze stamped at runtime. Documents != cartons/patients/sales.
Field-alias check: ALL text fields searched incl.
package_label_principal_display_panel (PDP/carton panel) flagged separately;
spl_product_data_elements excluded from phrase search (ingredient list).
"""
import urllib.request, urllib.parse, urllib.error, json, time, re, pathlib, collections, datetime

FREEZE = datetime.datetime.now(datetime.timezone.utc).isoformat()
PATTERNS = {
 "rx_exact": r"pruritus after discontinuation",
 "otc_exact": r"itching after stopping",
 "itching_after_discontinuation": r"itching after discontinuation",
 "pruritus_after_stopping": r"pruritus after stopping",
 "severe_itching": r"severe itching",
 "itch_near_discontinuation": r"(itch\w*|prurit\w*)[^.]{0,120}(discontinu\w*|stopping|stopped)|(discontinu\w*|stopping|stopped)[^.]{0,120}(itch\w*|prurit\w*)",
 "bare_pruritus": r"pruritus",
 "bare_itching": r"itching",
}
def fetch(q, endpoint="label"):
    out=[]; skip=0; meta=None
    while True:
        url=f"https://api.fda.gov/drug/{endpoint}.json?limit=100&skip={skip}&search="+urllib.parse.quote(q)
        d=None
        for a in range(6):
            try:
                with urllib.request.urlopen(url,timeout=60) as r: d=json.load(r); break
            except urllib.error.HTTPError as e:
                if e.code==404: return out, meta
                time.sleep(3*(a+1))
            except Exception: time.sleep(3*(a+1))
        if d is None: raise RuntimeError("fetch failed "+q)
        meta=d['meta']; out+=d['results']; skip+=len(d['results'])
        print(endpoint,q,skip,"/",meta['results']['total'],flush=True)
        if skip>=meta['results']['total']: return out, meta

def fields_text(r, include_pdp=True):
    parts=[]; names=[]
    for k,v in r.items():
        if k in ('openfda','spl_product_data_elements'): continue
        if k=='package_label_principal_display_panel' and not include_pdp: continue
        if isinstance(v,list):
            s=[x for x in v if isinstance(x,str)]
            if s: parts+=s; names.append(k)
    return " ".join(parts).lower(), names

def census(substance):
    rows,meta=fetch(f'openfda.substance_name:"{substance}"')
    out=[]
    for r in rows:
        o=r.get('openfda',{}); g=lambda k:(o.get(k) or [None])[0]
        allt,names=fields_text(r,True)
        nopdp,_=fields_text(r,False)
        pdp=" ".join(r.get('package_label_principal_display_panel') or []).lower()
        out.append(dict(
            set_id=r.get('set_id'), eff=r.get('effective_time'),
            mfr=g('manufacturer_name'), orig=g('is_original_packager'),
            ptype=g('product_type'), route=g('route'), generic=g('generic_name'),
            brand=g('brand_name'), app=g('application_number'),
            substances=o.get('substance_name') or [], ndc=o.get('product_ndc') or [],
            field_names=names, has_pdp=bool(pdp),
            flags={k:bool(re.search(p,allt)) for k,p in PATTERNS.items()},
            flags_nopdp={k:bool(re.search(p,nopdp)) for k,p in PATTERNS.items()},
            flags_pdp={k:bool(re.search(p,pdp)) for k,p in PATTERNS.items()},
        ))
    return out, meta['last_updated']

if __name__=="__main__":
    data={"freeze_utc":FREEZE}
    for name,sub in [("cetirizine","CETIRIZINE HYDROCHLORIDE"),
                     ("levocetirizine","LEVOCETIRIZINE DIHYDROCHLORIDE")]:
        rows,vint=census(sub); data[name]=rows; data[name+"_vintage"]=vint
        print(name,len(rows),"vintage",vint)
    p=pathlib.Path(__file__).with_name("census.json")
    p.write_text(json.dumps(data,indent=1)); print("wrote",p)
