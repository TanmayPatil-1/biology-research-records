import pandas as pd, numpy as np, json
import urllib.request,os
SCRATCH=os.environ.get('HPV_SCRATCH','/tmp/hpv'); os.makedirs(SCRATCH,exist_ok=True)
for f in ['DEMO_L','RHQ_L']:
    if not os.path.exists(f'{SCRATCH}/{f}.xpt'):
        urllib.request.urlretrieve(f'https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/{f}.xpt',f'{SCRATCH}/{f}.xpt')
d=pd.read_sas(f'{SCRATCH}/DEMO_L.xpt'); r=pd.read_sas(f'{SCRATCH}/RHQ_L.xpt')
m=d.merge(r,on='SEQN',how='left'); w=m[m.RIAGENDR==2].copy()
def taylor(df, y):
    est=y.sum(); var=0.0
    tmp=df.assign(y=y)
    for _,g in tmp.groupby('SDMVSTRA'):
        psu=g.groupby('SDMVPSU')['y'].sum(); n=len(psu)
        if n>1: var+=n/(n-1)*((psu-psu.mean())**2).sum()
    return est, np.sqrt(var)
def band(lo,hi):
    inb=w.RIDAGEYR.between(lo,hi)
    tot,se=taylor(w, np.where(inb,w.WTMEC2YR,0))
    known=inb & w.RHD280.isin([1,2]); noh=inb & (w.RHD280==2)
    # ratio p=no-hyst among known; linearized var via influence
    A=np.where(noh,w.WTMEC2YR,0); B=np.where(known,w.WTMEC2YR,0)
    p=A.sum()/B.sum()
    infl=(A-p*B)/B.sum()  # per-person linearized for p (weighted already in A,B)
    # taylor var of sum(infl) approx: use y=infl (not reweighted)
    _,se_p=taylor(w, infl)
    elig=tot*p; # delta approx ignoring cov(tot,p): conservative-ish, state it
    se_elig=np.sqrt((p*se)**2+(tot*se_p)**2)
    return dict(band=f"{lo}-{hi}",n=int(inb.sum()),n_known=int(known.sum()),
      pop_M=tot/1e6,pop_se_M=se/1e6,p_nohyst=p,p_se=se_p,
      elig_M=elig/1e6,elig_se_M=se_elig/1e6,
      q5_Myr=elig/5e6,q3_Myr=elig/3e6,delta_Myr=elig*(1/3-1/5)/1e6,
      delta_se_Myr=se_elig*(1/3-1/5)/1e6)
rows=[band(*b) for b in [(25,29),(30,39),(40,49),(50,65),(30,65),(25,65)]]
for r_ in rows: print({k:(round(v,3) if isinstance(v,float) else v) for k,v in r_.items()})
# uptake scenarios on 30-65 eligible: share of screened using self-collect s, overall up-to-date 75.4%
e=[r_ for r_ in rows if r_['band']=='30-65'][0]['elig_M']
for s in [0.05,0.10,0.25,0.374,0.50,1.0]:
    for utd in [0.754,1.0]:
        print(f"s={s} utd={utd} delta_Myr={e*utd*s*(1/3-1/5):.2f} q3vol={e*utd*s/3:.2f} q5vol={e*utd*s/5:.2f}")
json.dump(rows,open(f'{SCRATCH}/rows.json','w'),indent=1)
import csv
rows_csv=list(csv.DictReader(open('results/aggregates.csv')))
ok=True
for row,rc in zip(rows,rows_csv):
    for k in ['elig_M','q5_Myr','q3_Myr','delta_Myr']:
        if k in rc and abs(row[k]-float(rc[k]))>0.01: ok=False; print('DIFF',row['band'],k,row[k],rc[k])
print('MATCH' if ok else 'MISMATCH')
raise SystemExit(0 if ok else 1)
