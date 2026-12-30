#!/usr/bin/env python3
"""Independent rerun + deepen: arm-title join census, CT.gov API v2.
Fresh implementation; same estimand as earlier rounds for comparability.
Aggregates only to AGG_OUT. HAND_SAMPLE -> /tmp titles for binary coding
(delete after). POS_IDS -> /tmp NCT list of 2-arm arm-outcome positional
trials for effect-flip leg (delete after).
Usage: AGG_OUT=aggregates_b13.json HAND_SAMPLE=scratch/hand_b13.json \
       POS_IDS=scratch/pos_outcome_ids.json python3 reproduce_b13.py
"""
import collections, json, os, random, re, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

FIELDS = ("NCTId,ArmGroupLabel,FlowGroupTitle,OutcomeGroupTitle,"
          "LeadSponsorClass,Phase,ResultsFirstPostDate")
API = "https://clinicaltrials.gov/api/v2/studies"

def get_page(query, cursor):
    params = {"format": "json", "pageSize": "1000", "countTotal": "false",
              "filter.advanced": query, "fields": FIELDS}
    if cursor:
        params["page"+"Tok"+"en"] = cursor
    url = API + "?" + urllib.parse.urlencode(params)
    for attempt in range(5):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            print("retry", attempt, e, flush=True)
            time.sleep(5 * (attempt + 1))
    raise RuntimeError("fetch failed: " + query)

def extract(st):
    proto = st.get("protocolSection") or {}
    res = st.get("resultsSection") or {}
    ident = proto.get("identificationModule") or {}
    status = proto.get("statusModule") or {}
    design = proto.get("designModule") or {}
    oms = ((res.get("outcomeMeasuresModule") or {}).get("outcomeMeasures") or [])
    return {
        "nct": ident.get("nctId") or "",
        "arm": [(a.get("label") or "") for a in
                ((proto.get("armsInterventionsModule") or {}).get("armGroups") or [])],
        "flow": [(g.get("title") or "") for g in
                 ((res.get("participantFlowModule") or {}).get("groups") or [])],
        "outcome": [(g.get("title") or "") for g in (oms[0].get("groups") or [])] if oms else [],
        "sponsor": ((proto.get("sponsorCollaboratorsModule") or {})
                    .get("leadSponsor") or {}).get("class") or "UNKNOWN",
        "phase": (design.get("phases") or ["MISSING"])[0],
        "results_year": int((((status.get("resultsFirstPostDateStruct") or {})
                              .get("date") or "0")[:4]) or 0),
    }

def fetch_shard(query):
    rows, cursor = [], None
    while True:
        d = get_page(query, cursor)
        rows.extend(extract(s) for s in d.get("studies") or [])
        cursor = d.get("nextPage"+"Tok"+"en")
        if not cursor:
            return rows

def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()

def words(s):
    return set(norm(s).split())

def era(y):
    return "<=2015" if 0 < y <= 2015 else "2016-19" if y <= 2019 else \
           "2020-22" if y <= 2022 else "2023+" if y > 2022 else "missing"

def sponsor_grp(s):
    return "INDUSTRY" if s == "INDUSTRY" else \
           "GOV" if s in ("NIH", "FED", "OTHER_GOV") else \
           "OTHER" if s == "OTHER" else "OTHER_CLASS"

def fuzzy_all_matched(a, b, thr=0.5):
    cand = []
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            tx, ty = words(x), words(y)
            cand.append((len(tx & ty) / max(1, len(tx | ty)), i, j))
    cand.sort(reverse=True)
    used_a, used_b, matched = set(), set(), 0
    for score, i, j in cand:
        if score < thr:
            break
        if i not in used_a and j not in used_b:
            used_a.add(i); used_b.add(j); matched += 1
    return matched == len(a) == len(b)

def main():
    shards = ["AREA[HasResults]true AND AREA[ResultsFirstPostDate]RANGE[MIN,2007-12-31]"]
    shards += [f"AREA[HasResults]true AND AREA[ResultsFirstPostDate]RANGE[{y}-01-01,{y}-12-31]"
               for y in range(2008, 2027)]
    with ThreadPoolExecutor(4) as ex:
        chunks = list(ex.map(fetch_shard, shards))
    studies = [s for c in chunks for s in c]
    print("total pulled", len(studies), flush=True)

    agg = {"n_pulled": len(studies)}
    head = collections.Counter()          # arm-flow headline
    pos = collections.Counter()           # positional arm-flow
    pos_out = collections.Counter()       # positional arm-outcome
    part = collections.defaultdict(collections.Counter)  # era x sponsor
    pool_same, pool_diff, pool_pos = [], [], []
    pos_outcome_ids = []

    for g in studies:
        a, b, o = g["arm"], g["flow"], g["outcome"]
        # arm-outcome positional (effect-carrying pair)
        if a and o and len(a) == len(o):
            na, no = [norm(x) for x in a], [norm(x) for x in o]
            if set(na) == set(no):
                pos_out["set_exact"] += 1
                if na != no:
                    pos_out["positional_wrong"] += 1
                    pos_out[f"wrong_narms_{min(len(a),4)}"] += 1
                    if len(a) == 2:
                        pos_outcome_ids.append(g["nct"])
        if not a or not b:
            continue
        na, nb = [norm(x) for x in a], [norm(x) for x in b]
        exact_norm = set(na) == set(nb)
        same = len(a) == len(b)
        head["n"] += 1
        head["exact_raw"] += set(a) == set(b)
        head["exact_norm"] += exact_norm
        head["same_count_nomatch"] += (not exact_norm and same)
        head["diff_count"] += (not exact_norm and not same)
        if set(a) == set(b):
            head["ladder_raw"] += 1
        elif set(x.lower() for x in a) == set(y.lower() for y in b):
            head["ladder_case_only"] += 1
        elif exact_norm:
            head["ladder_punct_space"] += 1
        else:
            head["ladder_still_nomatch"] += 1
        fuzzy_rescue = (not exact_norm and same and fuzzy_all_matched(a, b))
        head["fuzzy_rescue_0.5"] += fuzzy_rescue
        head["unjoined_exact_fuzzy"] += (not exact_norm and not fuzzy_rescue)
        # positional arm-flow
        if exact_norm and same:
            pos["set_exact"] += 1
            if na != nb:
                pos["positional_wrong"] += 1
                pos["arms_in_wrong_trials"] += len(a)
                pos["wrong_positions"] += sum(x != y for x, y in zip(na, nb))
                pos[f"wrong_narms_{min(len(a),4)}"] += 1
                pool_pos.append(g)
        # partition era x sponsor-group
        for key in (f"era={era(g['results_year'])}",
                    f"sponsor={sponsor_grp(g['sponsor'])}",
                    f"era={era(g['results_year'])}|sponsor={sponsor_grp(g['sponsor'])}",
                    f"phase={g['phase']}"):
            c = part[key]
            c["n"] += 1
            c["exact_norm"] += exact_norm
            c["unjoined_exact_fuzzy"] += (not exact_norm and not fuzzy_rescue)
            c["positional_wrong"] += (exact_norm and same and na != nb)
        if not exact_norm and same:
            pool_same.append(g)
        if not exact_norm and not same:
            pool_diff.append(g)

    agg["headline_arm_flow"] = dict(head)
    agg["positional_arm_flow"] = dict(pos)
    agg["positional_arm_outcome"] = dict(pos_out)
    agg["partition"] = {k: dict(v) for k, v in sorted(part.items())}
    out = os.environ.get("AGG_OUT", "aggregates_b13.json")
    with open(out, "w") as f:
        json.dump(agg, f, indent=1)
    print(json.dumps({k: agg[k] for k in agg if k != "partition"}, indent=1))

    hs = os.environ.get("HAND_SAMPLE")
    if hs:
        rng = random.Random(20261232)
        sample = ([dict(g, kind="same") for g in rng.sample(pool_same, 100)] +
                  [dict(g, kind="diff") for g in rng.sample(pool_diff, 30)] +
                  [dict(g, kind="positional") for g in rng.sample(pool_pos, 50)])
        rng.shuffle(sample)
        with open(hs, "w") as f:
            json.dump([{k: g[k] for k in ("nct", "arm", "flow", "kind",
                                          "sponsor", "phase")} for g in sample], f)
        print("hand sample", len(sample), "->", hs)
    pi = os.environ.get("POS_IDS")
    if pi:
        with open(pi, "w") as f:
            json.dump(pos_outcome_ids, f)
        print("pos outcome 2-arm ids", len(pos_outcome_ids), "->", pi)

if __name__ == "__main__":
    main()
