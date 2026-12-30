#!/usr/bin/env python3
"""Reproduce every number and the figure in README.md.

Usage (one command, standard library only, no downloads):

    python3 reproduce.py

Reads data/aggregates.csv (published aggregate cells transcribed from
Mo et al. 2024, Tables 3-4; no individual-level data), checks the
totals and the sensitivity arithmetic quoted in the README, prints a
summary table, and regenerates figure.svg.
"""
import csv
import html
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROWS = list(csv.DictReader(open(HERE / "data" / "aggregates.csv", newline="")))


def synthetic(young_pct, old_pct, old_share):
    """Combined >=20 prevalence if adults 70+ are `old_share` of adults >=20."""
    return (1 - old_share) * young_pct + old_share * old_pct


def main():
    total_n = sum(int(r["n"]) for r in ROWS)
    assert total_n == 15498, total_n
    by_cycle = {r["cycle"]: r for r in ROWS}

    print(f"{'Cycle':<12}{'Ages tested':<14}{'n':>7}{'Hearing loss %':>16}")
    for r in ROWS:
        print(f"{r['cycle']:<12}{r['examined_age_band']:<14}"
              f"{int(r['n']):>7,}{float(r['hearing_loss_prevalence_pct']):>16.1f}")
    print(f"Total n = {total_n:,}")

    # Sensitivity bounds quoted in the README (early vs late band cells).
    early = synthetic(15.6, 79.9, 0.12), synthetic(15.6, 79.9, 0.15)
    late = synthetic(14.9, 64.5, 0.12), synthetic(14.9, 64.5, 0.15)
    assert [round(x, 1) for x in early] == [23.3, 25.2], early
    assert [round(x, 1) for x in late] == [20.9, 22.3], late
    print("\nSynthetic age-20+ prevalence (sensitivity, not a census estimate):")
    print(f"  early cells (15.6% ages 20-69, 79.9% ages 70+): "
          f"{early[0]:.1f}% if 70+ is 12% of adults, {early[1]:.1f}% if 15%")
    print(f"  late cells  (14.9% ages 20-69, 64.5% ages 70+): "
          f"{late[0]:.1f}% if 70+ is 12% of adults, {late[1]:.1f}% if 15%")

    # Band-restricted endpoints quoted in the README.
    assert float(by_cycle["1999-2000"]["hearing_loss_prevalence_pct"]) == 15.6
    assert float(by_cycle["2015-2016"]["hearing_loss_prevalence_pct"]) == 14.9
    assert float(by_cycle["2005-2006"]["hearing_loss_prevalence_pct"]) == 79.9
    assert float(by_cycle["2017-2018"]["hearing_loss_prevalence_pct"]) == 64.5
    print("\nAll README numbers check out against data/aggregates.csv.")
    write_figure()
    print("Regenerated figure.svg")


def write_figure():
    """Bar chart: prevalence by cycle, coloured by the age band tested."""
    width, height, base, top = 760, 420, 350, 50
    plot_h = base - top
    slot = (width - 90) / len(ROWS)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img">',
        "<title>Hearing-loss prevalence by NHANES cycle, coloured by age band tested</title>",
        "<desc>Cycles that tested ages 20-69 show about 14-16 percent. "
        "Cycles that tested ages 70 and over show about 65-80 percent. "
        "The jump between cycles is the change in who was tested, "
        "not a change in hearing.</desc>",
        f'<rect width="{width}" height="{height}" fill="white"/>',
        f'<text x="{width/2}" y="28" text-anchor="middle" font-family="sans-serif" '
        f'font-size="16" font-weight="bold">Hearing loss % by cycle — '
        f'the age band tested alternates</text>',
    ]
    for pct in (0, 20, 40, 60, 80, 100):
        y = base - plot_h * pct / 100
        parts.append(f'<line x1="60" y1="{y:.0f}" x2="{width-30}" y2="{y:.0f}" '
                     f'stroke="#dddddd"/>')
        parts.append(f'<text x="52" y="{y+4:.0f}" text-anchor="end" '
                     f'font-family="sans-serif" font-size="12">{pct}%</text>')
    for i, r in enumerate(ROWS):
        pct = float(r["hearing_loss_prevalence_pct"])
        young = r["examined_age_band"] == "20-69"
        colour = "#2b6cb0" if young else "#c53030"
        x = 70 + i * slot
        bar_h = plot_h * pct / 100
        parts.append(f'<rect x="{x:.0f}" y="{base-bar_h:.0f}" width="{slot-14:.0f}" '
                     f'height="{bar_h:.0f}" fill="{colour}"/>')
        parts.append(f'<text x="{x+(slot-14)/2:.0f}" y="{base-bar_h-6:.0f}" '
                     f'text-anchor="middle" font-family="sans-serif" '
                     f'font-size="13" font-weight="bold">{pct:.1f}%</text>')
        parts.append(f'<text x="{x+(slot-14)/2:.0f}" y="{base+18}" '
                     f'text-anchor="middle" font-family="sans-serif" '
                     f'font-size="11">{html.escape(r["cycle"])}</text>')
        parts.append(f'<text x="{x+(slot-14)/2:.0f}" y="{base+34}" '
                     f'text-anchor="middle" font-family="sans-serif" '
                     f'font-size="11" fill="{colour}">ages '
                     f'{html.escape(r["examined_age_band"])}</text>')
    parts.append(f'<rect x="70" y="{height-28}" width="14" height="14" fill="#2b6cb0"/>')
    parts.append(f'<text x="90" y="{height-16}" font-family="sans-serif" '
                 f'font-size="12">Tested ages 20-69</text>')
    parts.append(f'<rect x="250" y="{height-28}" width="14" height="14" fill="#c53030"/>')
    parts.append(f'<text x="270" y="{height-16}" font-family="sans-serif" '
                 f'font-size="12">Tested ages 70+</text>')
    parts.append("</svg>")
    (HERE / "figure.svg").write_text("\n".join(parts) + "\n")


if __name__ == "__main__":
    main()
