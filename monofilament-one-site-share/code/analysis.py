import pandas as pd, numpy as np, json, os, itertools, math
DATA=os.environ.get('DATA_DIR','scratch/data'); OUT=os.environ.get('OUT_DIR','results'); os.makedirs(OUT,exist_ok=True)
cycles=[('1999-2000','','LAB10'),('2001-2002','_B','L10_B'),('2003-2004','_C','L10_C')]
frames=[]
for i,(label,suf,lab) in enumerate(cycles):
    demo=pd.read_sas(f'{DATA}/DEMO{suf}.xpt',format='xport')[['SEQN','RIAGENDR','RIDAGEYR','RIDRETH1','WTMEC2YR','SDMVPSU','SDMVSTRA','RIDSTATR']]
    lex=pd.read_sas(f'{DATA}/LEXPN{suf}.xpt',format='xport')
    diq=pd.read_sas(f'{DATA}/DIQ{suf}.xpt',format='xport')[['SEQN','DIQ010','DIQ090','DIQ100','DIQ110','DIQ120','DIQ130']]
    gh=pd.read_sas(f'{DATA}/{lab}.xpt',format='xport')[['SEQN','LBXGH']]
    d=demo.merge(lex,on='SEQN',how='left').merge(diq,on='SEQN',how='left').merge(gh,on='SEQN',how='left')
    d['cycle']=label; d['cyc']=i; frames.append(d)
m=pd.concat(frames,ignore_index=True)
for c in ['LEALPN','LEARPN']: m[c]=m[c].round()
m=m[(m.RIDAGEYR>=40)&(m.RIDSTATR==2)].copy()  # MEC-examined eligible; WTMEC2YR>0 admits interview-only denormal-zero weights
m['w']=m.WTMEC2YR/3; m['stra']=m.cyc*1000+m.SDMVSTRA; m['psu']=m.SDMVPSU
m['Lvalid']=m.LEALPN.isin([0,1,2,3]); m['Rvalid']=m.LEARPN.isin([0,1,2,3])
m['bothvalid']=m.Lvalid&m.Rvalid; m['anyvalid']=m.Lvalid|m.Rvalid
m['sites']=np.where(m.bothvalid,m.LEALPN+m.LEARPN,np.nan)
m['sites_obs']=m[['LEALPN','LEARPN']].where(m[['LEALPN','LEARPN']].isin([0,1,2,3])).sum(axis=1,min_count=1)
m['agegrp']=pd.cut(m.RIDAGEYR,[39,59,74,200],labels=['40-59','60-74','75+'])
m['male']=(m.RIAGENDR==1).astype(float)
# diabetes: diagnosed or A1c>=6.5; no-diabetes requires DIQ010 in 2,3 and (A1c<6.5 or missing? require A1c for primary assoc; prevalence by diabetes uses known)
m['diagnosed']=np.where(m.DIQ010==1,1,np.where(m.DIQ010.isin([2,3]),0,np.nan))
m['diabetes']=np.where((m.diagnosed==1)|(m.LBXGH>=6.5),1,np.where((m.diagnosed==0)&(m.LBXGH<6.5),0,np.nan))
m['glycat']=np.where(m.diagnosed==1,'diagnosed',np.where(m.LBXGH>=6.5,'undiagnosed',np.where(m.LBXGH>=5.7,'prediabetes',np.where(m.LBXGH<5.7,'normoglycemia','unknown'))))
# Taylor domain ratio
def ratio(df,num,den):
    d=df.copy(); d['_n']=num.astype(float); d['_d']=den.astype(float)
    d=d[d._d.notna()&d._n.notna()]
    Wd=(d.w*d._d).sum(); est=(d.w*d._n).sum()/Wd
    d['_u']=d.w*(d._n-est*d._d)/Wd
    meat=0
    for s,g in d.groupby('stra'):
        ps=g.groupby('psu')['_u'].sum().values
        if len(ps)>1: meat+=len(ps)/(len(ps)-1)*((ps-ps.mean())**2).sum()
    return est,math.sqrt(meat),int(d._d.sum()) if set(d._d.unique())<= {0.,1.} else len(d)
def pct(df,mask,denmask):
    e,se,n=ratio(df,mask&denmask,denmask); return dict(pct=100*e,se=100*se,n=n)
rows=[]
def add(group,label,df):
    bv=df.bothvalid
    r=dict(group=group,label=label,n_eligible=len(df),n_bothvalid=int(bv.sum()))
    for k in [1,2,3]:
        p=pct(df,df.sites>=k,bv); r[f'ge{k}_pct']=p['pct']; r[f'ge{k}_se']=p['se']
    p=pct(df,df.sites==1,bv); r['exact1_pop_pct']=p['pct']; r['exact1_pop_se']=p['se']
    # exactly1 share among positives: num exact1 den ge1
    e,se,n=ratio(df,(df.sites==1).astype(float),(df.sites>=1).astype(float)); r['exact1_share_pos_pct']=100*e; r['exact1_share_pos_se']=100*se; r['n_pos']=n
    r['ratio_ge1_ge2']=r['ge1_pct']/r['ge2_pct'] if r['ge2_pct'] else np.nan
    r['diff_pp']=r['ge1_pct']-r['ge2_pct']
    # site count distribution
    for s in range(7):
        p=pct(df,df.sites==s,bv); r[f'sites{s}_pct']=p['pct']; r[f'sites{s}_se']=p['se']
    rows.append(r); return r
add('pooled','1999-2004 pooled',m)
for lab in m.cycle.unique(): add('cycle',lab,m[m.cycle==lab])
for lab in ['40-59','60-74','75+']: add('age',lab,m[m.agegrp==lab])
for lab,val in [('male',1),('female',2)]: add('sex',lab,m[m.RIAGENDR==val])
for lab,val in [('diabetes (diag or A1c>=6.5)',1),('no diabetes',0)]: add('diabetes',lab,m[m.diabetes==val])
for lab in ['diagnosed','undiagnosed','prediabetes','normoglycemia']: add('glycat',lab,m[m.glycat==lab])
for lab in ['40-59','60-74','75+']:
    for dlab,val in [('diabetes',1),('no diabetes',0)]: add('age_x_diabetes',f'{lab} {dlab}',m[(m.agegrp==lab)&(m.diabetes==val)])
res=pd.DataFrame(rows); res.to_csv(f'{OUT}/prevalence.csv',index=False)
print(res[['group','label','n_bothvalid','ge1_pct','ge1_se','ge2_pct','ge2_se','ge3_pct','exact1_share_pos_pct','exact1_share_pos_se','ratio_ge1_ge2','diff_pp']].round(2).to_string(index=False))
# flow / missingness
flow=[]
for lab,df in [('pooled',m)]+[(c,m[m.cycle==c]) for c in m.cycle.unique()]:
    r=dict(label=lab,n_eligible_mec40=len(df))
    for name,mask in [('bothvalid',df.bothvalid),('onefoot_only',df.anyvalid&~df.bothvalid),('no_valid_foot',~df.anyvalid),('L_minus1',df.LEALPN==-1),('R_minus1',df.LEARPN==-1),('L_missing',df.LEALPN.isna()),('R_missing',df.LEARPN.isna())]:
        r[name+'_n']=int(mask.sum()); p=pct(df,mask,pd.Series(True,index=df.index)); r[name+'_pct']=p['pct']; r[name+'_se']=p['se']
    flow.append(r)
flow=pd.DataFrame(flow); flow.to_csv(f'{OUT}/flow_missingness.csv',index=False); print('\nFLOW\n',flow.round(2).to_string(index=False))
# missingness differentials pooled: bothvalid rate by subgroup
miss=[]
for group,series in [('age',m.agegrp),('sex',np.where(m.RIAGENDR==1,'male','female')),('diabetes',m.diabetes),('cycle',m.cycle)]:
    mm=m.copy(); mm['_g']=series
    for lab,df in mm.groupby('_g',dropna=True):
        p=pct(df,df.bothvalid,pd.Series(True,index=df.index)); miss.append(dict(group=group,label=str(lab),n=len(df),bothvalid_pct=p['pct'],se=p['se']))
miss=pd.DataFrame(miss); miss.to_csv(f'{OUT}/missingness_by_subgroup.csv',index=False); print('\nMISS\n',miss.round(2).to_string(index=False))
# partial-info definitions
part={}
bv=m.bothvalid
# A bothvalid primary; B positive if any observed foot>=1, negative if both 0, else indeterminate (one foot 0 other invalid)
posB=(m.LEALPN>=1)|(m.LEARPN>=1); negB=(m.LEALPN==0)&(m.LEARPN==0)
e,se,n=ratio(m,posB.astype(float),(posB|negB).astype(float)); part['partial_ge1']=(100*e,100*se,n,int(posB.sum()),int(negB.sum()))
posB2=(m.sites_obs>=2); negB2=bv&(m.sites<2)  # indeterminate if obs<2 and a foot invalid
e,se,n=ratio(m,posB2.astype(float),(posB2|negB2).astype(float)); part['partial_ge2']=(100*e,100*se,n,int(posB2.sum()),int(negB2.sum()))
# C anyvalid denominator, obs sites (undercounts)
for k in [1,2]:
    p=pct(m,m.sites_obs>=k,m.anyvalid); part[f'anyvalid_ge{k}']=(p['pct'],p['se'],p['n'])
e,se,n=ratio(m,(m.sites_obs==1).astype(float),(m.sites_obs>=1).astype(float)); part['anyvalid_exact1_share']=(100*e,100*se,n)
# D missing coded negative (one published variant): denominator all eligible, pos bothvalid ge1
for k in [1,2]:
    p=pct(m,bv&(m.sites>=k),pd.Series(True,index=m.index)); part[f'missing_as_negative_ge{k}']=(p['pct'],p['se'],p['n'])
# bounds all eligible
for k in [1,2]:
    lo=pct(m,bv&(m.sites>=k),pd.Series(True,index=m.index))['pct']
    hi=pct(m,(bv&(m.sites>=k))|(~bv),pd.Series(True,index=m.index))['pct']
    part[f'bounds_ge{k}_all_eligible']=(lo,hi)
print('\nPARTIAL',json.dumps(part,indent=1,default=float)); json.dump(part,open(f'{OUT}/partial_definitions.json','w'),indent=1,default=float)
# GLM Taylor: logistic and log-Poisson
def glm(df,y,X,family='logit'):
    d=df.dropna(subset=[y]+X).copy(); Xv=np.column_stack([np.ones(len(d))]+[d[c].astype(float).values for c in X]); yv=d[y].astype(float).values; wv=d.w.values
    beta=np.zeros(Xv.shape[1]); beta[0]=np.log(max(yv.mean(),.01)/(1-yv.mean())) if family=='logit' else np.log(max(yv.mean(),.01))
    for it in range(100):
        eta=Xv@beta
        if family=='logit': mu=1/(1+np.exp(-eta)); dmu=mu*(1-mu)
        else: mu=np.exp(np.clip(eta,-20,5)); dmu=mu
        g=Xv.T@(wv*(yv-mu)); H=(Xv.T*(wv*dmu))@Xv
        step=np.linalg.solve(H,g); beta+=step
        if np.max(np.abs(step))<1e-10: break
    eta=Xv@beta; mu=1/(1+np.exp(-eta)) if family=='logit' else np.exp(np.clip(eta,-20,5)); dmu=mu*(1-mu) if family=='logit' else mu
    scores=Xv*(wv*(yv-mu))[:,None]; bread=np.linalg.inv((Xv.T*(wv*dmu))@Xv); meat=np.zeros((len(beta),len(beta)))
    d['_i']=range(len(d))
    for s,g in d.groupby('stra'):
        ps=np.array([scores[gg['_i'].values].sum(0) for _,gg in g.groupby('psu')])
        if len(ps)>1:
            c=ps-ps.mean(0); meat+=len(ps)/(len(ps)-1)*(c.T@c)
    V=bread@meat@bread; return beta,np.sqrt(np.diag(V)),len(d)
assoc=[]
base=m[m.bothvalid].copy(); base['age_c']=(base.RIDAGEYR-60)/10; base['age_c2']=base.age_c**2
for c in [2,3,4,5]: base[f'race{c}']=(base.RIDRETH1==c).astype(float)
for k in [1,2,3]:
    base['y']=(base.sites>=k).astype(float)
    for adj,X in [('crude',['diabetes']),('age_sex_race',['diabetes','age_c','age_c2','male','race2','race3','race4','race5'])]:
        for fam in ['logit','poisson']:
            b,se,n=glm(base,'y',X,fam); assoc.append(dict(outcome=f'ge{k}',adj=adj,model='OR' if fam=='logit' else 'PR',est=math.exp(b[1]),lo=math.exp(b[1]-1.96*se[1]),hi=math.exp(b[1]+1.96*se[1]),se_log=se[1],n=n))
# exact1 vs 0 and ge2 vs 0 (subset)
for name,mask in [('exact1_vs_0',base.sites.isin([0,1])),('ge2_vs_0',base.sites.isin([0])|(base.sites>=2)),('exact1_vs_ge2_among_pos',base.sites>=1)]:
    sub=base[mask].copy(); sub['y']=((sub.sites==1) if 'exact1' in name else (sub.sites>=2)).astype(float)
    for adj,X in [('crude',['diabetes']),('age_sex_race',['diabetes','age_c','age_c2','male','race2','race3','race4','race5'])]:
        b,se,n=glm(sub,'y',X,'logit'); assoc.append(dict(outcome=name,adj=adj,model='OR',est=math.exp(b[1]),lo=math.exp(b[1]-1.96*se[1]),hi=math.exp(b[1]+1.96*se[1]),se_log=se[1],n=n))
# diagnosed only exposure sensitivity
base['diabetes']=base['diagnosed']
for k in [1,2]:
    base['y']=(base.sites>=k).astype(float)
    b,se,n=glm(base,'y',['diabetes','age_c','age_c2','male','race2','race3','race4','race5'],'poisson')
    assoc.append(dict(outcome=f'ge{k}_diagnosed_only',adj='age_sex_race',model='PR',est=math.exp(b[1]),lo=math.exp(b[1]-1.96*se[1]),hi=math.exp(b[1]+1.96*se[1]),se_log=se[1],n=n))
assoc=pd.DataFrame(assoc); assoc.to_csv(f'{OUT}/diabetes_association.csv',index=False); print('\nASSOC\n',assoc.round(3).to_string(index=False))
# site-level: reconstruct insensate per site from trials: codes 1 correct,2 incorrect,3 unable,8 CNO
site_vars={'L_M1':['LEXLMH11','LEXLMH12','LEXLMH13'],'L_HAL':['LEXLHAL1','LEXLHAL2','LEXLHAL3'],'L_M5':['LEXLMH51','LEXLMH52','LEXLMH53'],
'R_M1':['LEXRMH11','LEXRMH12','LEXRMH13'],'R_HAL':['LEXRHAL1','LEXRHAL2','LEXRHAL3'],'R_M5':['LEXRMH51','LEXRMH52','LEXRMH53']}
def site_status(df,cols):
    v=df[cols].values; out=np.full(len(df),np.nan)
    for i,row in enumerate(v):
        bad=sum(x in (2,3) for x in row); good=sum(x==1 for x in row)
        if bad>=2: out[i]=1
        elif good>=1 and (row[0]==1 or good>=2): out[i]=0
        elif good>=2: out[i]=0
    return out
site_rows=[]
for name,cols in site_vars.items():
    m[name]=site_status(m,cols)
    valid=m[name].notna(); p=pct(m,m[name]==1,valid)
    retest=m[cols[1]].notna(); p2=pct(m,retest,m[cols[0]].isin([1,2,3]))
    site_rows.append(dict(site=name,n_valid=int(valid.sum()),insensate_pct=p['pct'],se=p['se'],retest_pct=p2['pct'],retest_se=p2['se']))
sites_df=pd.DataFrame(site_rows); sites_df.to_csv(f'{OUT}/site_level.csv',index=False); print('\nSITES\n',sites_df.round(2).to_string(index=False))
# exactly1 location + bilateral among ge2, unilateral
bv_df=m[m.bothvalid].copy()
loc={}
for name in site_vars:
    e,se,n=ratio(bv_df,((bv_df[name]==1)&(bv_df.sites==1)).astype(float),(bv_df.sites==1).astype(float)); loc[name]=(100*e,100*se)
bilat=((bv_df.LEALPN>=1)&(bv_df.LEARPN>=1)); unilat=((bv_df.LEALPN>=1)^(bv_df.LEARPN>=1))
extra={}
for nm,mask,den in [('bilateral_among_ge1',bilat,bv_df.sites>=1),('unilateral_among_ge1',unilat,bv_df.sites>=1),('bilateral_among_ge2',bilat,bv_df.sites>=2),('both_feet_ge1_pop',bilat,bv_df.sites>=0)]:
    e,se,n=ratio(bv_df,mask.astype(float),den.astype(float)); extra[nm]=(100*e,100*se,n)
extra['exact1_location_share']=loc
print('\nEXTRA',json.dumps(extra,indent=1,default=float)); json.dump(extra,open(f'{OUT}/extra.json','w'),indent=1,default=float)
# validation vs published: pooled ge1 overall/diabetes (Hicks 13.5, 27.2/11.6 with their exclusions)
print('done')
