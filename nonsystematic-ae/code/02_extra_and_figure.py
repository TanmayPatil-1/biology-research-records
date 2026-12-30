#!/usr/bin/env python3
"""Extra aggregates + era figure from trial_rows.csv (code/01 scratch output).

Usage: python3 02_extra_and_figure.py <trial_rows.csv> <aggregates.json> <out_dir>
Writes aggregates_extra.json and fig1_era.svg into out_dir. Stdlib only.
"""
import csv, json, statistics, sys, pathlib
from collections import Counter, defaultdict

rows_path, agg_path, out = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)
rows = list(csv.DictReader(open(rows_path)))
agg = json.load(open(agg_path))
prim = [r for r in rows if 2018 <= int(r["year"]) <= 2024]

def f(r, k):
    try: return float(r[k])
    except (ValueError, TypeError): return None

def median(xs): return statistics.median(xs) if xs else None

no_rows = [r for r in prim if int(r["n_ser_rows"]) + int(r["n_oth_rows"]) == 0]
def prop_state(r, k):
    v = f(r, k)
    return "none" if v is None else ("zero" if v == 0 else "gt0")
extra = {}
extra["no_rows"] = {
    "n": len(no_rows),
    "ae_module_present": sum(1 for r in no_rows if r["ae_module"] in ("True", "1", "true")),
    "serious_prop_zero": sum(1 for r in no_rows if prop_state(r, "serious_prop") == "zero"),
    "serious_prop_gt0": sum(1 for r in no_rows if prop_state(r, "serious_prop") == "gt0"),
    "serious_prop_none": sum(1 for r in no_rows if prop_state(r, "serious_prop") == "none"),
    "other_prop_zero": sum(1 for r in no_rows if prop_state(r, "other_prop") == "zero"),
    "other_prop_gt0": sum(1 for r in no_rows if prop_state(r, "other_prop") == "gt0"),
    "other_prop_none": sum(1 for r in no_rows if prop_state(r, "other_prop") == "none"),
    "both_zero": sum(1 for r in no_rows if f(r, "serious_prop") == 0 and f(r, "other_prop") == 0),
    "median_enrollment": median([f(r, "enrollment") for r in no_rows if f(r, "enrollment") is not None]),
    "by_phase": dict(Counter(r["phase_key"] or "MISSING" for r in no_rows)),
    "by_sponsor": dict(Counter(r["sponsor"] for r in no_rows)),
    "examples_serious_gt0_no_rows": [r["nct"] for r in no_rows if prop_state(r, "serious_prop") == "gt0"][:10],
}
for name, key in [("serious_prop_sanity", "serious_prop"), ("other_prop_sanity", "other_prop"),
                  ("deaths_prop_sanity", "deaths_prop")]:
    vals = [f(r, key) for r in prim if f(r, key) is not None]
    extra[name] = {"n": len(vals), "gt1": sum(1 for v in vals if v > 1),
                   "eq1": sum(1 for v in vals if v == 1), "max": max(vals) if vals else None,
                   "mean_pct": round(100 * sum(vals) / len(vals), 2) if vals else None}

typed = [r for r in prim if int(r["n_typed"]) > 0]
def class_cut(keyfn, bins):
    res = {}
    for label, lo, hi in bins:
        sub = [r for r in typed if lo <= keyfn(r) <= hi]
        n = len(sub)
        res[label] = {"n_typed": n,
                      "all_non_systematic": round(100 * sum(1 for r in sub if r["cls"] == "all_non_systematic") / n, 1) if n else None,
                      "all_systematic": round(100 * sum(1 for r in sub if r["cls"] == "all_systematic") / n, 1) if n else None,
                      "mixed": round(100 * sum(1 for r in sub if r["cls"] == "mixed") / n, 1) if n else None}
    return res
extra["class_by_rowcount"] = class_cut(lambda r: int(r["n_ser_rows"]) + int(r["n_oth_rows"]),
                                       [("1-5", 1, 5), ("6-20", 6, 20), ("21-50", 21, 50), ("51+", 51, 10**9)])
extra["class_by_enrollment"] = class_cut(lambda r: f(r, "enrollment") or -1,
                                         [("<50", 0, 49), ("50-199", 50, 199), ("200-999", 200, 999), ("1000+", 1000, 10**9)])
both_pure = [r for r in prim if r["cls_serious"] in ("all_non_systematic", "all_systematic")
             and r["cls_other"] in ("all_non_systematic", "all_systematic")]
conc = sum(1 for r in both_pure if r["cls_serious"] == r["cls_other"])
extra["serious_other_both_pure"] = {
    "n": len(both_pure),
    "concordant_pct": round(100 * conc / len(both_pure), 2) if both_pure else None,
    "ser_non_oth_sys": sum(1 for r in both_pure if r["cls_serious"] == "all_non_systematic" and r["cls_other"] == "all_systematic"),
    "ser_sys_oth_non": sum(1 for r in both_pure if r["cls_serious"] == "all_systematic" and r["cls_other"] == "all_non_systematic"),
}
extra["deaths_prop_gt50pct"] = sum(1 for r in prim if (f(r, "deaths_prop") or 0) > 0.5)
non_na = [r for r in prim if r["phase_key"] != "NA"]
nt = [r for r in non_na if int(r["n_typed"]) > 0]
extra["nonNA_primary"] = {
    "n": len(non_na), "n_typed": len(nt),
    "all_non_pct_typed": round(100 * sum(1 for r in nt if r["cls"] == "all_non_systematic") / len(nt), 2),
    "any_non_pct_typed": round(100 * sum(1 for r in nt if r["cls"] in ("all_non_systematic", "mixed")) / len(nt), 2),
    "no_rows_pct": round(100 * sum(1 for r in non_na if int(r["n_ser_rows"]) + int(r["n_oth_rows"]) == 0) / len(non_na), 2),
}

# Sponsor contrast medians + phase2/3 by sponsor (snapshot extra fields)
sc = {}
for sp in ("INDUSTRY","OTHER","NIH","FED","NETWORK"):
    entry = {}
    for cls in ("all_non_systematic", "all_systematic"):
        sub = [r for r in prim if r["sponsor"] == sp and r["cls"] == cls]
        if not sub: continue
        entry[cls] = {"n": len(sub),
                      "serious_med": round(100 * median([f(r, "serious_prop") for r in sub if f(r, "serious_prop") is not None]), 2),
                      "other_med": round(100 * median([f(r, "other_prop") for r in sub if f(r, "other_prop") is not None]), 2)}
    if entry: sc[sp] = entry
extra["sponsor_contrast_median_pct"] = sc
p23 = {}
for sp in ("INDUSTRY", "OTHER", "NIH"):
    sub = [r for r in prim if r["sponsor"] == sp and r["phase_key"] in ("PHASE2", "PHASE3")]
    st = [r for r in sub if int(r["n_typed"]) > 0]
    p23[sp] = {"n": len(sub), "n_typed": len(st),
               "all_non_pct_typed": round(100 * sum(1 for r in st if r["cls"] == "all_non_systematic") / len(st), 2),
               "any_non_pct_typed": round(100 * sum(1 for r in st if r["cls"] in ("all_non_systematic", "mixed")) / len(st), 2)}
extra["phase23_by_sponsor"] = p23
json.dump(extra, open(out / "aggregates_extra.json", "w"), indent=1)

# Era figure from aggregates by_era
eras = agg["by_era"]
items = [(k, v["all_non_systematic_pct_of_typed"], v.get("n_typed_trials")) for k, v in eras.items()]
W, H, base, top = 720, 420, 350, 70
bw = W / (len(items) * 1.6)
bars = []
for i, (label, val, n) in enumerate(items):
    x = 60 + i * (W - 100) / len(items)
    h = (base - top) * val / 40.0
    bars.append(f'<rect x="{x:.0f}" y="{base-h:.0f}" width="{bw:.0f}" height="{h:.0f}" fill="#4a6fa5"/>'
                f'<text x="{x+bw/2:.0f}" y="{base-h-8:.0f}" text-anchor="middle" font-size="15">{val:.1f}%</text>'
                f'<text x="{x+bw/2:.0f}" y="{base+22:.0f}" text-anchor="middle" font-size="14">{label}</text>'
                f'<text x="{x+bw/2:.0f}" y="{base+42:.0f}" text-anchor="middle" font-size="12" fill="#555">typed n={n:,}</text>')
ticks = "".join(f'<line x1="55" x2="{W-20}" y1="{base-(base-top)*t/40:.0f}" y2="{base-(base-top)*t/40:.0f}" stroke="#ddd"/>'
                f'<text x="48" y="{base-(base-top)*t/40+4:.0f}" text-anchor="end" font-size="12">{t}%</text>'
                for t in (0, 10, 20, 30, 40))
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" role="img" '
       f'aria-label="All-non-systematic AE assessment percent of typed trials by results-posted era, 23 to 27 percent, Preliminary">'
       f'<title>All-non-systematic AE assessment, % of typed trials, by results-posted era (Preliminary)</title>'
       f'<desc>ClinicalTrials.gov interventional trials with results, sponsor-reported assessmentType labels. '
       f'Values: ' + "; ".join(f"{l} {v:.1f}% (typed n={n:,})" for l, v, n in items) + '.</desc>'
       f'<rect width="100%" height="100%" fill="white"/>'
       f'<text x="{W/2}" y="30" text-anchor="middle" font-size="17" font-weight="bold">All-non-systematic AE assessment (% of typed trials)</text>'
       f'<text x="{W/2}" y="52" text-anchor="middle" font-size="13" fill="#555">ClinicalTrials.gov interventional, has-results, sponsor-reported labels · Preliminary</text>'
       + ticks + "".join(bars) +
       f'<text x="{W/2}" y="{H-8}" text-anchor="middle" font-size="12" fill="#555">Source: ClinicalTrials.gov API v2 snapshot 2026-12-30 · era = results first posted · typed = at least one typed AE row</text></svg>')
open(out / "fig1_era.svg", "w").write(svg)
print("wrote", out / "aggregates_extra.json", out / "fig1_era.svg")
