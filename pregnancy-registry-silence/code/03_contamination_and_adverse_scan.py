"""03: Contamination audit + expanded MedDRA adverse-outcome scan.

Re-fetches participant flow and adverse-event modules for the kept event
trials in <scratch>/event_trials.csv (from 01, outside the package). Classifies every pregnan*
reason in each trial's maximum period (wish/planning, negation/false,
composite, partner, suspected, pre-existing/enrollment, outcome-as-reason,
core), removes 22 definite-contamination trials (pregnant/seeking-
pregnancy/ART/pregnancy-outcome cohort at enrollment, +1 IUD trial;
pregnancy was the population or the goal, not an unintended in-trial
event) for the headline contamination-adjusted visibility base
(409/1,549 refined adverse, 0/1,549 live birth on the 2026-12-29
snapshot; unadjusted 419/1,571 and 0/1,571 retained as labelled
comparison), and scans AE
terms with an expanded MedDRA fetal-outcome pattern. This replaces the
strict substring definition in 01/02, which was a term-list artifact
(MedDRA: "abortion spontaneous", not "miscarriage"; see CHANGELOG.md).

Outputs: results/table7_contamination_audit_variants.csv in its
shipped 7-row x 21-column schema (2 visibility rows computed here;
PRIMARY audited-rate row - headline 7.20/1,000 (cohort-mix average), 4,700/652,907,
sensitivity 7.0-7.4 - and 4 sensitivity rows carried as labelled
2026-12-29 snapshot constants, not recomputed; unadjusted 6.86/1,000
superseded), results/table12_top_ae_terms.csv (distinct trials + AE
row hits per term, unadjusted-base per-term rows + adjusted summary
rows), results/table13_outcome_measure_titles.csv (aggregate counts;
the pregnancy-target/false-positive split of title hits is hand-read
and recorded as constants below), and the trial-level audit CSV in
scratch outside the package. A live re-run whose computed rows no longer match
the snapshot does NOT overwrite the committed tables: it writes
<scratch>/*_rerun.csv instead, for re-audit (see write_tables). Tables 8/9
and summary_reframed.json are snapshot aggregates assembled from that
audit output plus hand-coded validation/publication counts (see
README).
"""
import json, math, os, re, tempfile, time
from collections import Counter, defaultdict
from pathlib import Path
import pandas as pd, requests

PKG = Path(__file__).resolve().parent.parent
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA, RESULTS = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
            or Path(tempfile.gettempdir()) / "pregnancy-registry-silence-scratch"), PKG / "results"
H = {"User-Agent": "pregnancy-registry-silence research"}
API = "https://clinicaltrials.gov/api/v2/studies"

# Hand-audited 2026-12-29 (top-50 event trials read in full; cohort-wide
# title/condition/intervention keyword screen + reason-string screen).
# Pregnancy was the enrolled population or the treatment goal.
PREGNANCY_TARGET = {
    "NCT00696878": "IVF / controlled ovarian stimulation",
    "NCT00725491": "controlled ovarian stimulation",
    "NCT02333227": "preconception/postpartum, anticipating pregnancy; preterm-birth outcome",
    "NCT02913495": "recurrent preterm birth prevention",
    "NCT02944682": "pregnant cohort, low-birth-weight outcome",
    "NCT03614676": "pregnant women / neonates surveillance",
    "NCT03377699": "pregnant women with type 1 diabetes",
    "NCT03386578": "PrEP during pregnancy/postpartum",
    "NCT02210832": "pregnant women, smoking cessation",
    "NCT05440539": "pelvic-floor education during pregnancy",
    "NCT03463577": "immunization of pregnant women",
    "NCT01241318": "pregnant cohort (cord care); reason 'false pregnancies'",
    "NCT05236725": "postpartum cohort; reason is re-enrollment in second pregnancy",
}
# Definite contamination (2026-12-29 audit): top-51 hand audit + screen of
# all 1,571 by title, eligibility-inclusion text, conditions, interventions,
# flow-group titles. 22 trials, 790 maximum-period events, 110,515 women.
# Superset of PREGNANCY_TARGET (13) above, retained for provenance.
DEFINITE_CONTAMINATION = {
    **PREGNANCY_TARGET,
    "NCT04883541": "yoga/meditation on birth process; pregnant inclusion",
    "NCT03629028": "uterine closure at primary cesarean; singleton pregnancy inclusion",
    "NCT00553514": "ovulation induction",
    "NCT05057858": "TDF-FTC benchmark in pregnant women (viable pregnancy inclusion)",
    "NCT00427700": "induction of ovulation in PCOS/infertility",
    "NCT01721798": "IUD comparison - contraceptive-target, pregnancy is method failure",
    "NCT00213148": "follicular growth/ovulation stimulation in infertility",
    "NCT01185704": "assisted reproductive technology (Cetrotide)",
    "NCT01547390": "early prevention of preeclampsia; singleton pregnancy inclusion",
}
assert len(DEFINITE_CONTAMINATION) == 22
POSTPARTUM_ADJACENT = ["NCT02147626", "NCT03700736"]  # retained in main variant
DUPLICATE_SUBSTUDY = ["NCT02563327"]  # shares parent TB trial's 17 events

# --- Shipped table7 schema (aligned 2026-12-29) ---
# Committed results/table7_contamination_audit_variants.csv has 7 rows x
# 21 columns. Two rows are computed here from the trial-level audit
# (definite-contamination-removed visibility base; unadjusted kept
# cohort). The PRIMARY audited-rate row and the four sensitivity rows
# come from the contamination/period/reason audit (sequential-period
# sum, true-pregnancy reason filter, 11 probable-contamination trials);
# this script does not recompute them, so they are carried below as
# labelled 2026-12-29 snapshot constants, exactly as shipped. The
# earlier 13-trial / clean-reason variant rows this script used to emit
# are superseded and are no longer written (clean_events remains in the
# git-ignored trial-level audit CSV only).
TABLE7_COLUMNS = ['variant', 'trials', 'events', 'events_basis', 'denominator_trials', 'women', 'events_in_denominator_subset', 'events_per_1000_women', 'poisson_ci95_per_1000', 'adverse_fetal_ae_trials_unrefined', 'adverse_fetal_ae_pct_unrefined', 'adverse_refined_trials', 'adverse_refined_pct', 'live_birth_ae_trials', 'ae_affected_cell_sum', 'ae_affected_persons_lower_bound', 'accounted_upper_bound_events', 'accounted_upper_pct_of_max_period_events', 'no_adverse_outcome_accounted_lower_bound_events', 'no_adverse_outcome_accounted_lower_pct', 'note']
TABLE7_SNAPSHOT_ROWS = [{'variant': 'PRIMARY audited rate cohort (definite-contamination 22 + duplicate record removed; '
             'true-pregnancy reasons; sequential-period sum with overall/cumulative exceptions)',
  'trials': 1548,
  'events': 4979,
  'events_basis': 'true-pregnancy events, sequential-period sum (all 1,548 trials)',
  'denominator_trials': 1511,
  'women': 652907,
  'events_in_denominator_subset': 4700,
  'events_per_1000_women': 7.2,
  'poisson_ci95_per_1000': '6.99-7.41',
  'adverse_fetal_ae_trials_unrefined': 414,
  'adverse_fetal_ae_pct_unrefined': 26.7,
  'adverse_refined_trials': 409,
  'adverse_refined_pct': 26.4,
  'live_birth_ae_trials': 0,
  'ae_affected_cell_sum': 1093,
  'ae_affected_persons_lower_bound': 609,
  'accounted_upper_bound_events': 726,
  'accounted_upper_pct_of_max_period_events': 15.41,
  'no_adverse_outcome_accounted_lower_bound_events': 3988,
  'no_adverse_outcome_accounted_lower_pct': 84.59,
  'note': 'HEADLINE RATE 7.20/1,000 (4,700/652,907; cohort-mix average); sensitivity 7.0-7.4. Visibility on same 1,548 '
          'trials (duplicate had 0 adverse terms); accounted bound denominator is 4,714 '
          'maximum-period events in these trials, not 4,979 - i.e. a constructed denominator '
          '(per-trial maximum single period, all pregnan* reason types). Accounted upper bound '
          '= sum over trials of min(maximum-period events, refined AE affected cell sum); '
          'no-adverse-outcome lower bound is the complement. Missing/null numAffected treated '
          'as 0 affected. Bound, not estimate: accounted share not identifiable '
          '(AE counts not linkable to withdrawals)'},
 {'variant': 'Sensitivity: PRIMARY audited minus probable contamination (11 trials)',
  'trials': 1537,
  'events': 4875,
  'events_basis': 'true-pregnancy events, sequential-period sum',
  'denominator_trials': 1501,
  'women': 650576,
  'events_in_denominator_subset': 4598,
  'events_per_1000_women': 7.07,
  'poisson_ci95_per_1000': '6.86-7.27',
  'adverse_fetal_ae_trials_unrefined': '',
  'adverse_fetal_ae_pct_unrefined': '',
  'adverse_refined_trials': '',
  'adverse_refined_pct': '',
  'live_birth_ae_trials': '',
  'ae_affected_cell_sum': '',
  'ae_affected_persons_lower_bound': '',
  'accounted_upper_bound_events': '',
  'accounted_upper_pct_of_max_period_events': '',
  'no_adverse_outcome_accounted_lower_bound_events': '',
  'no_adverse_outcome_accounted_lower_pct': '',
  'note': 'Visibility not recomputed on this base'},
 {'variant': 'Sensitivity: realistic lower (probable removed + ambiguous follow-up-period events '
             'removed)',
  'trials': 1537,
  'events': 4856,
  'events_basis': 'true-pregnancy events, sequential-period sum',
  'denominator_trials': 1501,
  'women': 650576,
  'events_in_denominator_subset': 4579,
  'events_per_1000_women': 7.04,
  'poisson_ci95_per_1000': '6.84-7.25',
  'adverse_fetal_ae_trials_unrefined': '',
  'adverse_fetal_ae_pct_unrefined': '',
  'adverse_refined_trials': '',
  'adverse_refined_pct': '',
  'live_birth_ae_trials': '',
  'ae_affected_cell_sum': '',
  'ae_affected_persons_lower_bound': '',
  'accounted_upper_bound_events': '',
  'accounted_upper_pct_of_max_period_events': '',
  'no_adverse_outcome_accounted_lower_bound_events': '',
  'no_adverse_outcome_accounted_lower_pct': '',
  'note': 'Visibility not recomputed on this base'},
 {'variant': 'Sensitivity: upper (PRIMARY audited + composite-ambiguous + planned-pregnancy '
             'reasons)',
  'trials': 1548,
  'events': 5103,
  'events_basis': 'true-pregnancy + composite/planned events, sequential-period sum',
  'denominator_trials': 1511,
  'women': 652907,
  'events_in_denominator_subset': 4820,
  'events_per_1000_women': 7.38,
  'poisson_ci95_per_1000': '7.18-7.59',
  'adverse_fetal_ae_trials_unrefined': '',
  'adverse_fetal_ae_pct_unrefined': '',
  'adverse_refined_trials': '',
  'adverse_refined_pct': '',
  'live_birth_ae_trials': '',
  'ae_affected_cell_sum': '',
  'ae_affected_persons_lower_bound': '',
  'accounted_upper_bound_events': '',
  'accounted_upper_pct_of_max_period_events': '',
  'no_adverse_outcome_accounted_lower_bound_events': '',
  'no_adverse_outcome_accounted_lower_pct': '',
  'note': 'Visibility not recomputed on this base'},
 {'variant': 'Sensitivity: hard lower (probable removed; maximum-period instead of sequential sum)',
  'trials': 1537,
  'events': 4435,
  'events_basis': 'true-pregnancy events, maximum period',
  'denominator_trials': 1501,
  'women': 650576,
  'events_in_denominator_subset': 4164,
  'events_per_1000_women': 6.4,
  'poisson_ci95_per_1000': '6.21-6.60',
  'adverse_fetal_ae_trials_unrefined': '',
  'adverse_fetal_ae_pct_unrefined': '',
  'adverse_refined_trials': '',
  'adverse_refined_pct': '',
  'live_birth_ae_trials': '',
  'ae_affected_cell_sum': '',
  'ae_affected_persons_lower_bound': '',
  'accounted_upper_bound_events': '',
  'accounted_upper_pct_of_max_period_events': '',
  'no_adverse_outcome_accounted_lower_bound_events': '',
  'no_adverse_outcome_accounted_lower_pct': '',
  'note': 'Hard bound only; maximum-period counting undercounts sequential phases'}]
# Snapshot identity check: if a live re-run's computed rows no longer
# match the 2026-12-29 snapshot, the snapshot-constant rows above would
# be stale, so the run must not overwrite the committed tables (see
# write_tables). Keys: (trials, events, denominator_trials, women,
# events_in_denominator_subset, refined, unrefined, live_birth,
# cell_sum, persons_lb, accounted_upper) per computed row, plus
# outcome-title hits/titles and pregnancy-AE-term trials/no-adverse.
SNAPSHOT_CHECK = {
    "adjusted": (1549, 4731, 1512, 653580, 4454, 409, 414, 0, 1093, 609, 726),
    "unadjusted": (1571, 5521, 1534, 764095, 5244, 419, 424, 0, 1378, 737, 921),
    "outcome_title_hits": 5, "outcome_titles": 12,
    "pregnancy_ae_term_trials": 92, "pregnancy_ae_no_adverse": 58,
}

def _gammainc_reg(a, x):
    """Regularized lower incomplete gamma P(a, x) (series / continued
    fraction; Numerical Recipes gammp). Stdlib only: scipy is not in
    requirements.txt."""
    if x <= 0:
        return 0.0
    gln = math.lgamma(a)
    if x < a + 1:
        ap, s, d = a, 1.0 / a, 1.0 / a
        for _ in range(1000):
            ap += 1
            d *= x / ap
            s += d
            if abs(d) < abs(s) * 1e-15:
                break
        return s * math.exp(-x + a * math.log(x) - gln)
    tiny = 1e-300
    b, c, d = x + 1 - a, 1 / tiny, 1.0 / (x + 1 - a)
    h = d
    for i in range(1, 1000):
        an = -i * (i - a)
        b += 2
        d = an * d + b
        if abs(d) < tiny:
            d = tiny
        c = b + an / c
        if abs(c) < tiny:
            c = tiny
        d = 1 / d
        delta = d * c
        h *= delta
        if abs(delta - 1) < 1e-15:
            break
    return 1 - math.exp(-x + a * math.log(x) - gln) * h

def _gamma_ppf(p, a):
    lo, hi = 0.0, max(a, 1.0)
    while _gammainc_reg(a, hi) < p:
        hi *= 2
    for _ in range(200):
        mid = (lo + hi) / 2
        if _gammainc_reg(a, mid) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2

def poisson_ci95(events, women):
    """Garwood exact Poisson 95% CI for events/women, per 1,000 women,
    formatted as shipped (e.g. '6.62-7.02' adjusted, '6.68-7.05'
    unadjusted on the snapshot)."""
    lo = _gamma_ppf(0.025, events) / women * 1000 if events else 0.0
    hi = _gamma_ppf(0.975, events + 1) / women * 1000
    return f"{lo:.2f}-{hi:.2f}"

def bound_pct(pct, upper):
    """Bound percentage rounded OUTWARD so the printed inequality is
    strict-true: nearest 1 dp only when that is already outward,
    otherwise outward to 2 dp. E.g. 726/4,731 = 15.3456% prints as
    <=15.35% (not <=15.3%, which is false) and 4,005/4,731 = 84.6544%
    as >=84.65% (not >=84.7%); unadjusted 921/5,521 = 16.6818% ->
    <=16.7% and 4,600/5,521 = 83.3182% -> >=83.3% are already
    outward at 1 dp and keep that precision."""
    one = round(pct, 1)
    if (upper and one >= pct) or (not upper and one <= pct):
        return one
    return (math.ceil(pct * 100) / 100 if upper
            else math.floor(pct * 100) / 100)

def variant(label, d, note):
    """One maximum-period visibility row in the shipped table7 schema."""
    den = d[d.female_denominator.notna() & (d.female_denominator > 0)]
    events = int(d.events_max_period.sum())
    den_events = int(den.events_max_period.sum())
    women = int(den.female_denominator.sum())
    # Person-level counting bound: accounted events in a trial are
    # distinct people each contributing >=1 to that trial's cell sum,
    # and cannot exceed its events, so accounted <=
    # sum_i min(events_i, cell_sum_i) and no-adverse-outcome-in-AE-
    # tables >= events - that. events_i is the trial's maximum-period
    # pregnan* count (events_max_period from 01: largest single
    # participant-flow period, all pregnan* reason types), so the
    # percentages are shares of that constructed maximum-period
    # denominator - not of the sequential-period true-pregnancy total
    # behind the headline rate, and not of all in-trial pregnancies.
    # Missing/null numAffected is treated as 0 (see AE scan below).
    # Upper/lower bounds only; the accounted share itself is not
    # identifiable (AE counts not linkable to withdrawals). Do NOT sum
    # per-term maxima and read the total as accounted: that
    # double-counts across terms and bounds nothing (withdrawn
    # 2026-12-29, see CHANGELOG.md).
    accounted = int(d[["events_max_period", "ae_affected_cell_sum"]]
                    .min(axis=1).sum())
    return {"variant": label, "trials": len(d), "events": events,
            "events_basis": "maximum-period pregnan* events (constructed "
                            "denominator: per-trial maximum single period, "
                            "all pregnan* reason types)",
            "denominator_trials": len(den), "women": women,
            "events_in_denominator_subset": den_events,
            "events_per_1000_women": round(1000 * den_events / women, 2),
            "poisson_ci95_per_1000": poisson_ci95(den_events, women),
            "adverse_fetal_ae_trials_unrefined": int(d.adverse_ae.sum()),
            "adverse_fetal_ae_pct_unrefined": round(100 * d.adverse_ae.mean(), 1),
            "adverse_refined_trials": int(d.adverse_refined.sum()),
            "adverse_refined_pct": round(100 * d.adverse_refined.mean(), 1),
            "live_birth_ae_trials": int(d.live_birth_ae.sum()),
            "ae_affected_cell_sum": int(d.ae_affected_cell_sum.sum()),
            "ae_affected_persons_lower_bound":
                int(d.ae_affected_persons_lb_trial.sum()),
            "accounted_upper_bound_events": accounted,
            "accounted_upper_pct_of_max_period_events":
                bound_pct(100 * accounted / events, upper=True),
            "no_adverse_outcome_accounted_lower_bound_events":
                events - accounted,
            "no_adverse_outcome_accounted_lower_pct":
                bound_pct(100 * (events - accounted) / events, upper=False),
            "note": note}

def build_table7(aud):
    vadj = aud[~aud.nct.isin(DEFINITE_CONTAMINATION)]
    adjusted = variant(
        "Definite-contamination-removed visibility base (22 trials / 790 "
        "maximum-period events removed; duplicate retained)", vadj,
        "HEADLINE VISIBILITY BASE. Rate column is maximum-period/all-reason "
        "arithmetic for base reconciliation only - not the headline rate "
        "(audited 7.20/1,000 cohort-mix average above). Removed 22 trials carried 10 adverse-term "
        "trials and 285 of the AE affected cell sum. Accounted upper bound "
        "= sum over trials of min(events, cell sum). Percentages are shares of the "
        "constructed maximum-period denominator (4,731 = sum over trials "
        "of each trial's maximum single participant-flow period pregnan* "
        "reason-not-completed count, all pregnan* reason types), not of "
        "the sequential-period true-pregnancy total or of all in-trial "
        "pregnancies. Missing/null numAffected treated as 0 affected. "
        "ae_affected_persons_lower_bound (largest single refined AE cell "
        "per trial summed) is a distinct-person count, not a share of "
        "events")
    unadjusted = variant(
        "Unadjusted kept cohort (SUPERSEDED headline; labelled sensitivity "
        "only - do not quote rate as headline)", aud,
        "Pre-audit base retained for comparison only. 6.86 is superseded by "
        "audited 7.20/1,000 (cohort-mix average). Accounted upper bound as in adjusted row; "
        "percentages are shares of the constructed maximum-period "
        "denominator (5,521, per-trial maximum single period, all pregnan* "
        "reason types). Missing/null numAffected treated as 0 affected. "
        "Superseded per-term-maximum summed figure withdrawn (double-counts "
        "across terms, includes non-withdrawal affected, bounded nothing)")
    primary, sensitivities = TABLE7_SNAPSHOT_ROWS[0], TABLE7_SNAPSHOT_ROWS[1:]
    t7 = pd.DataFrame([primary, adjusted, unadjusted] + sensitivities,
                      columns=TABLE7_COLUMNS)
    return t7, adjusted, unadjusted

def build_table12(aud, vadj, term_trials, term_hits,
                  preg_term_trials, preg_no_adverse):
    """Table12 schema/labels: per-term rows are unadjusted-base (1,571
    trials); adjusted summary rows appended. pct_of_base_trials is the
    percentage of the row's own base - 1,571 for per-term/unadjusted
    rows, 1,549 for the adjusted summary rows (read the note)."""
    t12 = []
    for term, n in term_trials.most_common():
        preg = term in ("pregnancy", "pregnancy of partner")
        excl = any(k in term for k in ("partner", "threatened", "imminent"))
        t12.append({"ae_term_lowercased": term,
                    "distinct_trials_with_term_affected_ge1": n,
                    "ae_row_hits_serious_plus_other": term_hits[term],
                    "pct_of_base_trials": round(100 * n / len(aud), 2),
                    "category": ("pregnancy_term_not_adverse_outcome" if preg
                                 else "adverse_fetal_outcome_term"),
                    "counted_in_refined_unadjusted_419":
                        "no" if (preg or excl) else "yes",
                    "note": ("distinct trials <= row hits: a term can appear in both "
                             "serious and other AE tables"
                             if term_hits[term] > n else "")})
    t12 += [
        {"ae_term_lowercased": "live birth (any term containing 'live birth')",
         "distinct_trials_with_term_affected_ge1": int(aud.live_birth_ae.sum()),
         "ae_row_hits_serious_plus_other": int(aud.live_birth_ae.sum()),
         "pct_of_base_trials": round(100 * aud.live_birth_ae.mean(), 2),
         "category": "normal_outcome_term_searched",
         "counted_in_refined_unadjusted_419": "no",
         "note": "unadjusted 0/1571; adjusted headline 0/1549; AE-term search only"},
        {"ae_term_lowercased": "ANY refined adverse term (excl partner/threatened/imminent)",
         "distinct_trials_with_term_affected_ge1": int(aud.adverse_refined.sum()),
         "ae_row_hits_serious_plus_other": "",
         "pct_of_base_trials": round(100 * aud.adverse_refined.mean(), 1),
         "category": "summary", "counted_in_refined_unadjusted_419": "yes",
         "note": "UNADJUSTED base (1,571 trials); adjusted headline 409/1549 = 26.4% "
                 "(table9); term rows above are unadjusted-base counts and do not "
                 "sum to 419"},
        {"ae_term_lowercased": "ANY unrefined adverse term (incl partner/threatened/imminent)",
         "distinct_trials_with_term_affected_ge1": int(aud.adverse_ae.sum()),
         "ae_row_hits_serious_plus_other": "",
         "pct_of_base_trials": round(100 * aud.adverse_ae.mean(), 1),
         "category": "summary_sensitivity",
         "counted_in_refined_unadjusted_419": "no",
         "note": f"unadjusted sensitivity only; adjusted "
                 f"{int(vadj.adverse_ae.sum())}/{len(vadj)} = "
                 f"{round(100 * vadj.adverse_ae.mean(), 1)}%"},
        {"ae_term_lowercased": "pregnancy / pregnancy of partner as AE term (either)",
         "distinct_trials_with_term_affected_ge1": preg_term_trials,
         "ae_row_hits_serious_plus_other": "",
         "pct_of_base_trials": round(100 * preg_term_trials / len(aud), 2),
         "category": "pregnancy_term_not_adverse_outcome",
         "counted_in_refined_unadjusted_419": "no",
         "note": f"{preg_no_adverse} of these {preg_term_trials} trials had no "
                 f"adverse fetal-outcome AE term"},
        {"ae_term_lowercased":
             "ANY refined adverse term - ADJUSTED HEADLINE "
             "(definite-contamination 22 removed)",
         "distinct_trials_with_term_affected_ge1": int(vadj.adverse_refined.sum()),
         "ae_row_hits_serious_plus_other": "",
         "pct_of_base_trials": round(100 * vadj.adverse_refined.mean(), 1),
         "category": "summary_adjusted",
         "counted_in_refined_unadjusted_419": "yes",
         "note": "409/1549; removed trials carried 10 refined-adverse trials; "
                 "per-term rows above remain unadjusted-base"},
        {"ae_term_lowercased": "Live birth AE term - ADJUSTED HEADLINE",
         "distinct_trials_with_term_affected_ge1": int(vadj.live_birth_ae.sum()),
         "ae_row_hits_serious_plus_other": "",
         "pct_of_base_trials": round(100 * vadj.live_birth_ae.mean(), 1),
         "category": "normal_outcome_term_searched",
         "counted_in_refined_unadjusted_419": "no",
         "note": "0/1549 adjusted (0/1571 unadjusted)"},
    ]
    return pd.DataFrame(t12)

def build_table13(aud, vadj, om_hit_trials, om_titles):
    """Shipped table13 schema/labels. Totals and the adjusted row are
    computed; the pregnancy-target (4) / ectopic-beats false-positive
    (1) split is a hand read of the 5 hit trials on the 2026-12-29
    snapshot and must be re-read if a live re-run changes the hit
    count. The 4th pregnancy-target title trial is the early-
    prevention-of-preeclampsia trial in pregnant participants
    (1 pregnan* event; identified in the DEFINITE_CONTAMINATION
    audit list above, not named by NCT ID in the emitted aggregate
    table): it is NOT among the 13 PREGNANCY_TARGET
    exclusions above, but IS in the 22 DEFINITE_CONTAMINATION set, so
    all 4 pregnancy-target title trials leave the adjusted base."""
    adj_hits = int(vadj.om_title_hit.sum())
    return pd.DataFrame([
        {"measure": "Any fetal/pregnancy outcome-measure title matching expanded "
                    "pattern (abortion|ectopic|miscarriage|stillbirth|live birth|"
                    "fetal/foetal death/demise|neonatal death|birth defect|"
                    "congenital anomaly|termination of pregnancy)",
         "trials": om_hit_trials, "denominator_trials": len(aud),
         "pct": round(100 * om_hit_trials / len(aud), 2),
         "matching_outcome_titles": om_titles,
         "note": "resultsSection outcomeMeasuresModule titles only; pattern same "
                 "as AE scan in code/03; titles counted per trial, trials can "
                 "carry several"},
        {"measure": "Of those: pregnancy-target trials (pregnancy was "
                    "population/goal, hand read)",
         "trials": 4, "denominator_trials": len(aud),
         "pct": round(400 / len(aud), 2), "matching_outcome_titles": 10,
         "note": "3 of the 4 are among the 13 hand-audited pregnancy-target "
                 "trials in code/03; the 4th is a preeclampsia-prevention trial "
                 "in pregnant participants (1 event) not in that exclusion list"},
        {"measure": "Of those: false positive (ectopic ventricular/supraventricular "
                    "beats, cardiology)",
         "trials": 1, "denominator_trials": len(aud),
         "pct": round(100 / len(aud), 2), "matching_outcome_titles": 2,
         "note": "'ectopic' pattern hit unrelated to pregnancy"},
        {"measure": "Non-pregnancy-target trials with a genuine fetal/pregnancy "
                    "outcome-measure title",
         "trials": om_hit_trials - 5, "denominator_trials": len(aud),
         "pct": round(100 * (om_hit_trials - 5) / len(aud), 2),
         "matching_outcome_titles": om_titles - 12,
         "note": "derived: 5 hits - 4 pregnancy-target - 1 false positive"},
        {"measure": "Definite-contamination-adjusted: any matching "
                    "outcome-measure title",
         "trials": adj_hits, "denominator_trials": len(vadj),
         "pct": round(100 * adj_hits / len(vadj), 2),
         "matching_outcome_titles": "",
         "note": f"derived: {om_hit_trials} unadjusted hits - 4 pregnancy-target "
                 f"(all definite-contamination, incl. the preeclampsia-"
                 f"prevention trial in pregnant participants) "
                 f"= {adj_hits} cardiology false positive; genuine "
                 f"fetal/pregnancy outcome titles 0/{len(vadj)} adjusted"},
    ])

def snapshot_matches(adjusted, unadjusted, om_hit_trials, om_titles,
                     preg_term_trials, preg_no_adverse):
    def key(r):
        return (r["trials"], r["events"], r["denominator_trials"], r["women"],
                r["events_in_denominator_subset"], r["adverse_refined_trials"],
                r["adverse_fetal_ae_trials_unrefined"], r["live_birth_ae_trials"],
                r["ae_affected_cell_sum"], r["ae_affected_persons_lower_bound"],
                r["accounted_upper_bound_events"])
    return (key(adjusted) == SNAPSHOT_CHECK["adjusted"]
            and key(unadjusted) == SNAPSHOT_CHECK["unadjusted"]
            and om_hit_trials == SNAPSHOT_CHECK["outcome_title_hits"]
            and om_titles == SNAPSHOT_CHECK["outcome_titles"]
            and preg_term_trials == SNAPSHOT_CHECK["pregnancy_ae_term_trials"]
            and preg_no_adverse == SNAPSHOT_CHECK["pregnancy_ae_no_adverse"])

def write_tables(t7, t12, t13, matches, results_dir=RESULTS, data_dir=DATA):
    """Write table7/12/13 in shipped schema. Only a snapshot-matching
    run may overwrite the committed results/ tables: on registry drift
    the audited-rate snapshot-constant rows and hand-read splits would
    be stale, so rerun tables go to scratch *_rerun.csv (outside the package) for
    re-audit instead, leaving committed schema/numbers untouched."""
    if matches:
        targets = [(t7, results_dir / "table7_contamination_audit_variants.csv"),
                   (t12, results_dir / "table12_top_ae_terms.csv"),
                   (t13, results_dir / "table13_outcome_measure_titles.csv")]
    else:
        print("WARNING: computed rows differ from the 2026-12-29 snapshot; "
              "committed results/table7/12/13 NOT overwritten. Rerun tables "
              "written to scratch *_rerun.csv - the audited-rate rows and "
              "hand-read splits in them are snapshot constants and must be "
              "re-audited before any commit.")
        targets = [(t7, data_dir / "table7_contamination_audit_variants_rerun.csv"),
                   (t12, data_dir / "table12_top_ae_terms_rerun.csv"),
                   (t13, data_dir / "table13_outcome_measure_titles_rerun.csv")]
    for df, path in targets:
        df.to_csv(path, index=False)
        print("wrote", path)
    return [path for _, path in targets]

WISH = re.compile(r"wish|want|desire|planning|planned|plan to|trying|try to|attempt|intention|contemplating|would like|hoping|hope to", re.I)
NEG = re.compile(r"not pregnant|not biochemically|no pregnancy|no positive|not confirmed|did not|false|unconfirmed|not become pregnant|no ongoing|not attending|missed pregnancy test|hcg positive \(not|non-pregnant|not due to|no longer pregnant|not withdrawn", re.I)
PARTNER = re.compile(r"partner|wife|mother pregnant|subject's mother", re.I)
PREEXIST = re.compile(r"at baseline|prior to treat|prepregnant|enrolled during|second pregnancy|not treated: pregnancy|pregnant prior", re.I)
SUSPECT = re.compile(r"suspected|border ?line", re.I)
COMPOSITE = re.compile(r"incarceration|includes pregnancy|including pregnancy|unknown reasons|fear of covid|moving|surgery|noncompliance|non-compliant|lack of efficacy|consent withdrawal", re.I)
OUTCOME = re.compile(r"loss|miscarriage|ectopic|termination|interrupted|demise|died after birth|non-viable|biochemical|chemical pregnancy|twin|multiple pregnancy|heterotropic", re.I)
AE_PAT = re.compile(r"abortion|ectopic|miscarriage|stillbirth|live birth|fetal death|foetal death|fetal demise|foetal demise|neonatal death|birth defect|congenital anomaly|termination of pregnancy", re.I)

def classify(t):
    if PARTNER.search(t): return "partner_other_person"
    if WISH.search(t): return "wish_planning"
    if NEG.search(t): return "negation_false_unconfirmed"
    if SUSPECT.search(t): return "suspected_only"
    if COMPOSITE.search(t): return "composite_nonspecific"
    if PREEXIST.search(t): return "preexisting_enrollment"
    if OUTCOME.search(t): return "outcome_as_reason_real_pregnancy"
    return "core_pregnancy"

def fetch(ncts, fields):
    out = {}
    for i in range(0, len(ncts), 100):
        r = requests.get(API, params={"filter.ids": ",".join(ncts[i:i+100]),
                         "format": "json", "pageSize": 1000, "fields": fields},
                         headers=H, timeout=180)
        r.raise_for_status()
        for s in r.json().get("studies", []):
            out[s["protocolSection"]["identificationModule"]["nctId"]] = s
        time.sleep(0.3)
    return out

def main():
    df = pd.read_csv(DATA / "event_trials.csv")
    studies = fetch(df.nct.tolist(), "NCTId,ParticipantFlowModule,AdverseEventsModule,OutcomeMeasuresModule")
    term_trials, term_hits = Counter(), Counter()
    om_hit_trials, om_titles, preg_term_trials, preg_no_adverse = 0, 0, 0, 0
    rows = []
    for _, row in df.iterrows():
        res = studies.get(row.nct, {}).get("resultsSection", {}) or {}
        periods = []
        for per in (res.get("participantFlowModule", {}) or {}).get("periods", []) or []:
            items = []
            for dw in per.get("dropWithdraws", []) or []:
                if re.search(r"pregnan", dw.get("type", ""), re.I):
                    n = sum(int(float(x.get("numSubjects", 0) or 0)) for x in dw.get("reasons", []) or [])
                    if n > 0:
                        items.append((dw.get("type", ""), n, classify(dw.get("type", ""))))
            if items:
                periods.append(items)
        byclass = defaultdict(int)
        if periods:
            for t, n, c in max(periods, key=lambda its: sum(x[1] for x in its)):
                byclass[c] += n
        clean = max([sum(n for _, n, c in its
                         if c in ("core_pregnancy", "outcome_as_reason_real_pregnancy"))
                     for its in periods] or [0])
        # hand fixes: timing reason is a real pregnancy; risk is not one
        types = " ".join(t for its in periods for t, _, _ in its)
        if "Pregnancy before Week 96" in types: clean += 12
        if "Risk of multiple pregnancy" in types: clean -= 3
        ae_hits, refined, live_birth = 0, 0, 0
        cell_sum, max_cell = 0, 0
        trial_terms = set()
        for kind in ("seriousEvents", "otherEvents"):
            for ev in (res.get("adverseEventsModule", {}) or {}).get(kind, []) or []:
                term = ev.get("term") or ""
                # Assumption: missing/null numAffected is treated as 0
                # affected. A term with no positive cell contributes
                # nothing to cell_sum/max_cell and does not set the
                # refined/live-birth flags; if a missing count were
                # truly >0 the cell sum would be understated and the
                # accounted bound too tight (see README).
                aff = [st.get("numAffected") or 0 for st in ev.get("stats", []) or []]
                if any(a > 0 for a in aff) and (
                        AE_PAT.search(term)
                        or re.fullmatch(r"pregnancy|pregnancy of partner", term.strip(), re.I)):
                    term_hits[term.lower()] += 1
                    trial_terms.add(term.lower())
                if AE_PAT.search(term) and any(a > 0 for a in aff):
                    ae_hits = 1
                    if "live birth" in term.lower(): live_birth = 1
                    if not any(k in term.lower() for k in ("partner", "threatened", "imminent")):
                        refined = 1
                        # cell_sum: sum of numAffected over REFINED
                        # term/group cells only - partner/threatened/
                        # imminent terms are excluded here too, not
                        # just from the refined flag (A6 fix; ungated
                        # accumulation emitted U=758/975 instead of the
                        # shipped 726/921). Overcounts people across
                        # terms/groups and includes non-withdrawal
                        # affected, which is what makes the accounted
                        # bound below valid. max_cell: largest single
                        # refined cell (distinct persons).
                        cell_sum += sum(aff)
                        max_cell = max(max_cell, max(aff))
        for t in trial_terms:
            term_trials[t] += 1
        if trial_terms & {"pregnancy", "pregnancy of partner"}:
            preg_term_trials += 1
            if not ae_hits:
                preg_no_adverse += 1
        oms = (res.get("outcomeMeasuresModule", {}) or {}).get("outcomeMeasures", []) or []
        om_hits = [o for o in oms if AE_PAT.search(o.get("title") or "")]
        if om_hits:
            om_hit_trials += 1; om_titles += len(om_hits)
        rows.append({"nct": row.nct, "events_max_period": row.events_max_period,
                     "clean_events": clean, "female_denominator": row.female_denominator,
                     "adverse_ae": ae_hits, "adverse_refined": refined,
                     "ae_affected_cell_sum": cell_sum,
                     "ae_affected_persons_lb_trial": max_cell,
                     "live_birth_ae": live_birth,
                     "om_title_hit": 1 if om_hits else 0,
                     **{f"ev_{k}": v for k, v in byclass.items()}})
    aud = pd.DataFrame(rows).fillna(0)
    aud.to_csv(DATA / "contamination_audit_trial_level.csv", index=False)

    vadj = aud[~aud.nct.isin(DEFINITE_CONTAMINATION)]
    t7, adjusted, unadjusted = build_table7(aud)
    print(t7.to_string())
    print("live birth AE trials:", int(aud.live_birth_ae.sum()), "/", len(aud))
    # table12: per-term distinct trials (headline) + AE row hits.
    # A term can appear in both serious and other AE tables, so row hits
    # >= distinct trials; earlier README wording quoted row hits as trials.
    t12 = build_table12(aud, vadj, term_trials, term_hits,
                        preg_term_trials, preg_no_adverse)
    t13 = build_table13(aud, vadj, om_hit_trials, om_titles)
    matches = snapshot_matches(adjusted, unadjusted, om_hit_trials, om_titles,
                               preg_term_trials, preg_no_adverse)
    write_tables(t7, t12, t13, matches)
    print("outcome-measure title hit trials:", om_hit_trials, "titles:", om_titles)

if __name__ == "__main__":
    main()
