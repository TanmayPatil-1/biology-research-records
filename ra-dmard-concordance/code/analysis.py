import pandas as pd, numpy as np, json, re, os
from scipy import stats
os.makedirs('tables',exist_ok=True)
CYCLES=[(1999,''),(2001,'_B'),(2003,'_C'),(2005,'_D'),(2007,'_E'),(2009,'_F'),(2011,'_G'),(2013,'_H'),(2015,'_I'),(2017,'_J'),(2021,'_L')]
CORE=['METHOTREXATE','LEFLUNOMIDE','ADALIMUMAB','ETANERCEPT','INFLIXIMAB','CERTOLIZUMAB','GOLIMUMAB','ABATACEPT','RITUXIMAB','TOCILIZUMAB','SARILUMAB','ANAKINRA','TOFACITINIB','BARICITINIB','UPADACITINIB']
HCQSSZ=['HYDROXYCHLOROQUINE','SULFASALAZINE']
OTHER_IMM=['AZATHIOPRINE','CYCLOSPORINE','TACROLIMUS','MYCOPHENOLATE','CYCLOPHOSPHAMIDE','AURANOFIN','PENICILLAMINE','MINOCYCLINE','SIROLIMUS','EVEROLIMUS']
STEROID=['PREDNISONE','PREDNISOLONE','METHYLPREDNISOLONE','DEXAMETHASONE','TRIAMCINOLONE','BETAMETHASONE','DEFLAZACORT']
NSAID=['CELECOXIB','MELOXICAM','DICLOFENAC','NAPROXEN','IBUPROFEN','INDOMETHACIN','KETOROLAC','ETODOLAC','SULINDAC','PIROXICAM','NABUMETONE','OXAPROZIN','FLURBIPROFEN','KETOPROFEN']
SETS={'core':CORE,'broad':CORE+HCQSSZ,'broad_plus_immuno':CORE+HCQSSZ+OTHER_IMM,
      'broad_plus_steroid':CORE+HCQSSZ+STEROID,'hcq_ssz_only':HCQSSZ,'steroid':STEROID,'nsaid_rx':NSAID,
      'biologic_jak':[d for d in CORE if d not in ('METHOTREXATE','LEFLUNOMIDE')],
      'mtx_lef':['METHOTREXATE','LEFLUNOMIDE']}
def decode(x):
    if isinstance(x,bytes): return x.decode('utf-8','ignore')
    return '' if pd.isna(x) else str(x)
frames=[]; matched={}
for y,s in CYCLES:
    demo=pd.read_sas(f'data/DEMO{s}.xpt',format='xport')
    mcq=pd.read_sas(f'data/MCQ{s}.xpt',format='xport')
    rx=pd.read_sas(f'data/RXQ_RX{s}.xpt',format='xport')
    keep=['SEQN','RIAGENDR','RIDAGEYR','WTINT2YR','WTMEC2YR','SDMVSTRA','SDMVPSU']+(['WTINT4YR','WTMEC4YR'] if y in (1999,2001) else [])
    df=demo[keep].copy(); df['cycle']=y
    typevar='MCQ190' if y<=2007 else ('MCQ191' if y==2009 else 'MCQ195')
    df=df.merge(mcq[['SEQN','MCQ160A',typevar]],on='SEQN',how='left')
    df=df.rename(columns={typevar:'typecode'})
    # harmonize type
    def harm(r):
        if r.MCQ160A==2: return 'no_arthritis'
        if r.MCQ160A!=1: return 'unknown_status'
        c=r.typecode
        if y<=2009:  # 1 RA 2 OA (3 PsA in 2009, 3 Other pre-2009)
            if c==1: return 'RA'
            if c==2: return 'OA'
            if y==2009 and c==3: return 'PsA'
            if (y<2009 and c==3) or (y==2009 and c==4): return 'other'
        else: # 1 OA 2 RA 3 PsA 4 other
            if c==1: return 'OA'
            if c==2: return 'RA'
            if c==3: return 'PsA'
            if c==4: return 'other'
        if c==9: return 'dont_know'
        if c==7: return 'refused'
        return 'missing_type'
    df['atype']=df.apply(harm,axis=1)
    # drugs
    drugcol='RXD240B' if y<=2001 else ('RXDDRUG' if y<=2017 else None)
    users={k:set() for k in SETS}
    if drugcol:
        rx['drug']=rx[drugcol].apply(decode).str.upper()
        for k,drugs in SETS.items():
            pat='|'.join(drugs)
            m=rx[rx.drug.str.contains(pat,na=False)]
            users[k]=set(m.SEQN)
            for d,c in m.drug.value_counts().items():
                matched[d]=matched.get(d,0)+int(c)
    for k in SETS:
        df['rx_'+k]=df.SEQN.isin(users[k]).astype(float) if drugcol else np.nan
    frames.append(df)
    print(y, len(df), df.atype.value_counts().to_dict())
D=pd.concat(frames,ignore_index=True)
D=D[(D.RIDAGEYR>=20)&(D.WTINT2YR>0)].copy()
print('adults interviewed',len(D))
json.dump(matched,open('tables/matched_drug_strings.json','w'),indent=1,sort_keys=True)

def add_weights(df,cycles,weight='WTINT'):
    df=df[df.cycle.isin(cycles)].copy(); T=2*len(cycles)
    def w(r):
        if r.cycle in (1999,2001) and 1999 in cycles and 2001 in cycles:
            return r[weight+'4YR']*4/T
        return r[weight+'2YR']*2/T
    df['w']=df.apply(w,axis=1)
    df['strata']=df.cycle*1000+df.SDMVSTRA
    return df

def ratio(df,dom,y):
    # dom,y boolean/float arrays aligned; Taylor domain ratio
    d=dom.astype(float).values; yy=y.astype(float).values; w=df.w.values
    den=np.sum(w*d); R=np.sum(w*d*yy)/den if den>0 else np.nan
    z=w*d*(yy-R)/den
    tmp=pd.DataFrame({'s':df.strata.values,'p':df.SDMVPSU.values,'z':z})
    psu=tmp.groupby(['s','p']).z.sum().reset_index()
    var=0.0; npsu=0; nstr=0
    for s,g in psu.groupby('s'):
        n=len(g); npsu+=n; nstr+=1
        if n>1: var+= n/(n-1)*np.sum((g.z-g.z.mean())**2)
    se=np.sqrt(var); dfree=max(npsu-nstr,1); t=stats.t.ppf(0.975,dfree)
    return {'est':float(R),'se':float(se),'lo':float(R-t*se),'hi':float(R+t*se),
            'n_dom':int(d.sum()),'n_num':int((d*yy).sum()),'df':int(dfree)}
def pct(r): return {k:(v*100 if k in ('est','se','lo','hi') else v) for k,v in r.items()}
def diff(df,dom1,y1,dom2,y2):
    # R1-R2 linearization
    out=[]
    zs=[]
    for dom,y in [(dom1,y1),(dom2,y2)]:
        d=dom.astype(float).values; yy=y.astype(float).values; w=df.w.values
        den=np.sum(w*d); R=np.sum(w*d*yy)/den; out.append(R)
        zs.append(w*d*(yy-R)/den)
    z=zs[0]-zs[1]
    tmp=pd.DataFrame({'s':df.strata.values,'p':df.SDMVPSU.values,'z':z})
    psu=tmp.groupby(['s','p']).z.sum().reset_index(); var=0
    for s,g in psu.groupby('s'):
        n=len(g)
        if n>1: var+=n/(n-1)*np.sum((g.z-g.z.mean())**2)
    return {'diff_pp':float((out[0]-out[1])*100),'se_pp':float(np.sqrt(var)*100)}

RES={}
def block(name,cycles,weight='WTINT'):
    df=add_weights(D,cycles,weight)
    known=df.MCQ160A.isin([1,2])
    b={}
    b['n_adults']=int(len(df)); b['n_known']=int(known.sum())
    for t in ['RA','OA','PsA','other','dont_know','no_arthritis']:
        b[f'label_{t}_pct_adults']=pct(ratio(df,known,df.atype==t))
    arth=df.atype.isin(['RA','OA','PsA','other','dont_know','refused','missing_type'])
    b['any_arthritis_pct']=pct(ratio(df,known,arth))
    for t in ['RA','OA','PsA','other','dont_know']:
        b[f'share_{t}_of_arthritis']=pct(ratio(df,arth,df.atype==t))
    if max(cycles)<=2017:
        for sname in SETS:
            for t in ['RA','OA','other','dont_know','no_arthritis']:
                b[f'rx_{sname}_in_{t}']=pct(ratio(df,df.atype==t,df['rx_'+sname]))
            b[f'confirmed_RA_{sname}_pct_adults']=pct(ratio(df,known,(df.atype=='RA')&(df['rx_'+sname]==1)))
        b['diff_broad_RA_minus_OA']=diff(df,df.atype=='RA',df.rx_broad,df.atype=='OA',df.rx_broad)
        # distribution of broad DMARD users by label
        users=df.rx_broad==1
        for t in ['RA','OA','PsA','other','dont_know','no_arthritis']:
            b[f'share_broad_users_label_{t}']=pct(ratio(df,users,df.atype==t))
        b['broad_users_pct_adults']=pct(ratio(df,known,users))
        # strata
        for sex,lab in [(1,'men'),(2,'women')]:
            sub=df.RIAGENDR==sex
            b[f'RA_label_{lab}']=pct(ratio(df,known&sub,df.atype=='RA'))
            b[f'broad_in_RA_{lab}']=pct(ratio(df,(df.atype=='RA')&sub,df.rx_broad))
            b[f'confirmed_broad_{lab}']=pct(ratio(df,known&sub,(df.atype=='RA')&(df.rx_broad==1)))
        for lo,hi,lab in [(20,39,'20-39'),(40,59,'40-59'),(60,79,'60-79'),(80,200,'80+')]:
            sub=(df.RIDAGEYR>=lo)&(df.RIDAGEYR<=hi)
            b[f'RA_label_age{lab}']=pct(ratio(df,known&sub,df.atype=='RA'))
            b[f'broad_in_RA_age{lab}']=pct(ratio(df,(df.atype=='RA')&sub,df.rx_broad))
            b[f'OA_label_age{lab}']=pct(ratio(df,known&sub,df.atype=='OA'))
            b[f'broad_in_OA_age{lab}']=pct(ratio(df,(df.atype=='OA')&sub,df.rx_broad))
    RES[name]=b
    print('\n==',name,'n',b['n_adults'])
    for k in ['any_arthritis_pct','label_RA_pct_adults','label_OA_pct_adults','label_dont_know_pct_adults',
              'rx_broad_in_RA','rx_core_in_RA','rx_broad_in_OA','rx_broad_in_no_arthritis',
              'confirmed_RA_broad_pct_adults','confirmed_RA_core_pct_adults','broad_users_pct_adults']:
        if k in b: print(k, {kk:round(vv,3) if isinstance(vv,float) else vv for kk,vv in b[k].items()})
    return df

block('all_1999_2018',list(range(1999,2018,2)))
block('eraA_1999_2010',list(range(1999,2010,2)))
block('eraB_2011_2018',list(range(2011,2018,2)))
block('recent_2013_2018',[2013,2015,2017])
block('c2017_18_int',[2017])
block('c2017_18_mec',[2017],weight='WTMEC')
block('c2021_23_labelonly',[2021])
# per cycle
rows=[]
for y in range(1999,2018,2):
    df=add_weights(D,[y]); known=df.MCQ160A.isin([1,2])
    r={'cycle':f'{y}-{str(y+1)[2:]}','n':int(known.sum())}
    for t in ['RA','OA','dont_know','other']:
        e=pct(ratio(df,known,df.atype==t)); r[t]=e['est']; r[t+'_se']=e['se']; r[t+'_n']=e['n_num']
    for t in ['RA','OA']:
        e=pct(ratio(df,df.atype==t,df.rx_broad)); r[f'broad_in_{t}']=e['est']; r[f'broad_in_{t}_se']=e['se']; r[f'broad_in_{t}_n']=e['n_num']; r[f'{t}_dom_n']=e['n_dom']
    e=pct(ratio(df,known,(df.atype=='RA')&(df.rx_broad==1))); r['confirmed']=e['est']; r['confirmed_se']=e['se']
    rows.append(r); print(r)
pd.DataFrame(rows).to_csv('tables/per_cycle.csv',index=False)
# naive miscoding: apply 2011+ codes to all (1=OA,2=RA) -> pre-2011 swapped
df=add_weights(D,list(range(1999,2018,2))); known=df.MCQ160A.isin([1,2])
naive_RA=np.where(df.cycle<=2009, df.atype=='OA', df.atype=='RA')
naive_OA=np.where(df.cycle<=2009, df.atype=='RA', df.atype=='OA')
RES['naive_miscoding_all']={'naive_RA_pct':pct(ratio(df,known,pd.Series(naive_RA,index=df.index))),
                            'naive_OA_pct':pct(ratio(df,known,pd.Series(naive_OA,index=df.index)))}
print('naive',RES['naive_miscoding_all'])
# bounds grid from all_1999_2018
b=RES['all_1999_2018']
p=b['rx_broad_in_RA']['est']/100; bg=b['rx_broad_in_OA']['est']/100; bg2=b['rx_broad_in_no_arthritis']['est']/100
RES['bounds']={}
for cov in [0.4,0.5,0.65,0.75,0.87]:
    RES['bounds'][f'coverage_{cov}']={'implied_ppv_bgOA':(p-bg)/(cov-bg),'implied_ppv_bgNoArth':(p-bg2)/(cov-bg2),
        'implied_true_RA_pct_adults_bgOA':b['label_RA_pct_adults']['est']*(p-bg)/(cov-bg)}
print('bounds',RES['bounds'])
json.dump(RES,open('tables/results.json','w'),indent=1)
print('DONE')
