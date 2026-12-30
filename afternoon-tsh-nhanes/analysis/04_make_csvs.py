#!/usr/bin/env python3
"""Generate the flat CSV tables from the committed JSON outputs.

Run after 01_primary_analysis.py and 02_robustness.py. This script is the
sole generator of results/adjusted_odds_ratios.csv and
results/exceedance_by_session.csv (previously hand-made, which allowed
label/CI drift). Every row carries its source JSON key path so each number
can be traced without guessing which model produced it.

Model labels used here (and in README):
  - demographic-adjusted: age (+quadratic), sex, race/ethnicity, season, cycle
  - demographic + fasting hours: demographic set + linear fasting hours
    (clipped at 24 h). This is the spec called "full" inside
    01_primary_analysis.py; it is NOT the SES/health model.
  - demographic + SES + health: demographic set + education, income-to-poverty
    ratio, work status, marital status, BMI, smoking, diabetes, self-rated
    health (complete-case n=7,216).
  - demographic + SES + health + fasting hours: the SES/health set plus
    linear fasting hours (the spec keyed "all_fast" in
    results_robustness.json, same complete-case n=7,216); fasting is
    near-collinear with the morning session, so it extrapolates.
All estimates are survey-weighted; n/events are unweighted counts.
"""
import csv
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent  # repository root
OUT = BASE / "results"
P = json.loads((OUT / "results_primary.json").read_text())
R = json.loads((OUT / "results_robustness.json").read_text())

DEMO = "demographic-adjusted"
DEMO_FAST = "demographic + fasting hours"
DEMO_SES_HEALTH = "demographic + SES + health"
DEMO_SES_HEALTH_FAST = "demographic + SES + health + fasting hours"
SCH = "SCH (TSH>4.5 + normal FT4)"


def term_p(d):
    """Normalize a term dict from either JSON schema to (or, lo, hi, p)."""
    return (d.get("OR", d.get("est", d.get("ratio"))), d["lo"], d["hi"], d["p"])


def term_r(m, name):
    d = m["terms"][name]
    return d["ratio"], d["lo"], d["hi"], d["p"]


rows = []


def add(contrast, outcome, model, vals, n, events, source, note=""):
    orr, lo, hi, p = vals
    rows.append(dict(contrast=contrast, outcome=outcome, model=model,
                     or_=round(orr, 3), ci_lo=round(lo, 3), ci_hi=round(hi, 3),
                     p_value=float(f"{p:.3g}"), n=n, events=events,
                     source_json_key=source, note=note))


# Headline SCH models. Primary JSON "full" = demographic + fasting hours.
add("afternoon vs morning", SCH, "unadjusted",
    term_p(P["logistic"]["sch45"]["none"]["afternoon_vs_morning"]),
    P["model_n"], P["model_events_sch45"],
    "results_primary.json:logistic.sch45.none.afternoon_vs_morning")
add("afternoon vs morning", SCH, DEMO,
    term_p(P["logistic"]["sch45"]["demo"]["afternoon_vs_morning"]),
    P["model_n"], P["model_events_sch45"],
    "results_primary.json:logistic.sch45.demo.afternoon_vs_morning",
    "age (+quadratic)/sex/race-ethnicity/season/cycle; headline model")
add("afternoon vs morning", SCH, DEMO_FAST,
    term_p(P["logistic"]["sch45"]["full"]["afternoon_vs_morning"]),
    P["model_n"], P["model_events_sch45"],
    "results_primary.json:logistic.sch45.full.afternoon_vs_morning",
    "fasting near-collinear with morning session; extrapolates")
add("afternoon vs morning", SCH, DEMO_SES_HEALTH,
    term_r(R["models_sch45"]["all"], "afternoon_vs_morning"),
    R["models_sch45"]["all"]["n"], R["models_sch45"]["all"]["events"],
    "results_robustness.json:models_sch45.all.terms.afternoon_vs_morning",
    "complete-case; same-sample demographic-only OR 0.557 "
    "(models_sch45.demo_on_all_sample)")
add("afternoon vs morning", SCH, DEMO_SES_HEALTH_FAST,
    term_r(R["models_sch45"]["all_fast"], "afternoon_vs_morning"),
    R["models_sch45"]["all_fast"]["n"],
    R["models_sch45"]["all_fast"]["events"],
    "results_robustness.json:models_sch45.all_fast.terms."
    "afternoon_vs_morning",
    "all_fast; fasting near-collinear with morning session; extrapolates")
add("evening vs afternoon", SCH, DEMO,
    term_p(P["logistic"]["sch45"]["demo"]["evening_vs_afternoon"]),
    P["model_n"], P["model_events_sch45"],
    "results_primary.json:logistic.sch45.demo.evening_vs_afternoon",
    "headline evening contrast; survey-weighted mean fasting 3.35 h evening "
    "vs 3.44 h afternoon")
add("evening vs afternoon", SCH, DEMO_FAST,
    term_p(P["logistic"]["sch45"]["full"]["evening_vs_afternoon"]),
    P["model_n"], P["model_events_sch45"],
    "results_primary.json:logistic.sch45.full.evening_vs_afternoon",
    "adding fasting hours barely moves the evening contrast")
add("evening vs afternoon", SCH, DEMO_SES_HEALTH,
    term_r(R["models_sch45"]["all"], "evening_vs_afternoon"),
    R["models_sch45"]["all"]["n"], R["models_sch45"]["all"]["events"],
    "results_robustness.json:models_sch45.all.terms.evening_vs_afternoon",
    "demographic + SES + health; CI includes 1; complete-case sample is "
    "smaller and same-sample demographic-only evening OR is 1.697 "
    "(models_sch45.demo_on_all_sample)")
add("evening vs afternoon", SCH, DEMO_SES_HEALTH_FAST,
    term_r(R["models_sch45"]["all_fast"], "evening_vs_afternoon"),
    R["models_sch45"]["all_fast"]["n"],
    R["models_sch45"]["all_fast"]["events"],
    "results_robustness.json:models_sch45.all_fast.terms."
    "evening_vs_afternoon",
    "all_fast; CI includes 1; essentially unchanged from demographic + "
    "SES + health estimate 1.824")

# Strata / sensitivities (all demographic-adjusted unless stated).
tpo_pos = R["tpo_strata"]["tpo_pos"]
add("afternoon vs morning", "SCH within anti-TPO positive (>9 IU/mL)", DEMO,
    term_r(tpo_pos["sch_model_demo"], "afternoon_vs_morning"),
    tpo_pos["n"], tpo_pos["sch_events"],
    "results_robustness.json:tpo_strata.tpo_pos.sch_model_demo.terms."
    "afternoon_vs_morning")
tpo_neg = R["tpo_strata"]["tpo_neg"]
add("afternoon vs morning", "SCH within anti-TPO negative", DEMO,
    term_r(tpo_neg["sch_model_demo"], "afternoon_vs_morning"),
    tpo_neg["n"], tpo_neg["sch_events"],
    "results_robustness.json:tpo_strata.tpo_neg.sch_model_demo.terms."
    "afternoon_vs_morning",
    "anti-TPO measured in 8,476 of 8,534 (58 missing)")
w = R["subgroups"]["women_20_44"]
add("afternoon vs morning", "SCH in women 20-44", DEMO,
    term_r(w["sch_model_demo"], "afternoon_vs_morning"),
    w["n"], sum(w["sch_events_by_session"].values()),
    "results_robustness.json:subgroups.women_20_44.sch_model_demo.terms."
    "afternoon_vs_morning")
sch56 = R["robustness"]["sch56_full"]
add("afternoon vs morning", "SCH (TSH>5.6 + normal FT4)", DEMO,
    term_r(sch56["model"], "afternoon_vs_morning"),
    sch56["n"], sch56["events"],
    "results_robustness.json:robustness.sch56_full.model.terms."
    "afternoon_vs_morning")
add("evening vs afternoon", "SCH (TSH>5.6 + normal FT4)", DEMO,
    term_r(sch56["model"], "evening_vs_afternoon"),
    sch56["n"], sch56["events"],
    "results_robustness.json:robustness.sch56_full.model.terms."
    "evening_vs_afternoon")
hyper = R["robustness"]["subclin_hyper_tsh_lt04_ft4nl"]
add("afternoon vs morning",
    "subclinical hyperthyroidism (TSH<0.4 + normal FT4)", DEMO,
    term_r(hyper["model"], "afternoon_vs_morning"),
    hyper["n"], hyper["events"],
    "results_robustness.json:robustness.subclin_hyper_tsh_lt04_ft4nl.model."
    "terms.afternoon_vs_morning")
fast8 = R["robustness"]["fast_lt8_only"]
add("afternoon vs morning", "SCH restricted to fasting <8 h", DEMO,
    term_r(fast8["model"], "afternoon_vs_morning"),
    fast8["n"], fast8["events"],
    "results_robustness.json:robustness.fast_lt8_only.model.terms."
    "afternoon_vs_morning",
    "morning n=349 in this restriction (unweighted count)")

with open(OUT / "adjusted_odds_ratios.csv", "w", newline="") as f:
    wr = csv.writer(f)
    wr.writerow(["contrast", "outcome", "model", "or", "ci_lo", "ci_hi",
                 "p_value", "n", "events", "source_json_key", "note"])
    for r in rows:
        wr.writerow([r["contrast"], r["outcome"], r["model"], r["or_"],
                     r["ci_lo"], r["ci_hi"], r["p_value"], r["n"],
                     r["events"], r["source_json_key"], r["note"]])

# Exceedance: survey-weighted % with TSH strictly above threshold and normal
# free T4, by session. n/events are unweighted counts.
sess = ["morning", "afternoon", "evening"]
with open(OUT / "exceedance_by_session.csv", "w", newline="") as f:
    wr = csv.writer(f)
    wr.writerow(["tsh_threshold_miu_l", "operator",
                 "morning_pct_weighted", "afternoon_pct_weighted",
                 "evening_pct_weighted",
                 "morning_se_pp", "afternoon_se_pp", "evening_se_pp",
                 "morning_ci_lo_pct", "morning_ci_hi_pct",
                 "afternoon_ci_lo_pct", "afternoon_ci_hi_pct",
                 "evening_ci_lo_pct", "evening_ci_hi_pct",
                 "morning_events_unweighted", "afternoon_events_unweighted",
                 "evening_events_unweighted", "source_json_key", "note"])
    for thr in ["2.5", "3.0", "3.5", "4.0", "4.5", "5.6", "7.0", "10.0"]:
        v = R["exceedance"][thr]
        note = "normal free T4 required; survey-weighted %"
        if thr == "4.5":
            note += "; SCH definition"
        if thr == "10.0":
            note += ("; only 20 events total; strictly >10 here, while the "
                     "SCH>=10 outcome in by_session.csv uses >=10 (same "
                     "8/5/7 events; no participant sits exactly at 10.0)")
        wr.writerow(
            [thr, ">"]
            + [round(100 * v[s]["est"], 4) for s in sess]
            + [round(100 * v[s]["se"], 4) for s in sess]
            + [round(100 * v[s][k], 4) for s in sess for k in ("lo", "hi")]
            + [v["events"][s] for s in sess]
            + [f"results_robustness.json:exceedance.{thr}", note])

print("wrote", OUT / "adjusted_odds_ratios.csv",
      "and", OUT / "exceedance_by_session.csv")
