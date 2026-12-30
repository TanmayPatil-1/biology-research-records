#!/usr/bin/env python3
"""07: Audited pregnancy-withdrawal rate (sequential-period / true-reason).

This is the algorithm behind the headline rate
7.20/1,000 women (4,700/652,907; Poisson 95% CI 6.99-7.41; cohort-mix average), shipped so the
headline is end-to-end rerunnable from the package, not only recomputable
from the committed aggregates.

Provenance: adapted 2026-12-29 from the original audit scripts
that produced the shipped snapshot --
``scripts/01_fetch_flow.py`` (participant-flow refetch) and
``scripts/03_audit.py`` (reason taxonomy, period logic, contamination
lists, rate scenarios). The taxonomy, period-selection rules,
definite/probable/duplicate trial lists with rationale, ambiguous
follow-up adjustment, and Garwood exact-Poisson CI below are carried over
from that source; the adaptation is I/O only:

- input cohort is ``<scratch>/event_trials.csv`` as written by
  ``code/01_fetch_and_primary.py`` (columns nct, events_max_period,
  events_naive, female_denominator) instead of the audit's internal
  classified-trial file;
- participant-flow records are refetched from the ClinicalTrials.gov
  API v2 in batches of 100 NCT ids (fields as in the source fetch script)
  and cached at ``<scratch>/flow_details.json.gz`` (trial-level, outside
  the package;
  data, not redistributed); an existing cache is reused unless
  ``--refresh-flow`` is given, and ``--flow-cache``/``--event-trials``
  accept frozen inputs so the 2026-12-29 snapshot can be reproduced
  offline from frozen copies of those two files;
- outputs go to the scratch directory outside the package
  (``$OPENBIOLOGY_SCRATCH`` or ``$RECORD_SCRATCH``, else temp dir)
  (``audited_rate_scenarios.csv``, ``audited_rate_trial_level.csv``) and
  are compared against the committed snapshot aggregates, which are
  never overwritten: a live re-run drifts as the registry changes, and
  drift is reported, not committed.

Scenarios S0-S6 and S12 are the shipped table2/table7 audited-rate rows
(S3 PRIMARY, S4 minus-probable, S12 realistic lower, S5 hard lower,
S6 upper, S0 superseded unadjusted). The source audit's extra cohort
stratifications (S7-S11) required classified-trial fields that
``code/01`` does not emit and are not shipped table rows, so they are
not reproduced here.

Primary audited count per trial (source definition): true-pregnancy
reason types only (wish/planning, negative/unconfirmed, partner/mother,
pre-existing/enrolled-pregnant, and composite-ambiguous reason types
excluded), total/overall flow-group duplication removed, periods summed
sequentially EXCEPT an overall/total period that covers the others
(use it) and cumulative baseline-through-window periods (use the widest
window). Definite-contamination trials and one duplicate record are
excluded from the primary rate (events and denominator); probable-
contamination trials are retained in the primary and removed in S4.
"""
import argparse
import csv
import gzip
import json
import math
import os
import re
import tempfile
import time
from pathlib import Path

import requests
from scipy import stats

PKG = Path(__file__).resolve().parent.parent
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
            or Path(tempfile.gettempdir()) / "pregnancy-registry-silence-scratch")
API = "https://clinicaltrials.gov/api/v2/studies"
H = {"User-Agent": "pregnancy-registry-silence research (polite paginated pull)"}
FIELDS = ("NCTId,BriefTitle,OfficialTitle,Condition,InterventionName,InterventionType,"
          "EligibilityCriteria,Sex,MinimumAge,MaximumAge,EnrollmentCount,Phase,"
          "ParticipantFlowModule,BaselineCharacteristicsModule,OverallStatus,StartDate")

# Committed 2026-12-29 snapshot aggregates (results/table2_rate_variants.csv).
# A rerun is compared against these; it never overwrites them.
SNAPSHOT = {
    "S0": (1571, 1534, 5244, 764095, 5521),
    "S3": (1548, 1511, 4700, 652907, 4979),
    "S4": (1537, 1501, 4598, 650576, 4875),
    "S5": (1537, 1501, 4164, 650576, 4435),
    "S6": (1548, 1511, 4820, 652907, 5103),
    "S12": (1537, 1501, 4579, 650576, 4856),
}


# ---------------- reason taxonomy (source: 03_audit.py) ----------------
def reason_category(t):
    s = t.strip().lower()
    # composite / ambiguous bundles first
    if s in ("incarceration, pregnancy, misc", "includes pregnancy",
             "randomised in error; pregnancy; moving",
             "positive pregnancy test; subject- noncompliance; withdrew consent; lack of efficacy etc.",
             "subject: withdrew consent; non-compliant with visits; moved;lack of efficacy;positive pregnancy test",
             "phase 1b: pregnancy, phase 2: fear of covid-19 or local restrictions",
             "3 for unknown reasons and 1 pregnant",
             "pregnancy,moving away and surgery",
             "protocol violation (including pregnancy)",
             "planning to become pregnant/pregnancy",
             "pregnancy/intention to become pregnant"):
        return "composite_ambiguous"
    if re.search(r"wish|want|desire|planning|planned|plan to|trying|try to|attempt|"
                 r"intention|contemplat|would like|expressed pregnancy plans|"
                 r"she wants|pregnancy plans", s):
        return "wish_planning"
    if re.search(r"false pregnan|false positive|not due to|did not become|"
                 r"non-?pregnant|not pregnant|no pregnancy|no positive|not confirmed|"
                 r"unconfirmed|suspected|border ?line|hcg positive \(not|"
                 r"missed pregnancy test|risk of multiple pregnancy|"
                 r"not attending the pregnancy school|no ongoing", s):
        return "negative_unconfirmed"
    if re.search(r"wife|partner|mother pregnant", s):
        return "partner_mother"
    if re.search(r"prior to treat|enrolled prepregnant|enrolled during their second pregnancy|"
                 r"not treated: pregnancy|pregnant at baseline|enrolled pregnant", s):
        return "preexisting_enrolled"
    return "true_pregnancy"


PLANNED = re.compile(r"planned pregnancy|pregnancy planned|planning pregnancy|"
                     r"participants planning|subject planning|participant planning", re.I)

TOTAL_GROUP = re.compile(r"^(total|overall)\b|\btotal$", re.I)


def period_counts(per, gmap):
    """category -> count for one period, total-group duplication removed."""
    cats = {}
    for dw in per.get("dropWithdraws", []) or []:
        typ = dw.get("type", "") or ""
        if not re.search(r"pregnan", typ, re.I):
            continue
        rs = [(gmap.get(r.get("groupId"), "?"), int(float(r.get("numSubjects", 0) or 0)))
              for r in dw.get("reasons", []) or []]
        # drop a total/overall group that duplicates the sum of the others
        tot = [(g, n) for g, n in rs if TOTAL_GROUP.search(g) and n > 0]
        oth = [(g, n) for g, n in rs if not TOTAL_GROUP.search(g)]
        if tot and sum(n for _, n in oth) > 0 and tot[0][1] == sum(n for _, n in oth):
            rs = oth
        cat = reason_category(typ)
        cats[cat] = cats.get(cat, 0) + sum(n for _, n in rs)
        if cat == "wish_planning" and PLANNED.search(typ):
            cats["planned_subset"] = cats.get("planned_subset", 0) + sum(n for _, n in rs)
        cats["all_pregnan"] = cats.get("all_pregnan", 0) + sum(n for _, n in rs)
    return cats


OVERALL_TITLE = re.compile(r"\boverall\b|\bwhole\b|\bentire\b", re.I)
CUMUL_TITLE = re.compile(r"^baseline (through|to)\b", re.I)


def select_periods(titles, per_cats, key):
    """Primary period logic. Returns (count, rule)."""
    vals = [c.get(key, 0) for c in per_cats]
    if len(vals) <= 1:
        return sum(vals), "single_period"
    cumul = [i for i, t in enumerate(titles) if CUMUL_TITLE.search(t or "")]
    if len(cumul) >= 2:
        return vals[cumul[-1]], "cumulative_window_widest"
    overall = [i for i, t in enumerate(titles) if OVERALL_TITLE.search(t or "")]
    if len(overall) == 1:
        i = overall[0]
        others = sum(v for j, v in enumerate(vals) if j != i)
        if vals[i] >= others:
            return vals[i], "overall_period_covers"
        return max(vals[i], others), "overall_period_partial_max"
    return sum(vals), "sequential_sum"


# ---------------- contamination coding (source lists, verbatim) ----------------
DEFINITE = {  # pregnant / seeking pregnancy / ART / pregnancy-outcome cohort at enrollment
 "NCT00696878": "IVF controlled ovarian stimulation; 'pregnant prior to cycle 3'",
 "NCT02333227": "preterm-birth prevention; enrolled pregnant/postpartum/preconception anticipating pregnancy",
 "NCT02944682": "low-birth-weight cookstove; confirmed-pregnancy inclusion",
 "NCT01241318": "neonatal cord care; pregnant women 2nd/3rd trimester inclusion",
 "NCT03614676": "pregnancy-outcomes epidemiology in pregnant women",
 "NCT03377699": "insulin in pregnant women with T1D",
 "NCT05236725": "postpartum BP monitoring; enrolled in second pregnancy",
 "NCT03386578": "PrEP during pregnancy/postpartum; pregnant at entry",
 "NCT04883541": "yoga/meditation on birth process; pregnant inclusion",
 "NCT02210832": "smoking cessation in pregnant women",
 "NCT05440539": "pelvic-floor education during pregnancy",
 "NCT03629028": "uterine closure at primary cesarean; singleton pregnancy inclusion",
 "NCT03463577": "Boostrix safety after immunization of pregnant women",
 "NCT05057858": "TDF-FTC benchmark in pregnant women (viable pregnancy inclusion)",
 "NCT00553514": "ovulation induction",
 "NCT00725491": "controlled ovarian stimulation (IVF) — W2 hand case",
 "NCT00427700": "induction of ovulation in PCOS/infertility",
 "NCT00213148": "follicular growth/ovulation stimulation in infertility",
 "NCT01185704": "assisted reproductive technology (Cetrotide)",
 "NCT01547390": "early prevention of preeclampsia; singleton pregnancy inclusion",
 "NCT02913495": "progesterone for recurrent preterm birth; pregnant inclusion",
 "NCT01721798": "IUD comparison — contraceptive-target, pregnancy is method failure",
}
assert len(DEFINITE) == 22
PROBABLE = {  # pregnancy-adjacent cohort; incident pregnancy plausibly intended/enriched
 "NCT01711216": "menstrual-cycle regularization on dydrogesterone, oral contraceptives excluded; fertility-adjacent observational",
 "NCT00810342": "physical activity in mothers of infants 2-12mo (postpartum), planning excluded",
 "NCT01738984": "exercise in women with infants/young children (postpartum-adjacent)",
 "NCT00903344": "lactation-associated bone loss; fully lactating mothers",
 "NCT03700736": "post-partum weight loss, 8wk-12mo postpartum at enrollment",
 "NCT01856907": "recent gestational diabetes (pregnancy within 12mo)",
 "NCT02338193": "recent gestational diabetes (pregnancy within 12mo)",
 "NCT00442962": "women with prior HAART for MTCT prevention in pregnancy",
 "NCT00196313": "Seasonique (contraceptive) for dysmenorrhea",
 "NCT02668783": "etonogestrel/estradiol vaginal ring (contraceptive) for dysmenorrhea",
 "NCT00511797": "drospirenone (contraceptive) dose-finding for dysmenorrhea",
}
assert len(PROBABLE) == 11
DUPLICATE = {"NCT02563327": "PK/PD substudy record of TBTC Study 31 (NCT02410772): identical enrollment 2516, female 673, pregnancy 17 with identical arm split 8/4/5"}

# S12 realistic lower: ambiguous safety-follow-up period counts removed from
# S4 (source audit hand-identified these four follow-up-period counts; the
# 19 events are subtracted from both the denominator-subset and all-trial
# event totals, as in the source).
AMBIGUOUS_FOLLOWUP_EVENTS = {
    "NCT04184622": 10,
    "NCT03556202": 6,
    "NCT05810038": 2,
    "NCT02614261": 1,
}
assert sum(AMBIGUOUS_FOLLOWUP_EVENTS.values()) == 19


def audit_code(nct):
    if nct in DEFINITE:
        return "definite_contamination"
    if nct in PROBABLE:
        return "probable_contamination"
    if nct in DUPLICATE:
        return "duplicate_record"
    return "keep"


# ---------------- inputs ----------------
def read_event_trials(path):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    need = {"nct", "events_max_period", "events_naive", "female_denominator"}
    if not rows or not need.issubset(rows[0].keys()):
        raise SystemExit(f"{path}: expected columns {sorted(need)} "
                         "(run code/01_fetch_and_primary.py first)")
    seen = set()
    out = []
    for r in rows:
        nct = r["nct"].strip()
        if nct in seen:
            raise SystemExit(f"{path}: duplicate NCT row {nct}")
        seen.add(nct)
        denom = (r["female_denominator"] or "").strip()
        out.append({
            "nct": nct,
            "events_max_period": int(float(r["events_max_period"])),
            "events_naive": int(float(r["events_naive"])),
            "female_denominator": float(denom) if denom else None,
        })
    return out


def get(params, tries=4):
    for i in range(tries):
        r = requests.get(API, params=params, headers=H, timeout=180)
        if r.status_code == 200:
            return r.json()
        print(f" HTTP {r.status_code} try{i+1}: {r.text[:200]}", flush=True)
        time.sleep(5 * (i + 1))
    raise RuntimeError(params)


def fetch_flow(ncts, cache_path):
    """Refetch participant-flow + baseline for the kept event trials
    (source: 01_fetch_flow.py; batches of 100 ids, 0.3s apart)."""
    studies = []
    for i in range(0, len(ncts), 100):
        batch = ncts[i:i + 100]
        d = get({"filter.ids": ",".join(batch), "format": "json",
                 "pageSize": 1000, "fields": FIELDS})
        studies += d.get("studies", [])
        print(f"batch {i//100+1}/{(len(ncts)+99)//100} cum={len(studies)}", flush=True)
        time.sleep(0.3)
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = cache_path.with_suffix(cache_path.suffix + ".tmp")
    with gzip.open(tmp, "wt") as f:
        json.dump(studies, f)
    tmp.rename(cache_path)
    print("saved", len(studies), "->", cache_path)
    return studies


def load_flow(ncts, cache_path, refresh):
    if cache_path.exists() and not refresh:
        print(f"using cached flow records: {cache_path} "
              "(--refresh-flow to refetch live)")
        with gzip.open(cache_path, "rt") as f:
            studies = json.load(f)
    else:
        studies = fetch_flow(ncts, cache_path)
    by_nct = {s["protocolSection"]["identificationModule"]["nctId"]: s
              for s in studies}
    missing = [n for n in ncts if n not in by_nct]
    if missing:
        raise SystemExit(f"flow records missing for {len(missing)} cohort "
                         f"trials (first: {missing[:5]}); refusing to "
                         "count them as zero -- refresh the cache or "
                         "check the cohort file")
    return by_nct


# ---------------- rates (source poisson/rate, stdlib containers) ----------------
def poisson(events, denom):
    """Garwood exact Poisson rate per 1,000 and 95% CI."""
    if denom <= 0:
        return (math.nan, math.nan, math.nan)
    r = 1000 * events / denom
    lo = 1000 * stats.chi2.ppf(0.025, 2 * events) / 2 / denom if events > 0 else 0.0
    hi = 1000 * stats.chi2.ppf(0.975, 2 * (events + 1)) / 2 / denom
    return r, lo, hi


def rate(rows, numcol, label):
    d = [r for r in rows if (r["female_denominator"] or 0) > 0]
    e = int(sum(r[numcol] for r in d))
    f = float(sum(r["female_denominator"] for r in d))
    r, lo, hi = poisson(e, f)
    return {"scenario": label, "trials": len(rows), "denom_trials": len(d),
            "events_in_denom": e,
            "female_denom": int(f) if f == int(f) else f,
            "rate_per_1000": round(r, 3), "poisson_lo": round(lo, 3),
            "poisson_hi": round(hi, 3),
            "events_all_trials": int(sum(x[numcol] for x in rows))}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--event-trials", type=Path, default=DATA / "event_trials.csv",
                    help="cohort CSV from code/01 (default <scratch>/event_trials.csv)")
    ap.add_argument("--flow-cache", type=Path, default=DATA / "flow_details.json.gz",
                    help="participant-flow cache (default <scratch>/flow_details.json.gz)")
    ap.add_argument("--refresh-flow", action="store_true",
                    help="refetch flow records live instead of using the cache")
    ap.add_argument("--out-dir", type=Path, default=DATA,
                    help="output directory for scenario/trial-level CSVs (default scratch)")
    args = ap.parse_args()

    ev = read_event_trials(args.event_trials)
    print(f"cohort trials: {len(ev)} from {args.event_trials}")
    studies = load_flow([r["nct"] for r in ev], args.flow_cache, args.refresh_flow)

    keys = ["true_pregnancy", "wish_planning", "planned_subset",
            "negative_unconfirmed", "partner_mother", "preexisting_enrolled",
            "composite_ambiguous", "all_pregnan"]
    aud = []
    for r in ev:
        s = studies[r["nct"]]
        pf = (s.get("resultsSection") or {}).get("participantFlowModule", {}) or {}
        gmap = {g["id"]: g.get("title", "") for g in pf.get("groups", []) or []}
        periods = pf.get("periods", []) or []
        titles = [p.get("title", "") for p in periods]
        per_cats = [period_counts(p, gmap) for p in periods]
        rec = dict(r)
        rules = {}
        for key in keys:
            rec[f"prim_{key}"], rules[key] = select_periods(titles, per_cats, key)
            rec[f"naive_{key}"] = sum(c.get(key, 0) for c in per_cats)
            rec[f"maxper_{key}"] = max([c.get(key, 0) for c in per_cats], default=0)
        # Source audit stored the all_pregnan rule as period_rule (last key
        # in its loop); keep that, and also record the true-pregnancy rule.
        rec["period_rule"] = rules["all_pregnan"]
        rec["period_rule_true_pregnancy"] = rules["true_pregnancy"]
        rec["n_periods"] = len(periods)
        rec["period_titles"] = " | ".join(titles)
        rec["per_period_true"] = ";".join(str(c.get("true_pregnancy", 0)) for c in per_cats)
        rec["audit_code"] = audit_code(r["nct"])
        rec["audit_note"] = (DEFINITE.get(r["nct"]) or PROBABLE.get(r["nct"])
                             or DUPLICATE.get(r["nct"]) or "")
        rec["upper_events"] = (rec["prim_true_pregnancy"]
                               + rec["prim_composite_ambiguous"]
                               + rec["prim_planned_subset"])
        aud.append(rec)

    # replication check: all_pregnan naive/max vs code/01 input counts
    # (group dedup may differ in 2 trials, as in the source audit)
    diffs = [r for r in aud
             if r["naive_all_pregnan"] != r["events_naive"]
             or r["maxper_all_pregnan"] != r["events_max_period"]]
    print("replication diffs vs input counts (group-dedup only expected):")
    for r in diffs:
        print(f"  {r['nct']} max input={r['events_max_period']} "
              f"recomputed={r['maxper_all_pregnan']} naive input={r['events_naive']} "
              f"recomputed={r['naive_all_pregnan']}")
    if not diffs:
        print("  none")

    primary = [r for r in aud
               if r["audit_code"] not in ("definite_contamination", "duplicate_record")]
    conservative = [r for r in aud if r["audit_code"] == "keep"]
    scen = [
        rate(aud, "events_max_period", "S0 original: max-period, all pregnan* reasons, all 1571"),
        rate(aud, "prim_all_pregnan", "S1 period-fix only (sequential sum/overall/cumulative, group dedup)"),
        rate(aud, "prim_true_pregnancy", "S2 S1 + reason filter (true pregnancy only)"),
        rate(primary, "prim_true_pregnancy", "S3 PRIMARY audited: S2 - definite contamination - duplicate record"),
        rate(conservative, "prim_true_pregnancy", "S4 S3 - probable contamination"),
        rate(conservative, "maxper_true_pregnancy", "S5 lower bound: S4 with max-period instead of sequential sum"),
        rate(primary, "upper_events", "S6 upper bound: S3 + composite-ambiguous + planned-pregnancy reasons"),
    ]
    # S12 realistic lower: S4 minus ambiguous safety-follow-up period counts
    s4 = scen[4]
    e12 = s4["events_in_denom"] - sum(AMBIGUOUS_FOLLOWUP_EVENTS.values())
    r12, lo12, hi12 = poisson(e12, s4["female_denom"])
    scen.append({"scenario": "S12 realistic lower: S4 - ambiguous follow-up-period events (19)",
                 "trials": s4["trials"], "denom_trials": s4["denom_trials"],
                 "events_in_denom": e12, "female_denom": s4["female_denom"],
                 "rate_per_1000": round(r12, 3), "poisson_lo": round(lo12, 3),
                 "poisson_hi": round(hi12, 3),
                 "events_all_trials": s4["events_all_trials"]
                 - sum(AMBIGUOUS_FOLLOWUP_EVENTS.values())})

    for s in scen:
        print(f"{s['scenario']}: trials={s['trials']} denom_trials={s['denom_trials']} "
              f"events_in_denom={s['events_in_denom']} women={s['female_denom']} "
              f"rate={s['rate_per_1000']:.3f}/1000 "
              f"CI {s['poisson_lo']:.3f}-{s['poisson_hi']:.3f} "
              f"events_all={s['events_all_trials']}")

    total_max = sum(r["events_max_period"] for r in aud)
    for code_ in ["definite_contamination", "probable_contamination", "duplicate_record"]:
        g = [r for r in aud if r["audit_code"] == code_]
        gd = [r for r in g if (r["female_denominator"] or 0) > 0]
        print(f"{code_}: trials={len(g)} "
              f"events_max={sum(r['events_max_period'] for r in g)} "
              f"({100 * sum(r['events_max_period'] for r in g) / total_max:.1f}% of {total_max}) "
              f"prim_true={sum(r['prim_true_pregnancy'] for r in g)} "
              f"female={sum(r['female_denominator'] for r in gd):.0f}")
    for k in keys:
        print(f"reason {k}: prim={sum(r[f'prim_{k}'] for r in aud)} "
              f"naive={sum(r[f'naive_{k}'] for r in aud)}")
    changed = [r for r in aud if r["prim_all_pregnan"] != r["events_max_period"]]
    print(f"period-fix changes count in {len(changed)} trials, net "
          f"{sum(r['prim_all_pregnan'] for r in aud) - total_max} events "
          f"(prim {sum(r['prim_all_pregnan'] for r in aud)} vs max {total_max} "
          f"vs naive {sum(r['events_naive'] for r in aud)})")

    args.out_dir.mkdir(parents=True, exist_ok=True)
    scen_path = args.out_dir / "audited_rate_scenarios.csv"
    with open(scen_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(scen[0].keys()))
        w.writeheader()
        w.writerows(scen)
    trial_path = args.out_dir / "audited_rate_trial_level.csv"
    cols = (["nct", "audit_code", "audit_note", "events_max_period", "events_naive",
             "female_denominator", "n_periods", "period_rule",
             "period_rule_true_pregnancy", "period_titles", "per_period_true"]
            + [f"{p}_{k}" for k in keys for p in ("prim", "naive", "maxper")]
            + ["upper_events"])
    with open(trial_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(aud)
    print(f"wrote {scen_path} and {trial_path} (trial-level, git-ignored)")

    # Snapshot comparison: report drift, never overwrite committed results/.
    print("snapshot comparison vs committed 2026-12-29 aggregates "
          "(trials, denom_trials, events_in_denom, women, events_all):")
    all_match = True
    for s in scen:
        tag = s["scenario"].split()[0]
        if tag not in SNAPSHOT:
            continue
        got = (s["trials"], s["denom_trials"], s["events_in_denom"],
               s["female_denom"], s["events_all_trials"])
        match = got == SNAPSHOT[tag]
        all_match = all_match and match
        print(f"  {tag}: {'MATCH' if match else 'DRIFT'} got={got} "
              f"snapshot={SNAPSHOT[tag]}")
    print("SNAPSHOT MATCH: headline aggregate reproduced exactly"
          if all_match else
          "SNAPSHOT DRIFT: live/frozen inputs differ from the 2026-12-29 "
          "snapshot; committed results/ tables remain the snapshot record "
          "and were not overwritten")


if __name__ == "__main__":
    main()
