#!/usr/bin/env python3
"""Offline figure from bundled aggregates (stdlib only, no network).
Reads results/day_of_month_pooled.csv, writes figures/fig1-day-of-month.svg.
"""
import csv, os
ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))
rows = list(csv.DictReader(open(os.path.join(ROOT, "results/day_of_month_pooled.csv"))))
assert len(rows) == 31 and abs(float(rows[0]["share_pct"]) - 5.587) < 0.01
W, H, L, B, T = 720, 440, 70, 60, 30
pw, ph = W - L - 30, H - B - T
ymax = 6.0
bw = pw / 31
bars = []
for r in rows:
    d, v = int(r["day_of_month"]), float(r["share_pct"])
    x, h = L + (d - 1) * bw + 1, ph * v / ymax
    fill = "#b91c1c" if d == 1 else "#2563eb"
    bars.append(f'<rect x="{x:.1f}" y="{T+ph-h:.1f}" width="{bw-2:.1f}" height="{h:.1f}" fill="{fill}"/>')
    if d in (1, 15, 31):
        bars.append(f'<text x="{x:.1f}" y="{T+ph+18}" font-family="sans-serif" font-size="12">{d}</text>')
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="fig-title fig-desc">
<title id="fig-title">Share of dated MAUDE reports by day of month of event date, 2015-2025 pooled</title>
<desc id="fig-desc">Day 1 holds 5.59 percent of dated reports, about 1.75 times the median day; most other days are near 3.2 percent, day 15 is 3.56 percent, and day 31 is 1.73 percent. Data in results/day_of_month_pooled.csv.</desc>
<rect width="{W}" height="{H}" fill="white"/>
<line x1="{L}" y1="{T}" x2="{L}" y2="{T+ph}" stroke="#333"/>
<line x1="{L}" y1="{T+ph}" x2="{L+pw}" y2="{T+ph}" stroke="#333"/>
{chr(10).join(bars)}
<text x="{L+2:.1f}" y="{T+ph-ph*5.587/ymax-8:.1f}" font-family="sans-serif" font-size="14" fill="#b91c1c">day 1: 5.59%</text>
<text x="{L+pw/2-90}" y="{H-15}" font-family="sans-serif" font-size="14">day of month of date_of_event</text>
<text x="18" y="{T+ph/2}" font-family="sans-serif" font-size="14" transform="rotate(-90 18 {T+ph/2})">share of dated reports (%)</text>
<text x="{L-34}" y="{T+12}" font-family="sans-serif" font-size="12">6%</text>
</svg>
"""
os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
open(os.path.join(ROOT, "figures/fig1-day-of-month.svg"), "w").write(svg)
print("FIGURE_OK figures/fig1-day-of-month.svg")
