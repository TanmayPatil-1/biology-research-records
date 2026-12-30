#!/usr/bin/env python3
"""H4 independent rerun+deepening BRFSS pooled composition. Aggregates only out.
Reads LLCP{2021..2025}.XPT from scratch/ (public CDC downloads, NOT packaged)."""
import pandas as pd, numpy as np, json, os, glob
HERE=os.path.dirname(os.path.abspath(__file__)); BASE=os.environ.get('BRFSS_SCRATCH',os.path.join(HERE,'..','scratch'))
OUT=os.path.join(HERE,'..','results'); os.makedirs(OUT,exist_ok=True)

# indicator -> list of candidate source vars (first present), yes codes, no codes
SPEC={
 'fair_poor_health':(['_RFHLTH'],[2],[1]),'phys_distress14':(['_PHYS14D'],[3],[1,2]),
 'ment_distress14':(['_MENT14D'],[3],[1,2]),'no_coverage':(['_HLTHPL2','_HLTHPLN','HLTHPLN1','HLTHPLN'],[2],[1]),
 'no_leisure_PA':(['_TOTINDA'],[2],[1]),'diabetes':(['DIABETE4','DIABETE3'],[1],[3]),
 'current_asthma':(['_CASTHM1'],[2],[1]),'copd':(['CHCCOPD3','CHCCOPD2','CHCCOPD1'],[1],[2]),
 'depression_ever':(['ADDEPEV3','ADDEPEV2'],[1],[2]),'arthritis':(['HAVARTH4','HAVARTH3'],[1],[2]),
 'obesity':(['_BMI5CAT'],[4],[1,2,3]),'current_smoking':(['_RFSMOK3'],[2],[1]),
 'current_ecig':(['_CURECI3','_CURECI2','_CURECI1'],[2],[1]),
 'binge_drinking':(['_RFBING6','_RFBING5'],[2],[1]),
 'heavy_drinking':(['_RFDRHV9','_RFDRHV8','_RFDRHV7','_RFDRHV6'],[2],[1]),
 'flu_shot':(['_FLSHOT7','_FLSHOT6'],[1],[2]),'cost_barrier':(['MEDCOST1','MEDCOST'],[1],[2]),
 'checkup_1yr':(['CHECKUP1'],[1],[2,3,4]),'kidney_disease':(['CHCKDNY2','CHCKDNY1'],[1],[2]),
 'cancer_other':(['CHCOCNC1'],[1],[2]),'heart_attack':(['CVDINFR4'],[1],[2]),
 'stroke':(['CVDSTRK3'],[1],[2]),'hispanic_share':(['_HISPANC'],[1],[2]),
 'age65_share':(['_AGE65YR'],[2],[1])}
DIS=['DEAF','BLIND','DECIDE','DIFFWALK','DIFFDRES','DIFFALON']
import sys
YEARS=[int(a) for a in sys.argv[1:]] or [2021,2022,2023,2024,2025]

def xpt(year):
    f=glob.glob(os.path.join(BASE,f'LLCP{year}*.XPT'))+glob.glob(os.path.join(BASE,f'LLCP{year}*.xpt'))
    assert f, year; return f[0]

def indicators(df, varmap):
    d={}
    for name,(cands,yes,no) in SPEC.items():
        col=varmap.get(name)
        if col is None: d[name]=np.full(len(df),np.nan); continue
        s=df[col].values
        d[name]=np.where(np.isin(s,yes),1.0,np.where(np.isin(s,no),0.0,np.nan))
    dis=df[DIS].values
    d['any_disability']=np.where((dis==1).any(1),1.0,np.where((dis==2).all(1),0.0,np.nan))
    return d

# pass 1: per (year,state,indicator) sums; pop; presence; hisp subgroup
cell={}; pop={}; present={}; nrec={}; varmaps={}
import pickle
CACHE=os.path.join(BASE,'cellcache.pkl')
if os.path.exists(CACHE):
    cell,pop,present,nrec,varmaps=pickle.load(open(CACHE,'rb'))
    print('cache years',sorted(nrec),flush=True)
for year in YEARS:
    if year in nrec: continue
    varmap=None
    for df in pd.read_sas(xpt(year),format='xport',chunksize=60000):
        if varmap is None:
            varmap={n:next((c for c in cs if c in df.columns),None) for n,(cs,_,_) in SPEC.items()}
            varmaps[year]=varmap
            cols=['_STATE','_LLCPWT','_HISPANC']+DIS+[c for c in varmap.values() if c]
            cols=list(dict.fromkeys(cols))
        df=df[cols]; st=df['_STATE'].values.astype(int); w=df['_LLCPWT'].values.astype(float)
        nrec[year]=nrec.get(year,0)+len(df)
        for s in np.unique(st):
            present.setdefault(year,set()).add(int(s))
            pop[(year,int(s))]=pop.get((year,int(s)),0.0)+float(w[st==s].sum())
        hisp=(df['_HISPANC'].values==1)
        inds=indicators(df,varmap); names=list(inds)
        Y=np.column_stack([inds[n] for n in names]); valid=~np.isnan(Y)
        Y0=np.where(valid,Y,0.0)
        for grp,gmask in (('all',np.ones(len(df),bool)),('hisp',hisp)):
            for s in np.unique(st):
                m=gmask&(st==s)
                if not m.any(): continue
                wy=(w[m,None]*Y0[m]).sum(0); wv=(w[m,None]*valid[m]).sum(0); nn=valid[m].sum(0)
                for j,name in enumerate(names):
                    a=cell.setdefault((year,grp,int(s),name),[0.0,0.0,0])
                    a[0]+=float(wy[j]); a[1]+=float(wv[j]); a[2]+=int(nn[j])
    pickle.dump((cell,pop,present,nrec,varmaps),open(CACHE,'wb'))
    print(year,'records',nrec[year],'states',sorted(present[year]),'varmap-missing',
          [k for k,v in varmap.items() if v is None],flush=True)

ALL51=[s for s in range(1,57) if s not in (3,7,14,43,52)]  # 50+DC FIPS
def prev(year,states,name,grp='all'):
    wy=sum(cell.get((year,grp,s,name),[0,0,0])[0] for s in states)
    wv=sum(cell.get((year,grp,s,name),[0,0,0])[1] for s in states)
    n=sum(cell.get((year,grp,s,name),[0,0,0])[2] for s in states)
    return (100*wy/wv if wv else np.nan),n
NAMES=list(SPEC)+['any_disability']

def episode(y0,y1,grp='all'):
    s0=[s for s in ALL51 if s in present[y0]]; s1=[s for s in ALL51 if s in present[y1]]
    bal=sorted(set(s0)&set(s1)); rows=[]
    for name in NAMES:
        p0,_=prev(y0,s0,name,grp); p0b,n0=prev(y0,bal,name,grp)
        p1,_=prev(y1,s1,name,grp); p1b,n1=prev(y1,bal,name,grp)
        naive,baltr=p1-p0,p1b-p0b
        rows.append(dict(episode=f'{y0}->{y1}',indicator=name,p_y0_all=p0,p_y0_bal=p0b,
            p_y1_all=p1,p_y1_bal=p1b,naive_trend=naive,balanced_trend=baltr,
            trend_artifact=naive-baltr,
            sign_flip=bool(np.sign(naive)!=np.sign(baltr) and abs(naive)>0.05 and abs(baltr)>0.05),
            sign_flip_any=bool(np.sign(naive)!=np.sign(baltr)),n_y0_bal=n0,n_y1_bal=n1))
    return pd.DataFrame(rows),s0,s1,bal

eps={}; meta={'records':nrec,'present':{str(y):sorted(present[y]) for y in YEARS},
  'missing_50DC':{str(y):[s for s in ALL51 if s not in present[y]] for y in YEARS},
  'weighted_pop_50DC':{str(y):sum(pop.get((y,s),0) for s in ALL51) for y in YEARS},
  'varmaps':{str(y):varmaps[y] for y in YEARS}}
allrows=[]
for y0,y1 in [(a,a+1) for a in YEARS[:-1]]:
    r,s0,s1,bal=episode(y0,y1); eps[(y0,y1)]=r; allrows.append(r)
    a=r.trend_artifact.abs()
    meta[f'episode_{y0}_{y1}']=dict(n_y0=len(s0),n_y1=len(s1),n_bal=len(bal),
      median_abs_artifact=float(a.median()),max_abs_artifact=float(a.max()),
      n_ge_0p3=int((a>=0.3).sum()),n_ge_0p5=int((a>=0.5).sum()),
      n_sign_flips=int(r.sign_flip.sum()),n_sign_flips_any=int(r.sign_flip_any.sum()),
      median_abs_artifact_excl_demo=float(r[~r.indicator.isin(['hispanic_share','age65_share'])].trend_artifact.abs().median()))
pd.concat(allrows).to_csv(os.path.join(OUT,'episodes_2021_2025.csv'),index=False)
hisp,_ ,_,_=episode(2024,2025,grp='hisp'); hisp.to_csv(os.path.join(OUT,'hispanic_2024_2025.csv'),index=False)

# sensitivities 2024->2025
r=eps[(2024,2025)]; s24=[s for s in ALL51 if s in present[2024]]; s25=[s for s in ALL51 if s in present[2025]]
bal=sorted(set(s24)&set(s25))
sens=[]
for name in NAMES:
    # territories included (all present incl 66,72,78)
    t24=sorted(present[2024]); t25=sorted(present[2025]); tbal=sorted(set(t24)&set(t25))
    art_terr=(prev(2025,t25,name)[0]-prev(2024,t24,name)[0])-(prev(2025,tbal,name)[0]-prev(2024,tbal,name)[0])
    # state-median (CDC portal US value definition)
    def med(year,states):
        vals=[prev(year,[s],name)[0] for s in states]; return float(np.nanmedian(vals))
    art_med=(med(2025,s25)-med(2024,s24))-(med(2025,bal)-med(2024,bal))
    # share-fixed balanced: 2024 within-balanced pop shares both years
    tot=sum(pop[(2024,s)] for s in bal); sh={s:pop[(2024,s)]/tot for s in bal}
    sf={y:sum(sh[s]*prev(y,[s],name)[0] for s in bal) for y in (2024,2025)}
    naive=prev(2025,s25,name)[0]-prev(2024,s24,name)[0]
    art_sf=naive-(sf[2025]-sf[2024])
    # drop-CA-only counterfactual in 2024
    dropca=prev(2024,[s for s in s24 if s!=6],name)[0]-prev(2024,s24,name)[0]
    dropall=prev(2024,bal,name)[0]-prev(2024,s24,name)[0]  # also drops MS/NV (TN already out)
    sens.append(dict(indicator=name,artifact_primary=float(r[r.indicator==name].trend_artifact.iloc[0]),
        artifact_territories=art_terr,artifact_state_median=art_med,artifact_share_fixed=art_sf,
        counterfactual_dropCA_2024=dropca,counterfactual_dropCAMSNV_2024=dropall))
sens=pd.DataFrame(sens); sens.to_csv(os.path.join(OUT,'sensitivity_2024_2025.csv'),index=False)
for c in sens.columns[1:]:
    meta['sens_'+c]=dict(median_abs=float(sens[c].abs().median()),max_abs=float(sens[c].abs().max()))
tot24=sum(pop.get((2024,s),0) for s in ALL51)
meta['pop_share_2024_pct']={str(s):100*pop.get((2024,s),0)/tot24 for s in (6,28,32,47)}
meta['pop_share_CA_MS_NV_2024_pct']=100*sum(pop[(2024,s)] for s in (6,28,32))/tot24
# rotating missing share each year (share in adjacent present year)
json.dump(meta,open(os.path.join(OUT,'meta.json'),'w'),indent=1)
print(json.dumps({k:v for k,v in meta.items() if k!='varmaps'},indent=1))
print(r.round(3).to_string(index=False)); print(sens.round(3).to_string(index=False))
