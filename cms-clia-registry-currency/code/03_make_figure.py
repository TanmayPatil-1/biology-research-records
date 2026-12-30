#!/usr/bin/env python3
"""Figure from results/results.json: expired share by certificate type
(Q3 2026) and >90-day tail across four quarters. Pure stdlib SVG.
Usage: python3 code/03_make_figure.py"""
import json, os

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(PKG, "results", "results.json")) as f:
    data = json.load(f)
qs = data["quarters"]
q3 = qs[-1]
types = ["Compliance", "Registration", "PPM", "Waiver", "Accreditation"]
rows = []
for t in types:
    n = q3["active_by_cert_type"][t]
    e = q3["expired_by_cert_type"].get(t, 0)
    e90 = q3["expired_gt90_by_cert_type"].get(t, 0)
    rows.append((t, n, e, 100 * e / n, e90, 100 * e90 / n))

W, H = 760, 430
maxv = max(r[3] for r in rows) * 1.15
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" role="img" '
         f'aria-label="Bar chart of expired share by CLIA certificate type, Q3 2026. Registry currency as published only; not evidence of illegal testing.">',
         '<title>Active-coded labs past certificate expiration, by certificate type (CMS Q3 2026)</title>',
         '<rect width="100%" height="100%" fill="white"/>',
         '<text x="20" y="28" font-family="sans-serif" font-size="16" font-weight="bold">'
         'Active-coded labs past certificate expiration, by certificate type (CMS Q3 2026)</text>',
         '<text x="20" y="48" font-family="sans-serif" font-size="11" fill="#444">'
         'Registry currency as published only — not evidence of illegal testing or patient harm.</text>']
y = 78
for t, n, e, pct, e90, pct90 in rows:
    w = 430 * pct / maxv
    w90 = 430 * pct90 / maxv
    parts.append(f'<text x="20" y="{y+14}" font-family="sans-serif" font-size="13">{t}</text>')
    parts.append(f'<rect x="150" y="{y}" width="{w:.1f}" height="18" fill="#7aa6c2"/>')
    parts.append(f'<rect x="150" y="{y}" width="{max(w90,1.5):.1f}" height="18" fill="#b03a2e"/>')
    parts.append(f'<text x="{158+w:.1f}" y="{y+14}" font-family="sans-serif" font-size="12">'
                 f'{pct:.2f}% expired ({e:,}/{n:,}); &gt;90d {pct90:.3f}% ({e90:,})</text>')
    y += 34
parts.append(f'<text x="20" y="{y+8}" font-family="sans-serif" font-size="11" fill="#444">'
             'Blue = all expired at 2026-09-30; red overlay = expired &gt;90 days. '
             'Denominator: active-coded labs of that type.</text>')
y += 34
parts.append(f'<text x="20" y="{y}" font-family="sans-serif" font-size="13" font-weight="bold">'
             '&gt;90-day tail by quarter (active-coded denominator)</text>')
y += 22
for q in qs:
    c = q["counts"]
    parts.append(f'<text x="20" y="{y}" font-family="sans-serif" font-size="12">'
                 f'{q["quarter"]}: {c["expired_gt90d"]:,} / {c["active"]:,} '
                 f'({100*c["expired_gt90d"]/c["active"]:.3f}%)</text>')
    y += 20
parts.append("</svg>")
dst = os.path.join(PKG, "figures", "figure.svg")
os.makedirs(os.path.dirname(dst), exist_ok=True)
with open(dst, "w") as f:
    f.write("\n".join(parts))
print("wrote", dst)
for r in rows:
    print(r)
