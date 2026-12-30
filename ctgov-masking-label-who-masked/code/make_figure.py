#!/usr/bin/env python3
"""Regenerate figures/fig1_label_vs_who.png from results/aggregates_census.json.

Requires matplotlib (see requirements.txt). The figure shows the same
numbers as Table 1 in README.md; it is not needed to read the result.
Preliminary record: masking labels have legitimate count-of-roles
semantics; see README qualifiers.
"""
import json
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
with open(os.path.join(ROOT, "results", "aggregates_census.json")) as f:
    d = json.load(f)


def pct(n, denom):
    return 100.0 * n / denom


single_total = d["SINGLE_total"]
double_total = d["DOUBLE_total"]
panels = [
    (
        f"SINGLE label (n = {single_total:,})\nwho is masked?",
        [
            ("Participant", d["SINGLE_PARTICIPANT"]),
            ("Outcomes assessor", d["SINGLE_OUTCOMES_ASSESSOR"]),
            ("Investigator", d["SINGLE_INVESTIGATOR"]),
            ("Care provider", d["SINGLE_CARE_PROVIDER"]),
            ("No role listed", d["SINGLE_who_empty"]),
        ],
        single_total,
    ),
    (
        f"DOUBLE label (n = {double_total:,})\nis the participant masked?",
        [
            ("Participant listed", d["DOUBLE_PARTICIPANT"]),
            ("Roles listed,\nparticipant not among them", d["DOUBLE_nopart_nonempty"]),
            ("No role listed", d["DOUBLE_who_empty"]),
        ],
        double_total,
    ),
]

fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
for ax, (title, rows, denom) in zip(axes, panels):
    labels = [r[0] for r in rows][::-1]
    values = [pct(r[1], denom) for r in rows][::-1]
    counts = [r[1] for r in rows][::-1]
    bars = ax.barh(labels, values, color="#4C72B0")
    ax.set_xlim(0, 118)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.set_xlabel("Share of label group (%)")
    ax.set_title(title, fontsize=11)
    for bar, value, count in zip(bars, values, counts):
        ax.text(
            value + 1.5,
            bar.get_y() + bar.get_height() / 2,
            f"{value:.1f}% ({count:,})",
            va="center",
            fontsize=9,
        )
fig.suptitle(
    "ClinicalTrials.gov masking label vs who is masked (Preliminary, 2026-12-30)",
    fontsize=12,
)
fig.tight_layout()
out = os.path.join(ROOT, "figures", "fig1_label_vs_who.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
fig.savefig(out, dpi=200)
print(f"wrote {out}")
