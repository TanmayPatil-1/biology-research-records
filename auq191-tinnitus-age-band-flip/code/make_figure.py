#!/usr/bin/env python3
"""Stdlib-only accessible SVG: tinnitus % by who was asked. Data = results/aggregates.csv values, hard-coded with source note."""
import pathlib
bars=[("2011-12\nage 20-69",16.55,"#1f6f8b"),("2015-16\nage 20-69",15.95,"#1f6f8b"),
("2017-18\nage 16-19",8.26,"#b5651d"),("2017-18\nage 70+",23.06,"#7a1f3d"),
("2015-18 pooled\n'≥20' splice",16.93,"#555555")]
W,H,base,top=760,440,360,60; bw,gap=104,32; x0=70; scale=(base-top)/28
alt=("Preliminary bar chart, not peer-reviewed. Tinnitus (AUQ191) percent among respondents, by NHANES cycle and age band actually asked: "
"16.55 percent in 2011-12 age 20-69, 15.95 percent in 2015-16 age 20-69, 8.26 percent in 2017-18 age 16-19, 23.06 percent in 2017-18 age 70 and older, "
"and 16.93 percent for the naive pooled 2015-18 age 20-and-older splice (20-69 from 2015-16 plus 70+ from 2017-18). "
"Nobody age 20-69 was asked in 2017-18, so comparing 15.95 to 23.06 percent (+7.11 percentage points) is a splice artifact, not a trend. "
"The pooled level is barely biased by cancellation; trends and age subgroups are the broken quantities.")
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">',
f'<title id="t">NHANES tinnitus (AUQ191) by age band actually asked — Preliminary</title><desc id="d">{alt}</desc>',
f'<rect width="{W}" height="{H}" fill="white"/>',
f'<text x="{W//2}" y="28" text-anchor="middle" font-family="sans-serif" font-size="17" font-weight="bold" fill="#111">Tinnitus % depends on who was asked (AUQ191)</text>',
f'<text x="{W//2}" y="48" text-anchor="middle" font-family="sans-serif" font-size="12" fill="#333">Preliminary, not peer-reviewed · nobody age 20–69 asked in 2017–18</text>']
for gv in (0,10,20):
    y=base-gv*scale; s.append(f'<line x1="{x0-10}" y1="{y:.0f}" x2="{W-30}" y2="{y:.0f}" stroke="#ccc"/><text x="{x0-16}" y="{y+4:.0f}" text-anchor="end" font-family="sans-serif" font-size="12" fill="#333">{gv}%</text>')
for i,(lab,v,c) in enumerate(bars):
    x=x0+i*(bw+gap); h=v*scale; y=base-h
    s.append(f'<rect x="{x}" y="{y:.0f}" width="{bw}" height="{h:.0f}" fill="{c}"/>')
    s.append(f'<text x="{x+bw//2}" y="{y-8:.0f}" text-anchor="middle" font-family="sans-serif" font-size="14" font-weight="bold" fill="#111">{v:.2f}%</text>')
    for j,line in enumerate(lab.split("\n")):
        s.append(f'<text x="{x+bw//2}" y="{base+20+j*16}" text-anchor="middle" font-family="sans-serif" font-size="12" fill="#111">{line}</text>')
s.append(f'<line x1="{x0-10}" y1="{base}" x2="{W-30}" y2="{base}" stroke="#111"/></svg>')
out=pathlib.Path(__file__).resolve().parent.parent/"figures"
(out/"fig1_auq191-tinnitus-age-band-flip.svg").write_text("\n".join(s)+"\n")
(out/"fig1_alt-text.txt").write_text(alt+"\n")
print("figure written")
