"""Figure 1 from committed results tables (no raw data needed)."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(name):
    return list(csv.DictReader(open(f"{PKG}/results/{name}")))
eras = {r["era"]: r for r in rows("table1_era_rates.csv")}
rel = {r["label"]: r for r in rows("table3_relevance.csv")}
fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
# Panel A: era rates (current label)
labels = ["2012-2015", "2016-2019", "2020-2020", "2021-2025"]
pct = [float(eras[e]["ins65_pct"]) for e in labels]
lo = [p - float(eras[e]["wilson_lo"]) for p, e in zip(pct, labels)]
hi = [float(eras[e]["wilson_hi"]) - p for p, e in zip(pct, labels)]
ns = [eras[e]["geriatric_section"] for e in labels]
axes[0].bar([e.replace("-2020", "") for e in labels], pct,
            yerr=[lo, hi], capsize=4, color="#4C72B0", ecolor="black")
for i, (p, n) in enumerate(zip(pct, ns)):
    axes[0].text(i, p + hi[i] + 1.5, f"{p:.1f}%\nn={n}", ha="center", fontsize=8)
axes[0].set_ylim(0, 65); axes[0].set_ylabel("% with ≥65 insufficiency statement")
axes[0].set_title("A. Current label, by approval era", fontsize=10)
# Panel B: relevance + at-approval
items = [("All\n2012–25", rel["ALL 2012-25"]),
         ("Geriatric-\nrelevant", rel["RELEVANT-broad (primary)"]),
         ("Relevant\n2021–25", rel["RELEVANT-broad 2021-2025"]),
         ("High-burden\nsubset", rel["HIGH geriatric-burden keyword subset (of relevant-broad)"])]
pct = [float(r["pct"]) for _, r in items]
lo = [p - float(r["wilson_lo"]) for p, (_, r) in zip(pct, items)]
hi = [float(r["wilson_hi"]) - p for p, (_, r) in zip(pct, items)]
axes[1].bar([k for k, _ in items], pct, yerr=[lo, hi], capsize=4,
            color="#55A868", ecolor="black")
for i, (p, (_, r)) in enumerate(zip(pct, items)):
    axes[1].text(i, p + hi[i] + 1.5, f"{p:.1f}%\n{r['k']}/{r['n']}",
                 ha="center", fontsize=8)
axes[1].set_ylim(0, 65); axes[1].set_ylabel("% with ≥65 insufficiency statement")
axes[1].set_title("B. Relevance subsets (current label)", fontsize=10)
fig.suptitle("Geriatric insufficiency statements in NME labels, "
             "2026-12-29 snapshot (Wilson 95% CI)", fontsize=11)
fig.tight_layout()
os.makedirs(f"{PKG}/figures", exist_ok=True)
fig.savefig(f"{PKG}/figures/fig1_era_relevance.png", dpi=200)
print("wrote figures/fig1_era_relevance.png")
