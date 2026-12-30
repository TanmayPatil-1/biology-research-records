#!/usr/bin/env python3
"""
Dual extraction + age extraction + sensitivities.
Denominator: included.csv from 01_rebuild_funnel.py (in scratch
outside the package after a live pull; the shipped copy in data/
for the offline rerun) (n=56 primary;
55 = excl. NCT07743983 BrightGene; 62 = + BMI>=27-eligibility-only trials).

INPUT MODES:
- Shipped mode (default when the withheld all-pulled/raw files are absent;
  force with --shipped): reruns offline from the derived inputs shipped in
  data/ (shipped, read-only) — included.csv (56 trials), outcomes_included56.csv (all 1,211
  outcome measure+description rows for the 56, i.e. the Pass A text),
  bmi_broad_extra_trials.csv + outcomes_bmi_broad_extra.csv (the 6
  BMI-broad sensitivity trials and their 104 outcomes), and
  age_baseline_inputs.csv (flattened baseline age/denominator measures for
  the 56). This regenerates every results/ table this script writes.
  What it cannot rerun: the 891-record funnel and the selection of the 56
  and of the 6 BMI-broad trials (needs the withheld all-pulled tables /
  a live re-pull via 01_rebuild_funnel.py; see data/README.txt).
- Full mode (--full, or auto when <scratch>/outcomes_all_pulled.csv,
  <scratch>/trials_all_pulled.csv and <scratch>/raw_*.json.gz are present, e.g.
  after a live 01 run): original path over the all-pulled tables and raw
  registry responses; BMI-broad selection recomputed from all trials.

PRESPECIFIED HANDLING RULES (fixed before extraction, applied uniformly):
- LEP-CS (SLIMM-2 NCT05173714, other outcome): objective performance
  composite (SPPB-equivalent: 4-m walk + chair stand + balance per protocol
  paper: Christensen et al., Contemp Clin Trials 2025;149:107766,
  doi:10.1016/j.cct.2024.107766). Counts in objective_any and battery; does NOT count as named
  chair/SPPB/gait. Sensitivity: strict-named-only excludes it.
- Peak VO2 / CPET (FIT-HF): objective cardiopulmonary performance. Counts in
  objective_any; does NOT count as strength/function battery.
  Sensitivities exclude VO2, and exclude HF/CKD disease-endpoint trials.
- 6MWD/6MWT: objective performance; disease-endpoint flag when HF trial.
- Accelerometry / step count: physical ACTIVITY, not function; excluded from
  objective_any primary; sensitivity includes it.
- PRO physical function: named instrument with PF domain (SF-36, IWQOL,
  WOMAC function, PROMIS-PF, PGIS-PF, KCCQ). EQ-5D mobility dimension and
  generic QoL do NOT count. Sensitivity excludes KCCQ (HF-specific).
- Lean/muscle: lean mass, appendicular lean, fat-free mass, muscle
  mass/volume/cross-sectional area. Fat-mass/visceral-only and generic
  "body composition" without lean term do NOT count as lean.
- Outcome universe: primary + secondary + other registry outcomes,
  current record at pull date. Claim = registry prespecification/reporting.

DUAL EXTRACTION:
 Pass A: regex lexicon over measure+description (category definitions fixed in advance).
 Pass B: independent logic — token/stem dictionary over measure text only,
         plus explicit composite/instrument name list; no description text.
 Discordances at trial level printed + written for adjudication; final flags
 = adjudicated (rules above). Agreement stats reported.
"""
import gzip, json, re, os, math, glob, sys, tempfile
import pandas as pd, numpy as np
from scipy import stats

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(BASE, "results")
# Shipped derived inputs stay in data/ (read-only); raw pulls and
# all-pulled intermediates from a live 01 run live in scratch
# OUTSIDE this package tree (never data/): $OPENBIOLOGY_SCRATCH
# (or $RECORD_SCRATCH) if set, else a temp-dir folder.
SHIPPED = os.path.join(BASE, "data")
DATA = (os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
        or os.path.join(tempfile.gettempdir(), "glp1-function-gap-scratch"))
# A live pull writes included.csv to scratch; prefer it when present,
# else the shipped frozen copy in data/.
_inc_scratch = os.path.join(DATA, "included.csv")
inc = pd.read_csv(_inc_scratch if os.path.exists(_inc_scratch)
                  else os.path.join(SHIPPED, "included.csv"))

FULL_INPUTS = [os.path.join(DATA, "outcomes_all_pulled.csv"),
               os.path.join(DATA, "trials_all_pulled.csv")]
have_full = all(os.path.exists(p) for p in FULL_INPUTS) and \
    bool(glob.glob(os.path.join(DATA, "raw_*.json.gz")))
if "--full" in sys.argv:
    MODE = "full"
elif "--shipped" in sys.argv:
    MODE = "shipped"
else:
    MODE = "full" if have_full else "shipped"
print(f"02_dual_extract mode: {MODE}")

if MODE == "full":
    oc_all = pd.read_csv(FULL_INPUTS[0])
    # BMI-broad sensitivity set: included + trials passing all steps if BMI
    # rule added. Recompute from trials_all_pulled by re-applying steps
    # with bmi_obes.
    alltr = pd.read_csv(FULL_INPUTS[1], parse_dates=["start"])
    bmi_extra = alltr[(alltr.start >= "2019-01-01") & (alltr.start <= "2026-12-29")
                      & alltr.adult & (alltr.obes_pop | alltr.bmi_obes)
                      & (alltr.molecule != "neither_named")
                      & alltr.phases.isin(["PHASE2", "PHASE3", "PHASE2;PHASE3"])
                      & (alltr.enrollment >= 100) & (alltr.status != "WITHDRAWN")
                      & (alltr.dur_weeks >= 52) & ~alltr.nct.isin(inc.nct)]
else:
    # Shipped derived inputs: outcome rows (measure + Pass A description)
    # for the 56 included trials and the 6 BMI-broad sensitivity trials.
    # Selection of those trial sets is frozen (see header); extraction,
    # adjudication, headlines, sensitivities and age classification rerun.
    oc_all = pd.concat([
        pd.read_csv(os.path.join(SHIPPED, "outcomes_included56.csv")),
        pd.read_csv(os.path.join(SHIPPED, "outcomes_bmi_broad_extra.csv")),
    ], ignore_index=True)
    bmi_extra = pd.read_csv(os.path.join(SHIPPED, "bmi_broad_extra_trials.csv"),
                            parse_dates=["start"])
print("BMI-broad extra trials:", bmi_extra.nct.tolist())
denoms_extra = bmi_extra  # for sensitivity extraction

# ---------------- Pass A: regex over measure+description ----------------
CATS_A = {
 "grip": r"grip|dynamomet|handgrip",
 "chair": r"chair.?stand|sit.?to.?stand|sit.?stand|chair.?rise|30.?second.*stand|five.?times.*stand|5xsts",
 "sppb_named": r"\bsppb\b|short physical performance",
 "gait": r"gait|walk(ing)? speed|timed walk|4.?met(er|re) walk|10.?met(er|re) walk",
 "tug": r"timed up and go|\btug\b|get up and go",
 "stair": r"stair",
 "strength": r"muscle strength|leg press|knee extension|isokinetic|peak torque|muscle power|one.?repetition|1.?rm\b|force production|\bstrength\b",
 "sarcopenia_frailty": r"sarcopenia|frailty|fried phenotype",
 "lep_cs": r"lower extremity performance|lep-cs|performance battery composite",
 "sixmwd": r"6.?min(ute)? walk|six.?min(ute)? walk|6mwt|6mwd|walk(ing)? distance",
 "vo2": r"vo2|peak oxygen|cardiopulmonary exercise|\bcpet\b",
 "activity": r"acceleromet|actigraph|step count|daily steps|sedentary time|physical activity level",
 "lean": r"lean (body |soft tissue )?mass|lean tissue|fat.?free mass|appendicular|skeletal muscle|muscle mass|muscle volume|muscle cross|thigh muscle",
 "bc_any": r"\bdxa\b|\bdexa\b|dual.?energy|body composition|fat mass|body fat|visceral|adipose|lean|fat.?free|muscle (mass|volume|cross)",
 "pro_pf": r"sf-?36|iwqol|womac|promis[^|]{0,40}physical|pgis[^|]{0,40}physical|patient global impression[^|]{0,40}physical|kccq|kansas city cardiomyopathy",
}
def passA(measure, desc):
    text = (str(measure) + " | " + str(desc)).lower()
    hits = {c: bool(re.search(p, text)) for c, p in CATS_A.items()}
    # except-physical-function guard for PRO instruments
    if re.search(r"except (for )?(the )?physical function", text):
        hits["pro_pf"] = False
    return hits

# ---------------- Pass B: token dictionary, measure only ----------------
# Independent implementation: normalized token stems + phrase list, measure only.
PHRASES_B = {
 "grip": ["grip", "dynamometr"],
 "chair": ["chair stand", "sit to stand", "sit-to-stand", "chair rise", "stand test"],
 "sppb_named": ["sppb", "short physical performance"],
 "gait": ["gait", "walking speed", "walk speed"],
 "tug": ["timed up and go", "up and go"],
 "stair": ["stair"],
 "strength": ["strength", "leg press", "knee extension", "isokinetic", "torque"],
 "sarcopenia_frailty": ["sarcopenia", "frailty"],
 "lep_cs": ["lower extremity performance", "lep-cs", "lep cs"],
 "sixmwd": ["six-minute walk", "6-minute walk", "six minute walk", "6 minute walk",
            "6mwd", "6mwt", "walking distance", "walk distance"],
 "vo2": ["vo2", "peak oxygen", "cardiopulmonary exercise", "cpet"],
 "activity": ["accelerometr", "actigraph", "step count", "daily steps", "sedentary"],
 "lean": ["lean mass", "lean body", "lean tissue", "fat-free", "fat free mass",
          "appendicular", "skeletal muscle", "muscle mass", "muscle volume"],
 "bc_any": ["dxa", "dexa", "dual-energy", "dual energy", "body composition",
            "fat mass", "body fat", "visceral", "adipose", "lean", "muscle mass"],
 "pro_pf": ["sf-36", "sf 36", "short form 36", "iwqol", "womac", "promis",
            "kccq", "kansas city cardiomyopathy"],
}
def passB(measure, desc):
    text = str(measure).lower()
    hits = {c: any(ph in text for ph in phs) for c, phs in PHRASES_B.items()}
    if "except" in text and "physical function" in text:
        hits["pro_pf"] = False
    # PGIS physical function needs both tokens (measure-only rule)
    if ("pgis" in text or "patient global impression" in text) and "physical" in text:
        hits["pro_pf"] = True
    return hits

CATS = list(CATS_A.keys())
def extract(ncts):
    oc = oc_all[oc_all.nct.isin(ncts)].copy()
    rows = []
    for _, r in oc.iterrows():
        a = passA(r.measure, r.description); b = passB(r.measure, r.description)
        rows.append(dict(nct=r.nct, kind=r.kind, measure=r.measure,
                         **{f"A_{c}": a[c] for c in CATS},
                         **{f"B_{c}": b[c] for c in CATS}))
    return pd.DataFrame(rows)

oc = extract(inc.nct.tolist())
oc.to_csv(os.path.join(RES, "outcomes_dual_extract.csv"), index=False)
print(f"outcomes extracted: {len(oc)}", oc.kind.value_counts().to_dict())

# trial-level flags per pass + agreement
def trial_flags(ocdf, prefix):
    g = ocdf.groupby("nct")[[f"{prefix}_{c}" for c in CATS]].any()
    g.columns = CATS
    return g
FA, FB = trial_flags(oc, "A"), trial_flags(oc, "B")
FA = FA.reindex(inc.nct).fillna(False); FB = FB.reindex(inc.nct).fillna(False)
agree_rows, discord = [], []
for c in CATS:
    both = int((FA[c] & FB[c]).sum()); aonly = int((FA[c] & ~FB[c]).sum())
    bonly = int((~FA[c] & FB[c]).sum()); neither = int((~FA[c] & ~FB[c]).sum())
    agree_rows.append(dict(category=c, passA_trials=int(FA[c].sum()),
                           passB_trials=int(FB[c].sum()), both=both,
                           A_only=aonly, B_only=bonly, neither=neither,
                           agreement_pct=round(100*(both+neither)/len(inc), 1)))
    for nct in FA.index[(FA[c] != FB[c])]:
        sub = oc[(oc.nct == nct) & (oc[f"A_{c}"] | oc[f"B_{c}"])]
        for _, r in sub.iterrows():
            discord.append(dict(nct=nct, category=c, kind=r.kind, measure=r.measure,
                                A=bool(r[f"A_{c}"]), B=bool(r[f"B_{c}"])))
agree = pd.DataFrame(agree_rows); disc = pd.DataFrame(discord)
agree.to_csv(os.path.join(RES, "dual_extract_agreement.csv"), index=False)
disc.to_csv(os.path.join(RES, "dual_extract_discordances.csv"), index=False)
print("\nAGREEMENT\n", agree.to_string(index=False))
print("\nDISCORDANCES\n", disc.to_string(index=False) if len(disc) else "none")

# ---------------- adjudication ----------------
# Final = union of passes, then prespecified exclusions verified by hit review:
#  - strength hits that are only "strength" in non-muscle context removed below
#    after printing hit detail (manual adjudication log in report).
F = FA | FB
# --- adjudication corrections (documented, rule-based) ---
# 1. PROMIS sleep instruments are not physical function: trials whose only
#    pro_pf hit is a PROMIS sleep measure lose pro_pf (SURMOUNT-OSA, TIRZE-PAP).
for nct in list(F.index):
    sub = oc[(oc.nct == nct) & (oc.A_pro_pf | oc.B_pro_pf)]
    if len(sub) and sub.measure.str.lower().str.contains("promis").all() and \
       not sub.measure.str.lower().str.contains("physical").any():
        F.loc[nct, "pro_pf"] = False
        print("ADJUDICATE pro_pf off (PROMIS sleep only):", nct)
# 2. bc_any requires a body-composition term in the measure itself; a generic
#    catch-all other outcome whose description mentions BC does not count
#    (FIT-HF NCT06423599).
BC_MEASURE = re.compile(r"dxa|dexa|dual|body composition|fat|lean|muscle|visceral|adipose|adiposity|bone", re.I)
for nct in list(F.index):
    sub = oc[(oc.nct == nct) & (oc.A_bc_any | oc.B_bc_any)]
    if len(sub) and not sub.measure.str.contains(BC_MEASURE).any():
        F.loc[nct, "bc_any"] = False
        print("ADJUDICATE bc_any off (no BC term in measure):", nct)
hit_detail = oc[oc[[f"A_{c}" for c in CATS] + [f"B_{c}" for c in CATS]].any(axis=1)]
hit_detail.to_csv(os.path.join(RES, "outcome_hits_all.csv"), index=False)
print("\nALL HIT OUTCOMES (adjudication review):")
for _, r in hit_detail.iterrows():
    cats = [c for c in CATS if r[f"A_{c}"] or r[f"B_{c}"]]
    print(r.nct, r.kind, cats, "|", str(r.measure)[:160])

# Derived trial flags
BATTERY = ["grip", "chair", "sppb_named", "gait", "tug", "stair", "strength",
           "sarcopenia_frailty", "lep_cs"]
F["battery_any"] = F[BATTERY].any(axis=1)
F["named_battery"] = F[["grip", "chair", "sppb_named", "gait", "tug", "stair",
                        "strength"]].any(axis=1)
F["objective_any"] = F["battery_any"] | F["sixmwd"] | F["vo2"]
F["objective_excl_vo2"] = F["battery_any"] | F["sixmwd"]
F["objective_incl_activity"] = F["objective_any"] | F["activity"]
F = F.reset_index().rename(columns={"index": "nct"})
T = inc.merge(F, on="nct", how="left")
for c in CATS + ["battery_any", "named_battery", "objective_any",
                 "objective_excl_vo2", "objective_incl_activity"]:
    T[c] = T[c].fillna(False)
# PRO excl KCCQ sensitivity: recompute pro_pf without kccq phrase
pro_hits = oc[oc.A_pro_pf | oc.B_pro_pf].copy()
# instrument must be named in the measure (hierarchical-composite outcomes whose
# description mentions KCCQ do not count as a non-KCCQ PRO instrument)
pro_hits = pro_hits[pro_hits.measure.str.contains(
    r"sf[- ]?36|short.?form|iwqol|impact of weight|womac|promis|pgis|patient global|kccq|kansas city",
    case=False, na=False)]
pro_hits = pro_hits[~pro_hits.measure.str.lower().str.contains("kccq|kansas city", na=False)]
pro_hits = pro_hits[~(pro_hits.measure.str.lower().str.contains("promis", na=False)
                      & ~pro_hits.measure.str.lower().str.contains("physical", na=False))]
T["pro_pf_excl_kccq"] = T.nct.isin(set(pro_hits.nct))
T.to_csv(os.path.join(RES, "trials_adjudicated.csv"), index=False)

def wilson(k, n):
    if n == 0: return (np.nan, np.nan)
    p = k / n; z = 1.96; d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d
    h = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return (100*max(0, c-h), 100*min(1, c+h))

MEASURES = ["grip", "chair", "sppb_named", "gait", "tug", "stair", "strength",
            "sarcopenia_frailty", "lep_cs", "named_battery", "battery_any",
            "sixmwd", "vo2", "objective_any", "objective_excl_vo2",
            "objective_incl_activity", "activity", "lean", "bc_any",
            "pro_pf", "pro_pf_excl_kccq"]
def headline(Td, label):
    rows = []
    for m in MEASURES:
        k, n = int(Td[m].sum()), len(Td)
        lo, hi = wilson(k, n)
        rows.append(dict(denominator=label, measure=m, k=k, n=n,
                         pct=round(100*k/n, 1) if n else np.nan,
                         wilson_lo=round(lo, 1), wilson_hi=round(hi, 1)))
    return rows

COMPARATOR_ONLY = {"NCT06662383", "NCT07150975", "NCT07284979", "NCT07285902",
                   "NCT07400107", "NCT07668414", "NCT07743983"}  # last = BrightGene BGM0504 vs sema
sens = []
sens += headline(T, "PRIMARY rebuilt n=56")
sens += headline(T[T.nct != "NCT07743983"], "corrected-55 (excl BrightGene NCT07743983)")
sens += headline(T[~T.nct.isin(COMPARATOR_ONLY)], "excl comparator-only (next-gen vs sema/tirz)")
sens += headline(T[T.nct != "NCT07481747"], "excl Hudson SURMOUNT-1 duplicate NCT07481747")
sens += headline(T[~T.hf_flag], "excl HF trials")
sens += headline(T[~(T.hf_flag | T.ckd_flag)], "post-hoc descriptive subset excl. all 6 HF+CKD disease-endpoint trials (not prespecified)")
sens += headline(T[T.phases == "PHASE3"], "phase 3 only")
sens += headline(T[T.sponsor_class == "INDUSTRY"], "industry only")
sens += headline(T[T.sponsor_name.isin(["Novo Nordisk A/S", "Eli Lilly and Company"])],
                 "Novo+Lilly only")
sens += headline(T[T.enrollment >= 300], "enrollment>=300")
sens += headline(T[T.dur_weeks >= 68], "duration>=68w")
sens += headline(T[T.status == "COMPLETED"], "completed only")
sens += headline(T[T.has_results], "results-posted only")
sens += headline(T[T.start_year >= 2024], "start 2024-2026")
# BMI-broad denominator: extract extra trials, union flags
if len(denoms_extra):
    ocx = extract(denoms_extra.nct.tolist())
    FX = trial_flags(ocx, "A") | trial_flags(ocx, "B")
    FX = FX.reindex(denoms_extra.nct).fillna(False)
    FX["battery_any"] = FX[BATTERY].any(axis=1)
    FX["named_battery"] = FX[["grip", "chair", "sppb_named", "gait", "tug",
                              "stair", "strength"]].any(axis=1)
    FX["objective_any"] = FX["battery_any"] | FX["sixmwd"] | FX["vo2"]
    FX["objective_excl_vo2"] = FX["battery_any"] | FX["sixmwd"]
    FX["objective_incl_activity"] = FX["objective_any"] | FX["activity"]
    FX["pro_pf_excl_kccq"] = FX["pro_pf"]
    TX = denoms_extra.merge(FX.reset_index().rename(columns={"index": "nct"}),
                            on="nct", how="left")
    for c in MEASURES: TX[c] = TX[c].fillna(False)
    sens += headline(pd.concat([T, TX], ignore_index=True),
                     "BMI>=27-eligibility broadened (n=62)")
    print("\nBMI-extra trial flags:")
    print(TX[["nct", "acronym"] + [m for m in MEASURES if TX[m].any()]].to_string(index=False))
S = pd.DataFrame(sens)
S.to_csv(os.path.join(RES, "headline_and_sensitivities.csv"), index=False)
print("\nHEADLINE primary + key sensitivities:")
key = ["grip", "strength", "named_battery", "battery_any", "objective_any",
       "lean", "pro_pf"]
print(S[S.measure.isin(key)].pivot_table(index="denominator", columns="measure",
      values="k", aggfunc="first").to_string())
print(S[S.measure.isin(key)][["denominator", "measure", "k", "n", "pct"]].to_string(index=False))
# enrollment-weighted primary
print("\nenrollment-weighted primary:",
      {m: round(100*float(np.average(T[m], weights=T.enrollment)), 1)
       for m in ["objective_any", "battery_any", "lean", "pro_pf", "bc_any"]},
      "total enroll", int(T.enrollment.sum()))
print("\nobjective trials:", T[T.objective_any][["nct", "acronym", "hf_flag",
      "ckd_flag", "sixmwd", "vo2", "lep_cs", "battery_any"]].values.tolist())
print("lean trials:", T[T.lean][["nct", "acronym"]].values.tolist())
print("pro trials n:", int(T.pro_pf.sum()), "excl KCCQ:", int(T.pro_pf_excl_kccq.sum()))
print("activity trials:", T[T.activity][["nct", "acronym"]].values.tolist())
print("bc_any n:", int(T.bc_any.sum()))

# ---------------- age extraction (results-posted) ----------------
studies = {}
if MODE == "full":
    # Raw pulls are named raw_<drug>_<pull-date>.json.gz by 01_rebuild_funnel.py;
    # match any pull date (sorted, so a newer pull overwrites an older one per
    # NCT) instead of hardcoding the 2026-12-29 snapshot date, which would
    # silently find no studies on any later re-run.
    for f in sorted(glob.glob(os.path.join(DATA, "raw_*.json.gz"))):
        d = json.load(gzip.open(f, "rt"))
        for s in d["studies"]:
            studies[s["protocolSection"]["identificationModule"]["nctId"]] = s
else:
    # Rebuild the baseline-characteristics structure the age logic below
    # consumes, from the shipped flattened age/denominator measures
    # (shipped data/age_baseline_inputs.csv; row order preserves registry order).
    age_in = pd.read_csv(os.path.join(SHIPPED, "age_baseline_inputs.csv"),
                         dtype=str, keep_default_na=False)
    for nct, sub in age_in.groupby("nct", sort=False):
        if sub.has_results.iloc[0] != "True":
            studies[nct] = {}
            continue
        groups, measures = [], []
        seen_groups = set()
        for _, r in sub.iterrows():
            if r.group_id and r.group_id not in seen_groups:
                seen_groups.add(r.group_id)
                groups.append({"id": r.group_id, "title": r.group_title})
            meas = next((m for m in measures if m["title"] == r.measure_title),
                        None)
            if meas is None:
                meas = {"title": r.measure_title, "classes": []}
                measures.append(meas)
            cls = next((c for c in meas["classes"]
                        if (c.get("title") or "") == r.class_title), None)
            if cls is None:
                cls = {"title": r.class_title or None, "categories": []}
                meas["classes"].append(cls)
            cat = next((c for c in cls["categories"]
                        if (c.get("title") or "") == r.category_title), None)
            if cat is None:
                cat = {"title": r.category_title or None, "measurements": []}
                cls["categories"].append(cat)
            cat["measurements"].append(
                {"groupId": r.group_id, "value": r.value, "spread": r.spread})
        studies[nct] = {"resultsSection": {"baselineCharacteristicsModule":
                                           {"groups": groups,
                                            "measures": measures}}}

def age_bounds(title):
    if not title: return None
    t = title.lower().replace(",", "")
    nums = [float(x) for x in re.findall(r"\d+(?:\.\d+)?", t)]
    if not nums: return None
    if re.search(r"(>=|≥|at least|older|over|>|above)", t) and not re.search(r"(<=|≤|<|younger|under|below)", t):
        return "ge65" if nums[0] >= 65 else "straddle"
    if re.search(r"(<=|≤|<|younger|under|below)", t) and len(nums) == 1:
        return "lt65" if nums[0] <= 65 else "straddle"
    if len(nums) >= 2:
        return "ge65" if nums[0] >= 65 else "lt65" if nums[1] <= 65 else "straddle"
    return None

age_rows = []
for _, tr in T.iterrows():
    s = studies.get(tr.nct, {})
    rs = s.get("resultsSection") or {}
    bcmod = rs.get("baselineCharacteristicsModule") or {}
    row = dict(nct=tr.nct, acronym=tr.acronym, has_results=bool(rs),
               age_form="no results", pct_ge65_extractable=False,
               mean_age=np.nan, sd_age=np.nan, cat_titles="",
               pct_ge65=np.nan, pct_ge65_normal_approx=np.nan)
    if bcmod:
        groups = {g["id"]: g.get("title", "") for g in bcmod.get("groups", []) or []}
        total_ids = [g for g, t in groups.items() if t.strip().lower() == "total"]
        denoms = {}
        for meas in bcmod.get("measures", []) or []:
            if "denom" in meas.get("title", "").lower():
                for cls in meas.get("classes", []) or []:
                    for cat in cls.get("categories", []) or []:
                        for m in cat.get("measurements", []) or []:
                            try: denoms[m["groupId"]] = float(m["value"])
                            except Exception: pass
        for meas in bcmod.get("measures", []) or []:
            title = meas.get("title", "")
            if "age" not in title.lower(): continue
            if "continuous" in title.lower():
                vals, sds, wts = [], [], []
                for cls in meas.get("classes", []) or []:
                    for cat in cls.get("categories", []) or []:
                        for m in cat.get("measurements", []) or []:
                            if total_ids and m["groupId"] != total_ids[0]: continue
                            try: v = float(m["value"])
                            except Exception: continue
                            vals.append(v); wts.append(denoms.get(m["groupId"], np.nan))
                            try: sds.append(float(m["spread"]))
                            except Exception: sds.append(np.nan)
                if vals:
                    if total_ids or len(vals) == 1:
                        row["mean_age"], row["sd_age"] = vals[0], sds[0]
                    elif not np.isnan(wts).any():
                        row["mean_age"] = float(np.average(vals, weights=wts))
                        # pooled SD approx (within-arm)
                        row["sd_age"] = float(np.sqrt(np.average(
                            np.array(sds)**2, weights=wts))) if not np.isnan(sds).any() else np.nan
                    else:
                        row["mean_age"] = float(np.mean(vals))
                    row["age_form"] = "continuous mean/SD"
            else:
                cats = []
                for cls in meas.get("classes", []) or []:
                    for cat in cls.get("categories", []) or []:
                        ct = cat.get("title") or cls.get("title") or ""
                        ms = cat.get("measurements", []) or []
                        if total_ids:
                            v = next((m.get("value") for m in ms
                                      if m["groupId"] == total_ids[0]), None)
                        else:
                            vs = [float(m["value"]) for m in ms
                                  if m.get("value") not in (None, "", "NA")]
                            v = sum(vs) if vs else None
                        cats.append((ct, v))
                if cats:
                    row["cat_titles"] = "; ".join(f"{t}={v}" for t, v in cats)
                    ge = lt = strad = 0.0; ok = True
                    for t, v in cats:
                        b = age_bounds(t)
                        if v is None or b is None: ok = False; continue
                        if b == "ge65": ge += float(v)
                        elif b == "lt65": lt += float(v)
                        else: strad += float(v)
                    if ok and strad == 0 and ge + lt > 0:
                        row["pct_ge65_extractable"] = True
                        row["pct_ge65"] = 100 * ge / (ge + lt)
                        row["age_form"] = "categorical, %>=65 extractable"
                    else:
                        row["age_form"] = "categorical, bins straddle 65"
    if pd.notna(row["mean_age"]) and pd.notna(row["sd_age"]) and row["sd_age"] > 0:
        row["pct_ge65_normal_approx"] = 100 * (1 - stats.norm.cdf(
            (65 - row["mean_age"]) / row["sd_age"]))
    age_rows.append(row)
AGE = pd.DataFrame(age_rows)
AGE.to_csv(os.path.join(RES, "age_extraction.csv"), index=False)
rp = AGE[AGE.has_results]
print(f"\nAGE: results-posted {len(rp)}/{len(T)}; forms: {rp.age_form.value_counts().to_dict()}")
print(f"%>=65 extractable: {int(rp.pct_ge65_extractable.sum())}/{len(rp)}")
print(rp[["nct", "acronym", "age_form", "mean_age", "sd_age", "cat_titles",
          "pct_ge65_normal_approx"]].round(1).to_string(index=False))
est = rp[rp.pct_ge65_normal_approx.notna()]
print(f"normal-approx %>=65 (model-based, n={len(est)}): median "
      f"{est.pct_ge65_normal_approx.median():.1f} IQR "
      f"{est.pct_ge65_normal_approx.quantile(.25):.1f}-{est.pct_ge65_normal_approx.quantile(.75):.1f}")
# 55-set age
rp55 = rp[rp.nct != "NCT07743983"]
print(f"55-set: results {len(rp55)}, extractable {int(rp55.pct_ge65_extractable.sum())}")
