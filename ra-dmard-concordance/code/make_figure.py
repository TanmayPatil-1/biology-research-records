"""Figure 1 from committed aggregates only (results/results*.json)."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = json.load(open(os.path.join(BASE, "results", "results.json")))["all_1999_2018"]
fig, axes = plt.subplots(1, 2, figsize=(9, 4.6))
left = [("RA label", res["label_RA_pct_adults"], "///"),
        ("OA label", res["label_OA_pct_adults"], "---"),
        ("Don't-know type", res["label_dont_know_pct_adults"], "..."),
        ("DMARD-concordant core", res["confirmed_RA_broad_pct_adults"], "xxx")]
right = [("Broad DMARD in RA-labelled", res["rx_broad_in_RA"], "///"),
         ("Core-only DMARD in RA-labelled", res["rx_core_in_RA"], "xxx"),
         ("Broad DMARD in OA-labelled (neg. control)", res["rx_broad_in_OA"], "---")]
for ax, data, title, xlabel in [
    (axes[0], left, "Label shares", "% of adults 20+, known status (n=54,966)"),
    (axes[1], right, "Treatment concordance", "% within label group (30-day DMARD)")]:
    labels = [d[0] for d in data][::-1]
    vals = [d[1]["est"] for d in data][::-1]
    ses = [d[1]["se"] for d in data][::-1]
    hatches = [d[2] for d in data][::-1]
    bars = ax.barh(labels, vals, xerr=ses, color="#cfe0ef",
                   edgecolor="#1f4e79", capsize=3)
    for b, h in zip(bars, hatches): b.set_hatch(h)
    for i, v in enumerate(vals):
        ax.text(v + ses[i] + 0.25, i, f"{v:.2f}%", va="center", fontsize=10, fontweight="bold")
    ax.set_title(title, fontsize=11); ax.set_xlabel(xlabel, fontsize=9)
    ax.grid(axis="x", alpha=0.3); ax.tick_params(labelsize=9)
axes[0].set_xlim(0, 13); axes[1].set_xlim(0, 14)
fig.suptitle("Preliminary: RA label vs DMARD-concordant core, NHANES 1999-2018, adults 20+\n"
             "DMARD non-use does not mean false RA (SE bars shown)", fontsize=12)
fig.tight_layout(rect=[0, 0, 1, 0.90])
out = os.path.join(BASE, "figures", "fig1_ra-dmard-concordance.png")
fig.savefig(out, dpi=200); print("wrote", out)
