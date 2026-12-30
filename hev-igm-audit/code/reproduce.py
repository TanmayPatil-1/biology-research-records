"""Reproduce HEV IgM audit aggregates from public NHANES downloads.
Downloads HEPE_*.xpt (2009-2018, 2021-2023) + DEMO_L.xpt to a temp dir,
prints/saves aggregate counts only. No participant-level data is written.
Requires: pandas, numpy. Data: CDC/NCHS NHANES public-use files."""
import urllib.request, tempfile, os, json, math
import pandas as pd, numpy as np

CYCLES = [(2009,'F'),(2011,'G'),(2013,'H'),(2015,'I'),(2017,'J'),(2021,'L')]
tmp = tempfile.mkdtemp(prefix='nhanes_hev_')
def load(year, name):
    p = os.path.join(tmp, name + '.xpt')
    urllib.request.urlretrieve(
        f'https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.xpt', p)
    return pd.read_sas(p, format='xport')

rows = []
for yr, suf in CYCLES:
    he = load(yr, f'HEPE_{suf}')
    both = he[he.LBDHEG.isin([1,2]) & he.LBDHEM.isin([1,2])]
    igg = he[he.LBDHEG.isin([1,2])]
    rows.append(dict(
        cycle='2021-2023' if suf=='L' else f'{yr}-{yr+1}',
        igg_tested=int(len(igg)), igg_pos=int((igg.LBDHEG==1).sum()),
        igm_tested=int(he.LBDHEM.isin([1,2]).sum()),
        igm_pos=int((he.LBDHEM==1).sum()),
        igm_pos_among_igg_pos=int(((both.LBDHEG==1)&(both.LBDHEM==1)).sum()),
        igm_pos_among_igg_neg=int(((both.LBDHEG==2)&(both.LBDHEM==1)).sum())))
    print(rows[-1])

# Weighted Aug2021-Aug2023 (phlebotomy weight WTPH2YR in HEPE_L; age from DEMO_L)
he = load(2021, 'HEPE_L'); demo = load(2021, 'DEMO_L')[['SEQN','RIDAGEYR','SDMVPSU','SDMVSTRA']]
df = demo.merge(he, on='SEQN', how='inner')
def wprev(sub, y):
    w = sub.WTPH2YR.values; y = y.astype(float).values
    p = np.average(y, weights=w); z = w*(y-p)/w.sum()
    t = pd.DataFrame({'z':z,'psu':sub.SDMVPSU.values,'stra':sub.SDMVSTRA.values}); var=0.0
    for _,g in t.groupby('stra'):
        psu = g.groupby('psu').z.sum(); n=len(psu)
        if n>1: var += n/(n-1)*((psu-psu.mean())**2).sum()
    se = np.sqrt(var)
    return dict(n=int(len(sub)), pos=int(y.sum()), pct=round(100*p,3),
                ci=[round(100*max(0,p-1.96*se),3), round(100*min(1,p+1.96*se),3)])
out = {'by_cycle_unweighted': rows}
m = (df.RIDAGEYR>=6) & df.LBDHEG.isin([1,2])
out['hev_igg_age6_weighted'] = wprev(df[m], df[m].LBDHEG==1)
# Population IgM under reflex design: IgM measured only if IgG+; IgG- assumed IgM-
out['hev_igm_population_reflex_assumed_weighted'] = wprev(df[m], df[m].LBDHEM==1)
m2 = (df.RIDAGEYR>=6) & (df.LBDHEG==1) & df.LBDHEM.isin([1,2])
out['hev_igm_among_igg_pos_weighted'] = wprev(df[m2], df[m2].LBDHEM==1)
for lo,hi in [(6,19),(20,39),(40,59),(60,150)]:
    mm = (df.RIDAGEYR>=lo)&(df.RIDAGEYR<=hi)&df.LBDHEG.isin([1,2])
    out[f'igg_{lo}_{hi}'] = wprev(df[mm], df[mm].LBDHEG==1)
    out[f'igm_pop_{lo}_{hi}'] = wprev(df[mm], df[mm].LBDHEM==1)
igm = out['hev_igm_population_reflex_assumed_weighted']['pct']/100
for months in [4,6,12]:
    out[f'implied_annual_incidence_pct_if_igm_{months}mo'] = round(100*igm/(months/12),2)
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'results.json'),'w'), indent=1)
