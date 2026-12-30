#!/usr/bin/env python3
"""CT.gov denominator-exceeds-started census (HUNT-H3 worker2).
Frame: HasResults AND interventionModel=PARALLEL (server-side), chunked by
ResultsFirstPostDate year, pruned fields, fetched==totalCount asserted.
Eligible: 1 flow period, STARTED>0, first PRIMARY outcome denom sum>0.
Aggregates only; scratch/cache under CTGOV_SCRATCH or ./scratch.
"""
import json, urllib.request, urllib.parse, concurrent.futures, collections, re, os, random, statistics, sys

BASE = 'https://clinicaltrials.gov/api/v2/studies?'
FIELDS = ('NCTId,DesignInterventionModel,EnrollmentCount,LeadSponsorClass,ResultsFirstPostDate,'
          'FlowMilestoneType,FlowAchievementNumSubjects,FlowAchievementNumUnits,'
          'OutcomeMeasureType,OutcomeMeasureTitle,OutcomeMeasurePopulationDescription,'
          'OutcomeMeasureReportingStatus,OutcomeDenomUnits,OutcomeDenomCountValue,'
          'OutcomeDenomCountGroupId,OutcomeGroupTitle,OutcomeGroupId')
OUT = os.environ.get('CTGOV_SCRATCH', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scratch'))
os.makedirs(OUT, exist_ok=True)

def get(q):
    import time
    for attempt in range(6):
        try:
            req = urllib.request.Request(BASE + urllib.parse.urlencode(q),
                                         headers={'User-Agent': 'openbiology-hunt/1.0'})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)
        except Exception:
            if attempt == 5: raise
            time.sleep(5 * (attempt + 1))

def fetch_year(year):
    cache = os.path.join(OUT, 'cache', f'{year}.json')
    if os.path.exists(cache):
        d = json.load(open(cache))
        return year, d['total'], d['ncts'], d['rows'], collections.Counter(d['excl'])
    term = (f'AREA[HasResults]true AND AREA[DesignInterventionModel]PARALLEL '
            f'AND AREA[ResultsFirstPostDate]RANGE[{year}-01-01,{year}-12-31]')
    studies, token, total = [], None, None
    while True:
        q = {'query.term': term, 'pageSize': '1000', 'format': 'json',
             'countTotal': 'true', 'fields': FIELDS}
        if token: q['pageToken'] = token
        d = get(q)
        total = d.get('totalCount', total)
        studies += d.get('studies', [])
        token = d.get('nextPageToken')
        if not token: break
    assert len(studies) == total, (year, len(studies), total)
    ncts=[s['protocolSection']['identificationModule']['nctId'] for s in studies]
    rows,excl=analyze(studies)
    os.makedirs(os.path.join(OUT,'cache'), exist_ok=True)
    json.dump(dict(total=total,ncts=ncts,rows=rows,excl=dict(excl)), open(cache,'w'))
    return year,total,ncts,rows,excl

def num(x):
    try: return int(str(x).replace(',', ''))
    except Exception: return None

def analyze(studies):
    rows, excl = [], collections.Counter()
    for s in studies:
        p, r = s.get('protocolSection', {}), s.get('resultsSection', {})
        nct = p.get('identificationModule', {}).get('nctId')
        periods = r.get('participantFlowModule', {}).get('periods', [])
        if len(periods) != 1:
            excl['flow_periods!=1'] += 1; continue
        started = started_units = None
        for m in periods[0].get('milestones', []):
            if m.get('type') == 'STARTED':
                vals = [num(a.get('numSubjects')) for a in m.get('achievements', [])]
                started = sum(v for v in vals if v is not None)
                uvals = [num(a.get('numUnits')) for a in m.get('achievements', [])]
                if any(v is not None for v in uvals):
                    started_units = sum(v for v in uvals if v is not None)
        if not started:
            excl['no_started'] += 1; continue
        oms = [o for o in r.get('outcomeMeasuresModule', {}).get('outcomeMeasures', [])
               if o.get('type') == 'PRIMARY']
        if not oms or not oms[0].get('denoms'):
            excl['no_primary_denom'] += 1; continue
        def denom_sum(o, exclude_total=False):
            den = o['denoms'][0]
            titles = {g.get('id'): (g.get('title') or '') for g in o.get('groups', [])}
            tot = 0
            for c in den.get('counts', []):
                if exclude_total and re.search(r'\btotal\b', titles.get(c.get('groupId'), ''), re.I):
                    continue
                v = num(c.get('value'))
                if v is not None: tot += v
            return tot
        prim = denom_sum(oms[0])
        if prim <= 0:
            excl['denom<=0'] += 1; continue
        any_prim_excess = any(denom_sum(o) > 1.05 * started for o in oms if o.get('denoms'))
        rows.append(dict(
            nct=nct, started=started, started_units=started_units, prim=prim,
            prim_nototal=denom_sum(oms[0], exclude_total=True),
            ratio=prim / started, unit=oms[0]['denoms'][0].get('units'),
            enroll=p.get('designModule', {}).get('enrollmentInfo', {}).get('count'),
            sponsor=p.get('sponsorCollaboratorsModule', {}).get('leadSponsor', {}).get('class'),
            results_date=(p.get('statusModule', {}).get('resultsFirstPostDateStruct', {}) or {}).get('date'),
            n_primary=len(oms), any_prim_excess=any_prim_excess,
            title=(oms[0].get('title') or '')[:200] if prim>started else '',
            popdesc=(oms[0].get('populationDescription') or '')[:600] if prim>started else '',
            groups=[g.get('title') for g in oms[0].get('groups', [])][:8] if prim>started else []))
    return rows, excl

def main():
    years = list(range(2008, 2027))
    totals, rows, nctset = {}, [], set()
    excl = collections.Counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        for year, total, ncts, rws, ex_ in ex.map(fetch_year, years):
            totals[year] = total; rows += rws; excl.update(ex_)
            assert not (nctset & set(ncts)), 'dup NCT'
            nctset |= set(ncts)
            print(year, total, 'eligible', len(rws), flush=True)
    agg = dict(frame_parallel_hasresults=len(nctset), year_totals=totals,
               eligible=len(rows), exclusions=dict(excl))
    for thr in (1.0, 1.05, 1.2, 2.0):
        n = sum(1 for x in rows if x['ratio'] > thr)
        agg[f'gt_{thr}'] = dict(n=n, pct=round(100 * n / len(rows), 3))
    excess = [x for x in rows if x['ratio'] > 1.05]
    agg['excess_units'] = dict(collections.Counter(x['unit'] for x in excess))
    agg['eligible_units_top'] = dict(collections.Counter(x['unit'] for x in rows).most_common(12))
    agg['excess_nototal_still_gt105'] = sum(1 for x in excess if x['prim_nototal'] > 1.05 * x['started'])
    agg['excess_with_total_group'] = sum(1 for x in excess if x['prim_nototal'] != x['prim'])
    agg['any_primary_excess'] = sum(1 for x in rows if x['any_prim_excess'])
    agg['excess_vs_enroll_gt105'] = sum(1 for x in excess if x['enroll'] and x['prim'] > 1.05 * x['enroll'])
    agg['excess_started_units_present'] = sum(1 for x in excess if x['started_units'])
    agg['ratio_quantiles_excess'] = {str(q): round(statistics.quantiles(
        [x['ratio'] for x in excess], n=100)[q - 1], 3) for q in (25, 50, 75, 90, 99)}
    for label, keyfn in [('era', lambda x: ('pre2018' if (x['results_date'] or '9999') < '2018'
                                            else '2018-2024' if x['results_date'] < '2025' else '2025-26')),
                         ('sponsor', lambda x: x['sponsor'])]:
        strata = {}
        for x in rows:
            k = keyfn(x); d = strata.setdefault(k, [0, 0]); d[0] += 1
            d[1] += x['ratio'] > 1.05
        agg[label] = {k: dict(eligible=v[0], excess=v[1],
                              pct=round(100 * v[1] / v[0], 3)) for k, v in sorted(strata.items(), key=lambda kv: str(kv[0]))}
    json.dump(agg, open(os.path.join(OUT, 'aggregates.json'), 'w'), indent=1)
    rng = random.Random(20261230)
    sample = rng.sample(excess, min(80, len(excess)))
    print('handcode sample n=', len(sample), '(rows not written; aggregates only)')
    print(json.dumps(agg, indent=1))

if __name__ == '__main__':
    main()
