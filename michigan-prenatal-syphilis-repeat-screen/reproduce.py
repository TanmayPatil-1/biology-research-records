#!/usr/bin/env python3
"""Recompute headline numbers from published aggregates and redraw the figure.

Aggregates only. No individual-level data. Run: python3 reproduce.py
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Published aggregate inputs (see README Sources).
n_2017, n_2023 = 28898, 30923
early_third = (37.1, 53.7)
both = (30.1, 45.0)
gap = (53.8, 34.9)
late_only = (7.7, 9.5)
cs_rate = (9.0, 53.8)  # per 100,000 live births, statewide

checks = [
    ("early-third change (pp)", round(early_third[1] - early_third[0], 1), 16.6),
    ("both-window change (pp)", round(both[1] - both[0], 1), 14.9),
    ("gap change (pp)", round(gap[1] - gap[0], 1), -18.9),
    ("late-only change (pp)", round(late_only[1] - late_only[0], 1), 1.8),
    ("CS change (%)", round((cs_rate[1] / cs_rate[0] - 1) * 100, 1), 497.8),
    ("extra early-third deliveries 2023 (descriptive)", round(n_2023 * 0.166), 5133),
    ("extra both-window deliveries 2023 (descriptive)", round(n_2023 * 0.149), 4608),
    ("no early-third 2023 (%)", round(100 - early_third[1], 1), 46.3),
    ("not both-window 2023 (%)", round(100 - both[1], 1), 55.0),
    ("approx early-third count 2017", round(n_2017 * 0.371), 10721),
    ("approx early-third count 2023", round(n_2023 * 0.537), 16606),
    ("approx both-window count 2017", round(n_2017 * 0.301), 8698),
    ("approx both-window count 2023", round(n_2023 * 0.450), 13915),
]
for name, got, want in checks:
    status = "OK" if got == want else "MISMATCH"
    print(f"{status}: {name} = {got} (expected {want})")
    assert got == want, name

# Cross-check the CSV carries the same headline values.
rows = {r["quantity"]: r for r in csv.DictReader(open(HERE / "data/aggregates.csv"))}
assert float(rows["early_third_trimester_pct"]["year_2023"]) == 53.7
assert int(rows["extra_early_third_deliveries_2023_vs_2017_rate"]["year_2023"]) == 5133
print("OK: data/aggregates.csv matches headline values")

# Figure (optional dependency: matplotlib). Large text, direct labels,
# colorblind-safe blue/orange, values printed on bars so color is not required.
try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    labels = ["Early-third-\ntrimester screen", "Both windows\n(early + repeat)", "Early screen,\nno repeat (gap)"]
    v17 = [37.1, 30.1, 53.8]
    v23 = [53.7, 45.0, 34.9]
    x = range(len(labels))
    fig, ax = plt.subplots(figsize=(9, 5.5))
    b1 = ax.bar([i - 0.2 for i in x], v17, width=0.4, color="#0072B2", label="2017")
    b2 = ax.bar([i + 0.2 for i in x], v23, width=0.4, color="#E69F00", label="2023")
    for bars in (b1, b2):
        for bar in bars:
            ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.2,
                    f"{bar.get_height():.1f}%", ha="center", fontsize=13)
    ax.set_xticks(list(x)); ax.set_xticklabels(labels, fontsize=12)
    ax.set_ylabel("Share of Medicaid deliveries (%)", fontsize=13)
    ax.set_ylim(0, 65); ax.tick_params(labelsize=12)
    ax.set_title("Michigan Medicaid deliveries: repeat syphilis screening\n2017 vs 2023 (law effective 2019)", fontsize=14)
    ax.legend(fontsize=12, frameon=False)
    fig.tight_layout()
    fig.savefig(HERE / "figure.png", dpi=200)
    print("Wrote figure.png")
except ImportError:
    print("matplotlib not installed: skipped figure.png (numbers above still verified)")

print("All checks passed.")
