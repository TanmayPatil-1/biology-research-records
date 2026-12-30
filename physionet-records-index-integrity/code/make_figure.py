#!/usr/bin/env python3
"""Regenerate figures/fig1-defects-by-class.svg from results/figure-data.csv.
Standard library only. Numbers are read from the CSV, never hard-coded
except for labels/qualifiers, which must match the README."""
import csv, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(ROOT / "results/figure-data.csv")))
vals = {r["class"]: (int(r["count"]), int(r["projects"])) for r in rows}
dup, dup_p = vals["duplicate_extra_entries"]
hard, hard_p = vals["hard_unresolved_entries"]
soft, soft_p = vals["prefix_soft_entries"]
scale = 510.0 / dup
def bar(y, label, sub, value):
    w = value * scale
    return (f'<text x="318" y="{y+18}" text-anchor="end" font-size="17">{label}</text>'
            f'<text x="318" y="{y+40}" text-anchor="end" font-size="14" fill="#444">{sub}</text>\n'
            f'<rect x="330" y="{y}" width="{w:.1f}" height="42" fill="#2456a6" stroke="#111" stroke-width="1"/>\n'
            f'<text x="{340+w:.1f}" y="{y+28}" font-size="18" font-weight="bold">{value:,}</text>')
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="430" viewBox="0 0 900 430" role="img" aria-labelledby="title desc">
<title id="title">PhysioNet RECORDS index defects by class, 149 projects, 339,086 entries</title>
<desc id="desc">Bar chart. Duplicate extra entries: {dup:,} in {dup_p} projects. Hard unresolved entries: {hard:,} in {hard_p} projects, excluding the separately credited PTB-XL fused line. Prefix-soft entries: {soft:,} in {soft_p} project, counted separately. Index defects do not mean the underlying recordings are invalid.</desc>
<rect width="900" height="430" fill="white"/>
<text x="30" y="38" font-size="21" font-weight="bold">RECORDS index defects by class</text>
<text x="30" y="64" font-size="15" fill="#333">149 open latest-version projects with RECORDS; 339,086 entries. Index defect is not data invalidity.</text>
{bar(110, "Duplicate extra entries", f"({dup_p} projects)", dup)}
{bar(195, "Hard unresolved entries", f"({hard_p} projects, excl. PTB-XL credited line)", hard)}
{bar(280, "Prefix-soft entries", f"({soft_p} project, counted separately)", soft)}
<line x1="330" y1="95" x2="330" y2="365" stroke="#111"/>
<text x="30" y="405" font-size="14" fill="#333">Preliminary, 2026-12-30. Do not crop these qualifiers. Full data: results/figure-data.csv</text>
</svg>
"""
out = ROOT / "figures/fig1-defects-by-class.svg"
out.write_text(svg)
print(f"wrote {out}")
