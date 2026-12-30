"""G9 worker2 Heart-Atlas deepening. Aggregates only; no raw rows stored.
Sources: data.cdc.gov Socrata SoQL (Atlas heart/stroke windows);
County Health Rankings 2025 analytic CSV (ACS group numerators) for
population-weighted sensitivity, parsed in memory, aggregates out only.
Kill criteria (prestated 2026-12-30 before G9 pulls): kill if G8
2021-23 heart counts fail exact rerun; kill/demote if population-
weighted coverage >=90% for every group (county-count headline then
misleads); kill if a prior Atlas availability-by-race census is found;
demote stroke leg if only stale windows support it.
"""
import csv, io, os, requests
S = requests.Session(); S.headers['User-Agent'] = 'OpenBiology-G9-worker2'
OUT = os.environ.get('REPRODUCE_OUT_DIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results'))
os.makedirs(OUT, exist_ok=True)
HEART = [('2014-2016','48mw-5apu'),('2015-2017','mfvi-hkb9'),('2016-2018','6x7h-usvx'),
 ('2017-2019','s6p7-fvbw'),('2018-2020','jiwm-ppbh'),('2019-2021','55yu-xksw'),
 ('2021-2023','th8y-thx5'),('2022-2024','mri7-5jtw')]
STROKE = [('2014-2016','kgsi-35re'),('2015-2017','v246-z5tb'),('2016-2018','tqwu-4a7k'),
 ('2017-2019','ua33-yiiu'),('2018-2020','g5fg-bgtw'),('2019-2021','vutr-sfkh'),
 ('2021-2023','cpdh-8cna'),('2022-2024','y5ii-knwc')]
NORM = {'American Indian and Alaskan Native':'AIAN','American Indian or Alaska Native':'AIAN',
 'Asian and Pacific Islander':'API','Native Hawaiian or Other Pacific Islander':'NHPI',
 'More than one race':'Multiracial'}
def soql(id_, q):
    r = S.get(f'https://data.cdc.gov/resource/{id_}.json', params={'$query': q}, timeout=90)
    r.raise_for_status(); return r.json()
rows = []
for cause, windows in [('heart',HEART),('stroke',STROKE)]:
    for window, id_ in windows:
        for geo in ['County','State']:
            for row in soql(id_, "select stratification2,count(*) as n,count(data_value) as nv "
                    f"where geographiclevel='{geo}' and stratification1='Overall' "
                    "group by stratification2 order by stratification2"):
                n, nv = int(row['n']), int(row['nv'])
                rows.append([cause,window,id_,geo,'Overall-sex',
                             NORM.get(row['stratification2'],row['stratification2']),nv,n,round(100*nv/n,2)])
        # sex split, county, latest two windows only
        if window in ('2021-2023','2022-2024'):
            for row in soql(id_, "select stratification1,stratification2,count(*) as n,count(data_value) as nv "
                    "where geographiclevel='County' and stratification1 in('Female','Male') "
                    "group by stratification1,stratification2 order by stratification1,stratification2"):
                n, nv = int(row['n']), int(row['nv'])
                rows.append([cause,window,id_,'County',row['stratification1'],
                             NORM.get(row['stratification2'],row['stratification2']),nv,n,round(100*nv/n,2)])
with open(f'{OUT}/availability_by_window.csv','w',newline='') as f:
    w = csv.writer(f); w.writerow(['cause','window','dataset','geo','sex','group','available','denominator','pct']); w.writerows(rows)
for r in rows:
    if r[1] in ('2021-2023','2022-2024') and r[4]=='Overall-sex': print(r)

# Population-weighted sensitivity: latest heart+stroke county availability
# joined in memory to CHR2025 ACS numerators (all-age; Atlas is 35+).
CHR = {'Overall':'v051_rawvalue','White':'v126_numerator','Black':'v054_numerator',
 'AIAN':'v055_numerator','Asian':'v081_numerator','NHPI':'v080_numerator','Hispanic':'v056_numerator'}
r = S.get('https://www.countyhealthrankings.org/sites/default/files/media/document/analytic_data2025.csv', timeout=120)
r.raise_for_status()
rd = list(csv.reader(io.StringIO(r.text))); hdr = rd[1]; idx = {c:i for i,c in enumerate(hdr)}
pop = {}
for row in rd[2:]:
    if row[idx['countycode']] in ('0','000',''): continue
    pop[row[idx['fipscode']].zfill(5)] = {g:(float(row[idx[v]]) if row[idx[v]] else 0.0) for g,v in CHR.items()}
print('CHR counties', len(pop))
out = []
for cause, id_ in [('heart','mri7-5jtw'),('heart','th8y-thx5'),('stroke','y5ii-knwc'),('stroke','cpdh-8cna')]:
    avail = {}
    for row in soql(id_, "select locationid,stratification2,data_value where geographiclevel='County' "
                    "and stratification1='Overall' limit 50000"):
        g = NORM.get(row['stratification2'], row['stratification2'])
        avail.setdefault(g, {})[str(row['locationid']).zfill(5)] = 'data_value' in row
    for g in CHR:
        tot = sum(p[g] for f,p in pop.items() if f in avail.get(g,{}))
        cov = sum(p[g] for f,p in pop.items() if avail.get(g,{}).get(f))
        matched = sum(1 for f in pop if f in avail.get(g,{}))
        out.append([cause,id_,g,matched,round(tot),round(cov),round(100*cov/tot,2) if tot else ''])
        print(out[-1])
with open(f'{OUT}/population_weighted.csv','w',newline='') as f:
    w = csv.writer(f); w.writerow(['cause','dataset','group','chr_counties_matched','group_pop_matched','group_pop_in_available_county','pct_pop_covered']); w.writerows(out)
# Territory-exclusion sensitivity (50 states + DC), latest windows
sens = []
for cause, id_ in [('heart','mri7-5jtw'),('stroke','y5ii-knwc')]:
    for geo in ['County','State']:
        for row in soql(id_, "select stratification2,count(*) as n,count(data_value) as nv "
                f"where geographiclevel='{geo}' and stratification1='Overall' and "
                "locationabbr!='PR' and locationabbr!='AS' and locationabbr!='GU' and "
                "locationabbr!='MP' and locationabbr!='VI' group by stratification2 order by stratification2"):
            n, nv = int(row['n']), int(row['nv'])
            sens.append([cause,id_,geo,NORM.get(row['stratification2'],row['stratification2']),nv,n,round(100*nv/n,2)])
            print(sens[-1])
with open(f'{OUT}/sensitivity_50dc.csv','w',newline='') as f:
    w = csv.writer(f); w.writerow(['cause','dataset','geo','group','available','denominator','pct']); w.writerows(sens)
print('done', len(rows), 'availability rows')
