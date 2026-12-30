#!/usr/bin/env python3
"""Regenerate aggregates.csv and Figure 1 (SVG) from packaged census+inputs.

Usage: python3 code/compute.py <scratch_dir>
Stdlib only. AFP = alternative funding program (not alpha-fetoprotein).
The two receipt variants are unreconciled and are never averaged.
"""
import collections
import csv
import pathlib
import sys

PKG = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = pathlib.Path(sys.argv[1])

rows = list(csv.DictReader((PKG / "results/census.csv").open()))
by_family = collections.Counter(r["family"] for r in rows)
inp = {r["key"]: float(r["value"])
       for r in csv.DictReader((PKG / "results/inputs.csv").open())}

self_funded_m = (inp["employer_coverage_millions"]
                 * inp["self_funded_worker_share_pct"] / 100)
exposed_low_m = self_funded_m * inp["afp_employer_share_low_pct"] / 100
exposed_high_m = self_funded_m * inp["afp_employer_share_high_pct"] / 100

agg = [("census_documents", len(rows), "", "",
        "documents not covered lives")]
for fam in sorted(by_family):
    agg.append((f"census_family_{fam}", by_family[fam], len(rows),
                f"{by_family[fam]/len(rows)*100:.1f}", "document count"))
agg += [
    ("enacted_state_alter_terms_states", 3, "", "",
     "Indiana Maryland New Jersey; scope differs; state-regulated/PBM conduct only; Maryland terminates 2029-07-01"),
    ("indiana_alter_terms_subsection_e", 1, "", "",
     "IC 27-1-24.5-27.7(e) PBM alter-terms prohibition primary-verified; reach to every AFP arrangement untested"),
    ("cohort_access_gap_percentage_points",
     f"{inp['cohort_access_control_pct']-inp['cohort_access_afp_pct']:.0f}",
     "", "", "95 minus 83; trade-press variant n=260 AFP 500 control"),
    ("poster_access_gap_percentage_points",
     f"{inp['poster_access_control_pct']-inp['poster_access_afp_pct']:.0f}",
     "", "", "97 minus 86; poster variant n=299 AFP 547 control"),
    ("cohort_median_delay_gap_days",
     f"{inp['cohort_median_days_afp']-inp['cohort_median_days_control']:.0f}",
     "", "", "32 minus 8 median days; trade-press variant"),
    ("poster_median_delay_gap_days",
     f"{inp['poster_median_days_afp']-inp['poster_median_days_control']:.0f}",
     "", "", "33 minus 9 median days; poster variant"),
    ("self_funded_lives_approx_millions", f"{self_funded_m:.1f}", "", "",
     "154M times 67% worker share; approximation only"),
    ("exposed_lives_scenario_low_millions", f"{exposed_low_m:.1f}", "", "",
     "illustrative scenario only: 8% respondent share applied as if count equals lives; not a bound"),
    ("exposed_lives_scenario_high_millions", f"{exposed_high_m:.1f}", "", "",
     "illustrative scenario only: 14% employer share applied as if count equals lives; not a bound"),
]

out = SCRATCH / "results"
out.mkdir(parents=True, exist_ok=True)
with (out / "aggregates.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["measure", "value", "denominator", "percent", "note"])
    w.writerows(agg)

# Figure 1: access percent, two unreconciled variants side by side.
groups = [("Cohort variant\n260 AFP / 500 control",
           inp["cohort_access_afp_pct"], inp["cohort_access_control_pct"]),
          ("Poster variant\n299 AFP / 547 control",
           inp["poster_access_afp_pct"], inp["poster_access_control_pct"])]
W, H, base, top = 720, 460, 370, 100
scale = (base - top) / 100
parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
    f'viewBox="0 0 {W} {H}" role="img">',
    "<title>Alternative funding program access: two unreconciled "
    "variants, never averaged. Cohort variant access 83 percent AFP "
    "versus 95 percent control. Poster variant 86 versus 97 percent."
    "</title>",
    "<desc>Grouped bar chart, percent of patients who obtained the "
    "drug. Cohort variant, 260 alternative funding program patients "
    "and 500 control: 83 percent versus 95 percent. Poster variant, "
    "299 and 547: 86 percent versus 97 percent. The variants are "
    "unreconciled; do not average them. Same numbers in the README "
    "key-numbers table and results/aggregates.csv.</desc>",
    '<rect width="100%" height="100%" fill="white"/>',
    '<text x="360" y="34" text-anchor="middle" font-family="sans-serif" '
    'font-size="17" font-weight="bold">Access to drug: AFP vs control '
    '(two variants)</text>',
    '<text x="360" y="58" text-anchor="middle" font-family="sans-serif" '
    'font-size="13">Variants unreconciled - never average. AFP = '
    'alternative funding program.</text>',
    '<rect x="230" y="70" width="16" height="16" fill="#b7791f"/>',
    '<text x="252" y="83" font-family="sans-serif" font-size="13">'
    'AFP patients</text>',
    '<rect x="380" y="70" width="16" height="16" fill="#2b6cb0"/>',
    '<text x="402" y="83" font-family="sans-serif" font-size="13">'
    'Control patients</text>',
    f'<line x1="70" y1="{base}" x2="680" y2="{base}" stroke="black"/>',
]
for i, (label, afp, ctl) in enumerate(groups):
    for j, (val, color) in enumerate([(afp, "#b7791f"),
                                      (ctl, "#2b6cb0")]):
        x = 140 + i * 320 + j * 130
        h = val * scale
        parts.append(f'<rect x="{x}" y="{base-h:.1f}" width="110" '
                     f'height="{h:.1f}" fill="{color}"/>')
        parts.append(f'<text x="{x+55}" y="{base-h-10:.1f}" '
                     f'text-anchor="middle" font-family="sans-serif" '
                     f'font-size="16" font-weight="bold">{val:.0f}%'
                     f'</text>')
    for k, line in enumerate(label.split("\n")):
        parts.append(f'<text x="{140+i*320+125}" y="{base+24+k*18}" '
                     f'text-anchor="middle" font-family="sans-serif" '
                     f'font-size="13">{line}</text>')
parts.append("</svg>")
fig = SCRATCH / "figures"
fig.mkdir(parents=True, exist_ok=True)
(fig / "fig1_alternative_funding_access.svg").write_text(
    "\n".join(parts) + "\n")
print(f"census={len(rows)} self-funded-approx={self_funded_m:.1f}M "
      f"exposed-scenario={exposed_low_m:.1f}-{exposed_high_m:.1f}M")
