#!/usr/bin/env python3
"""CirCor DigiScope silent age-group revision v1.0.1->v1.0.2.
Downloads only training_data.csv (metadata) for v1.0.0-1.0.3 from PhysioNet.
Aggregates only; no waveforms. Asserts headline numbers."""
import csv, io, urllib.request, collections, hashlib, json, sys
def fetch(v):
    url=f"https://physionet.org/files/circor-heart-sound/{v}/training_data.csv"
    req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
    data=urllib.request.urlopen(req,timeout=120).read()
    rows=list(csv.DictReader(io.StringIO(data.decode('utf-8-sig'))))
    key=[k for k in rows[0] if 'Patient' in k and 'ID' in k][0]
    return {r[key].strip():r for r in rows}, hashlib.sha256(data).hexdigest(), url
out={}
D={}
for v in ['1.0.0','1.0.1','1.0.2','1.0.3']:
    D[v],h,url=fetch(v); out[v]={'n':len(D[v]),'sha256':h,'url':url}
    print(v,'n=',len(D[v]),'sha256=',h)
A,B=D['1.0.1'],D['1.0.2']
assert set(A)==set(B) and len(A)==942
trans=collections.Counter((A[k]['Age'],B[k]['Age']) for k in A if A[k]['Age']!=B[k]['Age'])
print('age transitions',dict(trans),'total changed',sum(trans.values()))
assert trans=={('Infant','Child'):65,('Young Adult','Adolescent'):7,('Adolescent','Child'):1}
for col in B[next(iter(B))]:
    acol='Locations' if col=='Recording locations:' else col
    if acol not in A[next(iter(A))]:
        print(col,'NEW',dict(collections.Counter(r[col] for r in B.values()))); continue
    ch=sum(1 for k in A if A[k][acol].strip()!=B[k][col].strip())
    print(f"{col}: changed {ch}/942")
    if col!='Age': assert ch==0, col
print('age dist 1.0.1',dict(collections.Counter(r['Age'] for r in A.values())))
print('age dist 1.0.2',dict(collections.Counter(r['Age'] for r in B.values())))
assert D['1.0.2'].keys()==D['1.0.3'].keys()
print('csv 1.0.2==1.0.3 sha:',out['1.0.2']['sha256']==out['1.0.3']['sha256'])
print(json.dumps(out,indent=1))
print('HEADLINE_ASSERTS=PASS')
