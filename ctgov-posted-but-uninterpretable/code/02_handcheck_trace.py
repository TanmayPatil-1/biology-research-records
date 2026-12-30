#!/usr/bin/env python3
"""Traceable hand-check for the ctgov composite record.

Supersedes an earlier hand-check description whose 30 NCTIds and sampling
procedure were not shipped (flagged in audit, 2026-12-29). This script makes
the check reproducible:

1. Reads both sample NCTId lists from results/summary.json (the committed
   2026-12-29 snapshot samples; it does NOT re-draw the 600s).
2. Fetches those records from the live ClinicalTrials.gov API v2 and
   re-derives, per record, the Phase-3-RCT primary-analysis classification
   and the subgroup group-title proxy (same definitions as
   code/01_fetch_and_analyze.py).
3. Hand-check draw: within the validation sample, Phase 3 (incl. Phase 2/3)
   randomized trials with >=1 multi-group primary outcome are split into
   no-analysis / with-analysis strata; NCTIds are sorted within each
   stratum; random.Random(99).sample draws 15 from the no-analysis stratum
   first, then 15 from the with-analysis stratum, using the same RNG.
4. Writes results/handcheck_trace.csv (30 rows: machine classification vs
   field-by-field adjudication of the raw registry JSON, with notes) and
   results/subgroup_proxy_adjudication.csv (every subgroup-proxy positive in
   both samples, adjudicated true demographic breakout vs population label).

Adjudications below were made by inspecting each listed record's primary
outcome measures, groups, analyses, and outcome/AE group titles in the raw
JSON on 2026-12-29 (AI-assisted; see README disclosure). The script fails
loudly if the live registry has drifted so that the drawn 30 or the proxy
positives no longer match the adjudicated NCTIds -- in that case re-inspect
and update the adjudication dicts rather than forcing the old verdicts.

Usage: python3 code/02_handcheck_trace.py [--inspect]
  --inspect prints the field-by-field dump used for adjudication and writes
  nothing.
"""
import urllib.request, urllib.parse, json, random, csv, re, os, sys
BASE = 'https://clinicaltrials.gov/api/v2/studies'
PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Same proxy regex as code/01_fetch_and_analyze.py (no trailing \b on the
# age-threshold alternative; see correction note in README Hand-check).
SUBRE = re.compile(r'\b(female|male|women|men|black|white|hispanic|asian|elderly)\b|\bage [<>≥]=?\s*\d|\b(≥ ?65|>= ?65)\b', re.I)

# nct_id -> (adjudicated_classification, note). Filled from --inspect dump,
# field-by-field inspection 2026-12-29.
HANDCHECK_ADJUDICATION = {
 'NCT03439072': ('no_analysis', 'Two-arm glucose-response primary, no analyses entry.'),
 'NCT03404518': ('no_analysis', 'Groups are analgesic sequence (Norco/Ibuprofen order); no analyses entry.'),
 'NCT02992899': ('no_analysis', 'Sham-controlled IL-6 primary, no analyses entry.'),
 'NCT03838874': ('no_analysis', 'Phase 2/3 anaesthetic comparison, no analyses entry.'),
 'NCT02880540': ('no_analysis', 'Pain-score primary, no analyses entry.'),
 'NCT03037931': ('no_analysis', 'Three primaries (deaths, HF hospitalizations, 6MWT), none analysed.'),
 'NCT03154125': ('no_analysis', 'Extension study; groups are injection sites (abdomen vs upper thigh), pregnancy-occurrence primary, no analyses entry.'),
 'NCT02585713': ('no_analysis', 'Safety primary (6-month bleeding rate), no analyses entry.'),
 'NCT04379713': ('no_analysis', 'Twelve safety primaries (reactions/AEs/SAEs by dose), none analysed.'),
 'NCT02486653': ('no_analysis', 'Binary catheterization primary, no analyses entry.'),
 'NCT03196973': ('no_analysis', 'Three-arm cure primary, no analyses entry.'),
 'NCT05869383': ('no_analysis', 'Phase 2/3 biomarker primaries (IGF-1, IL-6), none analysed.'),
 'NCT03703310': ('no_analysis', 'New-BCC-count primary, no analyses entry.'),
 'NCT04163458': ('no_analysis', 'Formulation comparison (liquid vs powder), no analyses entry.'),
 'NCT03717506': ('no_analysis', 'Bioequivalence study; lesion-count primaries, no analyses entry.'),
 'NCT01920711': ('with_analysis', 'Three model analyses with p-values and rate/hazard ratios.'),
 'NCT05249829': ('with_analysis', 'Analyses (geometric mean ratios) on 6 immunogenicity primaries; 6 safety primaries unanalysed.'),
 'NCT03896477': ('with_analysis', '20 GMC-ratio analyses on 1 of 4 primaries; 3 safety primaries unanalysed.'),
 'NCT03479307': ('with_analysis', 'Six ANCOVA analyses with p-values and mean differences.'),
 'NCT02578641': ('with_analysis', 'Log-rank analysis with hazard ratio.'),
 'NCT03247556': ('with_analysis', 'Two MMRM analyses (one per dose) with p-values.'),
 'NCT04249687': ('with_analysis', 'Cochran-Mantel-Haenszel analysis with p-value.'),
 'NCT03883828': ('with_analysis', 'Phase 2/3; Fisher exact plus Wilcoxon analyses.'),
 'NCT03814746': ('with_analysis', 'Two negative-binomial rate-ratio analyses.'),
 'NCT02616783': ('with_analysis', 'ANOVA analyses on spine/hip BMD primaries; population aged >=60, no demographic breakout.'),
 'NCT04492475': ('with_analysis', 'Analyses present; note primary outcome measures broken out by race, ethnicity, and sex in outcome titles (arm group titles only) -- subgroup breakout the group-title proxy misses.'),
 'NCT04918771': ('with_analysis', 'Two-sided t-test analysis with mean difference.'),
 'NCT04492020': ('with_analysis', 'GLMM analysis with odds ratio.'),
 'NCT03018028': ('with_analysis', 'Twelve MMRM/pattern-mixture treatment-difference analyses.'),
 'NCT04522167': ('with_analysis', 'LS mean difference analysis (biosimilar comparison).'),
}
# nct_id -> (adjudication, note); adjudication is
# 'true_demographic_breakout' or 'population_label_not_breakout'.
SUBGROUP_ADJUDICATION = {
 'NCT03022370': ('true_demographic_breakout', 'Women/Men x Intervention/Control outcome groups throughout.'),
 'NCT03394027': ('population_label_not_breakout', 'Cohort descriptors "(Male and Female)" / "(Female Only)"; no sex breakout within a cohort.'),
 'NCT01945593': ('true_demographic_breakout', 'Age-cohort groups (Age < 2, >= 2 to <12, >= 12 to <17, >= 17 Years); the spaced thresholds the corrected regex now catches.'),
 'NCT03373006': ('population_label_not_breakout', 'Single population label "Men With Gleason Score 7 Prostate Cancer".'),
 'NCT04373460': ('true_demographic_breakout', 'Adverse-event groups split by age ("Total Age < 65" in both arms).'),
 'NCT05376241': ('population_label_not_breakout', 'Single enrolled population "Women Age 39-49 in the United States".'),
 'NCT03891524': ('true_demographic_breakout', 'Female/Male and AGE <= 68 / >68 Years groups (also weight and renal-function groups).'),
 'NCT04596878': ('population_label_not_breakout', 'Pregnant-women population strata by HIV status; no sex/race/age breakout.'),
}


def fetch_studies(sample):
    studies = {}
    for i in range(0, len(sample), 40):
        q = ' OR '.join(f'AREA[NCTId]{x}' for x in sample[i:i + 40])
        url = BASE + '?' + urllib.parse.urlencode(
            {'query.term': q, 'pageSize': 100, 'format': 'json',
             'fields': ('NCTId,BriefTitle,Phase,DesignModule,'
                        'OutcomeMeasuresModule,AdverseEventsModule')})
        with urllib.request.urlopen(url, timeout=120) as r:
            d = json.load(r)
        for s in d['studies']:
            studies[s['protocolSection']['identificationModule']['nctId']] = s
        print('fetched', len(studies), file=sys.stderr)
    return studies


def derive(s):
    ps, rs = s.get('protocolSection', {}), s.get('resultsSection', {})
    design = ps.get('designModule', {})
    phases = design.get('phases', [])
    alloc = design.get('designInfo', {}).get('allocation', '')
    oms = rs.get('outcomeMeasuresModule', {}).get('outcomeMeasures', [])
    prim_multi = [o for o in oms if o.get('type') == 'PRIMARY'
                  and len(o.get('groups', [])) >= 2]
    n_an = sum(len(o.get('analyses', [])) for o in prim_multi)
    group_titles = [g.get('title', '') for o in oms for g in o.get('groups', [])] + \
                   [g.get('title', '') for g in
                    rs.get('adverseEventsModule', {}).get('eventGroups', [])]
    return dict(
        nct=ps['identificationModule']['nctId'],
        title=ps['identificationModule'].get('briefTitle', ''),
        phases=','.join(phases), alloc=alloc,
        is_phase3_rct=('PHASE3' in phases and alloc == 'RANDOMIZED'),
        prim_multi=prim_multi, n_analyses=n_an,
        classification=('no_analysis' if prim_multi and n_an == 0
                        else 'with_analysis' if prim_multi else 'not_in_leg'),
        matched_titles=[t for t in group_titles if SUBRE.search(t)],
        all_group_titles=group_titles)


def main():
    inspect = '--inspect' in sys.argv
    S = json.load(open(os.path.join(PKG, 'results', 'summary.json')))
    samples = {label: S[label]['sample_ids']
               for label in ('original_seed42', 'validation_seed20261229')}
    studies = fetch_studies(samples['original_seed42'] + samples['validation_seed20261229'])
    rows = {label: [derive(studies[n]) for n in ids if n in studies]
            for label, ids in samples.items()}
    missing = [n for ids in samples.values() for n in ids if n not in studies]
    if missing:
        print('WARNING missing from live registry:', missing, file=sys.stderr)

    # Hand-check draw (validation strata, sorted NCTIds, seed 99).
    leg = [r for r in rows['validation_seed20261229']
           if r['is_phase3_rct'] and r['prim_multi']]
    strata = {c: sorted(r['nct'] for r in leg if r['classification'] == c)
              for c in ('no_analysis', 'with_analysis')}
    print('validation leg strata:', {k: len(v) for k, v in strata.items()},
          file=sys.stderr)
    rng = random.Random(99)
    drawn = [(c, n) for c in ('no_analysis', 'with_analysis')
             for n in rng.sample(strata[c], 15)]
    by_nct = {r['nct']: r for r in rows['validation_seed20261229']}

    positives = [(label, r) for label in samples
                 for r in rows[label] if r['matched_titles']]

    if inspect:
        for stratum, nct in drawn:
            r = by_nct[nct]
            print(f"\n=== HANDCHECK {stratum} {nct} phases={r['phases']} "
                  f"alloc={r['alloc']} n_analyses={r['n_analyses']}")
            print(' title:', r['title'])
            for o in r['prim_multi']:
                print(f"  PRIMARY: {o.get('title','')!r} groups="
                      f"{[g.get('title','') for g in o.get('groups', [])]} "
                      f"analyses={len(o.get('analyses', []))} "
                      f"{[(a.get('statisticalMethod'), a.get('pValue'), a.get('paramType'), a.get('paramValue')) for a in o.get('analyses', [])]}")
            print('  subgroup-matched group titles:', r['matched_titles'])
        for label, r in positives:
            print(f"\n=== SUBGROUP POSITIVE {label} {r['nct']}")
            print(' title:', r['title'])
            print(' matched:', r['matched_titles'])
            print(' all group titles:', r['all_group_titles'])
        return

    drawn_ids = {n for _, n in drawn}
    assert drawn_ids == set(HANDCHECK_ADJUDICATION), (
        'hand-check draw drifted vs adjudicated NCTIds: '
        f'new={sorted(drawn_ids - set(HANDCHECK_ADJUDICATION))} '
        f'gone={sorted(set(HANDCHECK_ADJUDICATION) - drawn_ids)}; '
        're-run --inspect and re-adjudicate')
    pos_ids = {r['nct'] for _, r in positives}
    assert pos_ids == set(SUBGROUP_ADJUDICATION), (
        'subgroup positives drifted vs adjudicated NCTIds: '
        f'new={sorted(pos_ids - set(SUBGROUP_ADJUDICATION))} '
        f'gone={sorted(set(SUBGROUP_ADJUDICATION) - pos_ids)}; '
        're-run --inspect and re-adjudicate')

    with open(os.path.join(PKG, 'results', 'handcheck_trace.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['stratum', 'nct_id', 'brief_title', 'phases', 'allocation',
                    'n_multi_group_primaries', 'primary_titles',
                    'primary_group_titles', 'n_analyses_on_multi_primaries',
                    'machine_classification', 'adjudicated_classification',
                    'correct', 'adjudication_note'])
        n_correct = 0
        for stratum, nct in drawn:
            r = by_nct[nct]
            adj, note = HANDCHECK_ADJUDICATION[nct]
            correct = int(adj == r['classification'])
            n_correct += correct
            w.writerow([stratum, nct, r['title'], r['phases'], r['alloc'],
                        len(r['prim_multi']),
                        ' | '.join(o.get('title', '') for o in r['prim_multi']),
                        ' | '.join(g.get('title', '') for o in r['prim_multi']
                                   for g in o.get('groups', [])),
                        r['n_analyses'], r['classification'], adj, correct, note])
    print(f'hand-check: {n_correct}/{len(drawn)} classifications correct')

    with open(os.path.join(PKG, 'results', 'subgroup_proxy_adjudication.csv'),
              'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['sample', 'nct_id', 'brief_title', 'matched_group_titles',
                    'adjudication', 'note'])
        for label, r in positives:
            adj, note = SUBGROUP_ADJUDICATION[r['nct']]
            w.writerow([label, r['nct'], r['title'],
                        ' | '.join(dict.fromkeys(r['matched_titles'])), adj, note])
    for label in samples:
        sub = [(l, r) for l, r in positives if l == label]
        true_n = sum(SUBGROUP_ADJUDICATION[r['nct']][0] ==
                     'true_demographic_breakout' for _, r in sub)
        print(f'{label}: proxy positives {len(sub)}, '
              f'true demographic breakouts {true_n}')
    print('wrote results/handcheck_trace.csv, '
          'results/subgroup_proxy_adjudication.csv')


if __name__ == '__main__':
    main()
