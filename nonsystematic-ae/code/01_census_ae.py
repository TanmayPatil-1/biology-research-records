#!/usr/bin/env python3
"""Census: non-systematic AE assessmentType in ClinicalTrials.gov API v2.
Interventional, hasResults, results first posted 2010-01-01..2025-12-31.
Primary denominator pre-stated: 2018-2024. Aggregates only; no raw dump saved.
"""
import urllib.request, urllib.parse, json, time, statistics, collections, re, hashlib, os, sys

OUT = os.path.dirname(os.path.abspath(__file__))
FIELDS = ",".join([
 "NCTId","LeadSponsorClass","Phase","ResultsFirstPostDate","PrimaryCompletionDate",
 "StudyType","EventsFrequencyThreshold","EventsDescription",
 "SeriousEventAssessmentType","OtherEventAssessmentType",
 "EventGroupTitle","EventGroupSeriousNumAffected","EventGroupSeriousNumAtRisk",
 "EventGroupOtherNumAffected","EventGroupOtherNumAtRisk",
 "EventGroupDeathsNumAffected","EventGroupDeathsNumAtRisk",
 "EnrollmentCount","IsFDARegulatedDrug","InterventionType","DesignAllocation","DesignMasking"])
Y0=int(os.environ.get("Y0","2010")); Y1=int(os.environ.get("Y1","2025"))
SUFFIX=os.environ.get("SUFFIX","")
FILT = ("AREA[HasResults]true AND AREA[StudyType]INTERVENTIONAL AND "
        f"AREA[ResultsFirstPostDate]RANGE[{Y0}-01-01,{Y1}-12-31]")
BASE = "https://clinicaltrials.gov/api/v2/studies"

def fetch_page(token=None):
    p = {'countTotal':'true','pageSize':1000,'format':'json',
         'filter.advanced':FILT,'fields':FIELDS}
    if token: p['pageToken']=token
    url = BASE+'?'+urllib.parse.urlencode(p)
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={'User-Agent':'OpenBiology-audit/1.0 (registry aggregates)'})
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.load(r), url
        except Exception as e:
            print("retry", attempt, e, flush=True); time.sleep(5*(attempt+1))
    raise RuntimeError("fetch failed")

TOTAL_RE = re.compile(r'\b(total|overall|all participants|all subjects|combined|pooled)\b', re.I)
SPONT_RE = re.compile(r'spontaneous|self[- ]report|open[- ]ended|unsolicited|reported by (the )?(participant|patient|subject)', re.I)
SYST_RE  = re.compile(r'systematic|solicited|questionnaire|actively (asked|assessed|monitored)|structured (assessment|interview|question)', re.I)

def classify(types):
    """types: list incl None for missing"""
    typed=[t for t in types if t]
    if not types: return "no_rows"
    if not typed: return "rows_type_missing_all"
    s=set(typed)
    if s=={"NON_SYSTEMATIC_ASSESSMENT"}: return "all_non_systematic"
    if s=={"SYSTEMATIC_ASSESSMENT"}: return "all_systematic"
    return "mixed"

def prop(groups, num, den):
    # exclude obvious pooled-total groups when >1 group and title matches
    gs=groups
    if len(gs)>1:
        kept=[g for g in gs if not TOTAL_RE.search(g.get('title') or '')]
        if kept: gs=kept
    n=sum(g.get(num) or 0 for g in gs if g.get(den))
    d=sum(g.get(den) or 0 for g in gs if g.get(den))
    return (n/d if d>0 else None), n, d, len(groups)-len(gs)

rows=[]; token=None; total=None; pages=0; first_url=None
if os.environ.get("MERGE"):
    import glob
    for fn in sorted(glob.glob(os.path.join(OUT,"rows_*.json"))):
        rows+=json.load(open(fn)); print("merged",fn,len(rows))
    total=len(rows); pages=-1; first_url="merged chunks; see aggregates query note"
while not os.environ.get("MERGE"):
    if False: break
    d,url = fetch_page(token)
    if first_url is None: first_url=url
    if total is None: total=d.get('totalCount')
    pages+=1
    for st in d.get('studies',[]):
        ps=st.get('protocolSection',{}); rs=st.get('resultsSection',{})
        ae=rs.get('adverseEventsModule') or {}
        nct=ps.get('identificationModule',{}).get('nctId')
        rdate=(ps.get('statusModule',{}).get('resultsFirstPostDateStruct') or {}).get('date','')
        pcd=(ps.get('statusModule',{}).get('primaryCompletionDateStruct') or {}).get('date','')
        phases=ps.get('designModule',{}).get('phases') or []
        sponsor=(ps.get('sponsorCollaboratorsModule',{}).get('leadSponsor') or {}).get('class') or 'MISSING'
        ser=[e.get('assessmentType') for e in ae.get('seriousEvents') or []]
        oth=[e.get('assessmentType') for e in ae.get('otherEvents') or []]
        groups=ae.get('eventGroups') or []
        sp,sn,sd,sexcl=prop(groups,'seriousNumAffected','seriousNumAtRisk')
        op,on,od,_=prop(groups,'otherNumAffected','otherNumAtRisk')
        dp,dn,dd,_=prop(groups,'deathsNumAffected','deathsNumAtRisk')
        desc=ae.get('description') or ''
        rows.append(dict(
            nct=nct, year=int(rdate[:4]) if rdate[:4].isdigit() else None,
            pcd_year=int(pcd[:4]) if pcd[:4].isdigit() else None,
            sponsor=sponsor, phases="+".join(phases) if phases else "MISSING",
            phase_key=("PHASE3" if "PHASE3" in phases else "PHASE2" if "PHASE2" in phases
                       else "PHASE1" if "PHASE1" in phases else "PHASE4" if "PHASE4" in phases
                       else phases[0] if phases else "MISSING"),
            threshold=ae.get('frequencyThreshold'),
            ae_module=bool(ae), n_ser_rows=len(ser), n_oth_rows=len(oth),
            n_typed=sum(1 for t in ser+oth if t), n_missing_type=sum(1 for t in ser+oth if not t),
            cls=classify(ser+oth), cls_serious=classify(ser), cls_other=classify(oth),
            serious_prop=sp, serious_num=sn, serious_den=sd,
            other_prop=op, other_num=on, other_den=od,
            deaths_prop=dp, n_groups=len(groups), n_pooled_excluded=sexcl,
            enrollment=(ps.get('designModule',{}).get('enrollmentInfo') or {}).get('count'),
            fda_drug=(ps.get('oversightModule') or {}).get('isFdaRegulatedDrug'),
            interventions=sorted({i.get('type') for i in (ps.get('armsInterventionsModule') or {}).get('interventions') or [] if i.get('type')}),
            desc_present=bool(desc.strip()),
            desc_spont=bool(SPONT_RE.search(desc)), desc_syst=bool(SYST_RE.search(desc)),
            desc_len=len(desc),
            hash=hashlib.sha256((nct or '').encode()).hexdigest()[:12]))
    print(f"page {pages} cum {len(rows)}/{total}", flush=True)
    token=d.get('nextPageToken')
    if not token: break
    time.sleep(0.35)

assert len(rows)==total, (len(rows), total)
if SUFFIX and not os.environ.get("MERGE"):
    json.dump(rows, open(os.path.join(OUT,f"rows_{SUFFIX}.json"),"w"))
    print("CHUNK DONE",SUFFIX,len(rows)); sys.exit(0)
assert len({r['nct'] for r in rows})==len(rows), "dup NCT"

def era(y):
    if y is None: return "unknown"
    if y<=2012: return "2010-12"
    if y<=2017: return "2013-17"
    if y<=2020: return "2018-20"
    if y<=2024: return "2021-24"
    return "2025"
for r in rows: r['era']=era(r['year'])

def summ(sub):
    n=len(sub); c=collections.Counter(r['cls'] for r in sub)
    typed=[r for r in sub if r['cls'] in ('all_non_systematic','all_systematic','mixed')]
    out={'n':n,'class_counts':dict(c),
         'pct_of_n':{k:round(100*v/n,2) if n else None for k,v in c.items()},
         'n_typed_trials':len(typed)}
    if typed:
        for k in ('all_non_systematic','all_systematic','mixed'):
            out[k+'_pct_of_typed']=round(100*c.get(k,0)/len(typed),2)
        out['any_non_pct_of_typed']=round(100*(c.get('all_non_systematic',0)+c.get('mixed',0))/len(typed),2)
    tot_rows=sum(r['n_ser_rows']+r['n_oth_rows'] for r in sub)
    miss=sum(r['n_missing_type'] for r in sub)
    out['ae_rows']=tot_rows; out['rows_missing_type_pct']=round(100*miss/tot_rows,2) if tot_rows else None
    return out

def by(key, sub):
    g=collections.defaultdict(list)
    for r in sub: g[str(r[key])].append(r)
    return {k:summ(v) for k,v in sorted(g.items())}

primary=[r for r in rows if r['year'] and 2018<=r['year']<=2024]
typed_primary=[r for r in primary if r['cls'] in ('all_non_systematic','all_systematic','mixed')]

def rate_stats(sub, field):
    vals=sorted(r[field] for r in sub if r[field] is not None)
    if not vals: return {'n':0}
    q=lambda p: vals[min(len(vals)-1,int(p*len(vals)))]
    num=sum(r.get(field.replace('_prop','_num')) or 0 for r in sub if r[field] is not None)
    den=sum(r.get(field.replace('_prop','_den')) or 0 for r in sub if r[field] is not None)
    return {'n_trials':len(vals),'median_pct':round(100*statistics.median(vals),2),
            'q1_pct':round(100*q(0.25),2),'q3_pct':round(100*q(0.75),2),
            'mean_trial_pct':round(100*statistics.mean(vals),2),
            'zero_share_pct':round(100*sum(1 for v in vals if v==0)/len(vals),2),
            'pooled_participant_pct':round(100*num/den,2) if den else None,
            'pooled_num':num,'pooled_den':den}

def contrast(sub, label):
    out={'label':label}
    for cls in ('all_non_systematic','all_systematic','mixed'):
        s=[r for r in sub if r['cls']==cls]
        out[cls]={'n':len(s),'serious':rate_stats(s,'serious_prop'),
                  'other':rate_stats(s,'other_prop'),'deaths':rate_stats(s,'deaths_prop'),
                  'median_enrollment':statistics.median([r['enrollment'] for r in s if r['enrollment']]) if any(r['enrollment'] for r in s) else None,
                  'median_ser_rows':statistics.median([r['n_ser_rows'] for r in s]) if s else None,
                  'median_oth_rows':statistics.median([r['n_oth_rows'] for r in s]) if s else None}
    return out

def thr_key(r):
    t=r['threshold']
    if t is None: return 'missing'
    try: v=float(t)
    except: return 'non_numeric:'+str(t)
    return '0' if v==0 else 'gt0_lt5' if v<5 else '5' if v==5 else 'gt5'
for r in rows: r['thr']=thr_key(r)

agg={
 'snapshot_note':'fetched via API v2; interventional hasResults results-first-posted 2010-2025 (see file mtime / rerun log for fetch date)',
 'query_url_first_page':first_url,'filter':FILT,'fields':FIELDS,
 'totalCount':total,'fetched':len(rows),'pages':pages,
 'all_2010_2025':summ(rows),'primary_2018_2024':summ(primary),
 'by_era':by('era',rows),'by_year':by('year',rows),
 'primary_by_sponsor':by('sponsor',primary),
 'primary_by_phase_key':by('phase_key',primary),
 'primary_by_phases_exact':by('phases',primary),
 'primary_by_threshold':by('thr',primary),
 'primary_by_fda_drug':by('fda_drug',primary),
 'primary_serious_table_class':dict(collections.Counter(r['cls_serious'] for r in primary)),
 'primary_other_table_class':dict(collections.Counter(r['cls_other'] for r in primary)),
 'primary_serious_x_other_class':{f"{a} | {b}":v for (a,b),v in sorted(collections.Counter((r['cls_serious'],r['cls_other']) for r in primary).items())},
 'primary_threshold_raw_top':collections.Counter(str(r['threshold']) for r in primary).most_common(15),
 'primary_contrast_overall':contrast(primary,'2018-2024 all'),
 'contrast_by_phase':{p:contrast([r for r in primary if r['phase_key']==p],p)
                      for p in ('PHASE1','PHASE2','PHASE3','PHASE4','NA')},
 'contrast_by_threshold':{t:contrast([r for r in primary if r['thr']==t],t)
                          for t in ('0','gt0_lt5','5','missing')},
 'contrast_phase23_fda_drug':contrast([r for r in primary if r['phase_key'] in ('PHASE2','PHASE3') and r['fda_drug'] is True],'P2/3 FDA drug'),
 'contrast_phase23_fda_drug_thr5':contrast([r for r in primary if r['phase_key'] in ('PHASE2','PHASE3') and r['fda_drug'] is True and r['thr']=='5'],'P2/3 FDA thr5'),
 'contrast_phase23_fda_drug_thr0':contrast([r for r in primary if r['phase_key'] in ('PHASE2','PHASE3') and r['fda_drug'] is True and r['thr']=='0'],'P2/3 FDA thr0'),
 'contrast_by_sponsor':{s:contrast([r for r in primary if r['sponsor']==s],s)
                        for s in ('INDUSTRY','OTHER','NIH','FED','NETWORK')},
 'desc_lexicon_primary':{},
 'pooled_group_exclusions_primary':sum(1 for r in primary if r['n_pooled_excluded']>0),
 'handcheck_ncts':{},
}
for cls in ('all_non_systematic','all_systematic','mixed','no_rows','rows_type_missing_all'):
    s=[r for r in primary if r['cls']==cls]
    agg['desc_lexicon_primary'][cls]={
      'n':len(s),'desc_present_pct':round(100*sum(r['desc_present'] for r in s)/len(s),2) if s else None,
      'desc_spont_word_pct':round(100*sum(r['desc_spont'] for r in s)/len(s),2) if s else None,
      'desc_syst_word_pct':round(100*sum(r['desc_syst'] for r in s)/len(s),2) if s else None,
      'desc_both_pct':round(100*sum(r['desc_spont'] and r['desc_syst'] for r in s)/len(s),2) if s else None}
    agg['handcheck_ncts'][cls]=[r['nct'] for r in sorted(s,key=lambda x:x['hash'])[:15]]
# discordant-description examples (hash order)
agg['desc_discordant_examples']={
 'all_non_but_desc_syst_only':[r['nct'] for r in sorted(primary,key=lambda x:x['hash'])
   if r['cls']=='all_non_systematic' and r['desc_syst'] and not r['desc_spont']][:15],
 'all_sys_but_desc_spont_only':[r['nct'] for r in sorted(primary,key=lambda x:x['hash'])
   if r['cls']=='all_systematic' and r['desc_spont'] and not r['desc_syst']][:15]}
# intervention-type cut (drug-containing vs not)
agg['primary_drug_intervention']={
 'has_DRUG_or_BIOLOGICAL':summ([r for r in primary if {'DRUG','BIOLOGICAL'} & set(r['interventions'])]),
 'no_DRUG_or_BIOLOGICAL':summ([r for r in primary if not ({'DRUG','BIOLOGICAL'} & set(r['interventions']))])}
# PCD era within primary
agg['primary_by_pcd_era']={k:summ([r for r in primary if (r['pcd_year'] or 0)>=2017]) if k=='pcd>=2017'
                           else summ([r for r in primary if r['pcd_year'] and r['pcd_year']<2017])
                           for k in ('pcd>=2017','pcd<2017')}

with open(os.path.join(OUT,'aggregates.json'),'w') as f: json.dump(agg,f,indent=1)
# trial-level derived rows (no free text) for reproducibility of aggregates
import csv
with open(os.path.join(OUT,'trial_rows.csv'),'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=[k for k in rows[0] if k not in ('interventions',)])
    w.writeheader()
    for r in rows: w.writerow({k:v for k,v in r.items() if k!='interventions'})
print(json.dumps({'primary':agg['primary_2018_2024'],'by_era':agg['by_era']},indent=1))
