#!/usr/bin/env python3
"""11: Regenerate aggregate tables 10-11 with contraception classifier v2.

Applies code/10_contraception_classifier.py (v2.0, transparent rules) to
stored ClinicalTrials.gov eligibility text and writes ONLY aggregate
tables (results/table10_contraception_strictness.csv,
results/table11_tier_distribution_and_rates.csv). No NCT IDs, no
trial-level rows, no participant-level data in any output (asserted
before writing). Deterministic: same inputs -> same outputs.

Validation of record (see code/10 header): fresh held-out n=199,
single AI coder (not human; human second coder still owed),
contraception-required sensitivity 0.988 event / 0.999 non-event,
specificity 0.999 / 0.977, weighted tier agreement 0.973, kappa_w 0.990.
Dual-method sensitivity 0.716 and male-partner 0.778 pooled stay
cautioned. Full-cohort v2 required: 42.5% (566/1,332 event
drug/biological) vs 43.9% (1,098/2,500 non-event); difference sign not
established. Headline 7.20/1,000 (cohort-mix average) is untouched by this panel.

Inputs (stored snapshot files; kept in scratch OUTSIDE this package,
never redistributed -- same convention as code/01-03/07/08):
  --event-details    JSON(.gz) list of ClinicalTrials.gov API v2 study
                     records for the event cohort (eligibility text)
  --nonevent-details same, for the non-event sample
  --event-csv        cohort table with columns: nct, any_drug,
                     any_biological, sex, events_max_period,
                     female_denominator (table 11 rate base)
  --nonevent-csv     cohort table with column: nct
Defaults: $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) /
{event_details.json.gz, nonevent_details.json.gz, event_primary.csv,
nonevent_classified.csv}. A live re-fetch will drift from the
2026-12-29 snapshot as the registry changes.

Output dir: package results/ by default; --out-dir to write elsewhere
(e.g. scratch for a dry run). Percentages rounded to 1 dp; Wilson 95%
CIs for proportions; exact Poisson 95% CIs for tier rates per 1,000
women (per-trial min(maximum-period events, female denominator)
summed over the 1,471-trial event base; worked-analysis base, not
the audited headline).

Reproduce wiring (root owner): add after code/01 (and before
code/04_contraception_panel.py, which plots these tables):
    "$PY" code/11_regenerate_contraception_tables.py
provided the four input files above are present in scratch; otherwise
the committed tables remain the 2026-12-29 snapshot.
"""
import argparse, csv, gzip, json, math, os, re, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module
_clf = import_module("10_contraception_classifier")
classify_contraception_v2 = _clf.classify_contraception_v2
assert _clf.CLASSIFIER_VERSION == "2.0"

PKG = Path(__file__).resolve().parent.parent
SCRATCH = Path(os.environ.get("OPENBIOLOGY_SCRATCH")
               or os.environ.get("RECORD_SCRATCH")
               or Path(tempfile.gettempdir()) / "pregnancy-registry-silence-scratch")

# (component, plain_label, classifier output key or None for derived)
COMPONENTS = [
    ('preg_mention',
     'Pregnancy mentioned in eligibility text (validated mention; fresh n=199 sensitivity 1.00 pooled)',
     'preg_mention'),
    ('contra_mention',
     'Contraception / birth control mentioned in eligibility text (validated classifier v2; fresh n=199 sensitivity 1.00 / specificity 1.00 pooled)',
     'contra_mention'),
    ('contra_required',
     'Contraception required in eligibility text (validated classifier v2; fresh held-out n=199 sensitivity 0.988 event / 0.999 non-event, specificity 0.999 / 0.977; event-vs-non-event difference sign not established)',
     'contra_required'),
    ('highly_effective',
     "'Highly effective' contraception specified (validated classifier v2; fresh n=199 sensitivity 1.00 / specificity 1.00 pooled)",
     'highly_effective'),
    ('dual_method',
     'Dual / two-method contraception specified (classifier v2, CAUTION: fresh n=199 sensitivity only 0.716 pooled, specificity 1.00 - descriptive, understates prevalence)',
     'dual_method'),
    ('pregnancy_test',
     'Pregnancy test / hCG mentioned (validated mention; fresh n=199 sensitivity 0.954 pooled)',
     'pregnancy_test'),
    ('wocbp_mention',
     'Women of childbearing potential (WOCBP) defined/mentioned (validated classifier v2; fresh n=199 sensitivity 0.991 pooled)',
     'wocbp_mention'),
    ('abstinence_option',
     'Abstinence named as an option (validated classifier v2; fresh n=199 sensitivity 1.00 pooled, specificity 0.972)',
     'abstinence_option'),
    ('male_partner_req',
     'Male-partner contraception requirement (classifier v2, CAUTION: fresh n=199 sensitivity only 0.778 pooled, specificity 0.990 - descriptive, understates prevalence)',
     'male_partner_req'),
    ('post_tx_duration_specified',
     'Post-treatment contraception duration specified (validated classifier v2; fresh n=199 sensitivity 0.977 pooled, specificity 0.995)',
     'post_tx_duration'),
]
TIER_LABELS = {
    0: ('0 none (classifier v2 tier; validated, weighted exact tier agreement 0.973, kappa_w 0.990 on fresh n=199)',
        'No pregnancy or contraception/birth-control mention in eligibility text'),
    1: ('1 preg/test only (classifier v2 tier; validated)',
        'Pregnancy/test/exclusion mention, no contraception/birth-control mention'),
    2: ('2 mentioned, no requirement (classifier v2 tier; small n, do not rank)',
        'Contraception/birth-control mentioned, no requirement detected'),
    3: ('3 required generic (classifier v2 tier; validated)',
        'Contraception requirement detected by validated classifier v2, generic wording only'),
    4: ('4 required specified/highly-effective (classifier v2 tier; validated; dual-method component cautioned, sensitivity 0.716)',
        'Contraception requirement detected + highly-effective phrase and/or named method(s)/dual phrase'),
}
NCT_RE = re.compile(r"NCT\d{8}")


def wilson(k, n, z=1.959964):
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (100 * (c - h), 100 * (c + h))


def poisson_ci(k, denom):
    """Exact Poisson 95% CI for rate per 1,000 (scipy chi-square)."""
    from scipy.stats import chi2
    if denom <= 0:
        return (float("nan"), float("nan"))
    lo = chi2.ppf(0.025, 2 * k) / 2 / denom * 1000 if k > 0 else 0.0
    hi = chi2.ppf(0.975, 2 * (k + 1)) / 2 / denom * 1000
    return (lo, hi)


def load_texts(path):
    opener = gzip.open if str(path).endswith(".gz") else open
    with opener(path, "rt") as f:
        studies = json.load(f)
    texts = {}
    for s in studies:
        p = s["protocolSection"]
        texts[p["identificationModule"]["nctId"]] = (
            (p.get("eligibilityModule", {}) or {}).get("eligibilityCriteria", "")
            or "")
    return texts


def read_csv_rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def truthy(v):
    return str(v).strip().lower() in ("true", "1", "yes")


def classify_rows(rows, texts):
    out = []
    for r in rows:
        if r["nct"] not in texts:
            raise KeyError(f"eligibility text missing for a cohort trial "
                           f"(input mismatch; {len(texts)} texts loaded)")
        out.append(classify_contraception_v2(texts[r["nct"]]))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--event-details", default=str(SCRATCH / "event_details.json.gz"))
    ap.add_argument("--nonevent-details", default=str(SCRATCH / "nonevent_details.json.gz"))
    ap.add_argument("--event-csv", default=str(SCRATCH / "event_primary.csv"))
    ap.add_argument("--nonevent-csv", default=str(SCRATCH / "nonevent_classified.csv"))
    ap.add_argument("--out-dir", default=str(PKG / "results"))
    a = ap.parse_args()

    ev_rows = read_csv_rows(a.event_csv)
    ne_rows = read_csv_rows(a.nonevent_csv)
    ev = classify_rows(ev_rows, load_texts(a.event_details))
    ne = classify_rows(ne_rows, load_texts(a.nonevent_details))
    # Event drug/biological, sex ALL/FEMALE base (table 10 / tier shares).
    db = [i for i, r in enumerate(ev_rows)
          if (truthy(r["any_drug"]) or truthy(r["any_biological"]))
          and r["sex"] in ("ALL", "FEMALE")]
    ev_db = [ev[i] for i in db]
    print(f"event n={len(ev)} drugbio n={len(ev_db)} nonevent n={len(ne)}")

    # ---- table 10 ----
    t10 = []
    for comp, label, key in COMPONENTS:
        ek = sum(bool(o[key]) for o in ev_db)
        nk = sum(bool(o[key]) for o in ne)
        elo, ehi = wilson(ek, len(ev_db))
        nlo, nhi = wilson(nk, len(ne))
        t10.append([comp, label, ek, len(ev_db), round(100 * ek / len(ev_db), 1),
                    round(elo, 1), round(ehi, 1), nk, len(ne),
                    round(100 * nk / len(ne), 1), round(nlo, 1), round(nhi, 1)])
        print(f"{comp}: event {ek}/{len(ev_db)} "
              f"({100 * ek / len(ev_db):.1f}%) nonevent {nk}/{len(ne)} "
              f"({100 * nk / len(ne):.1f}%)")

    # ---- table 11 ----
    t11 = []
    for tier in range(5):
        ek = sum(o["tier"] == tier for o in ev_db)
        nk = sum(o["tier"] == tier for o in ne)
        base = [i for i, o in enumerate(ev) if o["tier"] == tier]
        events = int(sum(min(int(float(ev_rows[i]["events_max_period"])),
                         float(ev_rows[i]["female_denominator"] or 0))
                     for i in base))  # per-trial cap at denominator (shipped definition)
        denom = sum(float(ev_rows[i]["female_denominator"] or 0) for i in base)
        rate = 1000 * events / denom if denom else float("nan")
        lo, hi = poisson_ci(events, denom)
        label, definition = TIER_LABELS[tier]
        t11.append([tier, label, definition, ek, len(ev_db),
                    round(100 * ek / len(ev_db), 1), nk, len(ne),
                    round(100 * nk / len(ne), 1), len(base), events,
                    int(denom), round(rate, 2), round(lo, 2), round(hi, 2)])
        print(f"tier {tier}: drugbio {ek} nonevent {nk} rate-base "
              f"{len(base)} trials {events} events / {int(denom)} women "
              f"= {rate:.2f}/1,000")

    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    specs = [
        ("table10_contraception_strictness.csv",
         ["component", "plain_label", "event_k", "event_n", "event_pct",
          "event_ci_lo", "event_ci_hi", "nonevent_k", "nonevent_n",
          "nonevent_pct", "nonevent_ci_lo", "nonevent_ci_hi"], t10),
        ("table11_tier_distribution_and_rates.csv",
         ["tier", "tier_label", "definition", "event_drugbio_k",
          "event_drugbio_n", "event_drugbio_pct", "nonevent_k",
          "nonevent_n", "nonevent_pct", "rate_base_trials",
          "rate_base_events_in_denom", "rate_base_female_denom",
          "rate_per_1000_women", "rate_ci_lo", "rate_ci_hi"], t11),
    ]
    for fname, header, rows in specs:
        import io
        sio = io.StringIO()
        w = csv.writer(sio, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
        content = sio.getvalue()
        assert not NCT_RE.search(content), f"NCT ID leaked into {fname}"
        (out / fname).write_text(content)
        print("wrote", out / fname)


if __name__ == "__main__":
    main()
