import pandas as pd, numpy as np, os, tempfile, urllib.request, pathlib
D=pathlib.Path(os.environ.get("NHANES_SCRATCH", tempfile.mkdtemp(prefix="nhanes-cot-"))); D.mkdir(parents=True,exist_ok=True)
YEARS={"E":2007,"F":2009,"G":2011,"H":2013,"I":2015,"J":2017,"L":2021}
def fetch(fname,suf):
    p=D/f"{fname}.xpt"
    if not p.exists(): urllib.request.urlretrieve(f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{YEARS[suf]}/DataFiles/{fname}.xpt",p)
    return p
cycles=[("2007-08","E","COTNAL_E"),("2009-10","F","COTNAL_F"),("2011-12","G","COTNAL_G"),
("2013-14","H","COT_H"),("2015-16","I","COT_I"),("2017-18","J","COT_J"),("2021-23","L","COT_L")]

def load(suf,cotf):
    demo=pd.read_sas(fetch(f"DEMO_{suf}",suf),format='xport')[['SEQN','RIDAGEYR','WTMEC2YR','SDMVSTRA','SDMVPSU']]
    cot=pd.read_sas(fetch(cotf,suf),format='xport')
    keep=['SEQN','LBXCOT']+([c for c in ['WTPH2YR','URXNAL'] if c in cot.columns])
    df=demo.merge(cot[keep],on='SEQN',how='left')
    for stem in ['SMQ','SMQRTU']:
        q=pd.read_sas(fetch(f"{stem}_{suf}",suf),format='xport')
        df=df.merge(q,on='SEQN',how='left',suffixes=('','_q'))
    df['wt']=df['WTPH2YR'] if 'WTPH2YR' in df and df['WTPH2YR'].notna().any() else df['WTMEC2YR']
    # 2021: WTPH only for phlebotomy subsample; fallback where missing not used (cot missing there anyway)
    return df

def wprop(df,mask,y):
    """weighted % of y among mask, Taylor SE clustered strata/PSU"""
    d=df[mask & df['wt'].notna() & (df['wt']>0)].copy()
    if len(d)==0: return (np.nan,np.nan,0)
    d['y']=y[mask & df['wt'].notna() & (df['wt']>0)].astype(float)
    W=d['wt'].sum(); p=(d['wt']*d['y']).sum()/W
    d['lin']=d['wt']*(d['y']-p)/W
    var=0.0
    for _,g in d.groupby('SDMVSTRA'):
        psu=g.groupby('SDMVPSU')['lin'].sum()
        if len(psu)>1: var+=len(psu)/(len(psu)-1)*((psu-psu.mean())**2).sum()
    return (100*p,100*np.sqrt(var),len(d))

def wmed(df,mask,col='LBXCOT'):
    d=df[mask].dropna(subset=[col]); d=d.sort_values(col)
    cw=np.cumsum(d['wt']); return d[col].iloc[np.searchsorted(cw,0.5*cw.iloc[-1])] if len(d) else np.nan

rows=[]
for label,suf,cotf in cycles:
    df=load(suf,cotf)
    ad=(df.RIDAGEYR>=18)&df.LBXCOT.notna()
    cig_cur=(df.SMQ020==1)&df.SMQ040.isin([1,2])
    never=(df.SMQ020==2); former=(df.SMQ020==1)&(df.SMQ040==3)
    nonsmoke=never|former
    ecig_rtu=(df.get('SMQ690H',pd.Series(np.nan,index=df.index))==8)|(df.get('SMQ846',pd.Series(np.nan,index=df.index))==1)
    _s905=df.get('SMQ905',pd.Series(np.nan,index=df.index)); ecig_now=(_s905>=1)&(_s905<=30)  # past-30d e-cig days>=1
    ecig_any=ecig_rtu|ecig_now
    cig5=df.get('SMQ690A',pd.Series(np.nan,index=df.index))==1
    smokeless=df.get('SMQ851',pd.Series(np.nan,index=df.index))==1
    nrt=df.get('SMQ863',pd.Series(np.nan,index=df.index))==1
    any5=df.get('SMDANY',pd.Series(np.nan,index=df.index))==1
    none5=df.get('SMDANY',pd.Series(np.nan,index=df.index))==2
    # corrected no-nicotine-5d: SMDANY no AND not current e-cig (household) ; 2021 SMDANY already? check: based SMQ681/851/863 only, so add SMQ846
    none_corr=none5 & ~ecig_any
    ecig_only=ecig_any & ~cig_cur & ~cig5
    r={'cycle':label,'n_adult_cot':int(ad.sum())}
    for nm,mask in [('cig_cur',cig_cur),('never',never),('former',former),('nonsmoke',nonsmoke),
                    ('none5_SMDANY',none5),('none_corr',none_corr),('ecig_only',ecig_only),
                    ('ecig_any',ecig_any),('any5',any5)]:
        m=ad&mask
        r[nm+'_n']=int(m.sum())
        r[nm+'_prev']=round(wprop(df,ad,mask)[0],2) if m.sum() else np.nan
        for thr in [3.08,10]:
            p,se,n=wprop(df,m,df.LBXCOT>=thr)
            r[f'{nm}_cot{thr}']=round(p,2); r[f'{nm}_cot{thr}_se']=round(se,2)
        r[nm+'_medcot']=round(wmed(df,m),2) if m.sum()>20 else np.nan
    # composition of cot>=thr
    for thr in [3.08,10]:
        hi=ad&(df.LBXCOT>=thr)
        r[f'hi{thr}_prev']=round(wprop(df,ad,df.LBXCOT>=thr)[0],2)
        for nm,mask in [('cig_cur',cig_cur),('ecig_only',ecig_only),('nonsmoke',nonsmoke),
                        ('none5',none5),('none_corr',none_corr),('never',never)]:
            r[f'hi{thr}_share_{nm}']=round(wprop(df,hi,mask)[0],2)
    # e-cig capture: among ecig_now, % SMDANY=1 / SMQ681=1 / ecig_rtu
    if ecig_now.sum()>0:
        m=ad&ecig_now
        r['ecignow_SMDANY1']=round(wprop(df,m,any5)[0],2)
        r['ecignow_SMQ681_1']=round(wprop(df,m,df.SMQ681==1)[0],2)
        r['ecignow_rtu_capture']=round(wprop(df,m,ecig_rtu)[0],2)
        r['ecignow_noncig_SMDANY1']=round(wprop(df,m&~cig_cur,any5)[0],2)
        r['ecignow_noncig_n']=int((m&~cig_cur).sum())
    if 'URXNAL' in df:
        # NNAL ng/mL? values check quantiles; tobacco-specific: among cot>=10 & nonsmoke, NNAL median vs cig_cur
        for nm,mask in [('cig_cur',cig_cur),('nonsmoke_hi10',nonsmoke&(df.LBXCOT>=10))]:
            mm=ad&mask&df.URXNAL.notna()
            r[nm+'_NNAL_med']=float(np.median(df.loc[mm,'URXNAL'])) if mm.sum() else np.nan
            r[nm+'_NNAL_n']=int(mm.sum())
    r['hi10_share_unclassified']=round(100-r['hi10_share_cig_cur']-r['hi10_share_nonsmoke'],2)
    for lo,hi in [(18,29),(30,49),(50,200)]:
        m=ad&nonsmoke&(df.RIDAGEYR>=lo)&(df.RIDAGEYR<=hi)
        r[f'nonsmoke_cot10_age{lo}_{hi}']=round(wprop(df,m,df.LBXCOT>=10)[0],2) if m.sum() else np.nan
    if 'SMQ905' in df:
        freq=ad&nonsmoke&(df.SMQ905>=20)&(df.SMQ905<=30)
        r['smdany_capture_freqvape_nonsmoke']=round(wprop(df,freq,any5)[0],2) if freq.sum() else np.nan
        r['smdany_capture_freqvape_nonsmoke_n']=int(freq.sum())
    old=(df.get('SMQ681',pd.Series(np.nan,index=df.index))==1)|(df.get('SMQ851',pd.Series(np.nan,index=df.index))==1)|(df.get('SMQ863',pd.Series(np.nan,index=df.index))==1)
    valid=ad&df.get('SMDANY',pd.Series(np.nan,index=df.index)).isin([1,2])
    r['smdany_oldrule_agree_pct']=round(100*(old[valid]==(df.loc[valid,'SMDANY']==1)).mean(),2) if valid.sum() else np.nan
    new=old|(df.get('SMQ846',pd.Series(np.nan,index=df.index))==1)
    r['smdany_newrule_agree_pct']=round(100*(new[valid]==(df.loc[valid,'SMDANY']==1)).mean(),2) if valid.sum() else np.nan
    rows.append(r)
    print(label,"done n=",r['n_adult_cot'])
out=pd.DataFrame(rows)
pd.set_option('display.width',250); pd.set_option('display.max_columns',100)
print(out.T.to_string())
out.to_csv(pathlib.Path(__file__).resolve().parent.parent/"results"/"results.csv",index=False)
assert abs(out.loc[out.cycle=="2007-08","hi10_share_cig_cur"].iloc[0]-75.5)<0.1
assert abs(out.loc[out.cycle=="2021-23","hi10_share_cig_cur"].iloc[0]-57.1)<0.1
print("MATCH headlines 75.5 -> 57.1")
