# Fixes: systemic steroid / immuno exclusions; age-standardized era/cycle; duration; indication 2013-18
import pandas as pd, numpy as np, json
from scipy import stats
exec(open('scripts/analysis.py').read().split("RES={}")[0].split("frames=[]")[0])
# rebuild frames with extra vars (copy of loop, modified)
frames=[]
for y,s in CYCLES:
    demo=pd.read_sas(f'data/DEMO{s}.xpt',format='xport')
    mcq=pd.read_sas(f'data/MCQ{s}.xpt',format='xport')
    rx=pd.read_sas(f'data/RXQ_RX{s}.xpt',format='xport')
    keep=['SEQN','RIAGENDR','RIDAGEYR','WTINT2YR','WTMEC2YR','SDMVSTRA','SDMVPSU']+(['WTINT4YR','WTMEC4YR'] if y in (1999,2001) else [])
    df=demo[keep].copy(); df['cycle']=y
    typevar='MCQ190' if y<=2007 else ('MCQ191' if y==2009 else 'MCQ195')
    agevar=[c for c in mcq.columns if c.upper() in ('MCQ180A','MCD180A')]
    df=df.merge(mcq[['SEQN','MCQ160A',typevar]+agevar],on='SEQN',how='left').rename(columns={typevar:'typecode'})
    df['age_dx']=df[agevar[0]] if agevar else np.nan
    def harm(r):
        if r.MCQ160A==2: return 'no_arthritis'
        if r.MCQ160A!=1: return 'unknown_status'
        c=r.typecode
        if y<=2009:
            if c==1: return 'RA'
            if c==2: return 'OA'
            if y==2009 and c==3: return 'PsA'
            if (y<2009 and c==3) or (y==2009 and c==4): return 'other'
        else:
            if c==1: return 'OA'
            if c==2: return 'RA'
            if c==3: return 'PsA'
            if c==4: return 'other'
        if c==9: return 'dont_know'
        if c==7: return 'refused'
        return 'missing_type'
    df['atype']=df.apply(harm,axis=1)
    drugcol='RXD240B' if y<=2001 else ('RXDDRUG' if y<=2017 else None)
    def users_for(drugs,exclude=()):
        if not drugcol: return set()
        rx['drug']=rx[drugcol].apply(decode).str.upper()
        m=rx[rx.drug.str.contains('|'.join(drugs),na=False)]
        for e in exclude: m=m[~m.drug.str.contains(e,na=False)]
        return set(m.SEQN)
    excl=('TOPICAL','OPHTHALMIC','NASAL','OTIC')
    df['rx_broad']=df.SEQN.isin(users_for(CORE+HCQSSZ)).astype(float) if drugcol else np.nan
    df['rx_immuno2']=df.SEQN.isin(users_for(CORE+HCQSSZ+[d for d in OTHER_IMM if d!='MINOCYCLINE'],excl)).astype(float) if drugcol else np.nan
    df['rx_steroid_sys']=df.SEQN.isin(users_for(['PREDNISONE','PREDNISOLONE','METHYLPREDNISOLONE','DEXAMETHASONE','DEFLAZACORT'],excl+('TOBRAMYCIN','NEOMYCIN','SULFACETAMIDE'))).astype(float) if drugcol else np.nan
    df['rx_broad_steroid_sys']=((df.rx_broad==1)|(df.rx_steroid_sys==1)).astype(float) if drugcol else np.nan
    # indication 2013-18
    if 'RXDRSD1' in rx.columns:
        rx['ind']=rx['RXDRSD1'].apply(decode).str.upper()
        ra_ind=set(rx[rx.ind.str.contains('RHEUMATOID',na=False)].SEQN)
        df['ind_ra']=df.SEQN.isin(ra_ind).astype(float)
    else:
        df['ind_ra']=np.nan
    frames.append(df)
D=pd.concat(frames,ignore_index=True)
D=D[(D.RIDAGEYR>=20)&(D.WTINT2YR>0)].copy()
# reuse add_weights/ratio/pct defined in exec? they were after frames=[] split - redefine
def add_weights(df,cycles,weight='WTINT'):
    df=df[df.cycle.isin(cycles)].copy(); T=2*len(cycles)
    def w(r):
        if r.cycle in (1999,2001) and 1999 in cycles and 2001 in cycles: return r[weight+'4YR']*4/T
        return r[weight+'2YR']*2/T
    df['w']=df.apply(w,axis=1); df['strata']=df.cycle*1000+df.SDMVSTRA; return df
def lin_var(df,z):
    tmp=pd.DataFrame({'s':df.strata.values,'p':df.SDMVPSU.values,'z':z})
    psu=tmp.groupby(['s','p']).z.sum().reset_index(); var=0; npsu=nstr=0
    for s,g in psu.groupby('s'):
        n=len(g); npsu+=n; nstr+=1
        if n>1: var+=n/(n-1)*np.sum((g.z-g.z.mean())**2)
    return var, max(npsu-nstr,1)
def ratio(df,dom,y):
    d=dom.astype(float).values; yy=y.astype(float).values; w=df.w.values
    den=np.sum(w*d); R=np.sum(w*d*yy)/den
    z=w*d*(yy-R)/den; var,dfree=lin_var(df,z); se=np.sqrt(var); t=stats.t.ppf(0.975,dfree)
    return {'est':R*100,'se':se*100,'lo':(R-t*se)*100,'hi':(R+t*se)*100,'n_dom':int(d.sum()),'n_num':int((d*yy).sum())}
def show(name,e): print(name, f"{e['est']:.2f} (SE {e['se']:.2f}; {e['lo']:.2f}-{e['hi']:.2f}; n={e['n_num']}/{e['n_dom']})")
OUT={}
for name,cycles in [('all',list(range(1999,2018,2))),('eraA',list(range(1999,2010,2))),('eraB',list(range(2011,2018,2)))]:
    df=add_weights(D,cycles); known=df.MCQ160A.isin([1,2]); OUT[name]={}
    for sname in ['rx_immuno2','rx_steroid_sys','rx_broad_steroid_sys']:
        for t in ['RA','OA','dont_know','no_arthritis']:
            e=ratio(df,df.atype==t,df[sname]); OUT[name][f'{sname}_in_{t}']=e; show(f'{name} {sname} in {t}',e)
    # age-band labels
    for lo,hi,lab in [(20,39,'20-39'),(40,59,'40-59'),(60,79,'60-79'),(80,200,'80+')]:
        sub=(df.RIDAGEYR>=lo)&(df.RIDAGEYR<=hi)
        for t in ['RA','OA','dont_know']:
            e=ratio(df,known&sub,df.atype==t); OUT[name][f'label_{t}_age{lab}']=e; show(f'{name} label {t} {lab}',e)
    # duration among RA (age_dx valid <77777 etc, topcodes vary; require 0<age_dx<=age)
    ra=df.atype=='RA'; dur=df.RIDAGEYR-df.age_dx
    valid=ra&(df.age_dx>0)&(df.age_dx<200)&(dur>=0)
    print(name,'RA with valid age_dx',int(valid.sum()),'of',int(ra.sum()))
    for lo,hi,lab in [(0,1,'<2y'),(2,4,'2-4y'),(5,9,'5-9y'),(10,200,'10+y')]:
        sub=valid&(dur>=lo)&(dur<=hi)
        e=ratio(df,sub,df.rx_broad); OUT[name][f'broad_in_RA_dur{lab}']=e; show(f'{name} broad in RA dur {lab}',e)
# age-standardized label prevalence per cycle + eras, std = pooled 1999-2018 known adults age-band shares (weighted)
bands=[(20,39),(40,59),(60,79),(80,200)]
pool=add_weights(D,list(range(1999,2018,2))); known=pool.MCQ160A.isin([1,2])
std=[]
for lo,hi in bands:
    sub=known&(pool.RIDAGEYR>=lo)&(pool.RIDAGEYR<=hi); std.append(np.sum(pool.w[sub])/np.sum(pool.w[known]))
print('std weights',std)
def agestd(df,t):
    known=df.MCQ160A.isin([1,2]); est=0; z=np.zeros(len(df))
    for (lo,hi),sw in zip(bands,std):
        dom=(known&(df.RIDAGEYR>=lo)&(df.RIDAGEYR<=hi)).astype(float).values
        yy=(df.atype==t).astype(float).values; w=df.w.values; den=np.sum(w*dom); R=np.sum(w*dom*yy)/den
        est+=sw*R; z+=sw*w*dom*(yy-R)/den
    var,dfree=lin_var(df,z); se=np.sqrt(var)
    return {'est':est*100,'se':se*100}
rows=[]
for y in list(range(1999,2018,2))+[2021]:
    df=add_weights(D,[y]); r={'cycle':y}
    for t in ['RA','OA','dont_know','other']:
        e=agestd(df,t); r[t]=round(e['est'],2); r[t+'_se']=round(e['se'],2)
    rows.append(r); print('agestd',r)
pd.DataFrame(rows).to_csv('tables/per_cycle_agestd.csv',index=False)
for name,cycles in [('eraA',list(range(1999,2010,2))),('eraB',list(range(2011,2018,2))),('all',list(range(1999,2018,2)))]:
    df=add_weights(D,cycles)
    for t in ['RA','OA','dont_know']:
        e=agestd(df,t); OUT[name][f'agestd_{t}']=e; print(name,'agestd',t,e)
# indication 2013-18
df=add_weights(D,[2013,2015,2017])
for domname,dom in [('RA label',df.atype=='RA'),('RA+broad',(df.atype=='RA')&(df.rx_broad==1)),
                    ('OA label',df.atype=='OA'),('broad users',df.rx_broad==1),('no arthritis',df.atype=='no_arthritis')]:
    e=ratio(df,dom,df.ind_ra); show(f'2013-18 indication RA among {domname}',e); OUT.setdefault('ind2013_18',{})[domname]=e
json.dump(OUT,open('tables/results2.json','w'),indent=1)
print('DONE2')
