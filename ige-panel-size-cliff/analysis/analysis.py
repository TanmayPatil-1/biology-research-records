#!/usr/bin/env python3
"""IgE panel-size cliff, NHANES 2005-06. Downloads public CDC files to scratch,
survey-weighted (WTMEC2YR, Taylor SEs by SDMVSTRA/SDMVPSU)."""
import os, sys, urllib.request
import numpy as np, pandas as pd
SCRATCH=os.environ.get('SCRATCH_DIR','scratch'); os.makedirs(SCRATCH,exist_ok=True)
OUT=os.environ.get('OUTPUTS_DIR','results'); os.makedirs(OUT,exist_ok=True)
FILES={'AL_IGE_D':'https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/AL_IGE_D.xpt',
       'DEMO_D':'https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/DEMO_D.xpt'}
for name,url in FILES.items():
    p=os.path.join(SCRATCH,name+'.xpt')
    if not os.path.exists(p): urllib.request.urlretrieve(url,p)
d=pd.read_sas(os.path.join(SCRATCH,'DEMO_D.xpt')).merge(
  pd.read_sas(os.path.join(SCRATCH,'AL_IGE_D.xpt')),on='SEQN')
CHILD=['LBXID2','LBXID1','LBXIE1','LBXIE5','LBXII6','LBXIM6','LBXF13','LBXIF1','LBXIF2']
EXTRA=['LBXIW1','LBXIG5','LBXIG2','LBXIT7','LBXIT3','LBXF24','LBXIM3','LBXW11','LBXE72','LBXE74']
NAMES=dict(zip(CHILD+EXTRA,['D. farinae','D. pteronyssinus','Cat','Dog','Cockroach','Alternaria','Peanut','Egg','Milk','Ragweed','Rye grass','Bermuda grass','Oak','Birch','Shrimp','Aspergillus','Thistle','Mouse','Rat']))
def anypos(df,vs):
    s=df[vs]; return np.where(s.notna().any(axis=1),(s>=0.35).any(axis=1).astype(float),np.nan)
d['any9']=anypos(d,CHILD); d['any19']=anypos(d,CHILD+EXTRA); d['infl']=d.any19-d.any9
def wmean(df,y):
    df=df[df[y].notna()&(df.WTMEC2YR>0)].copy(); W=df.WTMEC2YR.sum()
    mu=(df.WTMEC2YR*df[y]).sum()/W; df['z']=df.WTMEC2YR*(df[y]-mu)/W; var=0.0
    for _,g in df.groupby('SDMVSTRA'):
        psu=g.groupby('SDMVPSU')['z'].sum(); m=len(psu)
        if m>1: var+=m/(m-1)*((psu-psu.mean())**2).sum()
    return mu,float(np.sqrt(var)),len(df)
rows=[]
for age in range(1,16):
    sub=d[d.RIDAGEYR==age]
    for y in ['any9','any19']:
        mu,se,n=wmean(sub,y); rows.append(dict(group=f'age {age}',measure=y,est_pct=round(100*mu,2),se_pct=round(100*se,2),n=n))
for lab,mask in [('1-5',d.RIDAGEYR.between(1,5)),('6-11',d.RIDAGEYR.between(6,11)),
                 ('12-19',d.RIDAGEYR.between(12,19)),('6-19',d.RIDAGEYR.between(6,19)),('6+',d.RIDAGEYR>=6)]:
    for y in ['any9','any19','infl']:
        mu,se,n=wmean(d[mask],y); rows.append(dict(group=lab,measure=y,est_pct=round(100*mu,2),se_pct=round(100*se,2),n=n))
res=pd.DataFrame(rows); res.to_csv(os.path.join(OUT,'ige_panel_results.csv'),index=False)
sub=d[d.RIDAGEYR.between(6,11)&d.infl.notna()].copy(); drivers=[]  # analytic sample n=924
for v in EXTRA:
    sub['x']=((sub[v]>=0.35)&(sub.any9==0)).astype(float)  # denominator analytic sample
    mu,se,n=wmean(sub,'x'); drivers.append(dict(allergen=NAMES[v],variable=v,extra_only_pct=round(100*mu,2),se_pct=round(100*se,2),n=n))
pd.DataFrame(drivers).to_csv(os.path.join(OUT,'ige_extra_drivers_6_11.csv'),index=False)
g=res[(res.group=='6-11')&(res.measure=='infl')].iloc[0]
print(f"6-11 panel inflation {g.est_pct:.2f}pp SE {g.se_pct:.2f} n {int(g.n)}")
assert abs(g.est_pct-4.48)<0.05, 'headline mismatch'
print('MATCH'); print('REPRODUCE_STATUS=FULL')
