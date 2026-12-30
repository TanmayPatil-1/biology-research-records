#!/usr/bin/env python3
"""DailyMed SPL rescue on absent headline docs + openFDA drug/ndc marketed join.
Aggregates only; XML text searched and discarded."""
import json, pathlib, urllib.request, urllib.parse, urllib.error, re, time, collections, datetime
D=json.loads(pathlib.Path(__file__).with_name("census.json").read_text())
def absent(name,ptype,flag,lo,sub):
    return [r for r in D[name] if r['substances']==[sub] and r['ptype']==ptype
            and (r['eff'] or '')>=lo and not r['flags'][flag]]
SETS={
 "cetirizine_OTC_eff>=20260901":absent("cetirizine","HUMAN OTC DRUG","otc_exact","20260901","CETIRIZINE HYDROCHLORIDE"),
 "levocetirizine_OTC_eff>=20260901":absent("levocetirizine","HUMAN OTC DRUG","otc_exact","20260901","LEVOCETIRIZINE DIHYDROCHLORIDE"),
 "cetirizine_Rx_eff>=20260101":absent("cetirizine","HUMAN PRESCRIPTION DRUG","rx_exact","20260101","CETIRIZINE HYDROCHLORIDE"),
 "levocetirizine_Rx_eff>=20260101":absent("levocetirizine","HUMAN PRESCRIPTION DRUG","rx_exact","20260101","LEVOCETIRIZINE DIHYDROCHLORIDE"),
}
PAT=re.compile(r"itching after stopping|pruritus after discontinuation|itching after discontinuation|pruritus after stopping",re.I)
NEAR=re.compile(r"(itch\w*|prurit\w*)[^.]{0,120}(discontinu\w*|stopping)|(discontinu\w*|stopping)[^.]{0,120}(itch\w*|prurit\w*)",re.I)
out={}
for k,rows in SETS.items():
    rescued=near=err=0
    for r in rows:
        url=f"https://dailymed.nlm.nih.gov/dailymed/services/v2/spls/{r['set_id']}.xml"
        xml=None
        for a in range(4):
            try:
                with urllib.request.urlopen(url,timeout=60) as resp: xml=resp.read().decode('utf-8','ignore'); break
            except Exception: time.sleep(2*(a+1))
        if xml is None: err+=1; continue
        if PAT.search(xml): rescued+=1
        if NEAR.search(xml): near+=1
    out[k]=dict(absent=len(rows),rescued_exact=rescued,near_context=near,fetch_errors=err)
    print(k,out[k],flush=True)

# Marketed join: openFDA drug/ndc for both substances; product_ndc -> marketing dates
def fetch_ndc(sub):
    rows=[];skip=0
    while True:
        q=urllib.parse.quote(f'active_ingredients.name:"{sub}"')
        url=f"https://api.fda.gov/drug/ndc.json?limit=100&skip={skip}&search={q}"
        try:
            with urllib.request.urlopen(url,timeout=60) as resp: d=json.load(resp)
        except urllib.error.HTTPError as e:
            if e.code==404: break
            raise
        rows+=d['results'];skip+=len(d['results'])
        if skip>=d['meta']['results']['total']: break
    return rows
today="20261230"
for name,sub,ptype,flag,lo in [("cetirizine","CETIRIZINE HYDROCHLORIDE","HUMAN OTC DRUG","otc_exact","20260901"),
                               ("levocetirizine","LEVOCETIRIZINE DIHYDROCHLORIDE","HUMAN OTC DRUG","otc_exact","20260901"),
                               ("cetirizine","CETIRIZINE HYDROCHLORIDE","HUMAN PRESCRIPTION DRUG","rx_exact","20260101"),
                               ("levocetirizine","LEVOCETIRIZINE DIHYDROCHLORIDE","HUMAN PRESCRIPTION DRUG","rx_exact","20260101")]:
    ndc={r['product_ndc']:r for r in fetch_ndc(sub) if r.get('product_ndc')}
    base=[r for r in D[name] if r['substances']==[sub] and r['ptype']==ptype and (r['eff'] or '')>=lo]
    def marketed(r):
        # any product_ndc listed in ndc endpoint with no marketing_end_date or end>=today
        hits=[ndc[n] for n in r['ndc'] if n in ndc]
        if not hits: return "no_ndc_match"
        if any((h.get('marketing_end_date') or '99999999')>=today for h in hits): return "listed_current"
        return "listed_ended"
    c=collections.Counter((marketed(r),r['flags'][flag]) for r in base)
    print(name,ptype,"eff>=",lo,"ndc_endpoint_products",len(ndc),dict(c))
    out[f"marketed_{name}_{ptype}_{lo}"]={str(k):v for k,v in c.items()}
pathlib.Path(__file__).with_name("rescue_marketed.json").write_text(json.dumps(out,indent=1))
print("done",datetime.datetime.now(datetime.timezone.utc).isoformat())
