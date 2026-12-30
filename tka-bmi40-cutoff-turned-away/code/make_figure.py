#!/usr/bin/env python3
"""Figure 1: Wilson et al. 2022 turned-away cohort pathways (aggregates only).
Colourblind-safe palette, direct labels (no legend-only encoding), large type.
Regenerate: python3 code/make_figure.py  (requires matplotlib)"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Wilson 2022: 256 complete 2-year follow-up of 288 denied/deferred, single centre.
labels = [
    "Neither knee replacement\nnor eligible at 2 years",
    "Knee replacement\nat BMI above 40",
    "Became eligible (BMI <40),\nno knee replacement",
    "Knee replacement\nat BMI below 40",
    "Surgery at an\noutside hospital",
]
counts = [136, 64, 37, 12, 7]
total = 256
assert sum(counts) == total
# Okabe-Ito colourblind-safe palette
colours = ["#D55E00", "#0072B2", "#009E73", "#56B4E9", "#E69F00"]

fig, ax = plt.subplots(figsize=(10, 5.6))
y = range(len(labels))
bars = ax.barh(list(y), counts, color=colours, edgecolor="black", linewidth=0.8, height=0.62)
ax.set_yticks(list(y))
ax.set_yticklabels(labels, fontsize=11)
ax.invert_yaxis()
ax.set_xlabel("Patients (of 256 with complete 2-year follow-up)", fontsize=12)
ax.set_xlim(0, 178)
ax.tick_params(axis="x", labelsize=11)
for bar, n in zip(bars, counts):
    ax.text(bar.get_width() + 2, bar.get_y() + bar.get_height() / 2,
            f"{n} of 256 ({100*n/total:.1f}%)", va="center", fontsize=12, fontweight="bold")
ax.set_title("Preliminary — What happened within 2 years to patients turned away\n"
             "under one centre's BMI-40 knee-replacement cutoff (Wilson et al. 2022)",
             fontsize=13, fontweight="bold", loc="left")
fig.text(0.01, 0.01,
         "Single centre, 2-year window only — not permanent denial. Gate leaked: 25.0% had surgery above BMI 40 anyway.\n"
         "Aggregates transcribed from the published paper; no patient-level data. Not peer reviewed (this record).",
         fontsize=9.5)
plt.tight_layout(rect=[0, 0.09, 1, 1])
fig.savefig("figures/figure1_wilson_pathways.png", dpi=200)
print("wrote figures/figure1_wilson_pathways.png")
