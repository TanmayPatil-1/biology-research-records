#!/usr/bin/env python3
"""Figure 1 from results/summary.json (aggregates only).

Usage: python3 code/make_figures.py [summary.json] [output.png]
Defaults: results/summary.json and figures/fig1-multicenter-title-locations.png
relative to the package root (parent of this file's directory).
Every bar is labelled directly with its percent and count/denominator,
so the figure does not rely on colour or a legend alone.
"""
import json
import pathlib
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

PKG = pathlib.Path(__file__).resolve().parent.parent
summary_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else PKG / "results" / "summary.json"
out_path = (
    pathlib.Path(sys.argv[2])
    if len(sys.argv) > 2
    else PKG / "figures" / "fig1-multicenter-title-locations.png"
)

d = json.loads(summary_path.read_text())
broad = d["multi_broad"]["completed2020_2025"]
plain = d["multi_plain_only"]["completed2020_2025"]
hyphen = d["multi_hyphen_only"]["completed2020_2025"]
single = d["single_reverse"]["completed2020_2025"]

# (label, numerator, denominator, colour) — Okabe-Ito palette, direct labels.
rows = [
    ("All multicenter spellings", broad["le1"], broad["n"], "#0072B2"),
    ("Plain spelling only\n(multicenter / multicentre)", plain["le1"], plain["n"], "#56B4E9"),
    ("Hyphen spelling only\n(multi-center / multi-centre)", hyphen["le1"], hyphen["n"], "#009E73"),
    ("No posted results", broad["by_has_results"]["False"]["flagged"],
     broad["by_has_results"]["False"]["n"], "#D55E00"),
    ("Posted results", broad["by_has_results"]["True"]["flagged"],
     broad["by_has_results"]["True"]["n"], "#E69F00"),
    ("Reverse check: “single-center”\ntitle, 2 or more locations",
     single["ge2"], single["n"], "#666666"),
]

labels = [r[0] for r in rows][::-1]
pcts = [100.0 * r[1] / r[2] for r in rows][::-1]
counts = [f"{r[1]:,} / {r[2]:,}  ({100.0 * r[1] / r[2]:.2f}%)" for r in rows][::-1]
colours = [r[3] for r in rows][::-1]

fig, ax = plt.subplots(figsize=(10, 6.2))
bars = ax.barh(labels, pcts, color=colours, height=0.62)
for bar, text in zip(bars, counts):
    ax.text(bar.get_width() + 0.7, bar.get_y() + bar.get_height() / 2,
            text, va="center", ha="left", fontsize=12)
ax.set_xlim(0, 52)
ax.set_xlabel("Percent of trials in the group (%)", fontsize=13)
ax.tick_params(axis="y", labelsize=12)
ax.tick_params(axis="x", labelsize=12)
ax.xaxis.set_major_formatter(lambda x, pos: f"{x:.0f}%")
ax.grid(axis="x", color="#CCCCCC", linewidth=0.7)
ax.set_axisbelow(True)
for spine in ("top", "right"):
    ax.spines[spine].set_visible(False)
ax.set_title(
    "“Multicenter” in the title,\none or fewer locations listed\n"
    "Completed interventional trials, 2020–2025 starts\n(snapshot 2026-12-30)",
    fontsize=15, loc="left", pad=14,
)
fig.text(
    0.01, 0.01,
    "First five bars: share listing 1 or 0 locations. Last bar is the reverse check.\n"
    "Discordance between two record fields; it does not show which field is wrong.",
    fontsize=11,
)
fig.tight_layout(rect=(0, 0.07, 1, 1))
out_path.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(out_path, dpi=200)
print(f"wrote {out_path}")
for label, num, den, _ in rows:
    print(f"{label.splitlines()[0]}: {num}/{den} = {100.0 * num / den:.2f}%")
