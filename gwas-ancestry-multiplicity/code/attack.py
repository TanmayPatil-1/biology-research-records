import pandas as pd, re, json
ini=pd.read_csv('data/gwas-catalog-ancestry.tsv',sep='\t',dtype=str,low_memory=False)
N="NUMBER OF INDIVDUALS"; ini[N]=pd.to_numeric(ini[N],errors='coerce')
ini=ini[ini.STAGE=='initial']; ini['year']=pd.to_datetime(ini.DATE,errors='coerce').dt.year
ini['euro']=ini["BROAD ANCESTRAL CATEGORY"]=="European"
stu=pd.read_csv('data/gwas-catalog-download-studies-v1.0.3.1.tsv',sep='\t',usecols=['STUDY ACCESSION','COHORT'],dtype=str).drop_duplicates('STUDY ACCESSION')
d=ini.merge(stu,on='STUDY ACCESSION',how='left'); tot=d[N].sum()
def toks(s): return {x.strip() for x in re.split(r'[|,;]',s) if x.strip()} if isinstance(s,str) else set()
d['toks']=d.COHORT.apply(toks); d['ntok']=d.toks.apply(len)
d['ukb']=d.toks.apply(lambda t: bool(t&{'UKB','UKBB'}))
out={}
for name,m in [('ukb_sole_cohort',d.ukb&(d.ntok==1)),('ukb_among_others',d.ukb&(d.ntok>1)),
               ('cohort_missing',d.COHORT.isna()),('cohort_NR_other',d.toks.apply(lambda t: t<={'NR','other'}))]:
    x=d[m]; out[name]=dict(rows=len(x),studies=int(x['STUDY ACCESSION'].nunique()),summed_N=float(x[N].sum()),
      share_pct=float(100*x[N].sum()/tot),euro_pct=float(100*x.loc[x.euro,N].sum()/x[N].sum()) if x[N].sum() else None)
# fractional cohort attribution: split study N equally among tokens
frac_ukb=sum(r[N]/r.ntok for _,r in d[d.ukb].dropna(subset=[N]).iterrows())
out['ukb_fractional_token_split']=dict(summed_N=float(frac_ukb),share_pct=float(100*frac_ukb/tot))
# cohort coverage by band
for lo,hi in [(2005,2016),(2017,2019),(2020,2022),(2023,2026)]:
    x=d[d.year.between(lo,hi)]; out[f'band_{lo}_{hi}']=dict(
      cohort_present_summed_share=float(100*x.loc[x.COHORT.notna(),N].sum()/x[N].sum()),
      ukb_share=float(100*x.loc[x.ukb,N].sum()/x[N].sum()))
# top publication cohort?
pub=d.groupby('PUBMEDID')[N].sum().sort_values(ascending=False)
top=d[d.PUBMEDID==pub.index[0]]
out['top_pub']=dict(share_pct=float(100*pub.iloc[0]/tot),studies=int(top['STUDY ACCESSION'].nunique()),
  cohorts=top.COHORT.value_counts().head(3).to_dict(),years=sorted(top.year.dropna().unique().tolist()))
print(json.dumps(out,indent=1,default=str)); json.dump(out,open('results/attack.json','w'),indent=1,default=str)
