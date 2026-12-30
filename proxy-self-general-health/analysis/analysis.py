#!/usr/bin/env python3
"""Proxy vs self general health, NHANES 2001-2018. Public CDC files to scratch.
HUQ010 household (proxy <16, self 16+); HSD010 MEC self-report 12+.
Survey-weighted WTMEC2YR/9, Taylor SEs strata=cycle x SDMVSTRA."""
import os, urllib.request
import numpy as np, pandas as pd
SCRATCH=os.environ.get('SCRATCH_DIR','scratch'); os.makedirs(SCRATCH,exist_ok=True)
OUT=os.environ.get('OUTPUTS_DIR','results'); os.makedirs(OUT,exist_ok=True)
CYC={'B':2001,'C':2003,'D':2005,'E':2007,'F':2009,'G':2011,'H':2013,'I':2015,'J':2017}
frames=[]
for c,y in CYC.items():
    for f in ['DEMO','HUQ','HSQ']:
        p=os.path.join(SCRATCH,f'{f}_{c}.xpt')
        if not os.path.exists(p):
            urllib.request.urlretrieve(f'https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{y}/DataFiles/{f}_{c}.xpt',p)
    d=pd.read_sas(os.path.join(SCRATCH,f'DEMO_{c}.xpt'))[['SEQN','RIDAGEYR','RIAGENDR','WTMEC2YR','SDMVSTRA','SDMVPSU']]
    d=d.merge(pd.read_sas(os.path.join(SCRATCH,f'HUQ_{c}.xpt'))[['SEQN','HUQ010']],on='SEQN',how='left')
    d=d.merge(pd.read_sas(os.path.join(SCRATCH,f'HSQ_{c}.xpt'))[['SEQN','HSD010']],on='SEQN',how='left')
    d['cc']=c; frames.append(d)
d=pd.concat(frames); d['wp']=d.WTMEC2YR/9
d=d[d.HUQ010.between(1,5)&d.HSD010.between(1,5)].copy()
d['disc']=(d.HUQ010!=d.HSD010).astype(float)
d['household_better']=(d.HUQ010<d.HSD010).astype(float)
d['mec_better']=(d.HUQ010>d.HSD010).astype(float)
d['fp_household']=(d.HUQ010>=4).astype(float); d['fp_mec']=(d.HSD010>=4).astype(float)
d['fp_diff']=d.fp_household-d.fp_mec
d['ev_household']=(d.HUQ010<=2).astype(float); d['ev_mec']=(d.HSD010<=2).astype(float)
d['ev_diff']=d.ev_household-d.ev_mec
def wmean(df,y):
    df=df.copy(); W=df.wp.sum(); mu=(df.wp*df[y]).sum()/W
    df['z']=df.wp*(df[y]-mu)/W; var=0.0
    for _,g in df.groupby(['cc','SDMVSTRA']):
        psu=g.groupby('SDMVPSU')['z'].sum(); m=len(psu)
        if m>1: var+=m/(m-1)*((psu-psu.mean())**2).sum()
    return mu,float(np.sqrt(var)),len(df)
rows=[]
groups=[(f'age {a}',d.RIDAGEYR==a) for a in range(12,20)]+[('12-15',d.RIDAGEYR.between(12,15)),
 ('16-19',d.RIDAGEYR.between(16,19)),('20-39',d.RIDAGEYR.between(20,39))]
for lab,mask in groups:
    for y in ['disc','household_better','mec_better','fp_household','fp_mec','fp_diff','ev_household','ev_mec','ev_diff']:
        mu,se,n=wmean(d[mask],y); rows.append(dict(group=lab,measure=y,est_pct=round(100*mu,2),se_pct=round(100*se,2),n=n))
res=pd.DataFrame(rows); res.to_csv(os.path.join(OUT,'proxy_self_results.csv'),index=False)
# per-cycle discordance 12-15 vs 16-19 (replication)
cyc=[]
for c in CYC:
    for lab,mask in [('12-15',d.RIDAGEYR.between(12,15)),('16-19',d.RIDAGEYR.between(16,19))]:
        mu,se,n=wmean(d[mask&(d.cc==c)],'disc'); cyc.append(dict(cycle=c,group=lab,disc_pct=round(100*mu,2),se_pct=round(100*se,2),n=n))
pd.DataFrame(cyc).to_csv(os.path.join(OUT,'proxy_self_by_cycle.csv'),index=False)
g=res[(res.group=='12-15')&(res.measure=='disc')].iloc[0]
print(f"12-15 discordance {g.est_pct:.2f}% SE {g.se_pct:.2f} n {int(g.n)}")
assert abs(g.est_pct-61.73)<0.05,'headline mismatch'
print('MATCH'); print('REPRODUCE_STATUS=FULL')
