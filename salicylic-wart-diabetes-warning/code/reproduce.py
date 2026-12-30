#!/usr/bin/env python3
"""Reproduce aggregate counts from public openFDA + DailyMed SPL full text.

Aggregates only: no raw label text is saved. Counts are compared with the
canonical aggregates.json in this record; live openFDA totals can drift as
labels are added/revised, so any mismatch is printed as DRIFT, not silently
overwritten. Standard library only.
"""
import json, urllib.parse, urllib.request, urllib.error, gzip, time, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cache={}
def fetchurl(u):
    for a in range(3):
        time.sleep(0.22)
        try:
            req=urllib.request.Request(u,headers={'Accept-Encoding':'gzip','User-Agent':'research-aggregate'})
            with urllib.request.urlopen(req,timeout=30) as r:
                raw=r.read()
                if r.headers.get('Content-Encoding')=='gzip': raw=gzip.decompress(raw)
                return raw
        except urllib.error.HTTPError as e:
            if e.code==404: return None
            time.sleep(2*(a+1))
        except Exception: time.sleep(2*(a+1))
    return None
def fetch(params):
    raw=fetchurl('https://api.fda.gov/drug/label.json?'+urllib.parse.urlencode(params))
    return json.loads(raw) if raw else None
def total(s):
    if s in cache: return cache[s]
    d=fetch({'search':s,'limit':1}); v=d['meta']['results']['total'] if d else 0
    cache[s]=v; return v
U='effective_time:[20240101 TO 20261231]'; U26='effective_time:[20260101 TO 20261231]'
ORIG='openfda.is_original_packager:true'
WARN=['boxed_warning','warnings_and_cautions','warnings','precautions','do_not_use','ask_doctor','stop_use','ask_doctor_or_pharmacist','contraindications','user_safety_warnings','when_using_this_product']
def clause(fields,phrases):
    if fields is None: return '('+' OR '.join(f'"{p}"' for p in phrases)+')'
    return '('+' OR '.join(f'{f}:"{p}"' for p in phrases for f in fields)+')'
def sub(*ss): return '('+' OR '.join(f'openfda.substance_name:"{s}"' for s in ss)+')'
OTC='openfda.product_type:"HUMAN OTC DRUG"'; RX='openfda.product_type:"HUMAN PRESCRIPTION DRUG"'
res={}
def T(name,q):
    v=total(q); res[name]=v; print(name,v,flush=True); return v
def hand(name,search,dm_terms=None):
    d=fetch({'search':search,'limit':100}); rows=d['results'] if d else []
    agg={"n_fetched":len(rows),
      "labelers":len(set((r.get('openfda',{}).get('manufacturer_name') or ['?'])[0] for r in rows)),
      "ndc_listed":sum(1 for r in rows if r.get('openfda',{}).get('package_ndc')),
      "brand_present":sum(1 for r in rows if r.get('openfda',{}).get('brand_name'))}
    if dm_terms:
        hits=checked=missing=0
        for r in rows:
            sid=r.get('set_id')
            if not sid: missing+=1; continue
            raw=fetchurl(f"https://dailymed.nlm.nih.gov/dailymed/services/v2/spls/{sid}.xml")
            if not raw: missing+=1; continue
            checked+=1; txt=raw.decode('utf-8','ignore').lower()
            if any(t in txt for t in dm_terms): hits+=1
        agg.update(dailymed_checked=checked,dailymed_term_hits=hits,dailymed_missing=missing)
    res[name]=agg; print(name,agg,flush=True); return agg
wart=f"{U} AND {ORIG} AND {sub('SALICYLIC ACID')} AND {OTC} AND indications_and_usage:\"wart\""
diab=["diabetes","diabetic","poor blood circulation","poor circulation","circulation problems"]
T("N",wart); T("diab_union_warn",wart+" AND "+clause(WARN,diab))
T("diab_union_whole",wart+" AND "+clause(None,diab))
res["residue"]=res["N"]-res["diab_union_whole"]
T("allpack_N",f"{U} AND {sub('SALICYLIC ACID')} AND {OTC} AND indications_and_usage:\"wart\"")
T("allpack_whole",f"{U} AND {sub('SALICYLIC ACID')} AND {OTC} AND indications_and_usage:\"wart\" AND "+clause(None,diab))
T("eff2026_N",f"{U26} AND {ORIG} AND {sub('SALICYLIC ACID')} AND {OTC} AND indications_and_usage:\"wart\"")
T("eff2026_whole",f"{U26} AND {ORIG} AND {sub('SALICYLIC ACID')} AND {OTC} AND indications_and_usage:\"wart\" AND "+clause(None,diab))
acne=f"{U} AND {ORIG} AND {sub('SALICYLIC ACID')} AND {OTC} AND indications_and_usage:\"acne\""
T("acne_control_N",acne); T("acne_control_diab_whole",acne+" AND "+clause(None,diab))
hand("hand_residue",wart+" AND NOT "+clause(None,diab),dm_terms=["diabetes","diabetic","poor circulation","blood circulation"])
hand("hand_present_sample",wart+" AND "+clause(WARN,diab))
os.makedirs(os.path.join(ROOT,"results"),exist_ok=True)
out=os.path.join(ROOT,"results","reproduced_aggregates.json")
json.dump(res,open(out,"w"),indent=1)
canon=json.load(open(os.path.join(ROOT,"aggregates.json")))
print("\nComparison with canonical aggregates.json (live data may drift):")
for k,v in canon.items():
    if k in res and isinstance(v,int):
        print(k,"canonical",v,"reproduced",res[k],"MATCH" if v==res[k] else "DRIFT")
print("Wrote",out)
