#!/usr/bin/env python3
"""ClinicalTrials.gov design-field census: allocation vs intervention model vs arm list.

One command:  python3 code/01_fetch_and_analyze.py
Stdlib only, no API key. Queries the live ClinicalTrials.gov API v2, so counts
drift as the registry changes; results/summary.json committed in this package
is the 2026-12-29 snapshot. Trial-level derived CSVs go to scratch
outside this package (never data/; not
redistributed); aggregate tables go to results/.
"""
import collections, csv, json, math, os, pathlib, re, tempfile, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
SCRATCH = pathlib.Path(os.environ.get("OPENBIOLOGY_SCRATCH")
                       or os.environ.get("RECORD_SCRATCH")
                       or pathlib.Path(tempfile.gettempdir())
                       / "ctgov-design-field-census-scratch")
BASE = "https://clinicaltrials.gov/api/v2/studies"
FIELDS = ("NCTId,BriefTitle,DesignAllocation,DesignInterventionModel,DesignMasking,"
          "ArmGroupLabel,ArmGroupType,BriefSummary,Phase,LeadSponsorClass,StartDate,OverallStatus")
I = "AREA[StudyType]INTERVENTIONAL"
R = f"{I} AND AREA[DesignAllocation]RANDOMIZED"
SG = "AREA[DesignInterventionModel]SINGLE_GROUP"
ERAS = [("<=2012", "RANGE[1990-01-01,2012-12-31]"), ("2013-2017", "RANGE[2013-01-01,2017-12-31]"),
        ("2018-2021", "RANGE[2018-01-01,2021-12-31]"), ("2022-2027", "RANGE[2022-01-01,2027-12-31]")]
# Census era strata: dated eras plus post-2027 starts and a separate undated
# stratum (missing start dates are never bucketed into a dated era).
CENSUS_ERAS = ["<=2012", "2013-2017", "2018-2021", "2022-2027", "2028+", "undated"]
COMPARATOR = ("PLACEBO_COMPARATOR", "SHAM_COMPARATOR", "ACTIVE_COMPARATOR", "NO_INTERVENTION")


def fetch(adv, page_size=1, token=None):
    p = {"pageSize": str(page_size), "filter.advanced": adv, "fields": FIELDS, "countTotal": "true"}
    if token:
        p["pageToken"] = token
    with urllib.request.urlopen(BASE + "?" + urllib.parse.urlencode(p), timeout=60) as r:
        return json.load(r)


def count(adv):
    return fetch(adv, 1)["totalCount"]


def row(s, era=None):
    ps = s["protocolSection"]
    arms = ps.get("armsInterventionsModule", {}).get("armGroups", [])
    di = ps.get("designModule", {}).get("designInfo", {})
    text = (ps.get("identificationModule", {}).get("briefTitle", "") + " " +
            ps.get("descriptionModule", {}).get("briefSummary", "")).lower()
    types = [a.get("type", "MISSING") for a in arms]
    return dict(era=era, nct=ps["identificationModule"]["nctId"],
                title=ps.get("identificationModule", {}).get("briefTitle", ""),
                allocation=di.get("allocation"), model=di.get("interventionModel"),
                masking=di.get("maskingInfo", {}).get("masking"),
                sponsor=ps.get("sponsorCollaboratorsModule", {}).get("leadSponsor", {}).get("class"),
                status=ps.get("statusModule", {}).get("overallStatus"),
                start=ps.get("statusModule", {}).get("startDateStruct", {}).get("date"),
                n_arms=len(arms), arm_types=";".join(types),
                comparator=any(t in COMPARATOR for t in types),
                txt_random=bool(re.search(r"random", text)),
                arm_labels=" | ".join(a.get("label", "") for a in arms))


def census(adv):
    rows, token = [], None
    while True:
        d = fetch(adv, 1000, token)
        rows += [row(s) for s in d["studies"]]
        token = d.get("nextPageToken")
        print(f"  census {len(rows)}/{d.get('totalCount')}")
        if not token:
            return rows


def sample(base_adv, per_era=250):
    """First `per_era` API-returned records per start-date era (NOT a random draw)."""
    rows = []
    for era, rng in ERAS:
        d = fetch(f"{base_adv} AND AREA[StartDate]{rng}", per_era)
        rows += [row(s, era) for s in d["studies"]]
    return rows


def wilson(k, n):
    if n == 0:
        return [None, None]
    p, z = k / n, 1.96
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return [round(100 * max(0, c - h), 2), round(100 * min(1, c + h), 2)]


def frac(rows, pred, ci=False):
    k, n = sum(1 for r in rows if pred(r)), len(rows)
    out = {"k": k, "n": n, "pct": round(100 * k / n, 2) if n else None}
    if ci:
        out["wilson95_pct"] = wilson(k, n)
    return out


def era_of(r):
    s = r["start"]
    if not s:
        return "undated"
    return "<=2012" if s <= "2012-12-31" else "2013-2017" if s <= "2017-12-31" \
        else "2018-2021" if s <= "2021-12-31" else "2022-2027" if s <= "2027-12-31" else "2028+"


def summarize_census(rows):
    return {
        "n": len(rows),
        "multi_arm": frac(rows, lambda r: r["n_arms"] >= 2),
        "multi_with_comparator": frac(rows, lambda r: r["n_arms"] >= 2 and r["comparator"]),
        "one_arm": frac(rows, lambda r: r["n_arms"] == 1),
        "zero_arms": frac(rows, lambda r: r["n_arms"] == 0),
        "one_arm_no_random_text": frac(rows, lambda r: r["n_arms"] == 1 and not r["txt_random"]),
        "masking_mix": dict(collections.Counter(r["masking"] for r in rows)),
        "by_era": {e: {"n": len([r for r in rows if era_of(r) == e]),
                       "multi_arm": frac([r for r in rows if era_of(r) == e], lambda r: r["n_arms"] >= 2),
                       "multi_with_comparator": frac([r for r in rows if era_of(r) == e],
                                                     lambda r: r["n_arms"] >= 2 and r["comparator"])}
                   for e in CENSUS_ERAS},
        "by_sponsor": {s: {"n": len([r for r in rows if r["sponsor"] == s]),
                           "multi_arm": frac([r for r in rows if r["sponsor"] == s], lambda r: r["n_arms"] >= 2)}
                       for s in sorted({r["sponsor"] for r in rows if r["sponsor"]})},
        "status_completed_terminated_pct": round(
            100 * sum(1 for r in rows if r["status"] in ("COMPLETED", "TERMINATED")) / len(rows), 1),
    }


def summarize_sample(rows):
    return {"n": len(rows),
            "multi_arm": frac(rows, lambda r: r["n_arms"] >= 2, ci=True),
            "multi_with_comparator": frac(rows, lambda r: r["n_arms"] >= 2 and r["comparator"], ci=True),
            "one_arm": frac(rows, lambda r: r["n_arms"] == 1, ci=True),
            "zero_arms": frac(rows, lambda r: r["n_arms"] == 0, ci=True)}


def main():
    counts = {
        "interventional": count(I), "randomized": count(R),
        "randomized_single_group": count(f"{R} AND {SG}"),
        "single_group_all_alloc": count(f"{I} AND {SG}"),
        "randomized_double": count(f"{R} AND AREA[DesignMasking]DOUBLE"),
        "randomized_double_single_group": count(f"{R} AND AREA[DesignMasking]DOUBLE AND {SG}"),
        "nonrandomized_single_group": count(f"{I} AND AREA[DesignAllocation]NON_RANDOMIZED AND {SG}"),
        "na_parallel": count(f"{I} AND AREA[DesignAllocation]NA AND AREA[DesignInterventionModel]PARALLEL"),
    }
    print(json.dumps(counts, indent=1))
    print("Census A: Randomized + SingleGroup")
    A = census(f"{R} AND {SG}")
    print("Census AD: Randomized + Double-masked + SingleGroup")
    AD = census(f"{R} AND AREA[DesignMasking]DOUBLE AND {SG}")
    print("Samples B/C/D: first 250 per era (not random)")
    B = sample(f"{R} AND AREA[DesignMasking]DOUBLE")   # RCT-filter reverse check
    C = sample(f"{I} AND {SG}")                        # single-arm filter contamination
    D = sample(f"{I} AND AREA[DesignAllocation]NA")    # clean-field control
    era_pop_C = {e: count(f"{I} AND {SG} AND AREA[StartDate]{rng}") for e, rng in ERAS}
    tot = sum(era_pop_C.values())
    est = sum(era_pop_C[e] * (sum(1 for r in C if r["era"] == e and r["n_arms"] >= 2) / 250) for e, _ in ERAS)
    summary = {
        "snapshot_note": "Live registry; committed summary.json is the 2026-12-29 snapshot.",
        "counts": counts,
        "A_census_randomized_single_group": summarize_census(A),
        "AD_census_randomized_double_single_group": summarize_census(AD),
        "B_sample_randomized_double": summarize_sample(B),
        "C_sample_single_group_all_alloc": summarize_sample(C),
        "D_sample_allocation_na": summarize_sample(D),
        "C_allocation_mix": dict(collections.Counter(r["allocation"] for r in C)),
        "C_multiarm_by_alloc": {a: frac([r for r in C if r["allocation"] == a], lambda r: r["n_arms"] >= 2)
                                for a in sorted({r["allocation"] for r in C if r["allocation"]})},
        "C_era_reweighted_multiarm_estimate": {"era_population_sum": tot, "est_count": round(est),
                                               "pct": round(100 * est / tot, 2)},
    }
    (ROOT / "results").mkdir(exist_ok=True)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    (ROOT / "results" / "summary.json").write_text(json.dumps(summary, indent=1))
    for rows, fn in [(A, "censusA_rand_single.csv"), (AD, "censusAD_rand_double_single.csv"),
                     (B, "sampleB_rand_double.csv"), (C, "sampleC_single_all.csv"), (D, "sampleD_alloc_na.csv")]:
        with open(SCRATCH / fn, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            w.writeheader(); w.writerows(rows)
    # Aggregate tables for the README / figure
    with open(ROOT / "results" / "table1_census_by_era.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["era", "n", "multi_arm_k", "multi_arm_pct", "multi_with_comparator_k", "multi_with_comparator_pct"])
        for e, v in summary["A_census_randomized_single_group"]["by_era"].items():
            w.writerow([e, v["n"], v["multi_arm"]["k"], v["multi_arm"]["pct"],
                        v["multi_with_comparator"]["k"], v["multi_with_comparator"]["pct"]])
    with open(ROOT / "results" / "table2_filter_samples.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["filter_sample", "n", "multi_arm_k", "multi_arm_pct", "one_arm_k", "one_arm_pct", "zero_arms_k", "zero_arms_pct"])
        for name, key in [("B Randomized+Double", "B_sample_randomized_double"),
                          ("C SingleGroup any allocation", "C_sample_single_group_all_alloc"),
                          ("D Allocation NA (control)", "D_sample_allocation_na")]:
            v = summary[key]
            w.writerow([name, v["n"], v["multi_arm"]["k"], v["multi_arm"]["pct"], v["one_arm"]["k"],
                        v["one_arm"]["pct"], v["zero_arms"]["k"], v["zero_arms"]["pct"]])
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
