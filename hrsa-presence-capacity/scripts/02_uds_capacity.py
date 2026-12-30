"""UDS 2024 capacity translation + second-snapshot stability.
Inputs: ../data/H80-2024.xlsx, ../data/LAL-2024.xlsx (HRSA UDS public use),
        ../data/fqhc_sites_fresh.csv (Dec 2026 register).
Org join: UDS GrantNumber <-> register Health Center Number.
Outputs: printed + ../results/uds_org_capacity.csv, uds_summary.json"""
import pandas as pd, numpy as np, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.join(HERE,'..','data'); OUT=os.path.join(HERE,'..','results')
def read_sheet(path,sheet):
    df=pd.read_excel(path,sheet_name=sheet,header=0,dtype=str)
    labels=df.iloc[0]; df=df.iloc[1:].copy()  # row2 = labels
    return df,labels
orgs=[]; sites24=[]
for fn,kind in [('H80-2024.xlsx','awardee'),('LAL-2024.xlsx','lookalike')]:
    p=os.path.join(DATA,fn)
    t4,_=read_sheet(p,'Table4'); t5,_=read_sheet(p,'Table5'); info,_=read_sheet(p,'HealthCenterInfo')
    si,_=read_sheet(p,'HealthCenterSiteInfo')
    print(fn,'orgs info',len(info),'t4',len(t4),'siteinfo rows',len(si))
    print(' siteinfo SiteType',si['SiteType'].value_counts(dropna=False).to_dict())
    print(' siteinfo SiteStatus',si['SiteStatus'].value_counts(dropna=False).to_dict())
    print(' siteinfo LocationType',si['LocationType'].value_counts(dropna=False).to_dict())
    print(' siteinfo LocationSetting',si['LocationSetting'].value_counts(dropna=False).to_dict())
    print(' siteinfo OperationalSchedule',si['OperationalSchedule'].value_counts(dropna=False).to_dict())
    print(' siteinfo CalendarSchedule',si['CalendarSchedule'].value_counts(dropna=False).to_dict())
    print(' siteinfo DataAsof',si['DataAsof'].value_counts(dropna=False).head(3).to_dict())
    si['kind']=kind; sites24.append(si)
    o=info[['BHCMISID','GrantNumber','HealthCenterName','UrbanRuralFlag']].copy(); o['kind']=kind
    for col,src in [('patients','T4_L6_Ca'),('school_patients','T4_L24_Ca'),('homeless_patients','T4_L23_Ca'),
                    ('ag_patients','T4_L16_Ca')]:
        o[col]=pd.to_numeric(t4.drop_duplicates('BHCMISID').set_index('BHCMISID')[src].reindex(o['BHCMISID']).values,errors='coerce')
    for col,src in [('fte_total','T5_L34_Ca'),('visits_clinic','T5_L34_Cb'),('visits_virtual','T5_L34_Cb2'),
                    ('fte_medical','T5_L15_Ca'),('visits_medical_clinic','T5_L15_Cb'),('visits_medical_virtual','T5_L15_Cb2')]:
        o[col]=pd.to_numeric(t5.drop_duplicates('BHCMISID').set_index('BHCMISID')[src].reindex(o['BHCMISID']).values,errors='coerce')
    orgs.append(o)
org=pd.concat(orgs,ignore_index=True); s24=pd.concat(sites24,ignore_index=True)
org['visits_total']=org.visits_clinic.fillna(0)+org.visits_virtual.fillna(0)
org['visits_medical']=org.visits_medical_clinic.fillna(0)+org.visits_medical_virtual.fillna(0)
print('\nUDS orgs',len(org),'patients',org.patients.sum(),'school patients',org.school_patients.sum(),
      'school share',org.school_patients.sum()/org.patients.sum())
print('visits total',org.visits_total.sum(),'medical visits',org.visits_medical.sum(),'FTE total',org.fte_total.sum(),'medical FTE',org.fte_medical.sum())
print('patients/FTE total',org.patients.sum()/org.fte_total.sum(),'visits/FTE',org.visits_total.sum()/org.fte_total.sum(),
      'medical visits/medical FTE',org.visits_medical.sum()/org.fte_medical.sum())
# 2024 site snapshot tiers (active service-delivery only)
a=s24[(s24.SiteStatus=='Active')&(s24.SiteType.str.contains('Service Delivery',na=False))].copy()
a['hrs']=pd.to_numeric(a['TotalWeeklyHoursOfOperation'],errors='coerce')
perm=a.LocationType=='Permanent'; free=a.LocationSetting.isin(['All Other Clinic Types','Freestanding'])
school=a.LocationSetting=='School'
print(f"\nUDS2024 active service-delivery sites {len(a)} permanent {perm.mean():.3f} school {school.mean():.3f} "
      f"seasonal {(a.LocationType=='Seasonal').mean():.3f} mobile {(a.LocationType.str.contains('Mobile')).mean():.3f}")
print(' setting values',a.LocationSetting.value_counts().to_dict())
print(f" perm+free(setting other)+>=40 {(perm&free&(a.hrs>=40)).mean():.3f} perm>=40 {(perm&(a.hrs>=40)).mean():.3f} "
      f"median hrs {a.hrs.median()} <=20h {(a.hrs<=20).mean():.3f} sched unknown {(a.OperationalSchedule=='-').mean():.3f} "
      f"cal unknown {(a.CalendarSchedule=='-').mean():.3f}")
# register org aggregation + join
df=pd.read_csv(os.path.join(DATA,'fqhc_sites_fresh.csv'),low_memory=False,dtype=str)
df['hrs']=pd.to_numeric(df['Operating Hours per Week'],errors='coerce')
df['hrs_cap60']=df.hrs.clip(upper=60)
perm26=df['Health Center Location Type Description']=='Permanent'
free26=df['Health Center Service Delivery Site Location Setting Description']=='Freestanding'
df['full']=(perm26&free26&(df.hrs>=40)).astype(int)
df['school']=(df['Health Center Service Delivery Site Location Setting Description']=='Co-located with School').astype(int)
g=df.groupby('Health Center Number').agg(n_sites26=('Site Name','count'),n_full26=('full','sum'),
    n_school26=('school','sum'),site_hrs26=('hrs','sum'),site_hrs_cap60=('hrs_cap60','sum')).reset_index()
g['share_full']=g.n_full26/g.n_sites26; g['share_school']=g.n_school26/g.n_sites26
m=org.merge(g,left_on='GrantNumber',right_on='Health Center Number',how='left')
print(f"\njoin: UDS orgs {len(m)} matched to register {m.n_sites26.notna().sum()} ({m.n_sites26.notna().mean():.1%}); "
      f"register orgs {len(g)} matched {g['Health Center Number'].isin(set(org.GrantNumber)).sum()}")
print('unmatched UDS patients share',m.loc[m.n_sites26.isna(),'patients'].sum()/m.patients.sum())
mm=m.dropna(subset=['n_sites26']).copy()
ident=mm.fte_total.notna()&(mm.fte_total>0)
print(f"Table5 ID-identifiable orgs {ident.sum()}/{len(mm)} patients share {mm.loc[ident,'patients'].sum()/mm.patients.sum():.1%} "
      f"sites share {mm.loc[ident,'n_sites26'].sum()/mm.n_sites26.sum():.1%} median share_full ident {mm.loc[ident,'share_full'].median():.3f} vs suppressed {mm.loc[~ident,'share_full'].median():.3f} "
      f"median patients ident {mm.loc[ident,'patients'].median():.0f} vs suppressed {mm.loc[~ident,'patients'].median():.0f}")
mm=mm[(mm.patients>0)&(mm.visits_total>0)&(mm.fte_total>0)]
print('analysis orgs',len(mm),'patients',mm.patients.sum(),'sites',mm.n_sites26.sum())
mm['visits_per_site']=mm.visits_total/mm.n_sites26
mm['visits_per_fullsite']=mm.visits_total/mm.n_full26.replace(0,np.nan)
mm['visits_per_sitehr_wk_annualized']=mm.visits_total/(mm.site_hrs_cap60*52)
mm['patients_per_fte']=mm.patients/mm.fte_total
mm['patients_per_site']=mm.patients/mm.n_sites26
mm['fte_per_site']=mm.fte_total/mm.n_sites26
mm['fte_per_equiv40']=mm.fte_total/(mm.site_hrs_cap60/40)
for c in ['visits_per_site','visits_per_sitehr_wk_annualized','patients_per_fte','patients_per_site','fte_per_site','fte_per_equiv40']:
    print(c,'median',round(mm[c].median(),2),'IQR',round(mm[c].quantile(.25),2),round(mm[c].quantile(.75),2))
# national capacity translation
tot_sites=mm.n_sites26.sum(); tot_full=mm.n_full26.sum(); equiv40=mm.site_hrs_cap60.sum()/40
print(f"\nmatched-org sites {tot_sites} full-tier {tot_full} ({tot_full/tot_sites:.1%}) equiv40(cap60) {equiv40:.0f} ({equiv40/tot_sites:.3f} of sites)")
print(f"visits per listed site {mm.visits_total.sum()/tot_sites:.0f}; per full-tier site {mm.visits_total.sum()/tot_full:.0f}; per equiv40 {mm.visits_total.sum()/equiv40:.0f}")
print(f"patients per listed site {mm.patients.sum()/tot_sites:.0f}; per full-tier {mm.patients.sum()/tot_full:.0f}")
print(f"school sites share {mm.n_school26.sum()/tot_sites:.1%} vs school patients share {mm.school_patients.sum()/mm.patients.sum():.2%}")
print(f"school patients per school site {mm.school_patients.sum()/mm.n_school26.sum():.0f} vs all patients per listed site {mm.patients.sum()/tot_sites:.0f} "
      f"ratio {(mm.school_patients.sum()/mm.n_school26.sum())/(mm.patients.sum()/tot_sites):.3f}")
# org-level: does share_full predict visits/site? (ecological, size-adjusted via strata)
mm['size_bin']=pd.qcut(mm.patients,4,labels=['Q1 small','Q2','Q3','Q4 large'])
mm['full_bin']=pd.cut(mm.share_full,[-.01,.4,.6,.8,1.01],labels=['<40% full','40-60%','60-80%','>80%'])
print('\nmedian visits/site by share_full bin:'); print(mm.groupby('full_bin',observed=True).agg(n=('GrantNumber','count'),vps=('visits_per_site','median'),pps=('patients_per_site','median'),fteps=('fte_per_site','median'),vph=('visits_per_sitehr_wk_annualized','median')).round(1).to_string())
print('\nmedian visits/site size_bin x full_bin:'); print(pd.crosstab(mm.size_bin,mm.full_bin,values=mm.visits_per_site,aggfunc='median').round(0).to_string())
print('counts:'); print(pd.crosstab(mm.size_bin,mm.full_bin).to_string())
print('\nmedian visits/site-hr size_bin x full_bin:'); print(pd.crosstab(mm.size_bin,mm.full_bin,values=mm.visits_per_sitehr_wk_annualized,aggfunc='median').round(2).to_string())
print('corr share_full vs visits/site',round(mm[['share_full','visits_per_site']].corr().iloc[0,1],3),
      'vs log visits/site',round(np.corrcoef(mm.share_full,np.log(mm.visits_per_site))[0,1],3),
      'share_school vs patients/site log',round(np.corrcoef(mm.share_school,np.log(mm.patients_per_site))[0,1],3))
mm.to_csv(os.path.join(OUT,'uds_org_capacity.csv'),index=False)
json.dump({'uds_orgs':int(len(org)),'patients':float(org.patients.sum()),'school_patients':float(org.school_patients.sum())},
          open(os.path.join(OUT,'uds_summary.json'),'w'),indent=1)
