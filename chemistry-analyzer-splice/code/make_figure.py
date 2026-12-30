#!/usr/bin/env python3
"""Figure 1 from aggregate CSVs only (no participant-level data)."""
import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", required=True)
    ap.add_argument("--census", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    res = pd.read_csv(args.results)
    cen = pd.read_csv(args.census)
    primary = cen[cen.in_primary_denominator == "yes"].coding.value_counts()
    labels = ["Adjusted\n(CDC equation)", "Era-restricted /\nstated handling",
              "Acknowledged\nonly", "No stated\nhandling found"]
    counts = [int(primary.get(k, 0)) for k in
              ("adjusted", "era_restricted", "acknowledged_only", "naive_splice")]

    ast = res[(res.analyte == "AST")].set_index("period")
    periods = ["2013-16", "2017-18_naive", "2017-18_backward_adjusted"]
    xlabels = ["2013-16\nBeckman DxC", "2017-18 unadjusted\nRoche, as published",
               "2017-18 adjusted\nCDC equation"]
    vals = [ast.loc[p, "pct_above_cutoff"] for p in periods]
    ses = [ast.loc[p, "pct_se"] for p in periods]

    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
    axes[0].bar(labels, counts, color=["#2e7d32", "#90a4ae", "#f9a825", "#c62828"])
    for i, c in enumerate(counts):
        axes[0].text(i, c + 0.3, str(c), ha="center", fontsize=11)
    axes[0].set_ylabel("Papers (of 20 codable)")
    axes[0].set_title("A. Uptake census: 2017-spanning papers", fontsize=11)
    axes[0].set_ylim(0, max(counts) * 1.2)
    axes[0].tick_params(axis="x", labelsize=8)

    axes[1].bar(xlabels, vals, yerr=ses, capsize=5,
                color=["#546e7a", "#c62828", "#2e7d32"])
    for i, v in enumerate(vals):
        axes[1].text(i, v + ses[i] + 0.25, f"{v:.2f}%", ha="center", fontsize=11)
    axes[1].set_ylabel("Adults 20+ with AST > 40 U/L (%)")
    axes[1].set_title("B. Unadjusted vs adjusted AST contrasts disagree in sign", fontsize=11)
    axes[1].set_ylim(0, max(vals) * 1.35)
    axes[1].tick_params(axis="x", labelsize=8)

    fig.suptitle("Preliminary, not peer-reviewed", fontsize=10, style="italic")
    fig.tight_layout()
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    fig.savefig(args.out, dpi=200)
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
