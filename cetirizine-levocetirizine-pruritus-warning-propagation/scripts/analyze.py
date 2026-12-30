#!/usr/bin/env python3
import json, collections, pathlib
D=json.loads(pathlib.Path(__file__).with_name("census.json").read_text())
print("freeze",D["freeze_utc"],"vintages",D["cetirizine_vintage"],D["levocetirizine_vintage"])
def single(r,sub): return r["substances"]==[sub]
def frac(rows,flag):
    return f"{sum(r['flags'][flag] for r in rows)}/{len(rows)}"
STRATA=[("all","00000000","99999999"),("eff<20250516","00000000","20250515"),
 ("20250516-20251231","20250516","20251231"),("2026H1","20260101","20260630"),
 ("20260701-0831","20260701","20260831"),("eff>=20260901","20260901","99999999"),
 ("eff>=20260101","20260101","99999999"),("eff>=20250516","20250516","99999999")]
for name,sub in [("cetirizine","CETIRIZINE HYDROCHLORIDE"),("levocetirizine","LEVOCETIRIZINE DIHYDROCHLORIDE")]:
    rows=D[name]
    print(f"\n== {name} total {len(rows)} ptypes {collections.Counter(r['ptype'] for r in rows)}")
    print(" substance-sets:",collections.Counter(tuple(r['substances']) for r in rows).most_common(6))
    print(" routes:",collections.Counter(r['route'] for r in rows))
    for pt in sorted(set(r['ptype'] for r in rows)):
        for scope,pred in [("single",lambda r:single(r,sub)),("combo",lambda r:not single(r,sub)),("all",lambda r:True)]:
            base=[r for r in rows if r['ptype']==pt and pred(r)]
            if not base: continue
            print(f" {pt} {scope} n={len(base)}")
            for sname,lo,hi in STRATA:
                s=[r for r in base if lo<=(r['eff'] or '')<=hi]
                if not s: continue
                orig=[r for r in s if r['orig'] is True]; non=[r for r in s if r['orig'] is not True]
                print(f"   {sname:18s} rx_exact {frac(s,'rx_exact'):>8s} otc_exact {frac(s,'otc_exact'):>8s} "
                      f"near {frac(s,'itch_near_discontinuation'):>8s} severe {frac(s,'severe_itching'):>8s} "
                      f"| orig rx {frac(orig,'rx_exact')} otc {frac(orig,'otc_exact')} | nonorig rx {frac(non,'rx_exact')} otc {frac(non,'otc_exact')}")
    # alias variants anywhere, single only
    srows=[r for r in rows if single(r,sub)]
    print(" alias variants (single, all eff):",{k:frac(srows,k) for k in
        ["rx_exact","otc_exact","itching_after_discontinuation","pruritus_after_stopping","severe_itching","itch_near_discontinuation","bare_pruritus","bare_itching"]})
    # near-but-not-exact: potential alias wording
    ne=[r for r in srows if r['flags']['itch_near_discontinuation'] and not r['flags']['rx_exact'] and not r['flags']['otc_exact']]
    print(" near-but-not-exact single:",len(ne),collections.Counter((r['ptype'],(r['eff'] or '')[:4]) for r in ne))
    sev=[r for r in srows if r['flags']['severe_itching'] and not r['flags']['rx_exact'] and not r['flags']['otc_exact']]
    print(" severe-itching-but-not-exact single:",len(sev),collections.Counter((r['ptype'],(r['eff'] or '')[:4]) for r in sev))
    # PDP / carton panel
    print(" has_pdp:",frac(srows,'bare_pruritus'),"pdp docs",sum(r['has_pdp'] for r in srows),"/",len(srows),
          "pdp otc_exact",sum(r['flags_pdp']['otc_exact'] for r in srows),
          "pdp rx_exact",sum(r['flags_pdp']['rx_exact'] for r in srows),
          "pdp-only exact (in pdp not elsewhere)",sum(1 for r in srows if (r['flags_pdp']['otc_exact'] or r['flags_pdp']['rx_exact']) and not (r['flags_nopdp']['otc_exact'] or r['flags_nopdp']['rx_exact'])))
    print(" field_names union:",sorted(set(f for r in rows for f in r['field_names'])))
    # monthly eff 2026 single OTC / Rx
    for pt,flag in [("HUMAN OTC DRUG","otc_exact"),("HUMAN PRESCRIPTION DRUG","rx_exact")]:
        base=[r for r in srows if r['ptype']==pt]
        months=collections.defaultdict(list)
        for r in base: months[(r['eff'] or '')[:6]].append(r)
        print(f" monthly {pt} {flag}:",{m:frac(months[m],flag) for m in sorted(months) if m>='202501'})
    # application collapse headline strata
    for pt,flag,lo in [("HUMAN OTC DRUG","otc_exact","20260901"),("HUMAN OTC DRUG","otc_exact","20260101"),
                       ("HUMAN PRESCRIPTION DRUG","rx_exact","20260101"),("HUMAN PRESCRIPTION DRUG","rx_exact","20250516")]:
        base=[r for r in srows if r['ptype']==pt and (r['eff'] or '')>=lo]
        apps=collections.defaultdict(list)
        for r in base: apps[r['app']].append(r)
        anyp=sum(1 for v in apps.values() if any(r['flags'][flag] for r in v))
        allp=sum(1 for v in apps.values() if all(r['flags'][flag] for r in v))
        print(f" apps {pt} eff>={lo}: docs {frac(base,flag)} apps any-present {anyp}/{len(apps)} all-present {allp}/{len(apps)} no-app docs {sum(1 for r in base if not r['app'])}")
        # manufacturer collapse
        mfrs=collections.defaultdict(list)
        for r in base: mfrs[(r['mfr'] or '?').upper()].append(r)
        print(f"   mfrs any-present {sum(1 for v in mfrs.values() if any(r['flags'][flag] for r in v))}/{len(mfrs)}; top absent mfrs:",
              collections.Counter((r['mfr'] or '?') for r in base if not r['flags'][flag]).most_common(8))
    # children-brand proxy
    base=[r for r in srows if r['ptype']=="HUMAN OTC DRUG" and (r['eff'] or '')>='20260101']
    ch=[r for r in base if 'CHILD' in ((r['brand'] or '')+' '+(r['generic'] or '')).upper()]
    print(" children-brand OTC eff>=2026 otc_exact",frac(ch,'otc_exact'),"other",frac([r for r in base if r not in ch],'otc_exact'))
    # duplicate set_ids?
    print(" dup set_id:",len(rows)-len(set(r['set_id'] for r in rows)),"missing eff:",sum(1 for r in rows if not r['eff']))
