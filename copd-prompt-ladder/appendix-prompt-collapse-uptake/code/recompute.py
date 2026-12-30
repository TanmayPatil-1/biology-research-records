"""COPD prompt-collapse recomputation. Downloads public NHANES XPT to scratch,
outputs aggregates only. Interview weights, Taylor linearization SEs."""
import pandas as pd, numpy as np, os, urllib.request
SCRATCH=os.environ.get('NHANES_SCRATCH','/tmp/c15w1/data'); os.makedirs(SCRATCH,exist_ok=True)
FILES={'2011-12':('2011','MCQ_G','DEMO_G'),'2013-14':('2013','MCQ_H','DEMO_H'),
'2015-16':('2015','MCQ_I','DEMO_I'),'2017-18':('2017','MCQ_J','DEMO_J'),
'2021-23':('2021','MCQ_L','DEMO_L'),'2017-Mar2020':('2017','P_MCQ','P_DEMO')}
def fetch(year,name):
    p=os.path.join(SCRATCH,name+'.xpt')
    if not os.path.exists(p):
        urllib.request.urlretrieve(f'https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.xpt',p)
    return p
def read(p):
    d=pd.read_sas(p,format='xport'); d.columns=[c.upper() for c in d.columns]
    for c in d.columns:
        if d[c].dtype.kind=='f': d.loc[d[c].abs()<1e-20,c]=0.0
    return d
def est(df,y,w):
    d=df.dropna(subset=[y,w]).copy()
    if len(d)==0: return (np.nan,np.nan,0)
    W=d[w].sum(); p=(d[w]*d[y]).sum()/W
    d['z']=d[w]*(d[y]-p)/W; var=0
    for s,g in d.groupby('SDMVSTRA'):
        psu=g.groupby('SDMVPSU')['z'].sum(); n=len(psu)
        if n>1: var+=n/(n-1)*((psu-psu.mean())**2).sum()
    return p*100,np.sqrt(var)*100,len(d)
def yn(s): return np.where(s==1,1.,np.where(s==2,0.,np.nan))
def anyof(sub,cs):
    if not all(c in sub for c in cs): return pd.Series(np.nan,index=sub.index)
    m=pd.DataFrame({c:yn(sub[c]) for c in cs},index=sub.index)
    return np.where(m.eq(1).any(axis=1),1.,np.where(m.notna().all(axis=1),0.,np.nan))
rows=[]
for cyc,(year,mc,dm) in FILES.items():
    d=read(fetch(year,mc)).merge(read(fetch(year,dm)),on='SEQN',suffixes=('','_dm'))
    w='WTINTPRP' if cyc=='2017-Mar2020' else 'WTINT2YR'
    for agelab,age in [('20+',20),('40+',40)]:
        sub=d[d.RIDAGEYR>=age].copy()
        sub['pre_GK']=anyof(sub,['MCQ160G','MCQ160K'])
        sub['plus_GKO']=anyof(sub,['MCQ160G','MCQ160K','MCQ160O'])
        sub['comb_P']=anyof(sub,['MCQ160P'])
        sub['O_only']=anyof(sub,['MCQ160O'])
        if all(c in sub for c in ['MCQ160G','MCQ160K','MCQ170K']):
            g,k,still=yn(sub['MCQ160G']),yn(sub['MCQ160K']),yn(sub['MCQ170K'])
            sub['emph_or_still_bronch']=np.where((g==1)|((k==1)&(still==1)),1.,
                np.where((g==0)&((k==0)|((k==1)&(still==0))),0.,np.nan))
        for y in ['pre_GK','plus_GKO','emph_or_still_bronch','comb_P','O_only']:
            if y in sub and sub[y].notna().sum()>100:
                p,se,n=est(sub,y,w); rows.append([cyc,agelab,y,round(p,4),round(se,4),n])
                print(f"{cyc} {agelab} {y}: {p:.2f}% (SE {se:.2f}, n={n})")
        if 'MCQ160O' in sub:
            sub['gap']=sub['plus_GKO']-sub['pre_GK']
            p,se,n=est(sub,'gap',w); rows.append([cyc,agelab,'paired_plus_minus_pre_pp',round(p,4),round(se,4),n])
            print(f"{cyc} {agelab} PAIRED plus-pre: {p:.2f}pp (SE {se:.2f}, n={n})")
out=pd.DataFrame(rows,columns=['cycle','age','definition','pct_or_pp','se','n'])
out.to_csv(os.environ.get('AGG_OUT','/tmp/c15w1/aggregates.csv'),index=False)
# headline splice (independent cycles)
a=out[(out.cycle=='2017-18')&(out.age=='20+')&(out.definition=='plus_GKO')].iloc[0]
b=out[(out.cycle=='2021-23')&(out.age=='20+')&(out.definition=='comb_P')].iloc[0]
print(f"SPLICE 20+ 2021-23 minus 2017-18: {b.pct_or_pp-a.pct_or_pp:.2f}pp (SE {np.hypot(a.se,b.se):.2f})")
a=out[(out.cycle=='2017-18')&(out.age=='40+')&(out.definition=='plus_GKO')].iloc[0]
b=out[(out.cycle=='2021-23')&(out.age=='40+')&(out.definition=='comb_P')].iloc[0]
print(f"SPLICE 40+: {b.pct_or_pp-a.pct_or_pp:.2f}pp (SE {np.hypot(a.se,b.se):.2f})")
