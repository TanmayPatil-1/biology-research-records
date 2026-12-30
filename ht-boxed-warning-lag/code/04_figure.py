#!/usr/bin/env python3
"""SVG bar figure from results/key_numbers.csv (stdlib only)."""
import csv, os
HERE=os.path.dirname(os.path.abspath(__file__)); PKG=os.path.dirname(HERE)
rows=list(csv.DictReader(open(os.path.join(PKG,"results","key_numbers.csv"))))
pick=["All labels in frame","Vaginal","Oral","Transdermal","Original-packager",
      "Repackager","Original oral + application","Original transdermal/topical",
      "Era >=2026-02-12 original","Era >=2026-02-12 repackager","Broader frame all"]
sel=[r for r in rows if r["subset"] in pick]
sel.sort(key=lambda r: pick.index(r["subset"]))
W,H,L,R=760,60+34*len(sel),300,90
out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Bar chart: share of menopausal hormone-therapy labels still carrying probable dementia in the boxed warning, by subset. Lag is not noncompliance.">',
     '<title>Share of labels still carrying "probable dementia" in the boxed warning</title>',
     f'<rect width="{W}" height="{H}" fill="white"/>',
     '<text x="10" y="24" font-family="sans-serif" font-size="15">Share of labels still carrying "probable dementia" in the boxed warning</text>',
     '<text x="10" y="42" font-family="sans-serif" font-size="11" fill="#555">openFDA label census, snapshot retrieved 2026-12-30. Lag is not noncompliance; not clinical guidance.</text>']
for i,r in enumerate(sel):
    y=58+i*34; pct=float(r["pct_old"]); bw=(W-L-R)*pct/100
    out.append(f'<text x="{L-8}" y="{y+15}" text-anchor="end" font-family="sans-serif" font-size="12">{r["subset"]}</text>')
    out.append(f'<rect x="{L}" y="{y}" width="{bw:.0f}" height="20" fill="#3366aa"/>')
    out.append(f'<text x="{L+bw+6:.0f}" y="{y+15}" font-family="sans-serif" font-size="12">{r["old_box"]}/{r["n"]} = {pct:.1f}%</text>')
out.append("</svg>")
dst=os.path.join(PKG,"figures","old_box_share.svg"); os.makedirs(os.path.dirname(dst),exist_ok=True)
open(dst,"w").write("\n".join(out)); print("wrote",dst)
