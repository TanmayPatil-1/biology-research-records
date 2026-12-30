#!/usr/bin/env python3
"""01: In-trial pregnancy via participant-flow reasons, ClinicalTrials.gov API v2.

Stage 1 screens all COMPLETED/TERMINATED trials with results first posted
>= 2008-01-01 (fields-limited, paginated) for a pregnan* participant-flow
reason-not-completed with >0 subjects, then excludes pregnancy-condition /
contraceptive trials by condition/intervention keywords. Stage 2 fetches full
records for the kept event trials (baseline female denominator + fetal-outcome
term search in the full record and in resultsSection only).

Outputs: results/summary_primary.json (aggregate), and in scratch
outside the package event_trials.csv + excluded_sample.json
(trial-level, not redistributed; never data/).
The registry is live: a re-run will not reproduce the 2026-12-29 snapshot
exactly. No participant-level data are involved; all inputs are public
registry records fetched from the ClinicalTrials.gov API.
"""
import json, os, re, tempfile, time, csv
from pathlib import Path
from collections import Counter
import requests

H = {"User-Agent": "pregnancy-registry-silence research (polite paginated pull)"}
PKG = Path(__file__).resolve().parent.parent
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
            or Path(tempfile.gettempdir()) / "pregnancy-registry-silence-scratch"); RESULTS = PKG / "results"
DATA.mkdir(parents=True, exist_ok=True); RESULTS.mkdir(exist_ok=True)
API = "https://clinicaltrials.gov/api/v2/studies"
PREG = re.compile(r"pregnan", re.I)
EXCL_KEYWORDS = ["pregnan", "contracept", "abortion", "obstetric", "postpartum",
    "perinatal", "prenatal", "antenatal", "lactation", "breastfeeding", "breast feeding",
    "infertility", "fertility", "embryo", "fetal", "foetal", "childbirth", "birth control",
    "miscarriage", "stillbirth", "puerperal", "gestational", "placenta"]
FETAL_TERMS = ["live birth", "miscarriage", "congenital", "stillbirth", "neonatal"]
EXTRA_TERMS = ["fetal outcome", "pregnancy outcome", "birth defect", "spontaneous abortion"]
# Audited-headline banner emitted as the FIRST key of summary_primary.json
# (identical block in 02_robustness.py for summary_addendum.json, and in the
# shipped results/summary.json, which no script regenerates). The rate
# fields this script computes are raw pre-audit machine outputs; without
# this banner a rerun would silently drop the warning that they are
# superseded by the audited headline (code/07 + code/03, 2026-12-29
# snapshot). Keep the two copies byte-identical.
AUDITED_HEADLINE_BANNER = {
    "rate_per_1000_women": 7.2,
    "rate_qualifier": "cohort-mix average, not a per-trial expectation",
    "events_in_denominator_subset": 4700,
    "women_denominator": 652907,
    "poisson_ci95_per_1000": [6.99, 7.41],
    "sensitivity_range_per_1000": [7.0, 7.4],
    "visibility_adjusted": "409/1549 refined adverse (26.4%); 0/1549 live-birth AE term; accounted in AE tables <=726/4731 (<=15.35% upper bound; share of constructed maximum-period denominator, missing/null numAffected treated as 0)",
    "note": "Rate fields in this file are raw pre-audit machine outputs (maximum-period, all pregnan* reasons, 1,571 trials) retained for provenance. Any 6.86/1,000 value in this file is superseded and must not be quoted as headline; see summary_reframed.json and table7.",
}

def get(params, tries=3):
    for i in range(tries):
        r = requests.get(API, params=params, headers=H, timeout=180)
        if r.status_code == 200:
            return r
        print(f"  HTTP {r.status_code} try {i+1}: {r.text[:200]}", flush=True)
        time.sleep(5 * (i + 1))
    raise RuntimeError(f"failed {params} last {r.status_code} {r.text[:300]}")

# ---------- Stage 1 ----------
params = {"filter.overallStatus": "COMPLETED,TERMINATED",
          "filter.advanced": "AREA[ResultsFirstPostDate]RANGE[2008-01-01,MAX]",
          "countTotal": "true", "pageSize": 1000, "format": "json",
          "fields": "NCTId,OverallStatus,Condition,InterventionName,InterventionType,ParticipantFlowModule"}
screened = 0; total_count = None; pages = 0
events = []  # dicts
reason_type_counter = Counter()       # pregnan-matching types, trials
reason_type_subjects = Counter()
trials_with_flow = 0; trials_preg_type_any = 0
t0 = time.time()
while True:
    r = get(params)
    data = r.json()
    if total_count is None:
        total_count = data.get("totalCount")
        print(f"totalCount={total_count}", flush=True)
    studies = data.get("studies", [])
    pages += 1
    for s in studies:
        screened += 1
        proto = s.get("protocolSection", {})
        nct = proto.get("identificationModule", {}).get("nctId")
        status = proto.get("statusModule", {}).get("overallStatus")
        conditions = proto.get("conditionsModule", {}).get("conditions", []) or []
        interventions = proto.get("armsInterventionsModule", {}).get("interventions", []) or []
        int_names = [i.get("name", "") for i in interventions]
        int_types = [i.get("type", "") for i in interventions]
        pf = s.get("resultsSection", {}).get("participantFlowModule", {}) or {}
        periods = pf.get("periods", []) or []
        if periods:
            trials_with_flow += 1
        per_period = []
        types_seen = set()
        for per in periods:
            p_sum = 0
            for dw in per.get("dropWithdraws", []) or []:
                typ = dw.get("type", "") or ""
                if PREG.search(typ):
                    n_sub = 0
                    for reason in dw.get("reasons", []) or []:
                        try:
                            n_sub += int(float(reason.get("numSubjects", 0) or 0))
                        except Exception:
                            pass
                    types_seen.add(typ)
                    p_sum += n_sub
                    reason_type_subjects[typ] += n_sub
            per_period.append(p_sum)
        for t in types_seen:
            reason_type_counter[t] += 1
        if types_seen:
            trials_preg_type_any += 1
        naive = sum(per_period)
        max_period = max(per_period) if per_period else 0
        if max_period > 0:
            hay = " | ".join(conditions + int_names).lower()
            excl_hits = [k for k in EXCL_KEYWORDS if k in hay]
            events.append({"nct": nct, "status": status, "conditions": conditions,
                           "interventions": int_names, "intervention_types": int_types,
                           "events_naive_sum_periods": naive, "events_max_period": max_period,
                           "per_period": per_period, "preg_reason_types": sorted(types_seen),
                           "excluded": bool(excl_hits), "excl_hits": excl_hits})
    if pages % 10 == 0 or not data.get("nextPageToken"):
        print(f"page {pages} screened={screened} event_trials_sofar={len(events)} "
              f"elapsed={time.time()-t0:.0f}s", flush=True)
    token = data.get("nextPageToken")
    if not token:
        break
    params["pageToken"] = token
    time.sleep(0.3)

print(f"Stage1 done: screened={screened} totalCount={total_count} pages={pages} "
      f"with_flow={trials_with_flow} preg_type_any={trials_preg_type_any} event_trials={len(events)}")
print("preg reason types (trials):", dict(reason_type_counter))
print("preg reason types (subjects naive):", dict(reason_type_subjects))

kept = [e for e in events if not e["excluded"]]
excluded = [e for e in events if e["excluded"]]
print(f"event trials pre-exclusion={len(events)} excluded={len(excluded)} kept={len(kept)}")
print(f"events kept: max_period sum={sum(e['events_max_period'] for e in kept)} "
      f"naive sum={sum(e['events_naive_sum_periods'] for e in kept)}")

# ---------- Stage 2: full records for kept event trials ----------
def parse_female(bc):
    """Return female count or None from baselineCharacteristicsModule."""
    if not bc:
        return None
    groups = {g.get("id"): (g.get("title") or "") for g in bc.get("groups", []) or []}
    for m in bc.get("measures", []) or []:
        title = (m.get("title") or "").lower()
        if "sex" not in title and "gender" not in title and title.strip() != "female":
            continue
        for cls in m.get("classes", []) or []:
            for cat in cls.get("categories", []) or []:
                ctitle = (cat.get("title") or "").strip().lower()
                is_female = ctitle == "female" or ctitle.startswith("female ") or \
                    (title.strip() == "female" and ctitle in ("", "total", "overall"))
                if not is_female:
                    continue
                meas = cat.get("measurements", []) or []
                vals = {}
                for mm in meas:
                    try:
                        vals[mm.get("groupId")] = float(mm.get("value"))
                    except Exception:
                        pass
                if not vals:
                    continue
                # prefer Total group
                for gid, v in vals.items():
                    if groups.get(gid, "").strip().lower() == "total":
                        return v
                return sum(vals.values())
    return None

kept_by_nct = {e["nct"]: e for e in kept}
ncts = list(kept_by_nct.keys())
fetched = 0
for i in range(0, len(ncts), 100):
    batch = ncts[i:i+100]
    r = get({"filter.ids": ",".join(batch), "format": "json", "pageSize": 1000})
    for s in r.json().get("studies", []):
        nct = s.get("protocolSection", {}).get("identificationModule", {}).get("nctId")
        e = kept_by_nct.get(nct)
        if e is None:
            continue
        fetched += 1
        bc = s.get("resultsSection", {}).get("baselineCharacteristicsModule", {})
        e["female_denominator"] = parse_female(bc)
        full_text = json.dumps(s).lower()
        results_text = json.dumps(s.get("resultsSection", {})).lower()
        # remove the flow reason itself so 'pregnancy' reason doesn't count; fetal terms are distinct anyway
        e["fetal_terms_full"] = [t for t in FETAL_TERMS if t in full_text]
        e["fetal_terms_results"] = [t for t in FETAL_TERMS if t in results_text]
        e["extra_terms_full"] = [t for t in EXTRA_TERMS if t in full_text]
        e["extra_terms_results"] = [t for t in EXTRA_TERMS if t in results_text]
    print(f"stage2 batch {i//100+1}: fetched cumulative={fetched}/{len(ncts)}", flush=True)
    time.sleep(0.3)

for e in kept:
    e.setdefault("female_denominator", None)
    e.setdefault("fetal_terms_full", []); e.setdefault("fetal_terms_results", [])
    e.setdefault("extra_terms_full", []); e.setdefault("extra_terms_results", [])

with_denom = [e for e in kept if e["female_denominator"] is not None and e["female_denominator"] > 0]
denom_missing_pct = 100 * (1 - len(with_denom) / len(kept)) if kept else None
fetal_full = [e for e in kept if e["fetal_terms_full"]]
fetal_results = [e for e in kept if e["fetal_terms_results"]]
total_female = sum(e["female_denominator"] for e in with_denom)
events_in_denom = sum(e["events_max_period"] for e in with_denom)
term_counter_full = Counter(t for e in kept for t in e["fetal_terms_full"])
term_counter_results = Counter(t for e in kept for t in e["fetal_terms_results"])
status_counter = Counter(e["status"] for e in kept)
events_per_trial = sorted(e["events_max_period"] for e in kept)

summary = {
    "_audited_headline_supersedes_rate_fields_in_this_file": AUDITED_HEADLINE_BANNER,
    "test": "in-trial pregnancy, ClinicalTrials.gov",
    "query_stage1": "filter.overallStatus=COMPLETED,TERMINATED & filter.advanced=AREA[ResultsFirstPostDate]RANGE[2008-01-01,MAX], pageSize=1000, fields=NCTId,OverallStatus,Condition,InterventionName,InterventionType,ParticipantFlowModule",
    "totalCount_api": total_count, "trials_screened": screened, "pages": pages,
    "trials_with_participant_flow": trials_with_flow,
    "trials_with_pregnan_reason_type_any_count_incl_zero": trials_preg_type_any,
    "preg_reason_types_trials": dict(reason_type_counter),
    "preg_reason_types_subjects_naive": dict(reason_type_subjects),
    "event_trials_pre_exclusion": len(events),
    "event_trials_excluded_pregnancy_condition_or_contraceptive_keywords": len(excluded),
    "exclusion_keywords": EXCL_KEYWORDS,
    "event_trials_kept": len(kept),
    "total_pregnancy_events_kept_max_period": sum(e["events_max_period"] for e in kept),
    "total_pregnancy_events_kept_naive_sum_periods": sum(e["events_naive_sum_periods"] for e in kept),
    "events_per_kept_trial_median": events_per_trial[len(events_per_trial)//2] if events_per_trial else None,
    "events_per_kept_trial_max": max(events_per_trial) if events_per_trial else None,
    "kept_status_counter": dict(status_counter),
    "stage2_full_records_fetched": fetched,
    "female_denominator_available_trials": len(with_denom),
    "female_denominator_available_pct": 100 * len(with_denom) / len(kept) if kept else None,
    "female_denominator_missing_pct": denom_missing_pct,
    "total_female_in_denom_trials": total_female,
    "events_in_denom_trials_max_period": events_in_denom,
    "events_per_1000_women_denom_subset": 1000 * events_in_denom / total_female if total_female else None,
    # Strict substring term counts are a superseded term-list artifact
    # (missed most MedDRA adverse-outcome terms; see CHANGELOG.md). Keys are
    # labelled DO_NOT_QUOTE and retained for provenance only, never as
    # visibility estimates. Primary: refined MedDRA scan 419/1,571 = 26.7%
    # (unrefined 424/1,571 = 27.0% sensitivity only), via script 03.
    "artifact_strict_substring_DO_NOT_QUOTE__fetal_terms": FETAL_TERMS,
    "artifact_strict_substring_DO_NOT_QUOTE__trials_any_fetal_term_full_record": len(fetal_full),
    "artifact_strict_substring_DO_NOT_QUOTE__pct_any_fetal_term_full_record": 100 * len(fetal_full) / len(kept) if kept else None,
    "artifact_strict_substring_DO_NOT_QUOTE__trials_any_fetal_term_results_section": len(fetal_results),
    "artifact_strict_substring_DO_NOT_QUOTE__pct_any_fetal_term_results_section": 100 * len(fetal_results) / len(kept) if kept else None,
    "artifact_strict_substring_DO_NOT_QUOTE__fetal_term_counter_full": dict(term_counter_full),
    "artifact_strict_substring_DO_NOT_QUOTE__fetal_term_counter_results": dict(term_counter_results),
    "elapsed_sec": round(time.time() - t0, 1),
    "analysis": "in-trial pregnancy registry visibility, ClinicalTrials.gov",
    "_artifact_warning_strict_substring_DO_NOT_QUOTE": (
        "Superseded strict substring-search fields were scrubbed from "
        "results/summary.json and results/summary_addendum.json (2026-12-29, "
        ") and are labelled DO_NOT_QUOTE here: that term list missed most "
        "MedDRA adverse-outcome terms (e.g. 'abortion spontaneous', 'ectopic "
        "pregnancy', 'foetal death'), so its visibility figure was a term-list "
        "artifact and must not be quoted; see CHANGELOG.md for the labelled "
        "historical warning. Primary adverse-visibility figure: refined scan "
        "419/1571 = 26.7%; unrefined 424/1571 = 27.0% is a labelled "
        "sensitivity only (results/table9_adverse_only_visibility.csv, "
        "results/summary_reframed.json). Fields renamed with the "
        "artifact_strict_substring_DO_NOT_QUOTE__ prefix are retained for "
        "provenance only and are not visibility estimates."),
}
(RESULTS / "summary_primary.json").write_text(json.dumps(summary, indent=2) + "\n")
with open(DATA / "event_trials.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["nct", "status", "events_max_period", "events_naive", "female_denominator",
                "fetal_terms_full", "fetal_terms_results", "conditions", "interventions"])
    for e in sorted(kept, key=lambda x: -x["events_max_period"]):
        w.writerow([e["nct"], e["status"], e["events_max_period"], e["events_naive_sum_periods"],
                    e["female_denominator"], ";".join(e["fetal_terms_full"]),
                    ";".join(e["fetal_terms_results"]), " | ".join(e["conditions"]),
                    " | ".join(e["interventions"])])
(DATA / "excluded_sample.json").write_text(json.dumps(excluded[:50], indent=2))
print(json.dumps(summary, indent=2))
