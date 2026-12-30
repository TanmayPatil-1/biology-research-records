#!/usr/bin/env python3
"""Effect-flip leg. Input: /tmp NCT list of 2-arm trials where arm
title set == first-outcome group title set (normalized) but order differs,
so a positional arm->outcome join swaps the two arms' values by
construction. Fetches first outcome measure values in ID batches (fields
limited; raw responses never stored), aggregates only to flip_aggregates.json.
Estimable = both group values numeric in first class/category."""
import collections, json, statistics, sys, time, urllib.parse, urllib.request

API = "https://clinicaltrials.gov/api/v2/studies"
FIELDS = ("NCTId,ArmGroupLabel,OutcomeGroupId,OutcomeGroupTitle,OutcomeMeasureParamType,"
          "OutcomeMeasurementGroupId,OutcomeMeasurementValue")

def fetch_batch(ids):
    params = {"format": "json", "pageSize": "100",
              "filter.ids": ",".join(ids), "fields": FIELDS}
    url = API + "?" + urllib.parse.urlencode(params)
    for attempt in range(5):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return json.load(r).get("studies") or []
        except Exception as e:  # noqa: BLE001
            print("retry", attempt, e, flush=True)
            time.sleep(5 * (attempt + 1))
    raise RuntimeError("batch fetch failed")

def main():
    ids = json.load(open(sys.argv[1]))
    agg = collections.Counter()
    agg["n_ids"] = len(ids)
    absdiff, reldiff = [], []
    param = collections.Counter()
    for k in range(0, len(ids), 100):
        for st in fetch_batch(ids[k:k + 100]):
            agg["n_returned"] += 1
            oms = ((st.get("resultsSection") or {})
                   .get("outcomeMeasuresModule") or {}).get("outcomeMeasures") or []
            if not oms:
                agg["no_outcome"] += 1
                continue
            om = oms[0]
            groups = om.get("groups") or []
            if len(groups) != 2:
                agg["groups_not_2"] += 1
                continue
            param[om.get("paramType") or "MISSING"] += 1
            classes = om.get("classes") or []
            cats = (classes[0].get("categories") or []) if classes else []
            meas = (cats[0].get("measurements") or []) if cats else []
            vals = {}
            for m in meas:
                try:
                    vals[m.get("groupId")] = float(m.get("value"))
                except (TypeError, ValueError):
                    pass
            gids = [g.get("id") for g in groups]
            if not all(g in vals for g in gids):
                agg["not_estimable"] += 1
                continue
            agg["estimable"] += 1
            v0, v1 = vals[gids[0]], vals[gids[1]]
            if v0 != v1:
                agg["values_differ_sign_flip"] += 1
                absdiff.append(abs(v0 - v1))
                denom = max(abs(v0), abs(v1))
                if denom > 0:
                    reldiff.append(abs(v0 - v1) / denom)
            else:
                agg["values_equal_no_flip"] += 1
        print("batch", k, dict(agg), flush=True)
    out = dict(agg)
    out["param_types"] = dict(param)
    if absdiff:
        out["median_abs_diff_differing"] = statistics.median(absdiff)
        out["q1_abs_diff"] = statistics.quantiles(absdiff, n=4)[0]
        out["q3_abs_diff"] = statistics.quantiles(absdiff, n=4)[2]
    if reldiff:
        out["median_rel_diff_differing"] = statistics.median(reldiff)
        out["share_rel_diff_gt_0.25"] = \
            sum(r > 0.25 for r in reldiff) / len(reldiff)
        out["share_rel_diff_gt_0.5"] = \
            sum(r > 0.5 for r in reldiff) / len(reldiff)
    with open("flip_aggregates.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps(out, indent=1))

if __name__ == "__main__":
    main()
