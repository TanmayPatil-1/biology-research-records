#!/usr/bin/env python3
"""Reproduce NHANES sleep break, adults>=18. Downloads public CDC XPTs to scratch outside package."""
import pandas as pd, numpy as np, os, json, tempfile, urllib.request, pathlib
SRC=pathlib.Path(os.environ.get("NHANES_SCRATCH", tempfile.mkdtemp(prefix="nhanes-sleep-")))
SRC.mkdir(parents=True, exist_ok=True)
OUT=pathlib.Path(__file__).resolve().parent.parent/"results"; OUT.mkdir(exist_ok=True)
YEARS={'D':2005,'E':2007,'F':2009,'G':2011,'H':2013,'I':2015,'J':2017}
def fetch(name,c):
    p=SRC/f"{name}_{c}.xpt"
    if not p.exists(): urllib.request.urlretrieve(f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{YEARS[c]}/DataFiles/{name}_{c}.xpt",p)
    return p
CYC={'D':'2005-06','E':'2007-08','F':'2009-10','G':'2011-12','H':'2013-14','I':'2015-16','J':'2017-18'}
def wmean(df,y,w):
    W=df[w].sum(); mu=(df[w]*df[y]).sum()/W
    z=df[w]*(df[y]-mu)/W; var=0.0
    tmp=pd.DataFrame({'cc':df.cc.values,'s':df.SDMVSTRA.values,'p':df.SDMVPSU.values,'z':z.values})
    for _,g in tmp.groupby(['cc','s']):
        psu=g.groupby('p')['z'].sum(); m=len(psu)
        if m>1: var+=m/(m-1)*((psu-psu.mean())**2).sum()
    return float(mu),float(np.sqrt(var)),len(df)
frames=[]
for c,label in CYC.items():
    demo=pd.read_sas(fetch("DEMO",c)); slq=pd.read_sas(fetch("SLQ",c))
    d=demo.merge(slq,on='SEQN',how='left'); d['cc']=c; d['cycle']=label
    d['sleep']=d['SLD012'] if 'SLD012' in d else d['SLD010H']
    d=d[(d.RIDAGEYR>=18)&(d.sleep.between(1,14))&(d.WTINT2YR>0)].copy()
    d['short7']=(d.sleep<7).astype(float); d['short6']=(d.sleep<=6).astype(float)
    d['long9']=(d.sleep>=9).astype(float); d['half']=(np.abs(d.sleep*2-np.round(d.sleep*2))<1e-9)&(np.abs(d.sleep-np.round(d.sleep))>0.25)
    d['half']=d['half'].astype(float)
    frames.append(d)
A=pd.concat(frames); rows=[]
for c,label in CYC.items():
    d=A[A.cc==c]
    r={'cycle':label,'n':len(d)}
    for v in ['sleep','short7','short6','long9','half']:
        mu,se,n=wmean(d,v,'WTINT2YR'); r[v]=mu; r[v+'_se']=se
    rows.append(r); print(label, 'n',len(d),'mean %.3f short7 %.2f%% short6 %.2f%% long9 %.2f%% half-hr %.2f%%'%(
        r['sleep'],100*r['short7'],100*r['short6'],100*r['long9'],100*r['half']))
pooled={}
for lab,cs in [('2009-14',['F','G','H']),('2015-18',['I','J']),('2005-14',['D','E','F','G','H']),
               ('2005-18_naivepool',list(CYC)),('2013-16_naivepool',['H','I'])]:
    d=A[A.cc.isin(cs)].copy(); d['wp']=d.WTINT2YR/len(cs); pooled[lab]={}
    for v in ['sleep','short7','short6','long9']:
        mu,se,n=wmean(d,v,'wp'); pooled[lab][v]=(mu,se,n)
    print(lab,'n',len(d),'mean %.3f (SE %.3f) short7 %.2f%% (SE %.2f) short6 %.2f%% long9 %.2f%%'%(
        pooled[lab]['sleep'][0],pooled[lab]['sleep'][1],100*pooled[lab]['short7'][0],
        100*pooled[lab]['short7'][1],100*pooled[lab]['short6'][0],100*pooled[lab]['long9'][0]))
pre,post=pooled['2009-14'],pooled['2015-18']
for v in ['sleep','short7','short6','long9']:
    diff=post[v][0]-pre[v][0]; se=np.sqrt(post[v][1]**2+pre[v][1]**2)
    print(f"DIFF 2015-18 minus 2009-14 {v}: {diff:+.4f} SE {se:.4f} z {diff/se:+.1f}")
h=[r for r in rows if r['cycle']=='2013-14'][0]; i=[r for r in rows if r['cycle']=='2015-16'][0]
print(f"STEP 2013-14->2015-16 short7 {100*(i['short7']-h['short7']):+.2f}pp mean {i['sleep']-h['sleep']:+.3f}h")
# naive linear trend in cycle short7 prevalence (pp per 2yr cycle), unweighted OLS on 7 points
x=np.arange(7); y=np.array([100*r['short7'] for r in rows])
slope=np.polyfit(x,y,1)[0]; slope_pre=np.polyfit(x[:5],y[:5],1)[0]; slope_post=np.polyfit(x[5:],y[5:],1)[0]
print(f"NAIVE TREND short7 pp/cycle all2005-18 {slope:+.2f}  pre2005-14 {slope_pre:+.2f}  post2015-18 {slope_post:+.2f} (2pts)")
pd.DataFrame(rows).to_csv(OUT/"break_by_cycle.csv",index=False)
with open(OUT/"break_summary.json","w") as f:
    json.dump({'by_cycle':rows,'pooled':{k:{v:list(t) for v,t in d.items()} for k,d in pooled.items()},
               'naive_trend_pp_per_cycle':float(slope),'pre_trend':float(slope_pre)},f,indent=1)
print("saved break_by_cycle.csv break_summary.json")

assert abs(100*pre["short7"][0]-35.65)<0.01 and abs(100*post["short7"][0]-21.79)<0.01, "headline mismatch"
print("MATCH headlines 35.65 -> 21.79")
