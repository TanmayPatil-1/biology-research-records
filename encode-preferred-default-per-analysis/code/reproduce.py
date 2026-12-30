"""ENCODE preferred_default census + default_analysis join (aggregates only).
Re-queries public portal metadata (www.encodeproject.org); counts drift as
the portal updates, so compare ratios/shares with results/results.json
(2026-12-30 snapshot), not absolute totals. No file downloads.
Writes results/reproduced-results.json; never overwrites the snapshot."""
import pathlib
import requests, collections, json, statistics
from datetime import date
S=requests.Session(); S.headers['User-Agent']='openbiology-hunt/1.0 (aggregate census)'
def fetch(p):
    r=S.get('https://www.encodeproject.org/search/',params={**p,'format':'json','limit':'all'},timeout=180)
    r.raise_for_status(); return r.json()['@graph']
def total(p):
    r=S.get('https://www.encodeproject.org/search/',params={**p,'format':'json','limit':'0'},timeout=60)
    if r.status_code==404: return 0
    r.raise_for_status(); return r.json()['total']
def census(assay, fmt):
    files=fetch({'type':'File','status':'released','preferred_default':'true','assembly':'GRCh38',
        'assay_title':assay,'file_format':fmt,
        'field':['accession','dataset','output_type','analyses','date_created','file_size','md5sum','biological_replicates']})
    exps=fetch({'type':'Experiment','assay_title':assay,'field':['accession','default_analysis']})
    default={('/experiments/%s/'%e['accession']):e.get('default_analysis') for e in exps}
    by=collections.defaultdict(list)
    for f in files:
        ans=f.get('analyses') or []
        f['_in']=any(a['@id']==default.get(f['dataset']) for a in ans)
        f['_an_status']=tuple(sorted(set(a.get('status') for a in ans)))
        by[f['dataset']].append(f)
    multi={d:v for d,v in by.items() if len(v)>1}
    in_def=[f for f in files if f['_in']]; out_def=[f for f in files if not f['_in']]
    ds_in=sum(1 for v in by.values() if any(f['_in'] for f in v))
    gaps=[]; ratios=[]
    for v in multi.values():
        ds=sorted(f['date_created'][:10] for f in v)
        gaps.append((date.fromisoformat(ds[-1])-date.fromisoformat(ds[0])).days)
        sz=sorted(f['file_size'] for f in v if f.get('file_size'))
        if len(sz)>1 and sz[0]>0: ratios.append(sz[-1]/sz[0])
    # output_type-restricted naive subsets
    ot_sub={}
    for ot in sorted(set(f['output_type'] for f in files)):
        sub=[f for f in files if f['output_type']==ot]
        ot_sub[ot]={'files':len(sub),'datasets':len(set(f['dataset'] for f in sub))}
    return {
      'files':len(files),'datasets':len(by),'files_per_dataset':round(len(files)/len(by),3) if by else None,
      'multi_datasets':len(multi),'multi_share':round(len(multi)/len(by),4) if by else None,
      'same_output_type_multi':sum(1 for v in multi.values() if len(set(f['output_type'] for f in v))==1),
      'in_default_files':len(in_def),'non_default_files':len(out_def),
      'non_default_share_files':round(len(out_def)/len(files),4) if files else None,
      'datasets_with_in_default':ds_in,'excess_within_default':len(in_def)-ds_in,
      'multi_exactly_one_in':sum(1 for v in multi.values() if sum(f['_in'] for f in v)==1),
      'nondefault_analysis_status':[[list(k),v] for k,v in collections.Counter(f['_an_status'] for f in out_def).most_common()],
      'files_with_analyses_field':sum(1 for f in files if f.get('analyses')),
      'md5_identical_multi_datasets':sum(1 for v in multi.values() if len(set(f['md5sum'] for f in v))<len(v)),
      'median_gap_days_multi':statistics.median(gaps) if gaps else None,
      'median_maxmin_filesize_ratio_multi':round(statistics.median(ratios),3) if ratios else None,
      'sum_file_size_naive':sum(f.get('file_size') or 0 for f in files),
      'sum_file_size_in_default':sum(f.get('file_size') or 0 for f in in_def),
      'output_type_subsets':ot_sub,
      'output_types_in_default':collections.Counter(f['output_type'] for f in in_def).most_common(),
      'output_types_non_default':collections.Counter(f['output_type'] for f in out_def).most_common(),
      'analyses_status_released_filter_total':total({'type':'File','status':'released','preferred_default':'true',
        'assembly':'GRCh38','assay_title':assay,'file_format':fmt,'analyses.status':'released'}),
    }
out={'date':date.today().isoformat(),'bed':{},'bigWig':{}}
for a in ['TF ChIP-seq','Histone ChIP-seq','DNase-seq','ATAC-seq','Mint-ChIP-seq','eCLIP','GM DNase-seq']:
    out['bed'][a]=census(a,'bed'); print('bed',a,out['bed'][a]['files'],out['bed'][a]['datasets'],out['bed'][a]['non_default_files'])
for a in ['TF ChIP-seq','Histone ChIP-seq','DNase-seq','ATAC-seq']:
    out['bigWig'][a]=census(a,'bigWig'); print('bigWig',a,out['bigWig'][a]['files'],out['bigWig'][a]['datasets'],out['bigWig'][a]['non_default_files'])
out['portal']={
 'released_preferred':total({'type':'File','status':'released','preferred_default':'true'}),
 'pref_hg19_released':total({'type':'File','status':'released','preferred_default':'true','assembly':'hg19'}),
 'pref_GRCh38_released':total({'type':'File','status':'released','preferred_default':'true','assembly':'GRCh38'}),
 'all_files':total({'type':'File'}),'archived':total({'type':'File','status':'archived'}),
 'revoked':total({'type':'File','status':'revoked'})}
print(json.dumps(out['portal']))
_p=pathlib.Path(__file__).resolve().parent.parent/'results'/'reproduced-results.json'
json.dump(out,open(_p,'w'),indent=1); print('wrote',_p)
