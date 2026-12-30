#!/usr/bin/env python3
"""Regenerate Figure 1 (accessible SVG) + alt text from results/aggregates.csv.
No number exists only in the figure. Standard library only."""
import csv, html, pathlib
root = pathlib.Path(__file__).parent.parent
agg = {r["measure"]: float(r["share_percent"])
       for r in csv.DictReader(open(root / "results/aggregates.csv"))
       if r["share_percent"]}
rows = [("Observed CA cohort (165/903 young cancer patients)",
         agg["mandate_eligible_ca_cohort"], "observed"),
        ("Modeled mandate state, nonelderly, no Medicaid",
         agg["modeled_mandate_state_indiv_group_no_medicaid"], "model"),
        ("Modeled Medicaid-inclusive mandate state",
         agg["modeled_medicaid_inclusive"], "model"),
        ("Modeled national, young cancer patients",
         agg["modeled_national_young_cancer_patients"], "model approx")]
alt = ("Preliminary bar chart, not peer-reviewed. Mandate-eligible share on four "
       "different denominators, each labelled with its denominator so they are not "
       "read as one series. Observed California cohort: 165 of 903 young cancer "
       "patients, 18.3 percent. Modeled nonelderly eligibility in a typical "
       "individual-plus-group mandate state without Medicaid: 27.0 percent. "
       "Modeled eligibility in a Medicaid-inclusive mandate state: 48.7 percent. "
       "Modeled national eligibility among young cancer patients: about 14 percent. "
       "A dashed reference line at 80 percent marks the pre-stated kill threshold; "
       "no denominator reaches it. Eligibility is not coverage: voluntary "
       "self-insured coverage is unmeasured.")
W, H, left, plotw, top, bh, gap = 920, 460, 430, 380, 70, 52, 28
bars = ""
for i, (label, v, kind) in enumerate(rows):
    y = top + i * (bh + gap); w = plotw * v / 100
    fill = "#0b5394" if kind == "observed" else "#5b7c99"
    bars += f'<text x="{left-12}" y="{y+22}" text-anchor="end" font-size="15" fill="#111">{html.escape(label)}</text>'
    bars += f'<rect x="{left}" y="{y}" width="{w:.1f}" height="{bh}" fill="{fill}" stroke="#111" stroke-width="1"/>'
    bars += f'<text x="{left+w+10:.1f}" y="{y+33}" font-size="17" font-weight="bold" fill="#111">{"about " if "approx" in kind else ""}{v:.1f}%</text>'
killx = left + plotw * 0.8
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="figtitle figdesc">
<title id="figtitle">Fertility-preservation mandate eligibility on four denominators (Preliminary)</title>
<desc id="figdesc">{html.escape(alt)}</desc>
<rect width="100%" height="100%" fill="#ffffff"/>
<text x="24" y="34" font-size="19" font-weight="bold" fill="#111">Mandate-eligible share — Preliminary, not peer-reviewed</text>
<text x="24" y="56" font-size="14" fill="#333">Each bar has a different denominator (labelled). Eligibility is not coverage.</text>
{bars}
<line x1="{killx:.1f}" y1="{top-8}" x2="{killx:.1f}" y2="{top+4*bh+3*gap+8}" stroke="#b00020" stroke-width="2" stroke-dasharray="7 5"/>
<text x="{killx:.1f}" y="{top+4*bh+3*gap+32}" text-anchor="middle" font-size="14" fill="#b00020">80% kill threshold (none reaches it)</text>
<line x1="{left}" y1="{top+4*bh+3*gap+8}" x2="{left+plotw}" y2="{top+4*bh+3*gap+8}" stroke="#111"/>
<text x="{left}" y="{H-12}" font-size="13" fill="#333">Dark bar = observed cohort. Lighter bars = model outputs. Values also in README tables.</text>
</svg>
'''
(root / "figures/fig1_fertility-preservation-mandate-reach.svg").write_text(svg)
(root / "figures/fig1_alt-text.txt").write_text(alt + "\n")
print("FIGURE_OK figures/fig1_fertility-preservation-mandate-reach.svg")
