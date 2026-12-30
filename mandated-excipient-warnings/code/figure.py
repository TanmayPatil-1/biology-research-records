#!/usr/bin/env python3
"""Regenerate figures/warning-presence.svg from snapshot headline values."""
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "figures" / "warning-presence.svg"
arms = [("Tartrazine", 89, 110), ("Sulfite", 240, 258)]
W, H, x0, x1 = 640, 300, 150, 560
rows = []
for i, (name, n, d) in enumerate(arms):
    pct = 100 * n / d
    y = 80 + i * 90
    w = (x1 - x0) * pct / 100
    rows.append(f'<text x="140" y="{y+24}" text-anchor="end" font-size="16">{name}</text>'
                f'<rect x="{x0}" y="{y}" width="{w:.1f}" height="36" fill="#38618c"/>'
                f'<text x="{x0+w+8:.1f}" y="{y+24}" font-size="16">{pct:.1f}% ({n}/{d})</text>')
axis = "".join(f'<line x1="{x0+(x1-x0)*p/100:.0f}" y1="60" x2="{x0+(x1-x0)*p/100:.0f}" y2="240" stroke="#ccc"/>'
               f'<text x="{x0+(x1-x0)*p/100:.0f}" y="262" text-anchor="middle" font-size="13">{p}%</text>'
               for p in (0, 25, 50, 75, 100))
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Mandated-warning presence: tartrazine 80.9 percent (89 of 110 documents), sulfite 93.0 percent (240 of 258 documents). Documents, not drugs.">
<title>Mandated excipient warning presence</title>
<desc>Bar chart. Tartrazine warning present in 89 of 110 composition-captured original-packager label documents (80.9%); sulfite in 240 of 258 (93.0%). Snapshot 2026-12-29. Documents, not drugs; SPL absence is not proof of regulatory error.</desc>
<rect width="100%" height="100%" fill="white"/>
<text x="320" y="32" text-anchor="middle" font-size="18" font-weight="bold">Mandated warning present in label documents</text>
{axis}
{''.join(rows)}
<text x="320" y="290" text-anchor="middle" font-size="13">Composition-captured original-packager documents, snapshot 2026-12-29</text>
</svg>
'''
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(svg)
print("wrote", OUT)
