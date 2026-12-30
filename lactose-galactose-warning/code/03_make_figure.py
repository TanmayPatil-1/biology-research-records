#!/usr/bin/env python3
"""Figure 1 from results/summary.json (single numbers source).

Horizontal bars with direct n/N + percent labels; no color-only
encoding (every bar is text-labelled); dark text on white for
contrast. Alt text in figures/fig1-alt.txt and the README image alt
must carry every plotted value -- update all three together.
Writes figures/fig1.png next to this package (scratch copy under
reproduce.sh, so the committed snapshot is not overwritten).
"""
import json, os, textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def main():
    with open(os.path.join(ROOT, "results", "summary.json")) as f:
        s = json.load(f)
    rows = s["figure_rows"]  # [{label, n, N}] in display order, top first
    labels = [r["label"] for r in rows][::-1]
    pcts = [100.0 * r["n"] / r["N"] for r in rows][::-1]
    texts = [f"{r['n']:,}/{r['N']:,} ({100.0*r['n']/r['N']:.1f}%)" for r in rows][::-1]
    fig, ax = plt.subplots(figsize=(10, 0.85 * len(rows) + 1.8))
    bars = ax.barh(labels, pcts, color="#1f4e79", height=0.55)
    for bar, t in zip(bars, texts):
        w = bar.get_width()
        inside = w > 72
        ax.text(w - 1.5 if inside else w + 1.5,
                bar.get_y() + bar.get_height() / 2, t, va="center",
                ha="right" if inside else "left", fontsize=10,
                color="#ffffff" if inside else "#111111")
    ax.set_xlim(0, 100)
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xlabel("Percent of label documents (documents, not drugs or patients)")
    ax.set_title("\n".join(textwrap.wrap(s["figure_title"], 58)), fontsize=11, loc="left")
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    fig.tight_layout()
    out = os.path.join(ROOT, "figures", "fig1.png")
    fig.savefig(out, dpi=200)
    print(f"wrote {out}")

if __name__ == "__main__":
    main()
