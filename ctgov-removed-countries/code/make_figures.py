#!/usr/bin/env python3
"""Figure 1 from results/summary.json only. Usage: make_figures.py SUMMARY_JSON OUT_PNG
Panel A: removal share by ever-country-count bin (opportunity gradient).
Panel B: per-country removal rate, top-5 and bottom-3 among countries
ever-present in >=1,000 primary ever-multicountry trials (selection rule
fixed here; values read from summary.json, never hand-entered)."""
import json, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

summary = json.load(open(sys.argv[1]))
out = sys.argv[2]
p = summary["primary_2015_2022"]

bins = ["2", "3-4", "5-9", "10+"]
bin_pct = [p["by_ever_country_count_bin"][b]["pct"] for b in bins]
bin_n = [f"{p['by_ever_country_count_bin'][b]['removed']:,}/"
         f"{p['by_ever_country_count_bin'][b]['denominator']:,}" for b in bins]
headline = p["ever_multicountry"]["pct"]

countries = (p["per_country_top_rate_ever_ge1000"][:5]
             + p["per_country_bottom_rate_ever_ge1000"][:3])
countries = sorted(countries, key=lambda c: -c["removed_pct_of_ever"])

fig, axes = plt.subplots(2, 1, figsize=(7.5, 8.5))
ax = axes[0]
ax.bar(bins, bin_pct, color="#4C72B0")
ax.axhline(headline, color="#C44E52", linestyle="--",
           label=f"All ever-multicountry: {headline:.2f}%")
for i, (v, n) in enumerate(zip(bin_pct, bin_n)):
    ax.text(i, v + 0.7, f"{v:.2f}%\n{n}", ha="center", fontsize=11)
ax.set_xlabel("Countries ever listed (current + removed)")
ax.set_ylabel("% of trials with ≥1 country\nremoved from the record")
ax.set_title("A. More countries listed,\nmore chance one was removed", fontsize=12)
ax.set_ylim(0, max(bin_pct) * 1.25)
ax.legend(fontsize=11, frameon=False, loc='upper left')

ax = axes[1]
labels = [c["country"] for c in countries][::-1]
vals = [c["removed_pct_of_ever"] for c in countries][::-1]
ax.barh(labels, vals, color="#2E7D4F")
for i, c in enumerate(countries[::-1]):
    ax.text(c["removed_pct_of_ever"] + 0.25, i,
            f"{c['removed_pct_of_ever']:.2f}% ({c['removed']:,}/{c['ever_present']:,})",
            va="center", fontsize=11)
ax.set_xlabel("% of ever-multicountry trials ever listing the country\nwhere it is now removed from the record")
ax.set_title("B. Per-country removal rate\n(ever-present ≥1,000; top 5 + bottom 3)", fontsize=12)
ax.set_xlim(0, max(vals) * 1.55)

fig.suptitle("Countries removed from the ClinicalTrials.gov record\ninterventional trials starting 2015–2022, snapshot 2026-12-29\nRecord churn only: not site closure, enrollment, or participant impact",
             fontsize=12)
fig.tight_layout(rect=[0, 0, 1, 0.94])
fig.savefig(out, dpi=200)
print("wrote", out)
