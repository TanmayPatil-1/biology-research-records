#!/usr/bin/env python3
"""Regenerate figures/fig1.svg from results/aggregates.csv (stdlib only).

Grouped bars: share of correct answers at each option position (A-D)
for the MedQA USMLE 4-option test split and for all splits pooled,
against the 25% uniform-guessing line. Values are read from
results/aggregates.csv; no question text is involved.
One command:  python3 code/make_figure.py
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def load():
    test = None
    counts = {l: 0 for l in "ABCD"}
    with open(os.path.join(ROOT, "results", "aggregates.csv"), newline="") as f:
        for row in csv.DictReader(f):
            if row["source"] == "bigbio_en4" and row["split"] in ("train", "validation", "test"):
                for l in "ABCD":
                    counts[l] += int(row[f"count_{l}"])
                if row["split"] == "test":
                    test = [float(row[f"share_{l}_pct"]) for l in "ABCD"]
    n = sum(counts.values())
    pooled = [100.0 * counts[l] / n for l in "ABCD"] if n else None
    assert test and pooled, "expected rows missing from CSVs"
    return test, pooled


def main():
    test, pooled = load()
    # Canvas / plot geometry (viewBox units; scales to any screen width)
    W, H = 720, 460
    x0, x1, y0, y1 = 70, 700, 70, 380  # plot area; y0 top, y1 bottom
    ymax = 32.0  # percent

    def y(v):
        return y1 - (v / ymax) * (y1 - y0)

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
        f'role="img" aria-labelledby="fig-title fig-desc">',
        '<title id="fig-title">MedQA USMLE 4-option answer-key shares by '
        "option position</title>",
        '<desc id="fig-desc">Grouped bar chart. Test split (1,273 questions): '
        "A 27.7 percent, B 24.3, C 27.2, D 20.8. All splits pooled "
        "(12,723 questions): A 25.7, B 25.8, C 25.6, D 23.0. A dashed line "
        "marks 25 percent, the share expected if correct answers were "
        "spread evenly. D is below the line in both series.</desc>",
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        '<text x="70" y="34" font-family="sans-serif" font-size="19" '
        'font-weight="bold" fill="#111111">Correct answers by option '
        "position (MedQA USMLE, 4 options)</text>",
        '<text x="70" y="56" font-family="sans-serif" font-size="13" '
        'fill="#333333">Share of questions whose correct answer sits at '
        "each position. Dashed line = 25% (even spread).</text>",
    ]
    # Gridlines + y-axis labels every 5%
    for v in range(0, 31, 5):
        parts.append(
            f'<line x1="{x0}" y1="{y(v):.1f}" x2="{x1}" y2="{y(v):.1f}" '
            'stroke="#dddddd" stroke-width="1"/>'
            f'<text x="{x0 - 8}" y="{y(v) + 4:.1f}" text-anchor="end" '
            f'font-family="sans-serif" font-size="12" fill="#333333">{v}%</text>'
        )
    # Uniform line at 25%
    parts.append(
        f'<line x1="{x0}" y1="{y(25):.1f}" x2="{x1}" y2="{y(25):.1f}" '
        'stroke="#111111" stroke-width="1.6" stroke-dasharray="7 5"/>'
        f'<text x="{x1}" y="{y(25) - 7:.1f}" text-anchor="end" '
        'font-family="sans-serif" font-size="12" fill="#111111">'
        "25% even spread</text>"
    )
    # Bars: two per position, value-labelled (not colour-only encoding)
    group_w = (x1 - x0) / 4
    bar_w = 52
    series = [("Test split (n = 1,273)", test, "#1f5fa8"),
              ("All splits pooled (n = 12,723)", pooled, "#c46a1b")]
    for i, letter in enumerate("ABCD"):
        cx = x0 + group_w * i + group_w / 2
        for j, (_name, vals, colour) in enumerate(series):
            bx = cx - bar_w - 4 + j * (bar_w + 8)
            v = vals[i]
            parts.append(
                f'<rect x="{bx:.1f}" y="{y(v):.1f}" width="{bar_w}" '
                f'height="{y1 - y(v):.1f}" fill="{colour}"/>'
                f'<text x="{bx + bar_w / 2:.1f}" y="{y(v) - 6:.1f}" '
                'text-anchor="middle" font-family="sans-serif" '
                f'font-size="13" font-weight="bold" fill="#111111">'
                f"{v:.1f}%</text>"
            )
        parts.append(
            f'<text x="{cx:.1f}" y="{y1 + 24}" text-anchor="middle" '
            'font-family="sans-serif" font-size="16" font-weight="bold" '
            f'fill="#111111">{letter}</text>'
        )
    # Legend with text labels
    lx = x0
    for name, _vals, colour in series:
        parts.append(
            f'<rect x="{lx}" y="{H - 34}" width="18" height="18" '
            f'fill="{colour}"/>'
            f'<text x="{lx + 26}" y="{H - 20}" font-family="sans-serif" '
            f'font-size="13" fill="#111111">{name}</text>'
        )
        lx += 330
    parts.append("</svg>")
    out = os.path.join(ROOT, "figures", "fig1.svg")
    with open(out, "w") as f:
        f.write("\n".join(parts) + "\n")
    print("wrote", out, "test=", test, "pooled=", pooled)


if __name__ == "__main__":
    main()
