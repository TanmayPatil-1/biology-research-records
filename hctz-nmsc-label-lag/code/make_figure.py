#!/usr/bin/env python3
"""Regenerate Figure 1 from aggregates.csv only (needs matplotlib)."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = {(r["frame"], r["metric"]): (int(r["n"]), int(r["N"]))
        for r in csv.DictReader(open(os.path.join(root, "aggregates.csv")))}
items = [("Headline frame\n(content-bearing)", rows[("primary_content_bearing", "nmsc_absent")]),
         ("Metoprolol\ntartrate/HCTZ", rows[("primary_content_bearing", "metoprolol_tartrate_hctz_absent")]),
         ("Losartan/HCTZ", rows[("primary_content_bearing", "losartan_hctz_absent")]),
         ("Single-agent\nHCTZ", rows[("primary_content_bearing", "single_agent_hctz_absent")]),
         ("Bisoprolol/HCTZ\n(control)", rows[("primary_content_bearing", "bisoprolol_hctz_absent_control")])]
labels = [k for k, _ in items]; vals = [v for _, v in items]
fig, ax = plt.subplots(figsize=(8, 4.2))
bars = ax.bar(labels, [100*n/N for n, N in vals], color=["#4C72B0", "#C44E52", "#4C72B0", "#4C72B0", "#55A868"])
for bar, (n, N) in zip(bars, vals):
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+1.5, f"{n}/{N}", ha="center", fontsize=10)
ax.set_ylabel("Documents lacking NMSC language (%)"); ax.set_ylim(0, 112)
ax.set_title("HCTZ documents lacking 2020 NMSC language, by family\n(2026-12-30 snapshot, documents not patients)")
plt.tight_layout(); os.makedirs(os.path.join(root, "figures"), exist_ok=True)
plt.savefig(os.path.join(root, "figures", "fig1_absent_by_family.png"), dpi=200)
print("wrote figures/fig1_absent_by_family.png")
