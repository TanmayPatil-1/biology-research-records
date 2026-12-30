#!/usr/bin/env python3
"""Figure 1 for the PLLR retired "Pregnancy Category" phrase record.

Reads only committed result files (results/api_counts.json,
results/summary.json, results/table_dedupe_levels.csv) and writes
figures/fig1_funnel_and_dedupe_shares.png. No network access.

Panel A: how the count narrows from a raw text search to the headline
492 unique generic names (the last step changes the unit from labels
to generic names, and is labelled as such).
Panel B: the same finding counted five ways, each bar labelled with
its numerator, denominator, and percentage.
"""
import csv
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
FIGURES = ROOT / "figures"

# Colourblind-safe palette (Okabe-Ito inspired); meaning is also carried
# by direct text labels, never by colour alone.
GREY = "#8c8c8c"
BLUE = "#0072B2"
ORANGE = "#D55E00"
INK = "#1a1a1a"


def main() -> None:
    api = json.loads((RESULTS / "api_counts.json").read_text())
    summary = json.loads((RESULTS / "summary.json").read_text())
    with (RESULTS / "table_dedupe_levels.csv").open(newline="") as fh:
        dedupe = {row["level"]: row for row in csv.DictReader(fh)}

    conc = summary["concordance_numerator_labels"]
    funnel = [
        ("Labels containing\n\u201cPregnancy Category\u201d anywhere",
         api["label_rx_phrase_anywhere"],
         f"of {api['label_rx_total']:,} prescription labels"),
        ("Phrase in the pregnancy section\nand revised in 2024 or later",
         conc["labels_total"], "labels"),
        ("Not a repackager relabel",
         conc["without_marker"],
         f"{summary['doc_level_eff24']['rate_pct']:.1f}% of "
         f"{summary['doc_level_eff24']['nonrepack_marker_labels_eff24']:,}"
         " non-repackager labels revised 2024+"),
        ("Matched to a product listed\nas marketed (original packager)",
         conc["matched_to_marketed_origpack_product"], "labels"),
        ("Unique generic drug names\n(headline count; unit changes)",
         summary["numerator_eff24_section_phrase"]["unique_generics"],
         f"of {summary['denominator']['unique_generics']:,} generic names"),
    ]

    levels = [
        ("products_product_ndc", "Products"),
        ("generic_labeler_pairs", "Generic name \u00d7 company (labeler)"),
        ("unique_generics", "Generic names (headline)"),
        ("unique_ingredient_sets", "Active-ingredient sets"),
        ("labelers", "Companies (labelers)"),
    ]
    shares = []
    for key, label in levels:
        row = dedupe[key]
        shares.append((label, int(row["numerator_eff24"]),
                       int(row["denominator_all_marketed_nonrep"]),
                       float(row["floor_share_pct"])))

    plt.rcParams.update({"font.size": 11, "text.color": INK,
                         "axes.edgecolor": INK, "axes.labelcolor": INK,
                         "xtick.color": INK, "ytick.color": INK})
    fig, (ax_a, ax_b) = plt.subplots(1, 2, figsize=(14.5, 5.6),
                                     gridspec_kw={"width_ratios": [1.15, 1]})

    # --- Panel A: narrowing funnel (horizontal bars, top = widest) ---
    labels = [s[0] for s in funnel][::-1]
    counts = [s[1] for s in funnel][::-1]
    notes = [s[2] for s in funnel][::-1]
    colours = [ORANGE] + [BLUE] * 3 + [GREY]
    bars = ax_a.barh(labels, counts, color=colours, height=0.62)
    for bar, count, note in zip(bars, counts, notes):
        ax_a.text(bar.get_width() + 140, bar.get_y() + bar.get_height() / 2,
                  f"{count:,}  ({note})", va="center", fontsize=10.5)
    ax_a.set_xlim(0, max(counts) * 1.58)
    ax_a.set_xlabel("Count at each step (note the last step counts\n"
                    "generic names, the steps above count labels)")
    ax_a.set_title("A. From a raw text search to the headline count",
                   loc="left", fontsize=13, fontweight="bold")
    ax_a.tick_params(axis="y", labelsize=10.5)
    for spine in ("top", "right"):
        ax_a.spines[spine].set_visible(False)

    # --- Panel B: share at each counting unit ---
    labels_b = [s[0] for s in shares][::-1]
    pcts = [s[3] for s in shares][::-1]
    colours_b = [GREY, GREY, ORANGE, GREY, GREY][::-1]
    bars_b = ax_b.barh(labels_b, pcts, color=colours_b, height=0.62)
    for bar, (_, num, den, pct) in zip(bars_b, shares[::-1]):
        ax_b.text(bar.get_width() + 0.4, bar.get_y() + bar.get_height() / 2,
                  f"{num:,} of {den:,}  ({pct:.1f}%)",
                  va="center", fontsize=10.5)
    ax_b.set_xlim(0, max(pcts) * 1.85)
    ax_b.set_xlabel("Share still carrying \u201cPregnancy Category\u201d in a\n"
                    "label revised in 2024 or later (%)")
    ax_b.set_title("B. Same finding, counted five ways",
                   loc="left", fontsize=13, fontweight="bold")
    ax_b.tick_params(axis="y", labelsize=10.5)
    for spine in ("top", "right"):
        ax_b.spines[spine].set_visible(False)

    fig.suptitle("The retired phrase \u201cPregnancy Category\u201d in US "
                 "prescription labels (snapshot 2026-12-29; headline: phrase-based floor)",
                 fontsize=14.5, fontweight="bold", x=0.015, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    FIGURES.mkdir(exist_ok=True)
    out = FIGURES / "fig1_funnel_and_dedupe_shares.png"
    fig.savefig(out, dpi=200, facecolor="white")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
