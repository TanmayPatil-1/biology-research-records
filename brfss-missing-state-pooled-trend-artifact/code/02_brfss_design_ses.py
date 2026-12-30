#!/usr/bin/env python3
"""Taylor-linearized design SEs (_STSTR/_PSU/_LLCPWT) for 2024->2025 naive trend,
balanced trend, and artifact=(p25all-p25bal)-(p24all-p24bal). Years independent.
Pass1 prevalences from results/episodes csv; pass2 PSU totals of linearized vars."""
import pandas as pd, numpy as np, os, glob, json
HERE=os.path.dirname(os.path.abspath(__file__)); BASE=os.environ.get('BRFSS_SCRATCH',os.path.join(HERE,'..','scratch'))
OUT=os.path.join(HERE,'..','results')
import importlib.util
# reuse SPEC/indicators by exec of definitions only
src=open(os.path.join(HERE,'01_brfss_episodes.py')).read()
defs=src.split('# pass 1')[0]; exec(defs)
ep=pd.read_csv(os.path.join(OUT,'episodes_2021_2025.csv'))
r=ep[ep.episode=='2024->2025'].set_index('indicator')
# valid-weight denominators per (year,subset,indicator) recomputed in pass A
den={}
for year,drop in [(2024,[]),(2025,[])]:
    bal_drop={2024:[6,28,32],2025:[47]}[year]
    varmap=None
    for df in pd.read_sas(xpt(year),format='xport',chunksize=60000):
        if varmap is None:
            varmap={n:next((c for c in cs if c in df.columns),None) for n,(cs,_,_) in SPEC.items()}
            cols=list(dict.fromkeys(['_STATE','_LLCPWT','_STSTR','_PSU']+DIS+[c for c in varmap.values() if c]))
        df=df[cols]; st=df['_STATE'].values.astype(int); w=df['_LLCPWT'].values.astype(float)
        keep=st<=56; df,st,w=df[keep],st[keep],w[keep]
        inds=indicators(df,varmap)
        for name,y in inds.items():
            v=~np.isnan(y)
            for subset,mask in [('all',np.ones(len(df),bool)),('bal',~np.isin(st,bal_drop))]:
                den[(year,subset,name)]=den.get((year,subset,name),0.0)+float(w[mask&v].sum())
    # pass B: PSU totals
    psu={}; ntot=[0]
    names=list(SPEC)+['any_disability']
    varmap=None
    for df in pd.read_sas(xpt(year),format='xport',chunksize=60000):
        if varmap is None:
            varmap={n:next((c for c in cs if c in df.columns),None) for n,(cs,_,_) in SPEC.items()}
            cols=list(dict.fromkeys(['_STATE','_LLCPWT','_STSTR','_PSU']+DIS+[c for c in varmap.values() if c]))
        df=df[cols]; st=df['_STATE'].values.astype(int); w=df['_LLCPWT'].values.astype(float)
        keep=st<=56; df,st,w=df[keep],st[keep],w[keep]
        strata=df['_STSTR'].values; psus=df['_PSU'].values
        inds=indicators(df,varmap); balm=~np.isin(st,bal_drop)
        U=np.zeros((len(df),len(names),3))
        for j,name in enumerate(names):
            y=inds[name]; v=~np.isnan(y)
            p_all=r.loc[name,'p_y0_all' if year==2024 else 'p_y1_all']/100
            p_bal=r.loc[name,'p_y0_bal' if year==2024 else 'p_y1_bal']/100
            u_all=np.where(v,w*(np.nan_to_num(y)-p_all)/den[(year,'all',name)],0.0)
            u_bal=np.where(v&balm,w*(np.nan_to_num(y)-p_bal)/den[(year,'bal',name)],0.0)
            U[:,j,0]=u_all; U[:,j,1]=u_bal; U[:,j,2]=u_all-u_bal
        key=strata.astype(np.int64)*100000000000+psus.astype(np.int64)
        uk,inv=np.unique(key,return_inverse=True)
        agg=np.zeros((len(uk),len(names)*3))
        Uf=U.reshape(len(df),-1)
        for c in range(Uf.shape[1]): agg[:,c]=np.bincount(inv,weights=Uf[:,c],minlength=len(uk))
        for i,k in enumerate(uk):
            a=psu.get(k)
            if a is None: psu[k]=agg[i].copy()
            else: a+=agg[i]
        ntot[0]+=len(df)
    var=np.zeros((len(names),3)); sing=0; byh={}
    for k,a in psu.items(): byh.setdefault(k//100000000000,[]).append(a.reshape(len(names),3))
    for h,arrs in byh.items():
        A=np.array(arrs)
        if len(A)<2: sing+=1; continue
        var+=len(A)/(len(A)-1)*((A-A.mean(0))**2).sum(0)
    print(year,'records',ntot[0],'PSUs',len(psu),'strata',len(byh),'singleton strata',sing,flush=True)
    if year==2024: var24=var
    else: var25=var
names=list(SPEC)+['any_disability']
rows=[]
for j,name in enumerate(names):
    se=np.sqrt(var24[j]+var25[j])*100  # pp
    rows.append(dict(indicator=name,naive_trend=r.loc[name,'naive_trend'],se_naive=se[0],
        balanced_trend=r.loc[name,'balanced_trend'],se_balanced=se[1],
        trend_artifact=r.loc[name,'trend_artifact'],se_artifact=se[2],
        z_artifact=r.loc[name,'trend_artifact']/se[2]))
out=pd.DataFrame(rows).sort_values('trend_artifact',key=abs,ascending=False)
out.to_csv(os.path.join(OUT,'design_ses_2024_2025.csv'),index=False)
print(out.round(3).to_string(index=False))
print('median |art|/SE',float((out.trend_artifact.abs()/out.se_artifact).median()),
      'n |z|>=2',int((out.z_artifact.abs()>=2).sum()),'median se_art',float(out.se_artifact.median()))
