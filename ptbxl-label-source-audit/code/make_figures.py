#!/usr/bin/env python3
"""Figures from results/ tables only (no raw data needed).

Fig 1: superclass + female prevalence by label source.
Fig 2: % not certainly human-validated by device (perfect confounding).
Fig 3: fold composition -- provenance/site/device shift vs matched labels.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
RESULTS, FIGURES = BASE / "results", BASE / "figures"
FIGURES.mkdir(exist_ok=True)
VAL, UNVAL = "#1f4e79", "#d97706"  # validated dark blue, unvalidated orange


def fig1():
    t = pd.read_csv(RESULTS / "table2_superclass_by_label_source.csv")
    # Exact percents from event counts, not the 2-dp rounded pct columns:
    # formatting rounded 26.35 to 1 dp double-rounds STTC to 26.4, while
    # the exact 1513/5743 = 26.345% rounds to 26.3 (as in the README).
    t["validated_pct"] = 100 * t.events_validated / t.n_validated
    t["unvalidated_pct"] = 100 * t.events_unvalidated / t.n_unvalidated
    t["diff_pp"] = t.unvalidated_pct - t.validated_pct
    t = t.reindex(t.diff_pp.abs().sort_values().index)
    y = range(len(t))
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.barh([i + 0.2 for i in y], t.validated_pct, height=0.4,
            color=VAL, label="Human-validated (n=16,056)")
    ax.barh([i - 0.2 for i in y], t.unvalidated_pct, height=0.4,
            color=UNVAL,
            label="Not certainly human-validated (n=5,743)")
    for i, r in enumerate(t.itertuples()):
        ax.text(r.validated_pct + 0.7, i + 0.2, f"{r.validated_pct:.1f}%",
                va="center", fontsize=8)
        ax.text(r.unvalidated_pct + 0.7, i - 0.2,
                f"{r.unvalidated_pct:.1f}%  ({r.diff_pp:+.1f} pp)",
                va="center", fontsize=8)
    ax.set_yticks(list(y), [m.upper() if m != "female" else "Female"
                           for m in t.measure])
    ax.set_xlabel("% of records in stratum")
    ax.set_xlim(0, 62)
    ax.set_title("PTB-XL composition by label source\n"
                 "(superclass = any mapped SCP code present, any likelihood; "
                 "rows overlap)", fontsize=10)
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    fig.tight_layout()
    fig.savefig(FIGURES / "fig1_composition_by_label_source.png", dpi=200)
    plt.close(fig)


def fig2():
    t = pd.read_csv(RESULTS / "table3_site_device_confounding.csv")
    d = t[t.variable == "device_clean"].sort_values(
        "pct_not_certainly_validated", ascending=True)
    fig, ax = plt.subplots(figsize=(8, 4.6))
    ax.barh(d.level, d.pct_not_certainly_validated, color=UNVAL)
    for i, r in enumerate(d.itertuples()):
        ax.text(r.pct_not_certainly_validated + 1.5, i,
                f"{r.pct_not_certainly_validated:.1f}%  (n={r.n:,})",
                va="center", fontsize=8)
    ax.set_xlabel("% of device's records not certainly human-validated")
    ax.set_xlim(0, 112)
    ax.set_title("Label source is near-perfectly confounded with device:\n"
                 "every not-certainly-validated record is CS100 3",
                 fontsize=10)
    fig.tight_layout()
    fig.savefig(FIGURES / "fig2_device_confounding.png", dpi=200)
    plt.close(fig)


def fig3():
    t = pd.read_csv(RESULTS / "table4_fold_composition.csv").set_index("group")
    groups = ["folds_1_8_train", "fold_9_validation", "fold_10_test"]
    labels = ["Train\nfolds 1-8", "Validation\nfold 9", "Test\nfold 10"]
    panels = [("What shifts", [("pct_not_certainly_validated",
                                "% not certainly validated"),
                               ("site0_pct", "% site 0"),
                               ("cs100_pct", "% CS100 device")]),
              ("What stratification matched", [("NORM_pct", "% NORM"),
                                              ("MI_pct", "% MI"),
                                              ("female_pct", "% female")])]
    fig, axes = plt.subplots(1, 2, figsize=(9, 4.2), sharey=True)
    for ax, (title, cols) in zip(axes, panels):
        x = range(len(groups))
        for j, (col, lab) in enumerate(cols):
            vals = [t.loc[g, col] for g in groups]
            bars = ax.bar([i + (j - 1) * 0.26 for i in x], vals, width=0.26,
                          label=lab)
            for b, val in zip(bars, vals):
                ax.text(b.get_x() + b.get_width() / 2, val + 0.8,
                        f"{val:.1f}", ha="center", fontsize=7.5)
        ax.set_xticks(list(x), labels, fontsize=8)
        ax.set_title(title, fontsize=10)
        ax.set_ylim(0, 56)
        ax.legend(frameon=False, fontsize=7.5, loc='upper center', bbox_to_anchor=(0.5, -0.14), ncol=2)
    axes[0].set_ylabel("% of records")
    fig.suptitle("Official PTB-XL folds: balanced on labels, "
                 "shifted on provenance/site/device", fontsize=11)
    fig.tight_layout()
    fig.savefig(FIGURES / "fig3_fold_composition.png", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("figures written to", FIGURES)
