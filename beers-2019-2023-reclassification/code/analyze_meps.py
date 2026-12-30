#!/usr/bin/env python3
"""Beers 2019->2023 reclassification, MEPS pooled 2021-2023, age>=65.
Estimand: broad ingredient-presence Table-2 avoid-list proxy (excluding
aspirin), double-coded against the published 2019 and 2023 AGS Beers
Criteria tables. Indication/dose/route/duration exceptions are mostly
uncoded, so levels are a proxy, not exact Table-2 prevalence. Table-8
decluttered drugs are kept in both years (2023 text: still potentially
inappropriate). Survey: pooled person weights /3, Taylor linearisation
with MEPS stratum/PSU design variables, domain age>=65.
Aggregates only in outputs."""
import pandas as pd, numpy as np, re, json, os, warnings; warnings.filterwarnings('ignore')
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # package root
YEARS = [(2021,'h233','h229a','AGE21X','PERWT21F'),(2022,'h243','h239a','AGE22X','PERWT22F'),
         (2023,'h251','h248a','AGE23X','PERWT23F')]

beers2019 = """brompheniramine carbinoxamine chlorpheniramine clemastine pyrilamine cyproheptadine dexbrompheniramine dexchlorpheniramine dimenhydrinate diphenhydramine doxylamine hydroxyzine meclizine promethazine triprolidine
benztropine trihexyphenidyl
atropine belladonna clidinium methscopolamine dicyclomine homatropine hyoscyamine propantheline scopolamine
dipyridamole nitrofurantoin
doxazosin prazosin terazosin clonidine guanabenz guanfacine methyldopa reserpine disopyramide dronedarone digoxin nifedipine amiodarone
amitriptyline amoxapine clomipramine desipramine doxepin imipramine nortriptyline paroxetine protriptyline trimipramine
aripiprazole asenapine brexpiprazole cariprazine chlorpromazine clozapine fluphenazine haloperidol iloperidone loxapine lurasidone molindone olanzapine paliperidone perphenazine pimavanserin pimozide quetiapine risperidone thioridazine thiothixene trifluoperazine ziprasidone
amobarbital primidone butabarbital butalbital mephobarbital pentobarbital phenobarbital secobarbital
alprazolam chlordiazepoxide clobazam clonazepam midazolam clorazepate diazepam estazolam flurazepam lorazepam oxazepam quazepam temazepam triazolam meprobamate
eszopiclone zaleplon zolpidem ergoloid isoxsuprine
methyltestosterone testosterone estradiol estrogens somatropin megestrol chlorpropamide glyburide glimepiride
metoclopramide omeprazole esomeprazole lansoprazole pantoprazole rabeprazole dexlansoprazole
meperidine ketorolac indomethacin diclofenac diflunisal etodolac fenoprofen ibuprofen ketoprofen meclofenamate meloxicam nabumetone naproxen oxaprozin piroxicam sulindac tolmetin
carisoprodol chlorzoxazone cyclobenzaprine metaxalone methocarbamol orphenadrine desmopressin mefenamic""".split()
beers2019 += ['mineral oil','conjugated estrogens','equine estrogens','desiccated thyroid']
beers2019 = sorted(set(beers2019))
removed2023 = []  # Table-8 decluttered drugs kept in both years (still PIMs per 2023 text)
table8_decluttered = ['flurazepam','quazepam','fenoprofen','ketoprofen','meclofenamate','mefenamic','tolmetin','belladonna']
new_avoid = ['glipizide','gliclazide','flurbiprofen','warfarin','rivaroxaban']
new_caution = ['canagliflozin','dapagliflozin','empagliflozin','ertugliflozin','ticagrelor']
ppi = ['omeprazole','esomeprazole','lansoprazole','pantoprazole','rabeprazole','dexlansoprazole']
nsaid = ['diclofenac','diflunisal','etodolac','fenoprofen','ibuprofen','ketoprofen','meclofenamate','mefenamic','meloxicam','nabumetone','naproxen','oxaprozin','piroxicam','sulindac','tolmetin','ketorolac','indomethacin','flurbiprofen']
extra = ['glyburide','glimepiride','apixaban','dabigatran','edoxaban','aspirin']
ALL = sorted(set(beers2019+removed2023+new_avoid+new_caution+extra))
PAT = {d: re.compile(r'\b'+re.escape(d)+r'\b') for d in ALL}
def drugs_in(name):
    if not isinstance(name,str): return []
    n = name.lower()
    return [d for d in ALL if PAT[d].search(n)]

persons_all, diag = [], {}
for yr,fycf,rxf,agec,wtc in YEARS:
    fyc = pd.read_stata(f'{BASE}/data/{fycf}.dta',
        columns=['DUPERSID',agec,'SEX','RACETHX',wtc,'VARSTR','VARPSU','CHDDX','ANGIDX','MIDX','STRKDX'],
        convert_categoricals=False)
    fyc = fyc[fyc[wtc]>0].copy()
    fyc['year']=yr; fyc['age']=fyc[agec]; fyc['w']=fyc[wtc]/3.0
    fyc['cvd'] = (fyc[['CHDDX','ANGIDX','MIDX','STRKDX']]==1).any(axis=1)
    rx = pd.read_stata(f'{BASE}/data/{rxf}.dta',
        columns=['DUPERSID','RXDRGNAM','RXBEGYRX','RXDAYSUP'], convert_categoricals=False)
    rx = rx[rx.DUPERSID.isin(set(fyc.DUPERSID))].copy()
    # map unique generic names -> ingredient list
    uniq = rx['RXDRGNAM'].dropna().unique()
    namemap = {u: drugs_in(u) for u in uniq}
    rx['drugs'] = rx['RXDRGNAM'].map(namemap)
    diag[yr] = dict(fyc_n=int(len(fyc)), rx_rows=int(len(rx)),
        rx_persons=int(rx.DUPERSID.nunique()),
        rxdrgnam_missing_rows=int(rx['RXDRGNAM'].isna().sum() + rx['RXDRGNAM'].astype(str).str.strip().isin(['-15','-9','-8','-7','-1','']).sum()),
        varstr_range=[int(fyc.VARSTR.min()),int(fyc.VARSTR.max())], n_strata=int(fyc.VARSTR.nunique()),
        oil_names=sorted([str(u) for u in uniq if re.search(r'\boil\b',str(u).lower())])[:10])
    # person-drug earliest valid start year + any incident/longterm
    recs = rx[rx['drugs'].apply(len)>0].explode('drugs')
    recs['beg'] = np.where((recs.RXBEGYRX>=1900)&(recs.RXBEGYRX<=yr), recs.RXBEGYRX, np.nan)
    g = recs.groupby(['DUPERSID','drugs'])['beg']
    pd_drug = pd.DataFrame({'beg_min':g.min(),'beg_any':g.apply(lambda s: s.notna().any())}).reset_index()
    piv_beg = pd_drug.pivot(index='DUPERSID',columns='drugs',values='beg_min')
    # person flags
    P = fyc[['DUPERSID','year','age','SEX','RACETHX','w','VARSTR','VARPSU','cvd']].copy()
    P = P.set_index('DUPERSID')
    for d in ALL:
        P['f_'+d] = P.index.isin(piv_beg.index[piv_beg[d].notna()]) if d in piv_beg else False
        # user with only missing start year: in pd_drug but beg_min nan
        users = set(pd_drug.loc[pd_drug.drugs==d,'DUPERSID'])
        P['f_'+d] = P.index.isin(users)
        P['beg_'+d] = piv_beg[d].reindex(P.index) if d in piv_beg else np.nan
    persons_all.append(P.reset_index())
    print(yr, diag[yr], flush=True)

P = pd.concat(persons_all, ignore_index=True)
P['dom'] = (P.age>=65).astype(float)
print('pooled persons', len(P), '>=65 person-years', int(P.dom.sum()),
      'weighted >=65 avg annual M', P.loc[P.dom==1,'w'].sum()/1e6)

def anyf(drugs): return P[['f_'+d for d in drugs]].any(axis=1)
P['pim2019'] = anyf(beers2019)
beers2023 = beers2019 + new_avoid
P['pim2023'] = anyf(beers2023)
P['pim2023_noremoval'] = anyf(beers2019+new_avoid)
P['newly'] = P.pim2023 & ~P.pim2019
P['deflagged'] = P.pim2019 & ~P.pim2023
P['delta'] = P.pim2023.astype(float)-P.pim2019.astype(float)
# initiation-aware variants
war_inc = P.f_warfarin & (P.beg_warfarin==P.year)                 # began survey year
war_inc_miss = P.f_warfarin & ((P.beg_warfarin==P.year)|P.beg_warfarin.isna())
riv_long = P.f_rivaroxaban & (P.beg_rivaroxaban<P.year)           # long-term proxy
riv_long_miss = P.f_rivaroxaban & ((P.beg_rivaroxaban<P.year)|P.beg_rivaroxaban.isna())
base23 = anyf(beers2019+['glipizide','gliclazide','flurbiprofen'])
P['pim2023_init'] = base23 | war_inc | riv_long
P['pim2023_init_misscounted'] = base23 | war_inc_miss | riv_long_miss
P['pim2023_warinc_rivall'] = base23 | war_inc | P.f_rivaroxaban
P['newly_init'] = P.pim2023_init & ~P.pim2019
P['newly_init_misscounted'] = P.pim2023_init_misscounted & ~P.pim2019
P['delta_init_misscounted'] = P.pim2023_init_misscounted.astype(float)-P.pim2019.astype(float)
P['delta_init'] = P.pim2023_init.astype(float)-P.pim2019.astype(float)
# aspirin prescribed, primary-prevention proxy
P['asa_rx'] = P.f_aspirin
P['asa_primary_rx'] = P.f_aspirin & ~P.cvd
P['pim2023_plus_asa'] = P.pim2023 | P.asa_primary_rx
P['newly_plus_asa'] = P.pim2023_plus_asa & ~P.pim2019
# (avoid+caution endpoint withdrawn: full Table 4 not built; SGLT2i prevalence only)
P['sglt2_any'] = anyf(new_caution[:4]); P['caution_new_any'] = anyf(new_caution)
# no PPI/NSAID sensitivity
pp = ppi+nsaid
P['pim2019_noPPINSAID'] = anyf([d for d in beers2019 if d not in pp])
P['pim2023_noPPINSAID'] = anyf([d for d in beers2023 if d not in pp])
P['newly_noPPINSAID'] = P.pim2023_noPPINSAID & ~P.pim2019_noPPINSAID
P['delta_noPPINSAID'] = P.pim2023_noPPINSAID.astype(float)-P.pim2019_noPPINSAID.astype(float)
# duration-qualified PPI/NSAID: counts only if began before survey year (missing=counts, variant in text)
def qual(drugs):
    out = pd.Series(False,index=P.index)
    for d in drugs: out |= P['f_'+d] & ((P['beg_'+d]<P.year)|P['beg_'+d].isna())
    return out
other19 = anyf([d for d in beers2019 if d not in pp])
other23 = anyf([d for d in beers2023 if d not in pp])
P['pim2019_qual'] = other19 | qual(ppi) | qual(nsaid)
P['pim2023_qual'] = other23 | qual(ppi) | qual(nsaid)
P['newly_qual'] = P.pim2023_qual & ~P.pim2019_qual
P['delta_qual'] = P.pim2023_qual.astype(float)-P.pim2019_qual.astype(float)
# incremental decomposition (non-exclusive) + exclusive hierarchy
for d in new_avoid+new_caution+['asa_primary_rx']:
    col = d if d=='asa_primary_rx' else 'f_'+d
    P['incr_'+d] = P[col] & ~P.pim2019
    P['incr_init_'+d] = P[col] & ~P.pim2019  # placeholder overwritten below for war/riv
P['incr_init_warfarin'] = war_inc & ~P.pim2019
P['incr_init_rivaroxaban'] = riv_long & ~P.pim2019
P['excl_glipizide'] = P.incr_glipizide
P['excl_warfarin'] = P.incr_warfarin & ~P.incr_glipizide
P['excl_rivaroxaban'] = P.incr_rivaroxaban & ~P.incr_glipizide & ~P.incr_warfarin
P['excl_gliclazide_flurbiprofen'] = (P.incr_gliclazide|P.incr_flurbiprofen) & ~P.incr_glipizide & ~P.incr_warfarin & ~P.incr_rivaroxaban

# ---- Taylor domain ratio / total ----
def _var_psu(codes_s, codes_p, z):
    # sum z within PSU, then within-stratum variance of PSU totals
    psu_tot = np.bincount(codes_p, weights=z)
    # stratum of each psu code
    psu_str = np.zeros(len(psu_tot), dtype=int)
    psu_str[codes_p] = codes_s
    var = 0.0
    for s in np.unique(psu_str):
        t = psu_tot[psu_str==s]; n=len(t)
        if n>1: var += n/(n-1)*((t-t.mean())**2).sum()
    return var
def taylor(df, x, strata_col='VARSTR'):
    w, d = df.w.values, df.dom.values
    xv = x.astype(float).values
    W = (w*d).sum(); p = (w*d*xv).sum()/W; tot = (w*d*xv).sum()
    z = w*d*(xv-p)/W; zt = w*d*xv
    cs = pd.factorize(df[strata_col])[0]
    cp = pd.factorize(df[strata_col].astype(str)+'_'+df.VARPSU.astype(str))[0]
    se = np.sqrt(_var_psu(cs,cp,z)); setot = np.sqrt(_var_psu(cs,cp,zt))
    return dict(n=int(((xv>0)&(d==1)).sum()), pct=round(100*p,3), se_pp=round(100*se,3),
        ci95=[round(100*(p-1.96*se),3),round(100*(p+1.96*se),3)],
        pop_m=round(tot/1e6,3), pop_ci95_m=[round((tot-1.96*setot)/1e6,3),round((tot+1.96*setot)/1e6,3)])

out = {'diag':{str(k):v for k,v in diag.items()},
  'cohort':dict(person_years_all=int(len(P)), n65=int(P.dom.sum()),
    pop65_m=round(P.loc[P.dom==1,'w'].sum()/1e6,3),
    n65_by_year={str(y):int(((P.year==y)&(P.dom==1)).sum()) for y in (2021,2022,2023)},
    pop65_m_by_year={str(y):round(P.loc[(P.year==y)&(P.dom==1),'w'].sum()*3/1e6,3) for y in (2021,2022,2023)})}
cols = ['pim2019','pim2023','pim2023_noremoval','newly','deflagged','delta',
 'pim2023_init','pim2023_init_misscounted','pim2023_warinc_rivall','newly_init','delta_init','newly_init_misscounted','delta_init_misscounted',
 'asa_rx','asa_primary_rx','pim2023_plus_asa','newly_plus_asa',
 'sglt2_any','caution_new_any',
 'pim2019_noPPINSAID','pim2023_noPPINSAID','newly_noPPINSAID','delta_noPPINSAID',
 'pim2019_qual','pim2023_qual','newly_qual','delta_qual',
 'excl_glipizide','excl_warfarin','excl_rivaroxaban','excl_gliclazide_flurbiprofen']
out['pooled'] = {c:taylor(P,P[c]) for c in cols}
for d in new_avoid+new_caution+extra:
    out['pooled']['drug_'+d] = taylor(P,P['f_'+d])
for d in new_avoid+new_caution+['asa_primary_rx']:
    out['pooled']['incr_'+d] = taylor(P,P['incr_'+d])
out['pooled']['incr_init_warfarin'] = taylor(P,P['incr_init_warfarin'])
out['pooled']['incr_init_rivaroxaban'] = taylor(P,P['incr_init_rivaroxaban'])
# share of delta-drug users already 2019 PIM (weighted, >=65)
out['already_pim_share'] = {}
for d in new_avoid+new_caution:
    m = (P.dom==1)&P['f_'+d]
    out['already_pim_share'][d] = round(100*P.loc[m&P.pim2019,'w'].sum()/max(P.loc[m,'w'].sum(),1),1)
# start-year profile among >=65 users (weighted; beg = earliest valid)
out['start_profile'] = {}
for d in new_avoid+['glimepiride','apixaban']+new_caution+['aspirin']:
    m = (P.dom==1)&P['f_'+d]; sub=P[m]
    if len(sub)==0: continue
    w=sub.w
    out['start_profile'][d]=dict(n=int(len(sub)),
      pct_began_survey_year=round(100*w[sub['beg_'+d]==sub.year].sum()/w.sum(),1),
      pct_began_before=round(100*w[sub['beg_'+d]<sub.year].sum()/w.sum(),1),
      pct_missing_start=round(100*w[sub['beg_'+d].isna()].sum()/w.sum(),1),
      median_beg_year=float(sub['beg_'+d].median()) if sub['beg_'+d].notna().any() else None)
# year-specific headline (weights x3 within year for pop; pct unaffected)
out['by_year']={}
for y in (2021,2022,2023):
    sub=P[P.year==y].copy(); sub['w']=sub['w']*3
    out['by_year'][str(y)]={c:taylor(sub,sub[c]) for c in
        ['pim2019','pim2023','newly','delta','pim2023_init','newly_init','delta_init','sglt2_any']}
    for d in new_avoid: out['by_year'][str(y)]['drug_'+d]=taylor(sub,sub['f_'+d])
# sensitivity: year-interacted strata
P['VARSTR_YR']=P.year*1000+P.VARSTR
out['sens_year_interacted_strata']={c:taylor(P,P[c],strata_col='VARSTR_YR') for c in ['pim2019','pim2023','newly','delta']}
# subgroups newly flagged (domain redefined)
out['subgroups']={}
for lab,mask in [('age65_74',(P.age>=65)&(P.age<75)),('age75plus',P.age>=75),
                 ('male',(P.age>=65)&(P.SEX==1)),('female',(P.age>=65)&(P.SEX==2))]:
    sub=P.copy(); sub['dom']=mask.astype(float)
    out['subgroups'][lab]={c:taylor(sub,sub[c]) for c in ['pim2019','pim2023','newly','f_glipizide']}
# removed-drug users
out['table8_decluttered_users']={d:taylor(P,P['f_'+d]) for d in table8_decluttered}
json.dump(out,open(f'{BASE}/results/results.json','w'),indent=1)
print(json.dumps(out,indent=1))
