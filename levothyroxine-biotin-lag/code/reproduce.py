#!/usr/bin/env python3
"""Reproduce levothyroxine-biotin aggregates from openFDA. Aggregates only."""
import json,urllib.parse,urllib.request,gzip,collections
U='effective_time:[20240101 TO 20261231] AND openfda.is_original_packager:true'
s=f'(openfda.generic_name:"levothyroxine sodium") AND {U}'
u='https://api.fda.gov/drug/label.json?'+urllib.parse.urlencode({'search':s,'limit':100})
req=urllib.request.Request(u,headers={'Accept-Encoding':'gzip'})
with urllib.request.urlopen(req,timeout=60) as r:
    raw=r.read()
    if r.headers.get('Content-Encoding')=='gzip': raw=gzip.decompress(raw)
    d=json.loads(raw); docs=d['results']
print('total',d['meta']['results']['total'],'pulled',len(docs))
def txt(doc): return ' '.join(x for k,v in doc.items() if k!='openfda' and isinstance(v,list) for x in v if isinstance(x,str)).lower()
for route in [None,'ORAL','INTRAVENOUS']:
    ds=[x for x in docs if route is None or route in (x.get('openfda',{}).get('route') or [])]
    pres=sum('biotin' in txt(x) for x in ds)
    print(route or 'ALL',f'biotin present {pres}/{len(ds)} absent {len(ds)-pres}')
    if route=='ORAL':
        ab=[x for x in ds if 'biotin' not in txt(x)]
        print(' absent oral NDCs',sum(len(x.get('openfda',{}).get('product_ndc') or []) for x in ab),
              'eff',dict(collections.Counter(x.get('effective_time','')[:4] for x in ab)),
              'labtest phrase',sum('laboratory test' in txt(x) for x in ab),'/',len(ab))
