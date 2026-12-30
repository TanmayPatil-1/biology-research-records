"""NHANES OGTT second-draw timing. Downloads public CDC XPTs to scratch dir (argv1), writes aggregates to results/."""
import os, sys, urllib.request
import numpy as np, pandas as pd
import tempfile
SCRATCH=sys.argv[1] if len(sys.argv)>1 else tempfile.mkdtemp(prefix="ogtt-scratch-"); os.makedirs(SCRATCH,exist_ok=True)
OUT=os.path.join(os.path.dirname(__file__),"..","results"); os.makedirs(OUT,exist_ok=True)
CYC=[(2007,'E'),(2009,'F'),(2011,'G'),(2013,'H'),(2015,'I')]
def get(name,yr):
    p=os.path.join(SCRATCH,name)
    if not os.path.exists(p):
        urllib.request.urlretrieve(f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{yr}/DataFiles/{name}",p)
    return pd.read_sas(p)
def ratio(df,y,dom):
    w=df.wt.values; yy=np.where(dom,y,0.); dd=dom.astype(float); R=(w*yy).sum()/(w*dd).sum()
    d=df.copy(); d['lin']=w*(yy-R*dd)/(w*dd).sum(); var=0.
    for _,g in d.groupby('stra'):
        ps=g.groupby('psu')['lin'].sum().values; n=len(ps)
        if n>1: var+=n/(n-1)*((ps-ps.mean())**2).sum()
    return R,float(np.sqrt(var))
def wls(df,y,X):
    w=df.wt.values; A=X.T@(X*w[:,None]); b=np.linalg.solve(A,X.T@(w*y)); resid=y-X@b
    sdf=pd.DataFrame(X*(w*resid)[:,None]); sdf['stra']=df.stra.values; sdf['psu']=df.psu.values
    meat=np.zeros((X.shape[1],X.shape[1]))
    for _,g in sdf.groupby('stra'):
        ps=g.groupby('psu').sum().drop(columns=['stra']).values; n=len(ps)
        if n>1:
            c=ps-ps.mean(0); meat+=n/(n-1)*(c.T@c)
    V=np.linalg.inv(A)@meat@np.linalg.inv(A); return b,np.sqrt(np.diag(V))
rows=[]
for yr,s in CYC:
    og=get(f"OGTT_{s}.xpt",yr); de=get(f"DEMO_{s}.xpt",yr)[['SEQN','RIDAGEYR','RIAGENDR','SDMVSTRA','SDMVPSU']]
    gl=get(f"GLU_{s}.xpt",yr)[['SEQN','LBXGLU']]; bm=get(f"BMX_{s}.xpt",yr)[['SEQN','BMXBMI']]
    d=og.merge(de,on='SEQN').merge(gl,on='SEQN',how='left').merge(bm,on='SEQN',how='left')
    d['cyc']=yr; d['stra']=yr*1000+d.SDMVSTRA; d['psu']=d.SDMVPSU; d['wt']=d.WTSOG2YR/5; rows.append(d)
df=pd.concat(rows)
a=df[(df.RIDAGEYR>=20)&df.LBXGLT.notna()&df.GTDDR2MN.notna()].copy()
r=a.dropna(subset=['LBXGLU','BMXBMI']).copy(); r['min10']=(r.GTDDR2MN-120)/10
def design(d,fe=True,psu_fe=False):
    Xd=d[['min10','LBXGLU','RIDAGEYR','RIAGENDR','BMXBMI']].copy()
    if fe and not psu_fe:  # strata nested in cycle; cycle FE + strata FE is collinear/singular
        for c in [2009,2011,2013,2015]: Xd[f'c{c}']=(d.cyc==c).astype(float)
    if psu_fe:
        for k in sorted(d.stra.unique())[1:]: Xd[f's{int(k)}']=(d.stra==k).astype(float)
    return np.column_stack([np.ones(len(d)),Xd.values])
res=[]
# timing distribution
for lab,cond in [('mean_minutes',None),('pct_lt105',a.GTDDR2MN<105),('pct_105_114',(a.GTDDR2MN>=105)&(a.GTDDR2MN<=114)),
                 ('pct_115_125',(a.GTDDR2MN>=115)&(a.GTDDR2MN<=125)),('pct_gt125',a.GTDDR2MN>125),('pct_lt120',a.GTDDR2MN<120)]:
    if cond is None: R,se=ratio(a,a.GTDDR2MN.values,np.ones(len(a),bool)); res.append([lab,len(a),R,se])
    else: R,se=ratio(a,cond.astype(float).values,np.ones(len(a),bool)); res.append([lab,len(a),100*R,100*se])
# slopes
X=design(r); b,se=wls(r,r.LBXGLT.values,X); slope=b[1]
res.append(['slope_mgdl_per10min_adj_cycleFE',len(r),b[1],se[1]])
b2,se2=wls(r,np.log(r.LBXGLT.values),X); res.append(['slope_log_pct_per10min',len(r),100*b2[1],100*se2[1]])
bf,sef=wls(r,r.LBXGLU.values,np.column_stack([np.ones(len(r)),r[['min10','RIDAGEYR','RIAGENDR','BMXBMI']].values]+[(r.cyc==c).astype(float).values for c in [2009,2011,2013,2015]]))
res.append(['falsification_fasting_glucose_slope_per10min',len(r),bf[1],sef[1]])
for thr in [140,200]:
    bl,sel=wls(r,(r.LBXGLT>=thr).astype(float).values,X); res.append([f'lpm_pp_per10min_ge{thr}',len(r),100*bl[1],100*sel[1]])
# outlier-trimmed slope
rt=r[(r.GTDDR2MN>=95)&(r.GTDDR2MN<=135)]; bt,set_=wls(rt,rt.LBXGLT.values,design(rt)); res.append(['slope_trim95_135',len(rt),bt[1],set_[1]])
# strata FE slope (within sampling strata, not sites)
bp,sep=wls(r,r.LBXGLT.values,design(r,psu_fe=True)); res.append(['slope_strataFE',len(r),bp[1],sep[1]])
# standardize to 120
r['glt120']=r.LBXGLT-slope*r.min10
for thr in [140,200]:
    for lab,col in [('obs','LBXGLT'),('std120','glt120')]:
        R,s=ratio(r,(r[col]>=thr).astype(float).values,np.ones(len(r),bool)); res.append([f'prev_ge{thr}_{lab}',len(r),100*R,100*s])
    flip=((r.LBXGLT>=thr)!=(r.glt120>=thr)); R,s=ratio(r,flip.astype(float).values,np.ones(len(r),bool))
    res.append([f'flip_ge{thr}',len(r),100*R,100*s])
out=pd.DataFrame(res,columns=['measure','n','estimate','se']); out.to_csv(os.path.join(OUT,'headline.csv'),index=False)
print(out.round(3).to_string(index=False))
# cycle table
ct=[]
for cyc,g in r.groupby('cyc'):
    row={'cycle':f"{cyc}-{cyc+1}",'n':len(g),'mean_minutes':g.GTDDR2MN.mean(),'pct_lt105':100*(g.GTDDR2MN<105).mean()}
    for thr in [140,200]:
        for lab,col in [('obs','LBXGLT'),('std120','glt120')]:
            R,s=ratio(g,(g[col]>=thr).astype(float).values,np.ones(len(g),bool)); row[f'ge{thr}_{lab}']=100*R; row[f'ge{thr}_{lab}_se']=100*s
    ct.append(row)
pd.DataFrame(ct).to_csv(os.path.join(OUT,'by_cycle.csv'),index=False); print(pd.DataFrame(ct).round(2).to_string(index=False))
# bins table
a['bin']=pd.cut(a.GTDDR2MN,[0,110,115,120,125,130,1000],labels=['<=110','111-115','116-120','121-125','126-130','>130'])
bt=[]
for bn in a['bin'].cat.categories:
    dom=(a['bin']==bn).values; row={'bin':bn,'n':int(dom.sum())}
    for lab,y in [('ge140',(a.LBXGLT>=140).astype(float).values),('ge200',(a.LBXGLT>=200).astype(float).values),('mean_glt',a.LBXGLT.values)]:
        R,s=ratio(a,y,dom); row[lab]=100*R if lab!='mean_glt' else R; row[lab+'_se']=100*s if lab!='mean_glt' else s
    bt.append(row)
pd.DataFrame(bt).to_csv(os.path.join(OUT,'by_timing_bin.csv'),index=False); print(pd.DataFrame(bt).round(2).to_string(index=False))
# headline assert
h=dict(zip(out.measure,out.estimate)); hse=dict(zip(out.measure,out.se))
assert abs(hse['slope_strataFE']-0.556)<0.01,('slope_strataFE_se',hse['slope_strataFE'])
for k,want in [('mean_minutes',111.38),('pct_lt120',88.49),('slope_mgdl_per10min_adj_cycleFE',-3.30),('slope_strataFE',-3.40),('prev_ge140_obs',20.57),('prev_ge140_std120',18.96),('prev_ge200_std120',4.85)]:
    assert abs(h[k]-want)<0.05,(k,h[k],want)
print('HEADLINE_MATCH')
