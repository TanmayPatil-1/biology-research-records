"""Render the paired inclusion-rule contrasts in results/selection.csv."""
from pathlib import Path
from html import escape
import csv

BASE = Path(__file__).resolve().parent
with (BASE / "results/selection.csv").open() as stream:
    cells = {int(r["start"]): r for r in csv.DictReader(stream)}
out = ['<svg xmlns="http://www.w3.org/2000/svg" width="930" height="592" viewBox="0 0 930 592" role="img" aria-labelledby="title desc">',
       '<title id="title">Hearing loss prevalence with four versus seven valid frequencies in both ears</title>',
       '<desc id="desc">The difference is 6.29 percentage points in 2017–18 among adults aged 70 or older. Every other cycle differs by less than 1.2 percentage points. Lines give paired approximate design-based 95% intervals.</desc>',
       '<rect width="930" height="592" fill="#ffffff"/>']
ink = "#172d41"
sub = "#485d72"
teal = "#00675e"


def text(x,y,s,size=15,color=ink,bold=False,anchor="start"):
    out.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" '
               f'font-weight="{700 if bold else 400}" fill="{color}" text-anchor="{anchor}">{escape(s)}</text>')


def line(x,y,z,w,color,width):
    out.append(f'<line x1="{x}" y1="{y}" x2="{z}" y2="{w}" stroke="{color}" stroke-width="{width}"/>')


def coord(x):
    return 334 + 41*x


text(25,37,"What changes when only the four outcome frequencies are required?",22,ink,True)
text(25,66,"Change in weighted hearing-loss prevalence, in percentage points. Lines show paired 95% intervals.",15,sub)
text(25,98,"NHANES cycle",14,sub,True)
text(167,98,"Added, n",14,sub,True)
text(790,98,"Change [95% CI]",14,sub,True,"middle")
out.append('<rect x="16" y="434" width="898" height="39" fill="#e7f6f1"/>')
for axis in [0,2,4,6,8]:
    x = coord(axis)
    line(x,114,x,476,"#8395a2" if axis==0 else "#dce2e6",1.5 if axis==0 else 1)
    text(x,498,str(axis),14,sub,False,"middle")
for band,top,years in [("Ages 20–69",116,[1999,2001,2003,2011,2015]),("Ages 70+",336,[2005,2009,2017])]:
    text(25,top+15,band,15,teal,True)
    for row,year in enumerate(years):
        cell = cells[year]
        effect,lo,hi = [float(cell[k]) for k in ["delta_pp", "low", "high"]]
        ypos = top + 45 + 36*row
        bold = year == 2017
        text(25,ypos+5,f"{year}–{year+1}",15,ink,bold)
        text(214,ypos+5,cell["added"],15,ink,bold,"end")
        line(coord(lo),ypos,coord(hi),ypos,teal,3)
        out.append(f'<circle cx="{coord(effect)}" cy="{ypos}" r="5" fill="{teal}"/>')
        text(790,ypos+5,f"{effect:+.2f} [{lo:.2f}, {hi:.2f}]",15,ink,bold,"middle")
line(25,516,905,516,"#dce2e6",1)
text(25,540,"Both rules use the same better-ear average at 0.5, 1, 2 and 4 kHz, with hearing loss defined as ≥20 dB.",14,sub)
text(25,563,"The seven-frequency rule also requires valid 3, 6 and 8 kHz values. No thresholds were imputed.",14,sub)
text(25,583,"Public NHANES data, AI-assisted reanalysis of Mo et al. (2024), exploratory and unreviewed.",12,sub)
out.append("</svg>")
(BASE / "selection.svg").write_text("\n".join(out)+"\n",encoding="utf8")
