#!/usr/bin/env python3
"""Offline figure from bundled aggregates: deaths retained by an inner
join of details to locations, by sampled year (2006 excluded: its
locations file is contaminated; see README). Stdlib only."""
import csv
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(ROOT / "results" / "by_year.csv")))
rows = [r for r in rows if r["year"] != "2006"]
data = [(r["year"], 100 * float(r["deaths_retained_distinct_share"]))
        for r in rows]
assert abs(dict(data)["2024"] - 9.64) < 0.05, data
assert abs(dict(data)["2005"] - 100.0) < 0.05

W, H, L, B, T = 760, 380, 56, 64, 36
pw, ph = W - L - 16, H - B - T
bw = pw / len(data)
parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
    f'viewBox="0 0 {W} {H}" role="img" aria-labelledby="figtitle figdesc">',
    '<title id="figtitle">Deaths retained after joining NOAA Storm Events '
    'details to locations, by sampled year</title>',
    '<desc id="figdesc">Bar chart. In 1996, 2000 and 2005, 100 percent of '
    'deaths are retained. From 2007 onward retention falls to between '
    '6.8 percent (2023) and 47.3 percent (2015); 2024 retains 9.6 '
    'percent. 2006 is excluded because its locations file is '
    'contaminated. Full data in results/by_year.csv.</desc>',
    '<rect width="100%" height="100%" fill="white"/>',
    f'<text x="{L}" y="20" font-family="sans-serif" font-size="15" '
    'font-weight="bold">Deaths retained by inner join to locations (%)</text>',
]
for pct in (0, 25, 50, 75, 100):
    y = T + ph * (1 - pct / 100)
    parts.append(f'<line x1="{L}" y1="{y:.1f}" x2="{L + pw}" y2="{y:.1f}" '
                 'stroke="#cccccc"/>')
    parts.append(f'<text x="{L - 6}" y="{y + 4:.1f}" text-anchor="end" '
                 f'font-family="sans-serif" font-size="11">{pct}</text>')
for i, (year, pct) in enumerate(data):
    x = L + i * bw + 3
    h = ph * pct / 100
    y = T + ph - h
    fill = "#4c78a8" if int(year) < 2007 else "#e4572e"
    parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw - 6:.1f}" '
                 f'height="{h:.1f}" fill="{fill}"/>')
    parts.append(f'<text x="{x + (bw - 6) / 2:.1f}" y="{y - 4:.1f}" '
                 'text-anchor="middle" font-family="sans-serif" '
                 f'font-size="10">{pct:.0f}</text>')
    parts.append(f'<text x="{x + (bw - 6) / 2:.1f}" y="{T + ph + 16}" '
                 'text-anchor="middle" font-family="sans-serif" '
                 f'font-size="11">{year}</text>')
parts.append(f'<text x="{L}" y="{H - 8}" font-family="sans-serif" '
             'font-size="11">Blue: 1996-2005 (100%). Orange: 2007 onward. '
             '2006 excluded (contaminated locations file).</text>')
parts.append("</svg>")
out = ROOT / "figures" / "fig1-deaths-retained.svg"
out.write_text("\n".join(parts) + "\n")
print("FIGURE_OK", out.name, len(data), "years")
