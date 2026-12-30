# Census of ClinicalTrials.gov masking label vs whoMasked (API v2 count queries).
# Writes aggregates to $AGG_OUT if set, else ../results/aggregates_census.json.
# Preliminary record; see README qualifiers (legitimate semantics; human coder owed).
import urllib.request,urllib.parse,json,time,itertools,os
B='https://clinicaltrials.gov/api/v2/studies?'
HERE=os.path.dirname(os.path.abspath(__file__))
def count(t):
 q=urllib.parse.urlencode({'query.term':t,'countTotal':'true','pageSize':1,'format':'json','fields':'NCTId'})
 for i in range(3):
  try:
   with urllib.request.urlopen(B+q,timeout=60) as r: return json.load(r).get('totalCount')
  except Exception:
   if i==2: return None
   time.sleep(2)
WHO=['PARTICIPANT','CARE_PROVIDER','INVESTIGATOR','OUTCOMES_ASSESSOR']
anywho='('+' OR '.join(f'AREA[DesignWhoMasked]{w}' for w in WHO)+')'
R={}
for m in ['NONE','SINGLE','DOUBLE','TRIPLE','QUADRUPLE']:
 R[f'{m}_total']=count(f'AREA[DesignMasking]{m}')
 R[f'{m}_who_empty']=count(f'AREA[DesignMasking]{m} AND NOT {anywho}')
 for w in WHO: R[f'{m}_{w}']=count(f'AREA[DesignMasking]{m} AND AREA[DesignWhoMasked]{w}')
for a,b in itertools.combinations(WHO,2):
 R[f'DOUBLE_{a}+{b}']=count(f'AREA[DesignMasking]DOUBLE AND AREA[DesignWhoMasked]{a} AND AREA[DesignWhoMasked]{b}')
R['DOUBLE_nopart_nonempty']=count(f'AREA[DesignMasking]DOUBLE AND NOT AREA[DesignWhoMasked]PARTICIPANT AND {anywho}')
R['SINGLE_outcomes_only']=count('AREA[DesignMasking]SINGLE AND AREA[DesignWhoMasked]OUTCOMES_ASSESSOR')
for lo,hi in [(2000,2009),(2010,2014),(2015,2019),(2020,2023),(2024,2026)]:
 e=f'AREA[StudyFirstPostDate]RANGE[{lo}-01-01,{hi}-12-31]'
 R[f'DOUBLE_{lo}_{hi}']=count(f'AREA[DesignMasking]DOUBLE AND {e}')
 R[f'DOUBLE_nopart_{lo}_{hi}']=count(f'AREA[DesignMasking]DOUBLE AND NOT AREA[DesignWhoMasked]PARTICIPANT AND {e}')
 R[f'DOUBLE_nopart_nonempty_{lo}_{hi}']=count(f'AREA[DesignMasking]DOUBLE AND NOT AREA[DesignWhoMasked]PARTICIPANT AND {anywho} AND {e}')
 R[f'SINGLE_{lo}_{hi}']=count(f'AREA[DesignMasking]SINGLE AND {e}')
 R[f'SINGLE_part_{lo}_{hi}']=count(f'AREA[DesignMasking]SINGLE AND AREA[DesignWhoMasked]PARTICIPANT AND {e}')
for s in ['INDUSTRY','NIH','FED','OTHER_GOV','OTHER','NETWORK','INDIV','UNKNOWN']:
 R[f'DOUBLE_sponsor_{s}']=count(f'AREA[DesignMasking]DOUBLE AND AREA[LeadSponsorClass]{s}')
 R[f'DOUBLE_nopart_sponsor_{s}']=count(f'AREA[DesignMasking]DOUBLE AND NOT AREA[DesignWhoMasked]PARTICIPANT AND AREA[LeadSponsorClass]{s}')
 R[f'SINGLE_sponsor_{s}']=count(f'AREA[DesignMasking]SINGLE AND AREA[LeadSponsorClass]{s}')
 R[f'SINGLE_part_sponsor_{s}']=count(f'AREA[DesignMasking]SINGLE AND AREA[DesignWhoMasked]PARTICIPANT AND AREA[LeadSponsorClass]{s}')
for t in ['DRUG','DEVICE','BIOLOGICAL','PROCEDURE','BEHAVIORAL','DIETARY_SUPPLEMENT','OTHER','DIAGNOSTIC_TEST','RADIATION','GENETIC','COMBINATION_PRODUCT']:
 R[f'DOUBLE_type_{t}']=count(f'AREA[DesignMasking]DOUBLE AND AREA[InterventionType]{t}')
 R[f'DOUBLE_nopart_nonempty_type_{t}']=count(f'AREA[DesignMasking]DOUBLE AND NOT AREA[DesignWhoMasked]PARTICIPANT AND {anywho} AND AREA[InterventionType]{t}')
OUT=os.environ.get('AGG_OUT') or os.path.join(HERE,'..','results','aggregates_census.json')
json.dump(R,open(OUT,'w'),indent=1)
for k,v in R.items(): print(k,v)
