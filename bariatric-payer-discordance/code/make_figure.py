"""Figure 1 from results/headline_medium_tiered.csv (aggregates only)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(HERE, "..", "results", "headline_medium_tiered.csv"))
labels = {"medicare": "Medicare\n(CMS template)", "medicaid_chip_state": "Medicaid/CHIP/state\n(NIH template)",
          "commercial": "Commercial\n(NIH template)", "other_gov_military": "Other gov/military\n(NIH template)"}
sub = df[df.group.isin(labels)].set_index("group").loc[list(labels)]
x = range(len(sub))
fig, ax = plt.subplots(figsize=(8.5, 4.8))
ax.bar(x, sub.template_eligible_M, label="Template-eligible", color="#4C72B0")
ax.bar(x, sub.discordant_recommend_tier_M, bottom=sub.template_eligible_M,
       label="Discordant, ASMBS recommend tier", color="#C44E52")
ax.bar(x, sub.discordant_consider_tier_M,
       bottom=sub.template_eligible_M + sub.discordant_recommend_tier_M,
       label="Discordant, ASMBS consider tier", color="#DD8452")
for i, (g, r) in enumerate(sub.iterrows()):
    ax.text(i, r.asmbs_any_M + 0.6, f"ASMBS-any {r.asmbs_any_M:.1f}M",
            ha="center", fontsize=9)
    ax.text(i, r.template_eligible_M / 2, f"{r.template_eligible_M:.1f}",
            ha="center", va="center", color="white", fontsize=9)
    ax.text(i, r.template_eligible_M + r.discordant_recommend_tier_M / 2,
            f"{r.discordant_recommend_tier_M:.1f}", ha="center", va="center",
            color="white", fontsize=9)
    ax.text(i, r.template_eligible_M + r.discordant_recommend_tier_M
            + r.discordant_consider_tier_M / 2,
            f"{r.discordant_consider_tier_M:.1f}", ha="center", va="center",
            color="white", fontsize=9)
ax.set_xticks(list(x), [labels[g] for g in sub.index], fontsize=9)
ax.set_ylabel("Adults (millions, weighted)")
ax.set_title("ASMBS 2022 vs payer-template discordance by payer, NHANES 2021-23\n"
             "insured adults, medium comorbidity definition (diabetes or told hypertension)",
             fontsize=11)
ax.legend(frameon=False, fontsize=9)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
out = os.path.join(HERE, "..", "figures", "fig1_bariatric_payer_discordance.png")
fig.savefig(out, dpi=200)
print("wrote", out)
