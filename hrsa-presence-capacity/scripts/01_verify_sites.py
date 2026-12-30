"""Verify HRSA site tiers, hours distribution, sensitivities, thin-presence, strata.
Inputs (../data/, from scripts/download_data.py): fqhc_sites_fresh.csv
(HRSA register, warehouse snapshot 2026-12-29), chr2025.csv (County
Health Rankings 2025 analytic file) for county denominators.
Outputs: printed summary + ../results/*.csv
Headline tier everywhere: full-tier = permanent + freestanding + >=40h."""
import pandas as pd, numpy as np, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.join(HERE,'..','data'); OUT=os.path.join(HERE,'..','results')
os.makedirs(OUT,exist_ok=True)
CHR=os.path.join(DATA,'chr2025.csv')
df=pd.read_csv(os.path.join(DATA,'fqhc_sites_fresh.csv'),low_memory=False,dtype=str)
print('rows',len(df),'cols',len(df.columns))
print('warehouse create dates:',df['Data Warehouse Record Create Date'].value_counts(dropna=False).head())
print('Site Status:',df['Site Status Description'].value_counts(dropna=False).to_dict())
print('Health Center Type:',df['Health Center Type'].value_counts(dropna=False).to_dict())
print('Location Type:',df['Health Center Location Type Description'].value_counts(dropna=False).to_dict())
print('Setting:',df['Health Center Service Delivery Site Location Setting Description'].value_counts(dropna=False).to_dict())
print('Schedule:',df['Health Center Operational Schedule Description'].value_counts(dropna=False).to_dict())
print('Calendar:',df['Health Center Operating Calendar'].value_counts(dropna=False).to_dict())
print('Operator:',df['Health Center Operator Description'].value_counts(dropna=False).to_dict())
df['hrs']=pd.to_numeric(df['Operating Hours per Week'],errors='coerce')
print('hours: n',df.hrs.notna().sum(),'missing',df.hrs.isna().sum(),'min',df.hrs.min(),'max',df.hrs.max())
print(df.hrs.describe(percentiles=[.05,.1,.25,.5,.75,.9,.95,.99]).round(2).to_string())
for lo,hi in [(0,0),(0.01,8),(8.01,20),(20.01,30),(30.01,34.99),(35,39.99),(40,40),(40.01,50),(50.01,80),(80.01,111.99),(112,167.99),(168,168)]:
    n=int(((df.hrs>=lo)&(df.hrs<=hi)).sum()); print(f'hrs {lo}-{hi}: {n} ({n/len(df):.1%})')
print('hrs==168 by setting:',df[df.hrs==168]['Health Center Service Delivery Site Location Setting Description'].value_counts().to_dict())
print('hrs>80 n',int((df.hrs>80).sum()),'hrs==0 n',int((df.hrs==0).sum()))
perm=df['Health Center Location Type Description']=='Permanent'
free=df['Health Center Service Delivery Site Location Setting Description']=='Freestanding'
school=df['Health Center Service Delivery Site Location Setting Description'].str.contains('School',na=False)
admin=df['Health Center Service Delivery Site Location Setting Description'].str.contains('Administrative',na=False)
print('admin-setting n',int(admin.sum()))
# tier sensitivity grid
rows=[]
for label,mask in [('permanent only',perm),('perm+freestanding',perm&free),
                   ('perm+not-school',perm&~school),('perm+freestanding+not-school',perm&free&~school),
                   ('all sites',pd.Series(True,index=df.index))]:
    for th in [20,30,35,40,45]:
        n=int((mask&(df.hrs>=th)).sum()); rows.append({'definition':label,'min_hrs':th,'n':n,'share':n/len(df)})
    n=int(mask.sum()); rows.append({'definition':label,'min_hrs':0,'n':n,'share':n/len(df)})
tiers=pd.DataFrame(rows); tiers.to_csv(os.path.join(OUT,'tier_sensitivity.csv'),index=False)
print(tiers.pivot(index='definition',columns='min_hrs',values='share').round(4).to_string())
# cross-tabs type x setting, type x hours band
print(pd.crosstab(df['Health Center Location Type Description'],
      df['Health Center Service Delivery Site Location Setting Description']).to_string())
df['hrs_band']=pd.cut(df.hrs,[-1,8,20,30,35,40,50,168],labels=['<=8','9-20','21-30','31-35','36-40','41-50','>50'])
print(pd.crosstab(df['Health Center Location Type Description'],df.hrs_band,normalize='index').round(3).to_string())
print('median hrs by type:',df.groupby('Health Center Location Type Description').hrs.median().to_dict())
print('median hrs by setting:',df.groupby('Health Center Service Delivery Site Location Setting Description').hrs.median().round(1).to_dict())
df['sched_unk']=(df['Health Center Operational Schedule Description']=='Unknown').astype(int)
print('schedule Unknown by type:',df.groupby('Health Center Location Type Description')['sched_unk'].mean().round(3).to_dict())
df['cal_unk']=(df['Health Center Operating Calendar']=='Unknown').astype(int)
print('calendar Unknown by type:',df.groupby('Health Center Location Type Description')['cal_unk'].mean().round(3).to_dict())
print('schedule Unknown by setting:',df.groupby('Health Center Service Delivery Site Location Setting Description')['sched_unk'].mean().round(3).to_dict())
# hours-weighted capacity (site-hours; cap sensitivities)
for cap in [None,60,50,40]:
    h=df.hrs.fillna(0); h=h.clip(upper=cap) if cap else h
    print(f'cap={cap}: total site-hrs/wk {h.sum():.0f} equiv40 {h.sum()/40:.0f} ratio_to_sites {h.sum()/40/len(df):.3f} overstatement_x {len(df)/(h.sum()/40):.3f}')
h=df.hrs.fillna(0).clip(upper=60)
full=perm&free&(df.hrs>=40)
print(f'full-tier sites {full.sum()} ({full.mean():.1%}) share of capped site-hours {h[full].sum()/h.sum():.1%}')
print(f'non-full sites {(~full).sum()} ({(~full).mean():.1%}) share of capped site-hours {h[~full].sum()/h.sum():.1%}')
for label,mask in [('school',school),('seasonal',df['Health Center Location Type Description']=='Seasonal'),
                   ('mobile',df['Health Center Location Type Description']=='Mobile')]:
    print(f'{label}: sites {mask.sum()} ({mask.mean():.1%}) capped-hr share {h[mask].sum()/h.sum():.1%} median hrs {df.loc[mask,"hrs"].median()}')
# county thin-presence under definition variants
df['fips']=df['State and County Federal Information Processing Standard Code'].astype(str).str.strip().str.zfill(5)
chr=pd.read_csv(CHR,low_memory=False,skiprows=[1],dtype={'5-digit FIPS Code':str})
chr=chr[chr['County FIPS Code'].astype(str).str.zfill(3)!='000'].copy(); chr['fips']=chr['5-digit FIPS Code'].astype(str).str.zfill(5); chr=chr.drop_duplicates('fips')
keep=['fips','State Abbreviation','Name','Population raw value','Uninsured raw value','Children in Poverty raw value','% Rural raw value']
c=chr[keep].copy()
for col in keep[3:]: c[col]=pd.to_numeric(c[col],errors='coerce')
variants={
 'perm>=40 any setting': perm&(df.hrs>=40),
 'perm>=35': perm&(df.hrs>=35),
 'perm>=30': perm&(df.hrs>=30),
 'perm+free>=40': perm&free&(df.hrs>=40),
 'any>=40': df.hrs>=40,
 'perm any hrs': perm,
 'perm>=40 non-school': perm&~school&(df.hrs>=40),
}
site_fips=set(df.fips)
out=[]
for name,mask in variants.items():
    cap_fips=set(df.loc[mask,'fips']); thin=site_fips-cap_fips
    sub=c[c.fips.isin(thin)]
    out.append({'definition':name,'thin_counties_all_fips':len(thin),
                'thin_counties_chr':len(sub),'thin_pop_chr':float(sub['Population raw value'].sum()),
                'thin_uninsured_est_chr':float((sub['Population raw value']*sub['Uninsured raw value']).sum())})
    print(out[-1])
pd.DataFrame(out).to_csv(os.path.join(OUT,'thin_presence_sensitivity.csv'),index=False)
# strata attack on prior definition
df['perm40']=(perm&(df.hrs>=40)).astype(int)
df['full40']=(perm&free&(df.hrs>=40)).astype(int)
g=df.groupby('fips').agg(n_sites=('Site Name','count'),n_perm40=('perm40','sum'),n_full40=('full40','sum'),sum_hrs=('hrs','sum'),max_hrs=('hrs','max')).reset_index()
m=c.merge(g,on='fips',how='left')
for col in ['n_sites','n_perm40','n_full40','sum_hrs','max_hrs']: m[col]=m[col].fillna(0)
m['has_site']=m.n_sites>0; m['thin_perm40']=m.has_site&(m.n_perm40==0)
m['thin_fulltier']=m.has_site&(m.n_full40==0); m['thin']=m['thin_perm40']
m.to_csv(os.path.join(OUT,'county_capacity_v2.csv'),index=False)
sub=m[m.has_site].copy()
sub['pop_bin']=pd.cut(sub['Population raw value'],[0,10000,25000,50000,100000,1e9],labels=['<10k','10-25k','25-50k','50-100k','>100k'])
sub['rural_bin']=pd.cut(sub['% Rural raw value'],[-.01,.25,.5,.75,1.01],labels=['<25%','25-50%','50-75%','>75%'])
sub['rural75']=sub['% Rural raw value']>0.75
sub['site_bin']=pd.cut(sub.n_sites,[0,1,2,5,10,1e9],labels=['1','2','3-5','6-10','>10'])
print('thin share by rural bin (unadjusted):'); print(sub.groupby('rural_bin',observed=True).agg(n=('fips','count'),thin=('thin','mean'),med_pop=('Population raw value','median'),med_sites=('n_sites','median')).round(3).to_string())
print('thin share pop_bin x rural75:'); print(pd.crosstab(sub.pop_bin,sub.rural75,values=sub.thin,aggfunc='mean').round(3).to_string())
print('counts pop_bin x rural75:'); print(pd.crosstab(sub.pop_bin,sub.rural75).to_string())
print('thin share by n_sites bin:'); print(sub.groupby('site_bin',observed=True).agg(n=('fips','count'),thin=('thin','mean')).round(3).to_string())
print('thin share pop_bin x site_bin:'); print(pd.crosstab(sub.pop_bin,sub.site_bin,values=sub.thin,aggfunc='mean').round(3).to_string())
# poverty quartile site-level (county child poverty assigned to sites)
q=pd.qcut(c.set_index('fips')['Children in Poverty raw value'],4,labels=['Q1 low','Q2','Q3','Q4 high'])
df['pov_q']=df.fips.map(q); df['full']=(perm&free&(df.hrs>=40)).astype(int)
print('full-tier share by county child-poverty quartile:'); print(df.groupby('pov_q',observed=True).agg(n=('full','size'),full=('full','mean')).round(3).to_string())
df['rural_c']=df.fips.map(c.set_index('fips')['% Rural raw value'])
df['rural_q']=pd.qcut(df.rural_c,4,labels=['Q1 urban','Q2','Q3','Q4 rural'])
print('full-tier share by county %rural quartile (site-level):'); print(df.groupby('rural_q',observed=True).agg(n=('full','size'),full=('full','mean')).round(3).to_string())
# thin counties detail: what sites do they have?
thin_fips=set(sub.loc[sub.thin,'fips']); td=df[df.fips.isin(thin_fips)]
print(f'thin counties {len(thin_fips)} sites in them {len(td)} median sites/county {td.groupby("fips").size().median()}')
print('thin-county site types:',td['Health Center Location Type Description'].value_counts().to_dict())
print('thin-county site settings:',td['Health Center Service Delivery Site Location Setting Description'].value_counts().to_dict())
print('thin-county max hrs distribution:',td.groupby('fips').hrs.max().describe().round(1).to_dict())
print('thin counties by state top:',sub[sub.thin]['State Abbreviation'].value_counts().head(10).to_dict())
print('orgs (BHCMIS) total',df['BHCMIS Organization Identification Number'].nunique(),
      'health center numbers',df['Health Center Number'].nunique())
print('sites per org median',df.groupby('BHCMIS Organization Identification Number').size().median())
json.dump({'n_sites':int(len(df))},open(os.path.join(OUT,'verify_meta.json'),'w'))
