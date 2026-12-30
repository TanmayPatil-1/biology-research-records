#!/usr/bin/env python3
"""ClinicalTrials.gov 'posted but uninterpretable' composite: original sample +
independent validation sample.

Cohort: interventional, COMPLETED, hasResults, Phase 2/3, primary completion
2018-01-01..2023-12-31 (post-2017 FDAAA Final Rule), CT.gov API v2.
Original sample n=600 seed 42 from sorted eligible IDs; validation sample
n=600 seed 20261229 from eligible IDs EXCLUDING the original 600 (disjoint).
Validation confirm/downgrade/kill criteria were pre-stated before the
validation pull (see README). Writes aggregates to results/, trial-level
derived CSVs to scratch outside this package (never data/; not
redistributed).
"""
import urllib.request, urllib.parse, json, random, csv, re, collections, math, time, os, statistics, tempfile
BASE = 'https://clinicaltrials.gov/api/v2/studies'
Q = ('AREA[HasResults]true AND AREA[OverallStatus]COMPLETED AND AREA[StudyType]INTERVENTIONAL '
     'AND (AREA[Phase]PHASE2 OR AREA[Phase]PHASE3) AND AREA[PrimaryCompletionDate]RANGE[2018-01-01,2023-12-31]')
PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
SCRATCH = (os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
           or os.path.join(tempfile.gettempdir(),
                           "ctgov-posted-but-uninterpretable-scratch"))
STD9 = {'Adverse Event', 'Death', 'Lack of Efficacy', 'Lost to Follow-up', 'Physician Decision',
        'Pregnancy', 'Protocol Violation', 'Withdrawal by Subject', 'Other'}
# NOTE: no trailing \b on the age-threshold alternative -- it missed spaced
# thresholds such as "Age < 2 Years" / "Age >= 2 Years" (comparator followed
# by space or '=' is not a word boundary). Corrected 2026-12-29:
# original-sample proxy 3/600, pooled proxy 8/1,200 (was 2/600 and 7/1,200).
SUBRE = re.compile(r'\b(female|male|women|men|black|white|hispanic|asian|elderly)\b|\bage [<>≥]=?\s*\d|\b(≥ ?65|>= ?65)\b', re.I)

# Manual harmonization mapping of the validation sample's top-50 nonstandard
# attrition strings (adjudicated by inspecting strings only, 2026-12-29).
HARMONIZATION_MAP = {
 'Subject Received Alternative Authorised Vaccine': 'admin_external',
 'Consent withdrawal, not due to a (S)AE': 'withdrawal_subject',
 'Protocol Specified Withdrawal Criterion Met': 'protocol',
 'Progressive Disease': 'progression',
 'Entered Expanded Access Program (EAP)/Navigator': 'admin_transition',
 'Ongoing in Study': 'admin_transition',
 'Completed Study, but not positive for influenza by RT-PCR (not included in ITTI population)': 'admin_transition',
 'Migrated/moved from the study area': 'lost_followup',
 'Disease progression': 'progression', 'Disease Relapse': 'progression',
 'Reason Not Specified': 'unspecified',
 'Did not fulfill rand criteria for DBT': 'eligibility',
 'Study terminated by sponsor': 'sponsor', 'Study Ended by Sponsor': 'sponsor',
 'Miscellaneous': 'unspecified', 'Withdrew Consent': 'withdrawal_subject',
 'Reason not Specified': 'unspecified', '103 did not complete the survey': 'unspecified',
 'Disease progression/relapse': 'progression',
 'Survival follow-up discontinued by sponsor': 'sponsor',
 'Ongoing in study': 'admin_transition', 'Alive and on study': 'admin_transition',
 'Study Concluded by Sponsor': 'sponsor', 'Subject choice': 'withdrawal_subject',
 'Other, not specified': 'unspecified',
 'Lack of Efficacy or Use of antifungal therapy': 'lack_efficacy',
 'Study closure by Sponsor': 'sponsor', 'Withdrew consent': 'withdrawal_subject',
 'Protocol Deviation': 'protocol', 'Global Deterioration of Health Status': 'other_clinical',
 'Screen Failure': 'eligibility', 'Consent withdrawn by subject': 'withdrawal_subject',
 'Patient Decision': 'withdrawal_subject', 'Progressive disease': 'progression',
 'Other Reasons': 'unspecified', 'Withdrawal by parent/guardian': 'withdrawal_subject',
 'Participant decision': 'withdrawal_subject', 'Lack of Qualifying Event': 'other_clinical',
 'Study Terminated By Sponsor': 'sponsor', 'Ineligible': 'eligibility',
 'Wish for pregnancy': 'withdrawal_subject', 'Did not receive tranfusion': 'other_clinical',
 'Did not move forward with 2nd Transplant': 'other_clinical',
 'Site Terminated by Sponsor': 'sponsor', 'Study Completed by Sponsor': 'sponsor',
 "Investigator's Discretion": 'physician', 'Discontinued': 'unspecified',
 'Sponsor Decision': 'sponsor', 'Did not meet inclusion criteria': 'eligibility',
 'Disease Progression': 'progression',
}

def get(params):
    url = BASE + '?' + urllib.parse.urlencode(params)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return json.load(r)
        except Exception as e:
            print('retry', e); time.sleep(3 * (attempt + 1))
    raise RuntimeError(url)

def fetch_eligible_ids():
    ids, token, total = [], None, None
    while True:
        p = {'query.term': Q, 'pageSize': 1000, 'countTotal': 'true', 'format': 'json', 'fields': 'NCTId'}
        if token: p['pageToken'] = token
        d = get(p); total = d.get('totalCount', total)
        ids += [s['protocolSection']['identificationModule']['nctId'] for s in d['studies']]
        token = d.get('nextPageToken')
        if not token: break
    return total, sorted(set(ids))

def fetch_studies(sample):
    studies = []
    for i in range(0, len(sample), 40):
        q = ' OR '.join(f'AREA[NCTId]{x}' for x in sample[i:i+40])
        d = get({'query.term': q, 'pageSize': 100, 'format': 'json',
                 'fields': 'NCTId,BriefTitle,Phase,PrimaryCompletionDate,LeadSponsorClass,DesignModule,ResultsSection'})
        studies += d['studies']; print('fetched', len(studies))
    return studies

def num(x):
    try: return int(float(x))
    except Exception: return 0

def derive(studies):
    rows, reason_part, reason_trials = [], collections.Counter(), collections.Counter()
    for s in studies:
        ps, rs = s.get('protocolSection', {}), s.get('resultsSection', {})
        nct = ps['identificationModule']['nctId']
        design = ps.get('designModule', {})
        phases, alloc = design.get('phases', []), design.get('designInfo', {}).get('allocation', '')
        sponsor = ps.get('sponsorCollaboratorsModule', {}).get('leadSponsor', {}).get('class', '')
        oms = rs.get('outcomeMeasuresModule', {}).get('outcomeMeasures', [])
        prim = [o for o in oms if o.get('type') == 'PRIMARY']
        prim_multi = [o for o in prim if len(o.get('groups', [])) >= 2]
        n_an = sum(len(o.get('analyses', [])) for o in prim_multi)
        has_p_est = any(a.get('pValue') or a.get('paramValue')
                        for o in prim_multi for a in o.get('analyses', []))
        lc = rs.get('moreInfoModule', {}).get('limitationsAndCaveats')
        lc = str(lc.get('description', '') if isinstance(lc, dict) else (lc or ''))
        base_titles = ' | '.join(m.get('title', '') for m in
                                 rs.get('baselineCharacteristicsModule', {}).get('measures', [])).lower()
        group_titles = [g.get('title', '') for o in oms for g in o.get('groups', [])] + \
                       [g.get('title', '') for g in rs.get('adverseEventsModule', {}).get('eventGroups', [])]
        nc = accounted = nonstd = 0; trial_reasons = {}
        pf = rs.get('participantFlowModule', {})
        if pf.get('periods'):
            per = pf['periods'][0]; started = completed = 0
            for m in per.get('milestones', []):
                v = sum(num(a.get('numSubjects')) for a in m.get('achievements', []))
                if m.get('type') == 'STARTED': started = v
                if m.get('type') == 'COMPLETED': completed = v
            nc = max(started - completed, 0)
            for dw in per.get('dropWithdraws', []):
                t = dw.get('type', ''); c = sum(num(r.get('numSubjects')) for r in dw.get('reasons', []))
                accounted += c; reason_part[t] += c; trial_reasons[t] = trial_reasons.get(t, 0) + c
                if t not in STD9: nonstd += c
            for t in trial_reasons: reason_trials[t] += 1
        rows.append(dict(nct=nct, sponsor=sponsor, phases=','.join(phases), alloc=alloc,
            is_phase3_rct=int('PHASE3' in phases and alloc == 'RANDOMIZED'),
            n_prim_multi=len(prim_multi),
            prim_multi_no_analysis=int(bool(prim_multi) and n_an == 0),
            prim_multi_analysis_no_p_est=int(bool(prim_multi) and n_an > 0 and not has_p_est),
            prim_measure_multi_no_analysis=sum(1 for o in prim_multi if not o.get('analyses')),
            limitations_empty=int(not lc.strip()), limitations_len=len(lc.strip()),
            has_sex=int('sex' in base_titles),
            has_race=int('race' in base_titles or 'ethnic' in base_titles),
            subgroup_title=int(bool(SUBRE.search(' | '.join(group_titles)))),
            noncompleters=nc, reason_accounted=accounted, nonstd_participants=nonstd))
    return rows, reason_part, reason_trials

def wilson(k, n, z=1.959964):
    if not n: return [None, None]
    p = k / n; d = 1 + z*z/n; c = (p + z*z/(2*n)) / d
    h = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return [round(100*max(0, c-h), 2), round(100*min(1, c+h), 2)]

def prop(k, n):
    return dict(k=k, n=n, pct=round(100*k/n, 2) if n else None, wilson95=wilson(k, n))

def cluster_boot(pairs, seed=7, B=10000):
    rng = random.Random(seed); vals = []; m = len(pairs)
    for _ in range(B):
        a = b = 0
        for _ in range(m):
            x, y = pairs[rng.randrange(m)]; a += x; b += y
        if b: vals.append(a/b)
    vals.sort()
    return [round(100*vals[int(0.025*B)], 2), round(100*vals[int(0.975*B)], 2)]

def summarize(rows, reason_part, reason_trials):
    p3r = [r for r in rows if r['is_phase3_rct'] and r['n_prim_multi'] >= 1]
    overall = [r for r in rows if r['n_prim_multi'] >= 1]
    reason_total = sum(reason_part.values())
    nonstd_total = sum(c for t, c in reason_part.items() if t not in STD9)
    with_reasons = [r for r in rows if r['reason_accounted'] > 0]
    S = dict(n=len(rows),
        phase3_rct_no_analysis=prop(sum(r['prim_multi_no_analysis'] for r in p3r), len(p3r)),
        phase3_rct_analysis_but_no_p_or_estimate=prop(
            sum(r['prim_multi_analysis_no_p_est'] for r in p3r), len(p3r)),
        phase3_rct_per_measure_no_analysis=prop(
            sum(r['prim_measure_multi_no_analysis'] for r in p3r),
            sum(r['n_prim_multi'] for r in p3r)),
        phase3_rct_no_analysis_and_limitations_empty=prop(
            sum(1 for r in p3r if r['prim_multi_no_analysis'] and r['limitations_empty']), len(p3r)),
        overall_multi_no_analysis=prop(sum(r['prim_multi_no_analysis'] for r in overall), len(overall)),
        limitations_empty=prop(sum(r['limitations_empty'] for r in rows), len(rows)),
        baseline_sex=prop(sum(r['has_sex'] for r in rows), len(rows)),
        baseline_race=prop(sum(r['has_race'] for r in rows), len(rows)),
        subgroup_title=prop(sum(r['subgroup_title'] for r in rows), len(rows)),
        attrition=dict(
            trials_with_noncompleters=sum(1 for r in rows if r['noncompleters'] > 0),
            noncompleters_first_period=sum(r['noncompleters'] for r in rows),
            reason_coded_participants=reason_total,
            distinct_strings=len(reason_part),
            distinct_nonstandard=len([t for t in reason_part if t not in STD9]),
            nonstandard_participants=nonstd_total,
            nonstandard_share_pct=round(100*nonstd_total/reason_total, 2),
            nonstandard_share_cluster_boot95=cluster_boot(
                [(r['nonstd_participants'], r['reason_accounted']) for r in rows]),
            trials_any_nonstandard_pct=round(100*sum(
                1 for r in with_reasons if r['nonstd_participants'] > 0)/max(len(with_reasons), 1), 1),
            median_per_trial_nonstandard_share_pct=round(100*statistics.median(
                [r['nonstd_participants']/r['reason_accounted'] for r in with_reasons]), 1)
                if with_reasons else None))
    for sp in sorted(set(r['sponsor'] for r in p3r)):
        sub = [r for r in p3r if r['sponsor'] == sp]
        if len(sub) >= 10:
            S[f'phase3_rct_no_analysis_{sp}'] = prop(sum(r['prim_multi_no_analysis'] for r in sub), len(sub))
    return S

def main():
    total, ids = fetch_eligible_ids()
    print('eligible', total, 'ids', len(ids))
    random.seed(42); original = random.sample(ids, 600)
    pool = sorted(set(ids) - set(original))
    random.seed(20261229); validation = random.sample(pool, 600)
    assert not (set(original) & set(validation))
    out = {'query': Q, 'eligible_total': total, 'snapshot_note': 'live registry; re-runs drift'}
    tables = []
    for label, sample in [('original_seed42', original), ('validation_seed20261229', validation)]:
        rows, rp, rt = derive(fetch_studies(sample))
        out[label] = summarize(rows, rp, rt)
        out[label]['sample_ids'] = sample
        os.makedirs(SCRATCH, exist_ok=True)
        with open(os.path.join(SCRATCH, f'derived_{label}.csv'), 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
        if label.startswith('validation'):
            with open(os.path.join(PKG, 'results', 'reason_strings_validation.csv'), 'w', newline='') as f:
                w = csv.writer(f); w.writerow(['reason_string', 'participants', 'trials', 'standard9'])
                for t, c in rp.most_common():
                    w.writerow([t, c, rt[t], int(t in STD9)])
            # harmonization of top-50 nonstandard strings
            nonstd = [(t, c) for t, c in rp.most_common() if t not in STD9]
            top50, nonstd_total = nonstd[:50], sum(c for _, c in nonstd)
            reason_total = sum(rp.values())
            cat, cat_n = collections.Counter(), collections.Counter()
            with open(os.path.join(PKG, 'results', 'harmonization_top50.csv'), 'w', newline='') as f:
                w = csv.writer(f); w.writerow(['rank', 'reason_string', 'participants', 'trials', 'canonical_category'])
                for i, (t, c) in enumerate(top50, 1):
                    cat[HARMONIZATION_MAP.get(t, 'UNMAPPED_DRIFT')] += c
                    cat_n[HARMONIZATION_MAP.get(t, 'UNMAPPED_DRIFT')] += 1
                    w.writerow([i, t, c, rt[t], HARMONIZATION_MAP.get(t, 'UNMAPPED_DRIFT')])
            admin = cat['admin_transition']
            out['harmonization_validation'] = dict(
                top50_coverage_pct=round(100*sum(c for _, c in top50)/nonstd_total, 1),
                canonical_participants=dict(cat.most_common()),
                canonical_string_counts=dict(cat_n),
                share_excl_admin_transition_pct=round(100*(nonstd_total-admin)/(reason_total-admin), 2))
    o, v = out['original_seed42'], out['validation_seed20261229']
    def pooled(key):
        return prop(o[key]['k'] + v[key]['k'], o[key]['n'] + v[key]['n'])
    out['pooled'] = dict(
        phase3_rct_no_analysis=pooled('phase3_rct_no_analysis'),
        limitations_empty=pooled('limitations_empty'),
        subgroup_title=pooled('subgroup_title'),
        attrition_nonstandard_share_pct=round(100*(
            o['attrition']['nonstandard_participants'] + v['attrition']['nonstandard_participants']) / (
            o['attrition']['reason_coded_participants'] + v['attrition']['reason_coded_participants']), 2))
    with open(os.path.join(PKG, 'results', 'summary.json'), 'w') as f:
        json.dump(out, f, indent=1)
    with open(os.path.join(PKG, 'results', 'table1_composite_legs.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['leg', 'original_k', 'original_n', 'original_pct',
            'validation_k', 'validation_n', 'validation_pct', 'validation_wilson95',
            'pooled_k', 'pooled_n', 'pooled_pct', 'pooled_wilson95'])
        for leg, key in [('Phase 3 RCT primary, zero analyses', 'phase3_rct_no_analysis'),
                         ('Limitations & Caveats empty', 'limitations_empty'),
                         ('Baseline sex present', 'baseline_sex'),
                         ('Baseline race/ethnicity present', 'baseline_race'),
                         ('Subgroup outcome/AE group title (proxy)', 'subgroup_title'),
                         ('Overall multi-group primary, zero analyses', 'overall_multi_no_analysis')]:
            p = prop(o[key]['k'] + v[key]['k'], o[key]['n'] + v[key]['n'])
            w.writerow([leg, o[key]['k'], o[key]['n'], o[key]['pct'], v[key]['k'], v[key]['n'],
                        v[key]['pct'], v[key]['wilson95'], p['k'], p['n'], p['pct'], p['wilson95']])
    print(json.dumps({k: out[k] for k in ('eligible_total', 'pooled', 'harmonization_validation')}, indent=1))
    for label in ('original_seed42', 'validation_seed20261229'):
        s = out[label]
        print(label, s['phase3_rct_no_analysis'], s['limitations_empty'], s['subgroup_title'],
              s['attrition']['nonstandard_share_pct'], s['attrition']['distinct_strings'])

if __name__ == '__main__':
    main()
