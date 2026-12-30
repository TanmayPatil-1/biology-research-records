#!/usr/bin/env python3
"""Figure 1 SVG from results/aggregates.csv. Stdlib only, colourblind-safe palette + labels."""
import csv, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
agg = {}
with open(os.path.join(ROOT, "results/aggregates.csv")) as f:
    for r in csv.DictReader(f):
        agg[(r["section"], r["cycle"], r["measure"])] = float(r["estimate_pct"]) if r["estimate_pct"] else float("nan")
series = [
    ("Naive code 1 (one map)", agg[("pop_crude","F","naive_RA_earlymap_code1")], agg[("pop_crude","G","naive_RA_earlymap_code1")]),
    ("Harmonised RA (by label)", agg[("pop_crude","F","harmonised_RA")], agg[("pop_crude","G","harmonised_RA")]),
    ("Harmonised OA, age-adj.", agg[("pop_ageadj3","F","harmonised_OA")], agg[("pop_ageadj3","G","harmonised_OA")]),
    ("Don't know, age-adj.", agg[("pop_ageadj3","F","harmonised_DK")], agg[("pop_ageadj3","G","harmonised_DK")]),
]
W,H,base,scale = 640,400,340,22
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img">',
 '<rect width="100%" height="100%" fill="white"/>',
 '<text x="20" y="28" font-family="sans-serif" font-size="16">Arthritis type: 2011 code swap (Preliminary, not peer-reviewed)</text>',
 '<text x="20" y="48" font-family="sans-serif" font-size="12">Adult-population share %: light = 2009-10, dark = 2011-12</text>']
for i,(label,a,b) in enumerate(series):
    x = 40 + i*150
    for j,(v,col) in enumerate([(a,"#7fb3d5"),(b,"#1a5276")]):
        h = v*scale
        out.append(f'<rect x="{x+j*52}" y="{base-h:.1f}" width="48" height="{h:.1f}" fill="{col}"/>')
        out.append(f'<text x="{x+j*52}" y="{base-h-6:.1f}" font-family="sans-serif" font-size="12">{v:.2f}</text>')
    out.append(f'<text x="{x}" y="{base+20}" font-family="sans-serif" font-size="11">{label}</text>')
out.append(f'<line x1="20" y1="{base}" x2="{W-20}" y2="{base}" stroke="black"/></svg>')
open(os.path.join(ROOT,"figures/fig1_arthritis-type-code-swap.svg"),"w").write("\n".join(out)+"\n")
print("FIGURE_OK")
