#!/usr/bin/env python3
"""
GLP-1 function gap — funnel rebuild (2026-12-29 pull).

Fresh ClinicalTrials.gov API v2 pull. NO condition filter at query stage
(an earlier version queried cond=Obesity, then applied a condition-list regex that
dropped STEP-HFpEF DM NCT04916470, whose condition list omits obesity).
Corrections vs the earlier funnel (445 -> 52):
  1. Adult eligibility: minimumAge>=18 OR (minimumAge blank AND eligibility
     text / stdAges indicate adult >=18). Recovers STEP 9 (NCT05064735) and
     REDEFINE 1 (NCT05567796), both blank minimumAge, text >=18.
  2. Obesity population adjudication (primary rule): condition list
     obes*/overweight OR title obes*/overweight. BMI>=27 eligibility
     alone is NOT sufficient (sensitivity denominator only, via the
     bmi_obes flag). Recovers STEP-HFpEF DM (title names obesity,
     condition list omits it).
All other criteria identical to that earlier version for comparability:
  start 2019-01-01..2026-12-29; semaglutide/tirzepatide named in
  interventions; phases subset of {PHASE2, PHASE3}; enrollment >=100;
  not WITHDRAWN; duration proxy >=52 weeks (max primary-outcome timeframe,
  else max any prim/sec timeframe, else start->primary-completion).
Outputs: results/funnel.csv, results/pull_metadata.json,
<scratch>/included.csv, <scratch>/trials_all_pulled.csv,
<scratch>/outcomes_all_pulled.csv, <scratch>/near_misses_duration.csv, and the
raw pull gzipped with pull date (<scratch>/raw_<drug>_<date>.json.gz).
Scratch is outside this package tree (never data/, which holds only
the shipped derived inputs; $OPENBIOLOGY_SCRATCH or $RECORD_SCRATCH
if set, else a temp-dir folder).
The all-pulled/raw outputs are git-ignored and not shipped; a fresh
pull differs from the frozen 2026-12-29 record as the registry changes.
"""
import urllib.request, urllib.parse, json, re, gzip, os, datetime, math, tempfile
import pandas as pd, numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(BASE, "results"); os.makedirs(RES, exist_ok=True)
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = (os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
        or os.path.join(tempfile.gettempdir(), "glp1-function-gap-scratch"))
os.makedirs(DATA, exist_ok=True)
PULL_TS = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
CUTOFF_START_MAX = pd.Timestamp("2026-12-29")

def fetch(drug):
    studies, token, total = [], None, None
    while True:
        params = {"query.intr": drug,
                  "filter.advanced": "AREA[StudyType]INTERVENTIONAL",
                  "pageSize": 1000, "countTotal": "true", "format": "json"}
        if token: params["pageToken"] = token
        url = "https://clinicaltrials.gov/api/v2/studies?" + urllib.parse.urlencode(params)
        with urllib.request.urlopen(url, timeout=180) as r:
            d = json.load(r)
        total = d.get("totalCount"); studies += d["studies"]
        token = d.get("nextPageToken")
        print(drug, "total", total, "cum", len(studies), "next", bool(token))
        if not token: break
    with gzip.open(os.path.join(DATA, f"raw_{drug}_{PULL_TS[:10]}.json.gz"), "wt") as f:
        json.dump({"pull_ts_utc": PULL_TS, "drug": drug, "totalCount": total,
                   "studies": studies}, f)
    return studies

SEMA = re.compile(r"semaglutide|ozempic|wegovy|rybelsus", re.I)
TIRZ = re.compile(r"tirzepatide|mounjaro|zepbound", re.I)
HF = re.compile(r"heart failure|hfpef|hfref", re.I)
CKD = re.compile(r"chronic kidney|ckd|renal insufficiency|kidney disease", re.I)

def parse_age(s):
    if not s: return np.nan
    m = re.match(r"([\d.]+)\s*(Year|Month|Week|Day)", s, re.I)
    if not m: return np.nan
    v = float(m.group(1)); u = m.group(2).lower()
    return v if u == "year" else v/12 if u == "month" else v/52 if u == "week" else v/365

def timeframe_weeks(tf):
    if not tf: return np.nan
    t = tf.lower(); vals = []
    for m in re.finditer(r"(\d+(?:\.\d+)?)\s*(weeks?|wks?|months?|mos?|years?|yrs?|days?)", t):
        v = float(m.group(1)); u = m.group(2)
        vals.append(v if u.startswith(("week", "wk")) else v*4.348 if u.startswith(("month", "mo"))
                    else v*52.18 if u.startswith(("year", "yr")) else v/7)
    for m in re.finditer(r"\b(week|month|year|day)\s*(\d+(?:\.\d+)?)", t):
        v = float(m.group(2)); u = m.group(1)
        vals.append(v if u == "week" else v*4.348 if u == "month" else v*52.18 if u == "year" else v/7)
    return max(vals) if vals else np.nan

ADULT_TEXT = re.compile(
    r"(age[ds]?\s*(of\s*)?(≥|>=|at least|over|older than|above or equal to|greater than or equal to|equal to or greater than)?\s*18\s*(years|yrs|y\.?o\.?)"
    r"|18\s*(years|yrs)\s*(of age\s*)?(or|and)\s*(older|above)"
    r"|≥\s*18\s*years|adults?\s*(aged\s*)?18)", re.I)
BMI_LOWER = re.compile(
    r"(?:bmi|body mass index)[^.;\n]{0,60}?(?:≥|>=|>|at least|of)\s*(\d{2}(?:\.\d+)?)"
    r"|(?:bmi|body mass index)\s*(?:between\s*)?(\d{2}(?:\.\d+)?)\s*(?:-|–|to|and)\s*\d{2}", re.I)

def bmi_lower_bound(elig_text):
    vals = []
    for m in BMI_LOWER.finditer(elig_text or ""):
        v = m.group(1) or m.group(2)
        if v: vals.append(float(v))
    return max(vals) if vals else np.nan

rows, outcome_rows = [], []
for drug in ["semaglutide", "tirzepatide"]:
    for s in fetch(drug):
        p = s["protocolSection"]; ident = p.get("identificationModule", {})
        nct = ident.get("nctId"); elig = p.get("eligibilityModule", {})
        design = p.get("designModule", {}); status = p.get("statusModule", {})
        outs = []
        for kind, key in [("primary", "primaryOutcomes"),
                          ("secondary", "secondaryOutcomes"),
                          ("other", "otherOutcomes")]:
            for o in p.get("outcomesModule", {}).get(key, []) or []:
                outs.append((kind, o.get("measure", "") or "",
                             o.get("description", "") or "", o.get("timeFrame", "") or ""))
                outcome_rows.append(dict(nct=nct, kind=kind, measure=o.get("measure", ""),
                                         description=o.get("description", "") or "",
                                         timeframe=o.get("timeFrame", "") or ""))
        prim_tf = [timeframe_weeks(tf) for k, _, _, tf in outs if k == "primary"]
        ps_tf = [timeframe_weeks(tf) for k, _, _, tf in outs if k in ("primary", "secondary")]
        prim_tf = [x for x in prim_tf if pd.notna(x)]; ps_tf = [x for x in ps_tf if pd.notna(x)]
        start = pd.to_datetime((status.get("startDateStruct") or {}).get("date"), errors="coerce")
        pcomp = pd.to_datetime((status.get("primaryCompletionDateStruct") or {}).get("date"), errors="coerce")
        date_dur = (pcomp - start).days / 7 if pd.notna(start) and pd.notna(pcomp) else np.nan
        if prim_tf: dur, dur_src = max(prim_tf), "primary_outcome_timeframe"
        elif ps_tf: dur, dur_src = max(ps_tf), "any_primsec_timeframe"
        elif pd.notna(date_dur): dur, dur_src = date_dur, "start_to_primary_completion"
        else: dur, dur_src = np.nan, "missing"
        interv = ";".join(i.get("name", "") for i in
                          p.get("armsInterventionsModule", {}).get("interventions") or [])
        conds = ";".join(p.get("conditionsModule", {}).get("conditions") or [])
        elig_text = elig.get("eligibilityCriteria", "") or ""
        min_age = parse_age(elig.get("minimumAge")); max_age = parse_age(elig.get("maximumAge"))
        std_ages = ";".join(elig.get("stdAges") or [])
        adult_text = bool(ADULT_TEXT.search(elig_text))
        # adult rule: explicit min>=18, or blank min + adult text/stdAges, never if min<18
        if pd.notna(min_age):
            adult, adult_src = min_age >= 18, "minimumAge"
        elif adult_text or ("ADULT" in std_ages and "CHILD" not in std_ages):
            adult, adult_src = True, "eligibility_text/stdAges (minimumAge blank)"
        else:
            adult, adult_src = False, "minimumAge blank, no adult text"
        bmi_lb = bmi_lower_bound(elig_text)
        cond_obes = bool(re.search(r"obes|overweight", conds, re.I))
        title_obes = bool(re.search(r"obes|overweight", ident.get("briefTitle", "") or "", re.I))
        bmi_obes = bool(pd.notna(bmi_lb) and bmi_lb >= 27)
        # PRIMARY obesity-population rule: condition list OR title names obesity/overweight.
        # BMI>=27 eligibility alone is NOT sufficient (captures T2D/NASH/TAVR/menopause
        # enrichment trials); retained as bmi_obes flag for sensitivity denominator.
        obes_pop = cond_obes or title_obes
        obes_src = ("condition" if cond_obes else
                    "title (condition list omits obesity)" if title_obes else "none")
        rows.append(dict(
            nct=nct, drug_query=drug, acronym=ident.get("acronym"),
            title=ident.get("briefTitle"), status=status.get("overallStatus"),
            start=start, start_year=start.year if pd.notna(start) else np.nan,
            phases=";".join(design.get("phases") or []) or "NA",
            enrollment=(design.get("enrollmentInfo") or {}).get("count"),
            enrollment_type=(design.get("enrollmentInfo") or {}).get("type"),
            sponsor_class=(p.get("sponsorCollaboratorsModule", {}).get("leadSponsor") or {}).get("class"),
            sponsor_name=(p.get("sponsorCollaboratorsModule", {}).get("leadSponsor") or {}).get("name"),
            min_age=min_age, max_age=max_age, std_ages=std_ages,
            adult=adult, adult_src=adult_src, bmi_lower=bmi_lb,
            cond_obes=cond_obes, bmi_obes=bmi_obes, title_obes=title_obes,
            obes_pop=obes_pop, obes_src=obes_src,
            conditions=conds, interventions=interv,
            hf_flag=bool(HF.search(conds + " " + (ident.get("briefTitle") or ""))),
            ckd_flag=bool(CKD.search(conds + " " + (ident.get("briefTitle") or ""))),
            dur_weeks=dur, dur_src=dur_src, date_dur_weeks=date_dur,
            n_outcomes=len(outs),
            n_prim=sum(1 for o in outs if o[0] == "primary"),
            n_sec=sum(1 for o in outs if o[0] == "secondary"),
            n_other=sum(1 for o in outs if o[0] == "other"),
            has_results=bool(s.get("hasResults")),
            elig_text=elig_text[:2000]))

raw = pd.DataFrame(rows)
both = set(raw[raw.duplicated("nct", keep=False)].nct)
df = raw.drop_duplicates("nct").copy()
df["in_both_queries"] = df.nct.isin(both)
df["mol_sema"] = df.interventions.str.contains(SEMA)
df["mol_tirz"] = df.interventions.str.contains(TIRZ)
df["molecule"] = np.where(df.mol_sema & df.mol_tirz, "both",
                  np.where(df.mol_sema, "semaglutide",
                  np.where(df.mol_tirz, "tirzepatide", "neither_named")))
oc = pd.DataFrame(outcome_rows).drop_duplicates(["nct", "kind", "measure"])
oc.to_csv(os.path.join(DATA, "outcomes_all_pulled.csv"), index=False)
print(f"\nPULL {PULL_TS} deduped interventional sema|tirz N={len(df)} both-query={len(both)}")

# ---- corrected funnel (explicit, sequential) ----
steps = []
cur = df.copy(); steps.append(("0. Deduped NCTs, interventional, query.intr semaglutide|tirzepatide (no condition filter)", len(cur)))
def step(name, mask_fn):
    global cur
    before = len(cur); cur = cur[mask_fn(cur)].copy()
    steps.append((name, len(cur))); print(f"{name}: {before} -> {len(cur)}")
step("1. Start date 2019-01-01..2026-12-29",
     lambda d: (d.start >= pd.Timestamp("2019-01-01")) & (d.start <= CUTOFF_START_MAX))
step("2. Adult population (minimumAge>=18, or blank minimumAge + eligibility-text/stdAges adult)",
     lambda d: d.adult)
step("3. Obesity population (condition list obes*/overweight OR title obes*/overweight; BMI>=27 eligibility alone insufficient, sensitivity only)",
     lambda d: d.obes_pop)
step("4. Semaglutide/tirzepatide named in interventions",
     lambda d: d.molecule != "neither_named")
step("5. Phase 2/3 only (phases subset of {PHASE2,PHASE3})",
     lambda d: d.phases.isin(["PHASE2", "PHASE3", "PHASE2;PHASE3"]))
step("6. Enrollment >=100", lambda d: d.enrollment >= 100)
step("7. Not WITHDRAWN", lambda d: d.status != "WITHDRAWN")
pre_dur = cur.copy()
step("8. Duration proxy >=52 weeks (max primary-outcome timeframe; else prim/sec; else start->primary-completion)",
     lambda d: d.dur_weeks >= 52)
R = cur.copy().sort_values(["start", "nct"])
pd.DataFrame(steps, columns=["step", "n_remaining"]).to_csv(
    os.path.join(RES, "funnel.csv"), index=False)
df.drop(columns=["elig_text"]).to_csv(os.path.join(DATA, "trials_all_pulled.csv"), index=False)
R.to_csv(os.path.join(DATA, "included.csv"), index=False)
print(f"\nINCLUDED n={len(R)}")
print(R[["nct", "acronym", "start_year", "phases", "enrollment", "molecule",
         "sponsor_name", "status", "dur_weeks", "adult_src", "obes_src"]].to_string(index=False))

# ---- reconciliation vs prior 52 + 3 named recoveries ----
prior52 = set()  # optional reconciliation list not shipped; see TRACEABILITY.md
named3 = {"NCT05064735", "NCT05567796", "NCT04916470"}
inc = set(R.nct)
print("\nRECONCILIATION vs prior52+3named=55:")
print(" prior52 in included:", len(prior52 & inc), " prior52 missing:", sorted(prior52 - inc))
print(" named3 in included:", sorted(named3 & inc), " named3 missing:", sorted(named3 - inc))
print(" extra beyond 55:", sorted(inc - prior52 - named3))
for nct in sorted(inc - prior52 - named3):
    r = R[R.nct == nct].iloc[0]
    print("  EXTRA", nct, r.acronym, r.title, "| cond:", r.conditions,
          "| bmi_lb:", r.bmi_lower, "| adult_src:", r.adult_src, "| obes_src:", r.obes_src,
          "| enroll:", r.enrollment, "| dur:", r.dur_weeks, "| sponsor:", r.sponsor_name)
for nct in sorted((prior52 | named3) - inc):
    r = df[df.nct == nct]
    print("  MISSING", nct, r[["acronym", "title", "start", "phases", "enrollment",
          "status", "dur_weeks", "adult", "obes_pop", "molecule"]].values.tolist() if len(r) else "NOT PULLED")

# near misses: pass all but duration (40-51.9w) or fail exactly one late step
nm = pre_dur[(pre_dur.dur_weeks >= 40) & (pre_dur.dur_weeks < 52)].copy()
nm["reason"] = "duration 40-51.9w"
nm.to_csv(os.path.join(DATA, "near_misses_duration.csv"), index=False)
print(f"\nnear-miss duration 40-51.9w: {len(nm)}")
if len(nm):
    print(nm[["nct", "acronym", "dur_weeks", "enrollment", "title"]].to_string(index=False))
print("duration sources included:", R.dur_src.value_counts().to_dict())
print("adult_src included:", R.adult_src.value_counts().to_dict())
print("obes_src included:", R.obes_src.value_counts().to_dict())
print("status:", R.status.value_counts().to_dict(), "phases:", R.phases.value_counts().to_dict())
print("molecule:", R.molecule.value_counts().to_dict(),
      "sponsor_class:", R.sponsor_class.value_counts().to_dict())
print("enrollment median", R.enrollment.median(), "IQR",
      R.enrollment.quantile(.25), R.enrollment.quantile(.75), "sum", int(R.enrollment.sum()))
print("has_results", int(R.has_results.sum()), "HF", int(R.hf_flag.sum()),
      "CKD", int(R.ckd_flag.sum()))
with open(os.path.join(RES, "pull_metadata.json"), "w") as f:
    json.dump({"pull_ts_utc": PULL_TS, "deduped_n": len(df), "included_n": len(R),
               "funnel": steps}, f, indent=1, default=str)
