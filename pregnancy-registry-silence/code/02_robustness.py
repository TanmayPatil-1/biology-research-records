"""02: Robustness — reason-type contamination and extra
gynaecology/fertility-adjacent exclusions.

The earlier strict substring fetal-term fields are NOT emitted: that term
list missed most MedDRA adverse-outcome terms, so its visibility figure was
a term-list artifact (see CHANGELOG.md). summary_addendum.json carries a
labelled artifact warning instead of those fields. Primary adverse
visibility is the refined MedDRA scan in 03 (419/1,571 = 26.7% on the
2026-12-29 snapshot; unrefined 424/1,571 = 27.0% sensitivity only).

Re-fetches participant flow for the kept event trials from
<scratch>/event_trials.csv (produced by 01_fetch_and_primary.py) to classify
wish/planning vs negation vs core pregnancy reasons.
Outputs: results/summary_addendum.json (aggregate) and
<scratch>/event_trials_classified.csv (trial-level, outside the package).
"""
import json, os, re, tempfile, time
from pathlib import Path
import pandas as pd, requests
PKG=Path(__file__).resolve().parent.parent
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA=Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
            or Path(tempfile.gettempdir()) / "pregnancy-registry-silence-scratch"); RESULTS=PKG/"results"
H={"User-Agent":"pregnancy-registry-silence research"}
# Audited-headline banner emitted as the FIRST key of summary_addendum.json
# (identical block in 01_fetch_and_primary.py for summary_primary.json, and
# in the shipped results/summary.json, which no script regenerates). The
# rate fields this script computes are raw pre-audit machine outputs;
# without this banner a rerun would silently drop the warning that they
# are superseded by the audited headline (code/07 + code/03, 2026-12-29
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
df=pd.read_csv(DATA/"event_trials.csv")
ncts=df.nct.tolist()
types_by_nct={}
for i in range(0,len(ncts),100):
    batch=ncts[i:i+100]
    r=requests.get("https://clinicaltrials.gov/api/v2/studies",
        params={"filter.ids":",".join(batch),"format":"json","pageSize":1000,
                "fields":"NCTId,ParticipantFlowModule"},headers=H,timeout=180)
    assert r.status_code==200, (r.status_code,r.text[:200])
    for s in r.json().get("studies",[]):
        nct=s["protocolSection"]["identificationModule"]["nctId"]
        types=[]
        for per in s.get("resultsSection",{}).get("participantFlowModule",{}).get("periods",[]) or []:
            for dw in per.get("dropWithdraws",[]) or []:
                if re.search(r"pregnan",dw.get("type",""),re.I):
                    n=sum(int(float(x.get("numSubjects",0) or 0)) for x in dw.get("reasons",[]) or [])
                    types.append((dw.get("type",""),n))
        types_by_nct[nct]=types
    time.sleep(0.3)
print("fetched flow for",len(types_by_nct))
WISH=re.compile(r"wish|want|desire|planning|planned|plan to|trying|try to|attempt|intention|contemplating|would like",re.I)
NEG=re.compile(r"not pregnant|not biochemically|no pregnancy|no positive|not confirmed|did not|false|unconfirmed|not become pregnant|no ongoing|not attending|missed pregnancy test|hcg positive \(not",re.I)
rows=[]
for _,row in df.iterrows():
    types=types_by_nct.get(row.nct,[])
    pos=[t for t,n in types if n>0]
    rows.append({"nct":row.nct,"types":"; ".join(pos),
        "exact_pregnancy": any(t.strip().lower()=="pregnancy" for t in pos),
        "wish_only": bool(pos) and all(WISH.search(t) for t in pos),
        "neg_only": bool(pos) and all(NEG.search(t) for t in pos),
        "wish_or_neg_only": bool(pos) and all(WISH.search(t) or NEG.search(t) for t in pos),
        "any_wish": any(WISH.search(t) for t in pos)})
cls=pd.DataFrame(rows); m=df.merge(cls,on="nct")
def summ(d,label):
    denom=d[d.female_denominator.notna()&(d.female_denominator>0)]
    print(f"{label}: trials={len(d)} events_maxperiod={int(d.events_max_period.sum())} "
          f"denom_trials={len(denom)} female={denom.female_denominator.sum():.0f} "
          f"events/1000women={1000*denom.events_max_period.sum()/denom.female_denominator.sum():.2f}")
    return {"trials":int(len(d)),"events":int(d.events_max_period.sum()),
            "denom_trials":int(len(denom)),"female":float(denom.female_denominator.sum()),
            "events_per_1000_women":float(1000*denom.events_max_period.sum()/denom.female_denominator.sum())}
res={"_audited_headline_supersedes_rate_fields_in_this_file": AUDITED_HEADLINE_BANNER}
res["all_kept"]=summ(m,"all kept")
res["exact_pregnancy_type"]=summ(m[m.exact_pregnancy],"exact 'Pregnancy' type")
res["wish_only"]=summ(m[m.wish_only],"wish/planning-only")
res["neg_only"]=summ(m[m.neg_only],"negation-only")
res["wish_or_neg_only"]=summ(m[m.wish_or_neg_only],"wish-or-negation-only")
res["excluding_wish_neg_only"]=summ(m[~m.wish_or_neg_only],"excluding wish/neg-only")
EXTRA=["fertilization","preterm","infant","menstrual","menopause","ovarian","uterine","cervical","vaginal","hysterectomy","endometriosis","polycystic","amenorrhea","dysmenorrhea"]
hay=(m.conditions.fillna("")+" | "+m.interventions.fillna("")).str.lower()
extra_mask=hay.apply(lambda x:any(k in x for k in EXTRA))
res["extra_gyn_exclusion_keywords"]=EXTRA
res["extra_excluded_trials"]=int(extra_mask.sum())
res["excluding_wishneg_and_extra_gyn"]=summ(m[~m.wish_or_neg_only & ~extra_mask],"excl wish/neg + extra gyn keywords")
# Strict substring fetal-term fields deliberately not emitted (term-list
# artifact, scrubbed 2026-12-29; see CHANGELOG.md). Labelled warning only.
res["_artifact_warning_strict_substring_DO_NOT_QUOTE"]=(
    "Superseded strict substring-search fields were scrubbed from this file "
    "(2026-12-29): that term list missed most MedDRA adverse-outcome terms "
    "(e.g. 'abortion spontaneous', 'ectopic pregnancy', 'foetal death'), so its "
    "visibility figure was a term-list artifact and must not be quoted; see "
    "CHANGELOG.md for the labelled historical warning. Primary adverse-visibility "
    "figure: refined scan 419/1571 = 26.7%; unrefined 424/1571 = 27.0% is a "
    "labelled sensitivity only (results/table9_adverse_only_visibility.csv, "
    "results/summary_reframed.json).")
m.to_csv(DATA/"event_trials_classified.csv",index=False)
(RESULTS/"summary_addendum.json").write_text(json.dumps(res,indent=2)+"\n")
print(json.dumps(res,indent=2))
