#!/usr/bin/env python3
"""Cheap test: CKD screening eligibility rules vs single-measure CKD yield, NHANES 2015-2018.
Rules: A diabetes only (ADA) | B +hypertension | C +CVD (KDIGO core) | D C or age>=55 | E universal >=18
Endpoints: E1 any CKD (UACR>=30 or eGFR<60); E2 high-risk (UACR>=300 or eGFR<45);
E3 EMPA-KIDNEY-like SGLT2 trial eligibility (eGFR 20-45, or eGFR 45-90 & UACR>=200).
Weighted with MEC weights/4 cycles. Excludes known kidney disease (KIQ022=1) & pregnancy.
"""
import pandas as pd, numpy as np, os, json
BASE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data')
cycles=['I','J']
def load(f,s,cols):
    df=pd.read_sas(os.path.join(BASE,f"{f}_{s}.xpt"),format='xport')
    keep=[c for c in cols if c in df.columns]
    return df[keep]
frames=[]
for s in cycles:
    d=load('DEMO',s,['SEQN','RIAGENDR','RIDAGEYR','RIDRETH3','WTMEC2YR','RIDEXPRG','SDMVPSU','SDMVSTRA'])
    for f,cols in [('BMX',['SEQN','BMXBMI']),('BPX',['SEQN','BPXSY1','BPXSY2','BPXSY3','BPXDI1','BPXDI2','BPXDI3']),
                   ('DIQ',['SEQN','DIQ010','DIQ050','DIQ070']),('BPQ',['SEQN','BPQ020','BPQ050A']),
                   ('MCQ',['SEQN','MCQ160B','MCQ160C','MCQ160D','MCQ160E','MCQ160F']),
                   ('ALB_CR',['SEQN','URXUMA','URXUCR']),('BIOPRO',['SEQN','LBXSCR']),('GHB',['SEQN','LBXGH']),
                   ('KIQ_U',['SEQN','KIQ022','KIQ025'])]:
        d=d.merge(load(f,s,cols),on='SEQN',how='left')
    d['cycle']=s; frames.append(d)
df=pd.concat(frames,ignore_index=True)
df=df[(df.RIDAGEYR>=18)&(df.RIDEXPRG!=1)].copy()
df['wt']=df.WTMEC2YR/2
# eGFR CKD-EPI 2021 race-free
scr=df.LBXSCR; female=df.RIAGENDR==2
k=np.where(female,0.7,0.9); a=np.where(female,-0.241,-0.302)
df['egfr']=142*np.minimum(scr/k,1)**a*np.maximum(scr/k,1)**-1.200*0.9938**df.RIDAGEYR*np.where(female,1.012,1.0)
df['uacr']=100*df.URXUMA/df.URXUCR
df=df[df.egfr.notna()&df.uacr.notna()&(df.uacr>=0)].copy()
known=(df.KIQ022==1)
print(f"adults with eGFR+UACR: {len(df)}; known kidney disease excluded: {known.sum()}")
df=df[~known].copy()
df['diabetes']=((df.DIQ010==1)|(df.LBXGH>=6.5)|(df.DIQ050==1)|(df.DIQ070==1))
sbp=df[['BPXSY1','BPXSY2','BPXSY3']].replace(0,np.nan).mean(axis=1)
dbp=df[['BPXDI1','BPXDI2','BPXDI3']].replace(0,np.nan).mean(axis=1)
df['htn140']=((df.BPQ020==1)|(df.BPQ050A==1)|(sbp>=140)|(dbp>=90))
df['htn130']=((df.BPQ020==1)|(df.BPQ050A==1)|(sbp>=130)|(dbp>=80))
df['cvd']=df[['MCQ160B','MCQ160C','MCQ160D','MCQ160E','MCQ160F']].eq(1).any(axis=1)
df['E1']=(df.uacr>=30)|(df.egfr<60)
df['E2']=(df.uacr>=300)|(df.egfr<45)
df['E3']=(((df.egfr>=20)&(df.egfr<45))|((df.egfr>=45)&(df.egfr<90)&(df.uacr>=200)))
df['E1b_alb_only']=(df.uacr>=30)&(df.egfr>=60)
rules={
 'A_diabetes_ADA':df.diabetes,
 'B_diab_or_htn140':df.diabetes|df.htn140,
 'B2_diab_or_htn130':df.diabetes|df.htn130,
 'C_KDIGO_core_diab_htn_cvd':df.diabetes|df.htn140|df.cvd,
 'D_C_or_age55':df.diabetes|df.htn140|df.cvd|(df.RIDAGEYR>=55),
 'D2_C_or_age60':df.diabetes|df.htn140|df.cvd|(df.RIDAGEYR>=60),
 'E_universal40':df.RIDAGEYR>=40,
 'F_universal18':pd.Series(True,index=df.index),
}
W=df.wt.sum()
out={'n':int(len(df)),'weighted_pop_millions':round(W/1e6,1),'endpoints':{},'rules':{}}
for e in ['E1','E2','E3','E1b_alb_only']:
    out['endpoints'][e]={'unweighted_events':int(df[e].sum()),
        'weighted_prev_pct':round(100*df.loc[df[e],'wt'].sum()/W,2)}
prev=None
for name,flag in rules.items():
    r={'flagged_pct':round(100*df.loc[flag,'wt'].sum()/W,1),'unweighted_flagged':int(flag.sum())}
    for e in ['E1','E2','E3']:
        cases=df[e]; cap=df.loc[flag&cases,'wt'].sum(); tot=df.loc[cases,'wt'].sum()
        r[e]={'sensitivity_pct':round(100*cap/tot,1),'missed_pct':round(100*(1-cap/tot),1),
              'yield_among_flagged_pct':round(100*cap/df.loc[flag,'wt'].sum(),2),
              'flagged_per_case_captured':round(df.loc[flag,'wt'].sum()/cap,1),
              'unweighted_cases_captured':int((flag&cases).sum()),'unweighted_cases_total':int(cases.sum())}
    out['rules'][name]=r
# incremental frontier A->B->C->D(age55)->F and C->D2
chain=['A_diabetes_ADA','B_diab_or_htn140','C_KDIGO_core_diab_htn_cvd','D_C_or_age55','F_universal18']
out['incremental']=[]
for i in range(1,len(chain)):
    f0,f1=rules[chain[i-1]],rules[chain[i]]
    row={'from':chain[i-1],'to':chain[i],'extra_flagged_pct_pop':round(100*df.loc[f1&~f0,'wt'].sum()/W,1)}
    for e in ['E1','E2','E3']:
        extra_cases=df.loc[(f1&~f0)&df[e],'wt'].sum(); extra_flag=df.loc[f1&~f0,'wt'].sum()
        row[e]={'extra_cases_pct_of_all_cases':round(100*extra_cases/df.loc[df[e],'wt'].sum(),1),
                'incremental_flagged_per_extra_case':round(extra_flag/extra_cases,1) if extra_cases>0 else None,
                'unweighted_extra_cases':int(((f1&~f0)&df[e]).sum())}
    out['incremental'].append(row)
# missed high-risk profile under KDIGO core
miss=df[df.E2 & ~rules['C_KDIGO_core_diab_htn_cvd']]
out['missed_E2_under_KDIGO_core']={'unweighted_n':int(len(miss)),
  'weighted_median_age':float(np.average(miss.RIDAGEYR,weights=miss.wt)) if len(miss) else None,
  'pct_age_lt55':round(100*miss.loc[miss.RIDAGEYR<55,'wt'].sum()/miss.wt.sum(),1) if len(miss) else None,
  'pct_female':round(100*miss.loc[miss.RIAGENDR==2,'wt'].sum()/miss.wt.sum(),1) if len(miss) else None,
  'pct_uacr300_egfr_ge45':round(100*miss.loc[(miss.uacr>=300)&(miss.egfr>=45),'wt'].sum()/miss.wt.sum(),1) if len(miss) else None,
  'pct_egfr_lt45_uacr_lt300':round(100*miss.loc[(miss.egfr<45)&(miss.uacr<300),'wt'].sum()/miss.wt.sum(),1) if len(miss) else None,
  'pct_obese':round(100*miss.loc[miss.BMXBMI>=30,'wt'].sum()/miss.wt.sum(),1) if len(miss) else None}
# by cycle E2 missed under C (stability)
out['by_cycle']={}
for s in cycles:
    sub=df[df.cycle==s]; flag=rules['C_KDIGO_core_diab_htn_cvd'].loc[sub.index]
    out['by_cycle'][s]={'n':int(len(sub)),'E2_events':int(sub.E2.sum()),
      'E2_missed_pct_wtd':round(100*sub.loc[sub.E2&~flag,'wt'].sum()/sub.loc[sub.E2,'wt'].sum(),1) if sub.E2.sum() else None,
      'E1_prev_pct':round(100*sub.loc[sub.E1,'wt'].sum()/sub.wt.sum(),1)}
print(json.dumps(out,indent=1))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'results.json'),'w') as fh: json.dump(out,fh,indent=1)
