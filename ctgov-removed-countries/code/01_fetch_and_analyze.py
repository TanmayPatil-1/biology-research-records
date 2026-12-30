#!/usr/bin/env python3
"""Removed-countries census. ClinicalTrials.gov API v2.
Kill criteria pre-stated in ../PRESTATE.md before the original pull.
Primary: interventional StartDate 2015-2022. Secondary 2010-2014, 2023-2024
(reported separately, never pooled into the headline).
Denominator ever-multicountry: |current LocationCountry set UNION removedCountries|>=2.
Numerator: removedCountries non-empty ("removed from the record" only).
Usage: 01_fetch_and_analyze.py SCRATCH_DIR RESULTS_DIR
Compact per-trial cache rows live only in SCRATCH_DIR/cache (outside the
package tree, enforced by reproduce.sh); RESULTS_DIR receives aggregates
only (summary.json, tables.csv). No per-trial rows are written to results.
"""
import urllib.request, urllib.parse, urllib.error, json, time, collections, statistics, os, csv, gzip, random, math, datetime

BASE="https://clinicaltrials.gov/api/v2/studies"
import sys
if len(sys.argv)!=3:
    raise SystemExit("usage: 01_fetch_and_analyze.py SCRATCH_DIR RESULTS_DIR")
SCRATCH=os.path.join(os.path.abspath(sys.argv[1]),"cache")
RESULTS=os.path.abspath(sys.argv[2])
os.makedirs(SCRATCH,exist_ok=True); os.makedirs(RESULTS,exist_ok=True)
FIELDS=",".join(["NCTId","LeadSponsorClass","Phase","OverallStatus","StartDate",
 "PrimaryCompletionDate","CompletionDate","LastUpdatePostDate","StudyFirstPostDate",
 "EnrollmentCount","EnrollmentType","LocationCountry","RemovedCountry","StudyType",
 "InterventionType","HasResults"])

def get(url):
    for a in range(5):
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'OpenBiology-audit/1.0 (registry aggregates)'})
            with urllib.request.urlopen(req,timeout=180) as r: return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code==429: raise RuntimeError("429 rate limit - hard stop")
            print("retry",a,e,flush=True); time.sleep(5*(a+1))
        except Exception as e:
            print("retry",a,e,flush=True); time.sleep(5*(a+1))
    raise RuntimeError("fetch failed "+url)

CACHE_REUSED=[]
def fetch_year(y):
    cache=os.path.join(SCRATCH,f"rows-{y}.csv.gz")
    meta_p=os.path.join(SCRATCH,f"rows-{y}.meta.json")
    if os.path.exists(cache) and os.path.exists(meta_p):
        rows=list(csv.DictReader(gzip.open(cache,'rt')))
        meta=json.load(open(meta_p)); assert len(rows)==meta['totalCount'],(y,len(rows),meta)
        CACHE_REUSED.append(y); print(y,"cache",len(rows),flush=True); return rows,meta
    filt=f"AREA[StudyType]INTERVENTIONAL AND AREA[StartDate]RANGE[{y}-01-01,{y}-12-31]"
    rows=[]; token=None; total=None
    while True:
        p={'countTotal':'true','pageSize':1000,'format':'json','filter.advanced':filt,'fields':FIELDS}
        if token: p['pageToken']=token
        d=get(BASE+'?'+urllib.parse.urlencode(p))
        if total is None: total=d.get('totalCount')
        for s in d.get('studies',[]):
            ps=s.get('protocolSection',{}); sm=ps.get('statusModule',{})
            locs=(ps.get('contactsLocationsModule') or {}).get('locations') or []
            cur=sorted({l.get('country') for l in locs if l.get('country')})
            rem=(s.get('derivedSection',{}).get('miscInfoModule',{}) or {}).get('removedCountries') or []
            enr=(ps.get('designModule',{}).get('enrollmentInfo') or {})
            rows.append({
             'nct':ps['identificationModule']['nctId'],'start_year':y,
             'start':(sm.get('startDateStruct') or {}).get('date',''),
             'status':sm.get('overallStatus',''),
             'sponsor':(ps.get('sponsorCollaboratorsModule',{}).get('leadSponsor') or {}).get('class') or 'MISSING',
             'phases':"/".join(ps.get('designModule',{}).get('phases') or []) or 'MISSING',
             'enrollment':enr.get('count',''),'enrollment_type':enr.get('type',''),
             'has_results':str(bool(s.get('hasResults'))),
             'last_update':(sm.get('lastUpdatePostDateStruct') or {}).get('date',''),
             'n_locations':len(locs),'current':";".join(cur),'removed':";".join(rem)})
        token=d.get('nextPageToken')
        if not token: break
        time.sleep(0.3)
    assert len(rows)==total,(y,len(rows),total)
    assert len({r['nct'] for r in rows})==len(rows),y
    with gzip.open(cache,'wt',newline='') as fh:
        w=csv.DictWriter(fh,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    meta={'year':y,'totalCount':total,'fetched':len(rows)}
    json.dump(meta,open(meta_p,'w'),indent=2)
    print(y,"fetched",len(rows),flush=True)
    return rows,meta

def pct(n,d): return round(100*n/d,2) if d else None
def wilson(n,d):
    if not d: return None
    p=n/d; z=1.96; den=1+z*z/d; c=(p+z*z/(2*d))/den
    h=z*math.sqrt(p*(1-p)/d+z*z/(4*d*d))/den
    return [round(100*(c-h),2),round(100*(c+h),2)]
def rate(n,d): return {'removed':n,'denominator':d,'pct':pct(n,d),'wilson95':wilson(n,d)}

NAME_PAIRS=[("Turkey","Türkiye"),("Turkey","Turkey (Türkiye)"),("Türkiye","Turkey (Türkiye)"),
 ("Czechia","Czech Republic"),("North Macedonia","Macedonia"),("Eswatini","Swaziland"),
 ("Timor-Leste","East Timor"),("Cabo Verde","Cape Verde"),("Myanmar","Burma"),
 ("Russia","Russian Federation"),("South Korea","Korea, Republic of"),("Vietnam","Viet Nam"),
 ("Iran","Iran, Islamic Republic of"),("Moldova","Republic of Moldova"),
 ("Tanzania","United Republic of Tanzania"),("Syria","Syrian Arab Republic"),
 ("Laos","Lao People's Democratic Republic"),("Brunei","Brunei Darussalam"),
 ("Venezuela","Venezuela, Bolivarian Republic of"),("Bolivia","Bolivia, Plurinational State of"),
 ("Serbia","Serbia and Montenegro"),("Serbia","Federal Republic of Yugoslavia"),
 ("Serbia and Montenegro","Federal Republic of Yugoslavia"),("Montenegro","Serbia and Montenegro"),
 ("Sudan","South Sudan"),("Netherlands","Netherlands Antilles")]

def enrich(r):
    cur=set(filter(None,r['current'].split(';'))); rem=set(filter(None,r['removed'].split(';')))
    r['_cur']=cur; r['_rem']=rem; r['_ever']=cur|rem
    return r

def strata(rows,keyfn):
    agg=collections.defaultdict(lambda:[0,0])
    for r in rows:
        if len(r['_ever'])>=2:
            k=keyfn(r); agg[k][1]+=1; agg[k][0]+= 1 if r['_rem'] else 0
    return {str(k):rate(v[0],v[1]) for k,v in sorted(agg.items(),key=lambda x:-x[1][1])}

def cohort_summary(rows,label):
    rows=[enrich(r) for r in rows]
    em=[r for r in rows if len(r['_ever'])>=2]
    rem=[r for r in em if r['_rem']]
    all_rem=[r for r in rows if r['_rem']]
    out={'label':label,'n_interventional':len(rows),
      'ever_multicountry':rate(len(rem),len(em)),
      'ever_multicountry_share_of_all_pct':pct(len(em),len(rows)),
      'removed_share_of_all_pct':pct(len(rem),len(rows)),
      'any_removed_all_trials_n':len(all_rem),
      'ever_ge1_removed_share':rate(len(all_rem),len([r for r in rows if len(r['_ever'])>=1])),
      'ever_single_country_removed_n':sum(1 for r in all_rem if len(r['_ever'])==1),
      'zero_current_countries_removed_n':sum(1 for r in all_rem if len(r['_cur'])==0),
      'zero_current_locations_removed_n':sum(1 for r in all_rem if int(r['n_locations'])==0),
      'no_current_no_removed_n':sum(1 for r in rows if not r['_ever']),
      'by_start_year':strata(rows,lambda r:r['start_year']),
      'by_sponsor':strata(rows,lambda r:r['sponsor']),
      'by_phase':strata(rows,lambda r:r['phases']),
      'by_status':strata(rows,lambda r:r['status']),
      'status_mix_removed':dict(collections.Counter(r['status'] for r in rem).most_common()),
      'status_mix_evermulti_not_removed':dict(collections.Counter(r['status'] for r in em if not r['_rem']).most_common()),
      'n_removed_dist':dict(sorted(collections.Counter(len(r['_rem']) for r in rem).items())),
      'removed_ge2_n':sum(1 for r in rem if len(r['_rem'])>=2),
      'removed_ge3_n':sum(1 for r in rem if len(r['_rem'])>=3),
      'median_removed_per_removed_trial':statistics.median([len(r['_rem']) for r in rem]) if rem else None,
      'median_ever_countries_evermulti':statistics.median([len(r['_ever']) for r in em]) if em else None,
      'median_ever_countries_removed':statistics.median([len(r['_ever']) for r in rem]) if rem else None,
      'median_share_ever_removed_among_removed':round(statistics.median([len(r['_rem'])/len(r['_ever']) for r in rem]),4) if rem else None,
      'country_trial_instances':{
        'ever_instances':sum(len(r['_ever']) for r in em),
        'removed_instances':sum(len(r['_rem']) for r in em),
        'removed_pct_of_ever_instances':pct(sum(len(r['_rem']) for r in em),sum(len(r['_ever']) for r in em))},
      'overlap_removed_intersect_current_n':sum(1 for r in rem if r['_rem']&r['_cur']),
      'overlap_examples_country_counts':dict(collections.Counter(c for r in rem for c in (r['_rem']&r['_cur'])).most_common(10)),
      'current_country_count_among_removed':dict(sorted(collections.Counter(str(min(len(r['_cur']),5)) if len(r['_cur'])<5 else '5+' for r in rem).items())),
      'has_results_removed_pct':pct(sum(1 for r in rem if r['has_results']=='True'),len(rem)),
      'has_results_evermulti_not_removed_pct':pct(sum(1 for r in em if not r['_rem'] and r['has_results']=='True'),len(em)-len(rem)),
    }
    # ever-country-count bins (mechanical opportunity check)
    def binfn(r):
        n=len(r['_ever']); return '2' if n==2 else '3-4' if n<=4 else '5-9' if n<=9 else '10+'
    out['by_ever_country_count_bin']=strata(rows,binfn)
    out['by_sponsor_x_everbin']={s:strata([r for r in rows if r['sponsor']==s],binfn)
                                 for s in ['INDUSTRY','OTHER'] if any(r['sponsor']==s for r in rows)}
    out['by_sponsor_x_phase']={}
    for s in ['INDUSTRY','OTHER','NIH','FED','NETWORK']:
        sub=[r for r in rows if r['sponsor']==s]
        if sub: out['by_sponsor_x_phase'][s]=strata(sub,lambda r:r['phases'])
    # enrollment medians
    for name,sub in [('removed',rem),('evermulti_not_removed',[r for r in em if not r['_rem']])]:
        vals=[int(r['enrollment']) for r in sub if str(r['enrollment']).isdigit()]
        out[f'median_enrollment_{name}']=statistics.median(vals) if vals else None
        out[f'enrollment_n_{name}']=len(vals)
    # name-change pairs: one in removed, other in current (or vice versa)
    pair_counts={}
    for a,b in NAME_PAIRS:
        n=sum(1 for r in rem if (a in r['_rem'] and b in r['_cur']) or (b in r['_rem'] and a in r['_cur']))
        if n: pair_counts[f"{a} <-> {b}"]=n
    out['name_change_pair_trials']=pair_counts
    out['name_change_pair_any_n']=sum(1 for r in rem if any(
        (a in r['_rem'] and b in r['_cur']) or (b in r['_rem'] and a in r['_cur']) for a,b in NAME_PAIRS))
    # per-country ever-present rates within ever-multicountry
    ever_c=collections.Counter(); rem_c=collections.Counter(); cur_c=collections.Counter()
    for r in em:
        ever_c.update(r['_ever']); rem_c.update(r['_rem']); cur_c.update(r['_cur'])
    countries=[]
    for c,n in ever_c.items():
        countries.append({'country':c,'ever_present':n,'removed':rem_c.get(c,0),
                          'current':cur_c.get(c,0),'removed_pct_of_ever':pct(rem_c.get(c,0),n)})
    out['per_country_top_by_removed_count']=sorted(countries,key=lambda x:-x['removed'])[:25]
    out['per_country_top_rate_ever_ge1000']=sorted([c for c in countries if c['ever_present']>=1000],
                                                  key=lambda x:-x['removed_pct_of_ever'])[:25]
    out['per_country_top_rate_ever_ge500']=sorted([c for c in countries if c['ever_present']>=500],
                                                 key=lambda x:-x['removed_pct_of_ever'])[:25]
    out['per_country_bottom_rate_ever_ge1000']=sorted([c for c in countries if c['ever_present']>=1000],
                                                     key=lambda x:x['removed_pct_of_ever'])[:15]
    for c in ['United States','China','Russia','Ukraine','Germany','United Kingdom','India','Canada']:
        out.setdefault('per_country_named',{})[c]=next((x for x in countries if x['country']==c),None)
    out['distinct_ever_countries']=len(ever_c)
    out['distinct_removed_countries']=len(rem_c)

    def inst(rows_sub):
        e=sum(len(r['_ever']) for r in rows_sub if len(r['_ever'])>=2)
        rm=sum(len(r['_rem']) for r in rows_sub if len(r['_ever'])>=2)
        return {'removed_instances':rm,'ever_instances':e,'removed_pct':pct(rm,e)}
    out['instance_by_start_year']={str(y):inst([r for r in rows if int(r['start_year'])==y])
                                   for y in sorted({int(r['start_year']) for r in rows})}
    for nm,ys in [('sens_2017_2022',range(2017,2023)),('sens_2015_2016',range(2015,2017))]:
        sub=[r for r in rows if int(r['start_year']) in ys]
        ems=[r for r in sub if len(r['_ever'])>=2]
        if ems: out[nm]={'trial':rate(sum(1 for r in ems if r['_rem']),len(ems)),'instance':inst(sub)}
    cur_multi=[r for r in rows if len(r['_cur'])>=2]
    out['currently_multicountry_sensitivity']={
      'trial':rate(sum(1 for r in cur_multi if r['_rem']),len(cur_multi)),
      'removed_trials_current_lt2_n':sum(1 for r in rem if len(r['_cur'])<2),
      'note':'Denominator by current countries only; ever-multicountry headline includes trials entering via removed countries.'}
    tot_inst=sum(len(r['_rem']) for r in rem)
    out['clustering']={
      'removed_ge5_trials_n':sum(1 for r in rem if len(r['_rem'])>=5),
      'removed_ge5_instances':sum(len(r['_rem']) for r in rem if len(r['_rem'])>=5),
      'removed_ge5_instance_share_pct':pct(sum(len(r['_rem']) for r in rem if len(r['_rem'])>=5),tot_inst),
      'removed_ge2_instance_share_pct':pct(sum(len(r['_rem']) for r in rem if len(r['_rem'])>=2),tot_inst),
      'note':'Country instances cluster within trials; instance share is descriptive, not independent.'}
    zc=[r for r in all_rem if len(r['_cur'])==0]
    out['zero_current_composition']={'n':len(zc),
      'ever_single_n':sum(1 for r in zc if len(r['_ever'])==1),
      'ever_multicountry_inside_headline_n':sum(1 for r in zc if len(r['_ever'])>=2),
      'status_mix':dict(collections.Counter(r['status'] for r in zc).most_common())}
    def fine_bin(r):
        n=len(r['_ever'])
        return '2' if n==2 else '3' if n==3 else '4' if n==4 else '5-6' if n<=6 else '7-9' if n<=9 else '10-14' if n<=14 else '15+'
    def standardized(keyfn):
        cells=collections.defaultdict(lambda:collections.defaultdict(lambda:[0,0]))
        pooled=collections.Counter()
        for r in em:
            k=keyfn(r); pooled[k]+=1
            if r['sponsor'] in ('INDUSTRY','OTHER'):
                cells[r['sponsor']][k][1]+=1; cells[r['sponsor']][k][0]+=1 if r['_rem'] else 0
        res2={}
        for sp in ('INDUSTRY','OTHER'):
            est=0.0; used=0
            for k,w in pooled.items():
                n,d=cells[sp].get(k,[0,0])
                if d: est+=w*(n/d); used+=w
            res2[sp]=round(100*est/used,2) if used else None
        res2['gap_pp']=round(res2['INDUSTRY']-res2['OTHER'],2)
        return res2
    out['sponsor_standardized']={
      'crude_gap_pp':round(out['by_sponsor']['INDUSTRY']['pct']-out['by_sponsor']['OTHER']['pct'],2)
        if 'INDUSTRY' in out['by_sponsor'] and 'OTHER' in out['by_sponsor'] else None,
      'footprint_fine_bins':standardized(fine_bin),
      'status_x_footprint_coarse':standardized(lambda r:(r['status'],binfn(r))),
      'instance_by_sponsor':{sp:inst([r for r in rows if r['sponsor']==sp]) for sp in ('INDUSTRY','OTHER')},
      'note':'Direct standardization to pooled ever-multicountry mix; residual is finer-footprint/era-confounded.'}
    out['name_change_pair_any_all_removed_n']=sum(1 for r in all_rem if any(
        (a in r['_rem'] and b in r['_cur']) or (b in r['_rem'] and a in r['_cur']) for a,b in NAME_PAIRS))
    out['name_change_pairs_checked']=len(NAME_PAIRS)
    return out,em,rem

def write_tables(res,path):
    cohorts=['primary_2015_2022','secondary_2010_2014','secondary_2023_2024']
    with open(path,'w',newline='') as fh:
        w=csv.writer(fh); w.writerow(['cohort','stratum_type','stratum','removed','denominator','pct'])
        for label in cohorts:
            s=res[label]
            w.writerow([label,'headline','ever_multicountry',s['ever_multicountry']['removed'],
                        s['ever_multicountry']['denominator'],s['ever_multicountry']['pct']])
            for typ in ['by_start_year','by_sponsor','by_phase','by_status','by_ever_country_count_bin']:
                for k,v in s[typ].items(): w.writerow([label,typ,k,v['removed'],v['denominator'],v['pct']])
            for c in s['per_country_top_by_removed_count']:
                w.writerow([label,'per_country_top_count',c['country'],c['removed'],c['ever_present'],c['removed_pct_of_ever']])

def handcheck(primary_removed):
    """Seeded sample re-fetched as single full records; counts only.
    Validates field extraction, NOT version history (history endpoints
    returned 404/403 in the original probe and were not bypassed)."""
    rng=random.Random(20261230)
    sample=rng.sample(sorted(primary_removed,key=lambda r:r['nct']),30)
    cur_match=rem_match=0
    for s in sample:
        d=get(f"https://clinicaltrials.gov/api/v2/studies/{s['nct']}")
        ps=d.get('protocolSection',{})
        locs=(ps.get('contactsLocationsModule') or {}).get('locations') or []
        cur=sorted({l.get('country') for l in locs if l.get('country')})
        rem=sorted((d.get('derivedSection',{}).get('miscInfoModule',{}) or {}).get('removedCountries') or [])
        cur_match+= cur==sorted(s['_cur']); rem_match+= rem==sorted(s['_rem'])
        time.sleep(0.4)
    return {'seed':20261230,'n':len(sample),'current_match':cur_match,
            'removed_match':rem_match,
            'history_endpoint_probe_recorded_2026_12_30_not_rerun':{'v2_history':'404','internal_history':'403 (not bypassed)'},
            'note':'Extraction concordance only; record-history validation owed '
                   '(see README Pending gates). No per-trial rows or NCT list '
                   'shipped; aggregates only.'}

def main():
    version=get("https://clinicaltrials.gov/api/v2/version")
    print("version",version,flush=True)
    all_rows=[]; metas={}
    for y in range(2010,2025):
        rows,meta=fetch_year(y); all_rows+=rows; metas[str(y)]=meta
    assert len({r['nct'] for r in all_rows})==len(all_rows)
    res={'snapshot':{'run_date':datetime.date.today().isoformat(),'api_version':version,
                     'fields':FIELDS,'year_totals':metas,'n_2010_2024':len(all_rows),'cache_reused_years':CACHE_REUSED},
         'definitions':{'primary':'interventional, StartDate 2015-2022',
           'ever_multicountry':'|current LocationCountry UNION removedCountries|>=2',
           'removed':'removedCountries non-empty (all facilities in that country removed from record)'}}
    cohorts={'primary_2015_2022':[r for r in all_rows if 2015<=int(r['start_year'])<=2022],
             'secondary_2010_2014':[r for r in all_rows if 2010<=int(r['start_year'])<=2014],
             'secondary_2023_2024':[r for r in all_rows if 2023<=int(r['start_year'])<=2024]}
    primary_removed=None
    for label,rows in cohorts.items():
        summary,em,rem=cohort_summary([dict(r) for r in rows],label)
        res[label]=summary
        if label.startswith('primary'): primary_removed=rem
        print(label,summary['n_interventional'],summary['ever_multicountry'],flush=True)
    res['handcheck_validation']=handcheck(primary_removed)
    with open(os.path.join(RESULTS,'summary.json'),'w') as fh:
        json.dump(res,fh,indent=2); fh.write("\n")
    write_tables(res,os.path.join(RESULTS,'tables.csv'))
    print(json.dumps(res['primary_2015_2022']['ever_multicountry'],indent=2))

if __name__=='__main__': main()
