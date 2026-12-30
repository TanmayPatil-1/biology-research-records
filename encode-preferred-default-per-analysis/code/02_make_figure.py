"""Figure 1 from the frozen aggregate snapshot results/results.json (offline)."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
data = json.loads((ROOT / "results" / "results.json").read_text())
bed = data["bed"]
order = ["GM DNase-seq", "Histone ChIP-seq", "TF ChIP-seq", "DNase-seq",
         "Mint-ChIP-seq", "ATAC-seq", "eCLIP"]
labels = [a.replace(" ChIP-seq", "").replace("-seq", "") for a in order]
vals = [bed[a]["files_per_dataset"] for a in order]
# From counts, not the rounded multi_share (Histone 2449/3071 = 79.7%; avoid double-rounding).
multi = [100 * bed[a]["multi_datasets"] / bed[a]["datasets"] for a in order]

fig, ax = plt.subplots(figsize=(8.5, 4.6))
bars = ax.barh(labels[::-1], vals[::-1], color="#3a6ea5", height=0.62)
ax.axvline(1.0, color="#b03a2e", linewidth=1.4)
ax.text(1.02, -0.62, "1.0 = one file per dataset", color="#b03a2e", fontsize=8)
for bar, v, m in zip(bars, vals[::-1], multi[::-1]):
    ax.text(v + 0.03, bar.get_y() + bar.get_height() / 2,
            f"{v:.3f}x  ({m:.1f}% of datasets have >1 file)",
            va="center", fontsize=8.5)
ax.set_xlim(0, 2.75)
ax.set_xlabel("Released GRCh38 bed files with preferred_default=true, per dataset")
ax.set_title("ENCODE preferred_default is per-analysis, not one-per-experiment\n"
             "Preliminary census, 2026-12-30 (released GRCh38 bed slice only)",
             fontsize=10.5, loc="left")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
out = ROOT / "figures" / "fig1_files_per_dataset.png"
fig.savefig(out, dpi=200)
print(f"wrote {out}")
