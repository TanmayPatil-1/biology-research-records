#!/usr/bin/env python3
"""Regenerate figures/fig1-decomposition.png from results/summary.json."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
root = os.path.join(os.path.dirname(__file__), "..")
s = json.load(open(os.path.join(root, "results", "summary.json")))
hv = s["hand_validation_all68"]
fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.8))
left = [s["discordant_units_raw_field_presence"], s["discordant_units_after_stub_exclusion"], s["real_units_validated"]]
axes[0].bar(["Raw\ndiscordant", "After stub\nremoval", "Real\n(validated)"], left, color=["#4477aa", "#88ccee", "#cc6677"])
axes[0].set_ylabel("Ingredient+route+form units")
axes[0].set_title("Discordant units decompose")
for i, v in enumerate(left): axes[0].text(i, v + 2, str(v), ha="center", fontsize=13)
axes[0].set_ylim(0, 140)
labels = ["Real", "Format-era\nrelocation", "Bulk-package\npseudo-boxed", "Legit split", "Other\nartifact"]
vals = [hv["real"], hv["format_era_relocation"], hv["pharmacy_bulk_package"], hv["legit_indication_formulation_strength_split"], hv["other_artifact"]]
axes[1].bar(labels, vals, color=["#cc6677", "#4477aa", "#ddaa33", "#228833", "#999999"])
axes[1].set_ylabel("Units")
axes[1].set_title("Hand-validated classification, all 68 post-stub units")
for i, v in enumerate(vals): axes[1].text(i, v + 0.6, str(v), ha="center", fontsize=13)
axes[1].set_ylim(0, 36)
fig.suptitle("Preliminary — boxed-warning field discordance, openFDA snapshot 2026-12-29", fontsize=13)
fig.text(0.5, 0.01, "Label documents and units, not drugs. Discordance is not proof of noncompliance. 8 real depends on format-era definition (see Limits).", ha="center", fontsize=9)
fig.tight_layout(rect=[0, 0.05, 1, 0.94])
fig.savefig(os.path.join(root, "figures", "fig1-decomposition.png"), dpi=160)
print("wrote figures/fig1-decomposition.png")
