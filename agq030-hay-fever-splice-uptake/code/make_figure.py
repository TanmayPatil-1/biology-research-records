"""Regenerate Figure 1 (accessible SVG) from results/aggregates.csv.

Standard library only. Series are distinguished by marker shape and
direct labels, not colour alone; the SVG carries <title> and <desc>.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(ROOT / 'results' / 'aggregates.csv')))
W, H = 760, 420
L, R, T, B = 70, 30, 64, 92
pw, ph = W - L - R, H - T - B
ymax = 70.0


def x(i):
    return L + pw * i / (len(rows) - 1)


def y(v):
    return T + ph * (1 - v / ymax)


def pts(key):
    return " ".join(f"{x(i):.1f},{y(float(r[key])):.1f}"
                    for i, r in enumerate(rows))


gates = ["ever hay\nfever only", "all age 1+", "all age 1+", "all age 1+",
         "current asthma\nonly", "current asthma\nonly", "current asthma\nonly",
         "all age 1+*"]
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" role="img" '
         f'aria-labelledby="fig-title fig-desc">',
         '<title id="fig-title">AGQ030 yes share by cycle under two naive '
         'codings — Preliminary, not peer-reviewed</title>',
         '<desc id="fig-desc">Among those asked: 59.29, 15.71, 14.44, '
         '16.80, 32.68, 30.76, 24.50, 17.98 percent. Counting not-asked '
         'as no: 5.99, 15.61, 14.39, 16.75, 3.06, 2.83, 2.16, 17.97 '
         'percent. Cycles 2005-06 to 2021-23. The jumps are changes in '
         'who was asked, not a hay-fever trend.</desc>',
         f'<rect width="{W}" height="{H}" fill="white"/>',
         '<text x="70" y="28" font-family="sans-serif" font-size="16" '
         'font-weight="bold">AGQ030 yes share — the jumps are who was '
         'asked</text>',
         '<text x="70" y="48" font-family="sans-serif" font-size="12">'
         'Preliminary, not peer-reviewed. Age 1+, weighted %.</text>']
for gv in range(0, 71, 10):
    parts.append(f'<line x1="{L}" y1="{y(gv):.1f}" x2="{W-R}" '
                 f'y2="{y(gv):.1f}" stroke="#dddddd"/>')
    parts.append(f'<text x="{L-8}" y="{y(gv)+4:.1f}" text-anchor="end" '
                 f'font-family="sans-serif" font-size="11">{gv}</text>')
parts.append(f'<text x="18" y="{T+ph/2:.0f}" font-family="sans-serif" '
             f'font-size="12" transform="rotate(-90 18 {T+ph/2:.0f})" '
             'text-anchor="middle">Yes (%)</text>')
# gate-change dividers between eras
for i in (0, 3, 6):
    mx = (x(i) + x(i + 1)) / 2
    parts.append(f'<line x1="{mx:.1f}" y1="{T}" x2="{mx:.1f}" y2="{T+ph}" '
                 'stroke="#888888" stroke-dasharray="4 4"/>')
parts.append(f'<polyline fill="none" stroke="#b03030" stroke-width="2.5" '
             f'points="{pts("nonmissing_pct")}"/>')
parts.append(f'<polyline fill="none" stroke="#3060b0" stroke-width="2.5" '
             f'stroke-dasharray="7 4" points="{pts("missing_as_no_pct")}"/>')
for i, r in enumerate(rows):
    v1, v2 = float(r['nonmissing_pct']), float(r['missing_as_no_pct'])
    parts.append(f'<circle cx="{x(i):.1f}" cy="{y(v1):.1f}" r="4.5" '
                 'fill="#b03030"/>')
    parts.append(f'<rect x="{x(i)-4:.1f}" y="{y(v2)-4:.1f}" width="8" '
                 'height="8" fill="#3060b0"/>')
    parts.append(f'<text x="{x(i):.1f}" y="{y(v1)-10:.1f}" '
                 'text-anchor="middle" font-family="sans-serif" '
                 f'font-size="11">{v1:.1f}</text>')
    parts.append(f'<text x="{x(i):.1f}" y="{T+ph+18}" text-anchor="middle" '
                 f'font-family="sans-serif" font-size="11">{r["cycle"]}</text>')
    for j, line in enumerate(gates[i].split("\n")):
        parts.append(f'<text x="{x(i):.1f}" y="{T+ph+34+j*13}" '
                     'text-anchor="middle" font-family="sans-serif" '
                     f'font-size="10" fill="#444444">{line}</text>')
parts.append('<circle cx="470" cy="40" r="4.5" fill="#b03030"/>'
             '<text x="482" y="44" font-family="sans-serif" font-size="12">'
             'among those asked</text>')
parts.append('<rect x="466" y="54" width="8" height="8" fill="#3060b0"/>'
             '<text x="482" y="62" font-family="sans-serif" font-size="12">'
             'not-asked counted as no</text>')
parts.append(f'<text x="{L}" y="{H-8}" font-family="sans-serif" '
             'font-size="11">*2021-23 wording: told hay fever / seasonal '
             'allergies. Dashed lines = gate changes.</text>')
parts.append('</svg>')
out = ROOT / 'figures' / 'fig1_agq030-hay-fever-splice-uptake.svg'
out.write_text("\n".join(parts) + "\n")
print(f'wrote {out}')
