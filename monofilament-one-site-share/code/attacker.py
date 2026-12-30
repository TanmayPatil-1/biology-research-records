# Sensitivity / falsification checks. Reuses analysis.py machinery by exec of its top part.
# Writes attacker_checks.csv to OUT_DIR (default results/) in addition to printing.
import pandas as pd, numpy as np, json, math, os
exec(open('code/analysis.py').read().split("# GLM Taylor")[0].split("res=pd.DataFrame")[0])
# m, ratio, pct available; rows built
bv=m[m.bothvalid].copy()
# age-standardised cycle prevalence (std = pooled bothvalid agegrp weighted shares)
std={}
for g in ['40-59','60-74','75+']:
    std[g]=(bv[bv.agegrp==g].w.sum())/bv.w.sum()
print('STD weights',std)
for cyc in bv.cycle.unique():
    for k in [1,2]:
        est=0; var=0
        for g in std:
            df=bv[(bv.cycle==cyc)&(bv.agegrp==g)]; p=pct(df,df.sites>=k,pd.Series(True,index=df.index))
            est+=std[g]*p['pct']; var+=(std[g]*p['se'])**2  # approx indep age cells (conservative note)
        print(f'AGESTD {cyc} ge{k} {est:.2f} (approx SE {math.sqrt(var):.2f})')
# site rates by cycle + L-R
site_vars={'L_M1':['LEXLMH11','LEXLMH12','LEXLMH13'],'L_HAL':['LEXLHAL1','LEXLHAL2','LEXLHAL3'],'L_M5':['LEXLMH51','LEXLMH52','LEXLMH53'],
'R_M1':['LEXRMH11','LEXRMH12','LEXRMH13'],'R_HAL':['LEXRHAL1','LEXRHAL2','LEXRHAL3'],'R_M5':['LEXRMH51','LEXRMH52','LEXRMH53']}
def site_status(df,cols):
    v=df[cols].values; out=np.full(len(df),np.nan)
    bad=np.isin(v,[2,3]).sum(1); good=(v==1).sum(1)
    out[bad>=2]=1; out[(v[:,0]==1)|(good>=2)]=0; out[bad>=2]=1
    return out
for name,cols in site_vars.items(): m[name]=site_status(m,cols)
for cyc in m.cycle.unique():
    df=m[m.cycle==cyc]; line=[]
    for name in site_vars:
        p=pct(df,df[name]==1,df[name].notna()); line.append(f"{name} {p['pct']:.2f}({p['se']:.2f})")
    print('SITECYCLE',cyc,' '.join(line))
# L vs R any-insensate paired diff (bothvalid): mean diff Taylor via ratio with den=1
for cyc,df in [('pooled',bv)]+[(c,bv[bv.cycle==c]) for c in bv.cycle.unique()]:
    diff=((df.LEALPN>=1).astype(float)-(df.LEARPN>=1).astype(float))
    e,se,n=ratio(df,diff,pd.Series(1.0,index=df.index)); print(f'LminusR_any {cyc} {100*e:.2f}pp SE {100*se:.2f} n={n}')
    e,se,n=ratio(df,(df.LEALPN-df.LEARPN).astype(float),pd.Series(1.0,index=df.index)); print(f'LminusR_sites {cyc} {e:.3f} SE {se:.3f}')
bv=m[m.bothvalid].copy()
# exact1 location fixed
for name in site_vars:
    e,se,n=ratio(bv,((bv[name]==1)&(bv.sites==1)).astype(float),(bv.sites==1).astype(float)); print(f'EXACT1LOC {name} {100*e:.1f} ({100*se:.1f})')
# symptoms / ulcer by site count
bv['numb_feet']=np.where(bv.DIQ100==2,0,np.where((bv.DIQ100==1)&(bv.DIQ110.isin([2,3])),1,np.where((bv.DIQ100==1)&(bv.DIQ110==1),0,np.nan)))
bv['pain_feet']=np.where(bv.DIQ120==2,0,np.where((bv.DIQ120==1)&(bv.DIQ130.isin([2,3])),1,np.where((bv.DIQ120==1)&(bv.DIQ130==1),0,np.nan)))
bv['anysymp']=np.where((bv.numb_feet==1)|(bv.pain_feet==1),1,np.where((bv.numb_feet==0)&(bv.pain_feet==0),0,np.nan))
bv['ulcer']=np.where(bv.DIQ090==1,1,np.where(bv.DIQ090==2,0,np.nan))
for var in ['numb_feet','pain_feet','anysymp','ulcer']:
    for lab,mask in [('0',bv.sites==0),('1',bv.sites==1),('2',bv.sites==2),('3+',bv.sites>=3),('ge1',bv.sites>=1),('ge2',bv.sites>=2)]:
        df=bv[mask]; p=pct(df,df[var]==1,df[var].notna()); print(f'SYMP {var} sites={lab} {p["pct"]:.2f} ({p["se"]:.2f}) n={p["n"]}')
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

# Diabetes-category (Katon-style categories, non-identical sample/model) replication
base=bv.copy(); base['age_c']=(base.RIDAGEYR-60)/10; base['age_c2']=base.age_c**2; base['male']=(base.RIAGENDR==1).astype(float)
for c in [2,3,4,5]: base[f'race{c}']=(base.RIDRETH1==c).astype(float)
for cat in ['prediabetes','undiagnosed','diagnosed']: base[cat]=(base.glycat==cat).astype(float)
sub=base[base.glycat!='unknown'].copy()
for k in [1,2,3]:
    sub['y']=(sub.sites>=k).astype(float)
    for fam in ['poisson','logit']:
        b,se,n=glm(sub,'y',['prediabetes','undiagnosed','diagnosed','age_c','male','race2','race3','race4','race5'],fam)
        print(f'KATON ge{k} {fam} n={n} '+' '.join(f"{cat} {math.exp(b[i+1]):.3f} ({math.exp(b[i+1]-1.96*se[i+1]):.3f}-{math.exp(b[i+1]+1.96*se[i+1]):.3f})" for i,cat in enumerate(['prediabetes','undiagnosed','diagnosed'])))
# diabetes PR by cycle adj
base['diabetes_bin']=base['diabetes']
for cyc in base.cycle.unique():
    df=base[base.cycle==cyc].copy()
    for k in [1,2]:
        df['y']=(df.sites>=k).astype(float)
        b,se,n=glm(df,'y',['diabetes_bin','age_c','age_c2','male','race2','race3','race4','race5'],'poisson')
        print(f'CYCLEPR {cyc} ge{k} PR {math.exp(b[1]):.3f} ({math.exp(b[1]-1.96*se[1]):.3f}-{math.exp(b[1]+1.96*se[1]):.3f}) n={n}')

# ---- Save auditable summary of the checks above + headline sensitivities ----
import csv as _csv
_rows=[]
def _add(check,group,est,se=None,lo=None,hi=None,n=None,note=''):
    _rows.append(dict(check=check,group=group,estimate=est,se=se,ci_lo=lo,ci_hi=hi,n=n,note=note))
for cyc in bv.cycle.unique():
    for k in [1,2]:
        est=0; var=0
        for g in std:
            df=bv[(bv.cycle==cyc)&(bv.agegrp==g)]; pp=pct(df,df.sites>=k,pd.Series(True,index=df.index))
            est+=std[g]*pp['pct']; var+=(std[g]*pp['se'])**2
        _add(f'age_standardised_ge{k}_pct',cyc,est,math.sqrt(var),n=int((bv.cycle==cyc).sum()),note='std=pooled both-valid age-group shares; SE approx (independent age cells)')
for cyc,df in [('pooled',bv)]+[(c,bv[bv.cycle==c]) for c in bv.cycle.unique()]:
    diff=((df.LEALPN>=1).astype(float)-(df.LEARPN>=1).astype(float))
    e,se,n=ratio(df,diff,pd.Series(1.0,index=df.index))
    _add('left_minus_right_any_insensate_pp',cyc,100*e,100*se,n=n)
for var in ['numb_feet','pain_feet','anysymp','ulcer']:
    for lab,mask in [('0',bv.sites==0),('1',bv.sites==1),('2',bv.sites==2),('3+',bv.sites>=3)]:
        df=bv[mask]; pp=pct(df,df[var]==1,df[var].notna())
        _add(f'symptom_{var}_pct',f'sites={lab}',pp['pct'],pp['se'],n=pp['n'],note='unadjusted; subset-linearised SE')
# adjusted symptom ORs: symptom outcome, site category vs 0, adj age/sex/race/diabetes/cycle
adj=bv.copy(); adj['age_c']=(adj.RIDAGEYR-60)/10; adj['age_c2']=adj.age_c**2
for c in [2,3,4,5]: adj[f'race{c}']=(adj.RIDRETH1==c).astype(float)
for c in [1,2]: adj[f'cyc{c}']=(adj.cyc==c).astype(float)
adj['exact1']=(adj.sites==1).astype(float); adj['ge2']=(adj.sites>=2).astype(float); adj['diabetes_bin']=adj['diabetes']
for var in ['numb_feet','ulcer']:
    b,se,n=glm(adj,var,['exact1','ge2','age_c','age_c2','male','race2','race3','race4','race5','diabetes_bin','cyc1','cyc2'],'logit')
    for i,lab in enumerate(['exactly1_vs_0','ge2_vs_0']):
        _add(f'adjusted_or_{var}',lab,math.exp(b[i+1]),se[i+1],math.exp(b[i+1]-1.96*se[i+1]),math.exp(b[i+1]+1.96*se[i+1]),n,'adj age/sex/race/diabetes/cycle; se is SE of log OR')
for k in [1,2,3]:
    sub['y']=(sub.sites>=k).astype(float)
    b,se,n=glm(sub,'y',['prediabetes','undiagnosed','diagnosed','age_c','male','race2','race3','race4','race5'],'poisson')
    for i,cat in enumerate(['prediabetes','undiagnosed','diagnosed']):
        _add(f'diabetes_category_pr_ge{k}',cat,math.exp(b[i+1]),se[i+1],math.exp(b[i+1]-1.96*se[i+1]),math.exp(b[i+1]+1.96*se[i+1]),n,'vs normoglycemia; linear age; non-identical to Katon et al. sample/model; se is SE of log PR')
# headline sensitivities for exactly-1 share
e,se,n=ratio(bv,(bv.sites==1).astype(float),(bv.sites>=1).astype(float))
_add('exact1_share_pct','pooled both-valid',100*e,100*se,100*(e-1.96*se),100*(e+1.96*se),n,'95% CI includes 50%')
# cell-IPW: reweight both-valid to eligible within age-group x sex x diabetes-status cells
elig=m.copy(); elig['dcell']=elig['diabetes'].fillna(-1)
bv_ipw=bv.copy(); bv_ipw['dcell']=bv_ipw['diabetes'].fillna(-1)
_num=elig.groupby(['agegrp','male','dcell'],observed=True).w.sum(); _den=bv_ipw.groupby(['agegrp','male','dcell'],observed=True).w.sum()
bv_ipw['w']=bv_ipw.w*[(_num[k]/_den[k]) for k in zip(bv_ipw.agegrp,bv_ipw.male,bv_ipw.dcell)]
e,se,n=ratio(bv_ipw,(bv_ipw.sites==1).astype(float),(bv_ipw.sites>=1).astype(float))
_add('exact1_share_ipw_pct','cell-IPW to eligible',100*e,100*se,n=n,note='cells age-group x sex x diabetes status (unknown own cell)')
for k in [1,2]:
    pp=pct(bv_ipw,bv_ipw.sites>=k,pd.Series(True,index=bv_ipw.index))
    _add(f'ipw_ge{k}_pct','cell-IPW to eligible',pp['pct'],pp['se'],n=pp['n'])
# left-excess artifact bound: remove L-R excess (pp of population) from exactly-1 and >=1
_lr=[r for r in _rows if r['check']=='left_minus_right_any_insensate_pp' and r['group']=='pooled'][0]['estimate']
_e1=pct(bv,bv.sites==1,pd.Series(True,index=bv.index))['pct']; _g1=pct(bv,bv.sites>=1,pd.Series(True,index=bv.index))['pct']
_add('exact1_share_left_artifact_max_bound_pct','entire L-R excess removed',100*(_e1-_lr)/(_g1-_lr),note=f'maximal bound; L-R excess {_lr:.2f}pp assumed all artifact, all exactly-1')
_add('exact1_share_left_artifact_half_bound_pct','half L-R excess removed',100*(_e1-_lr/2)/(_g1-_lr/2),note='half the L-R excess assumed artifact, all exactly-1')
# missingness tipping point: pp of eligible population that would need to be multi-site
# positives (with no exactly-1 among missing) to push share to 50%
_bvshare=m.w[m.bothvalid].sum()/m.w.sum()
_tip=2*_bvshare*_e1/100*100-_bvshare*_g1  # = bvshare*(2*exact1_pop - ge1) in pp of eligible
_add('missingness_tipping_point_pp_of_eligible','multi-site positives among missing',_tip,note='with zero exactly-1 among missing; share falls to 50% at this value')
# first-trial-only site rule (protocol dependence): site insensate if first trial not felt
_ft=sum(np.isin(bv[cols[0]].values,[2,3]).astype(float) for cols in site_vars.values())
pp=pct(bv,pd.Series(_ft>=1,index=bv.index),pd.Series(True,index=bv.index))
_add('first_trial_only_ge1_pct','pooled both-valid',pp['pct'],pp['se'],n=pp['n'],note='site counted insensate on first trial alone, ignoring 2-of-3 retest rule')
_out=os.environ.get('OUT_DIR','results'); os.makedirs(_out,exist_ok=True)
with open(f'{_out}/attacker_checks.csv','w',newline='') as f:
    w=_csv.DictWriter(f,fieldnames=list(_rows[0].keys())); w.writeheader(); w.writerows(_rows)
for r in _rows: print('CHECK',r['check'],r['group'],round(r['estimate'],3) if isinstance(r['estimate'],float) else r['estimate'])
print(f'attacker_checks.csv written ({len(_rows)} rows) to {_out}')
