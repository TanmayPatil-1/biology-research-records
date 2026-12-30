#!/usr/bin/env python3
"""Regenerate Figure 1 from aggregates.json only (needs matplotlib)."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
agg = json.load(open(os.path.join(root, "aggregates.json")))
labels = ["OTC\n'allergic'\n(of 174)", "OTC\n'hypersensitivity'\n(of 174)",
          "OTC\n'allergy alert'\n(of 174)", "OTC sensitivity-\ntest direction\n(of 174)",
          "Rx\n'hypersensitivity'\n(of 39)", "Rx\n'allergic'\n(of 39)"]
vals = [agg["otc_allergic"], agg["otc_hypersensitivity"], agg["otc_allergy_alert"],
        agg["otc_sensitivity_test_new_user"], agg["rx_hypersensitivity"], agg["rx_allergic"]]
dens = [agg["otc_frame"]]*4 + [agg["rx_frame"]]*2
fig, ax = plt.subplots(figsize=(8, 4.2))
bars = ax.bar(labels, [100*v/d for v, d in zip(vals, dens)], color=["#4C72B0"]*4 + ["#DD8452"]*2)
for bar, v, d in zip(bars, vals, dens):
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+1.5, f"{v}/{d}", ha="center", fontsize=10)
ax.set_ylabel("Documents containing phrase (%)"); ax.set_ylim(0, 105)
ax.set_title("Serious-allergy wording: OTC vs Rx benzoyl peroxide labels\n(2026-12-30 snapshot, documents not patients)")
plt.tight_layout(); os.makedirs(os.path.join(root, "figures"), exist_ok=True)
plt.savefig(os.path.join(root, "figures", "fig1_otc_vs_rx.png"), dpi=200)
print("wrote figures/fig1_otc_vs_rx.png")
