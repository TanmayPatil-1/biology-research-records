#!/usr/bin/env python3
"""Figure 1 from results/falsification.csv + results/tpo_decomposition.csv.
No participant-level data needed."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
f = pd.read_csv(ROOT / "results" / "falsification.csv")
tpo = pd.read_csv(ROOT / "results" / "tpo_decomposition.csv").iloc[:3]  # per-cycle rows only
labels = {
    "HbA1c_mean_pct": "HbA1c mean (bound ±0.10)",
    "HbA1c_ge6.5": "HbA1c ≥6.5% label (±1.0 pp)",
    "antiTPO_pos_gt9": "Anti-TPO >9 label (±2.0 pp) ★",
    "log10_TPO_titer": "log10 anti-TPO titer (±0.10)",
    "sodium_mean": "Sodium mean (±0.5)",
    "Na_lt135": "Na <135 label (±1.0 pp)",
    "Na_gt145": "Na >145 label (±0.5 pp)",
    "MCV_fL_extra": "MCV mean (±1.0 fL)",
    "height_cm_posctl": "Height, pos. control (±0.5 cm)",
}
order = list(labels)[::-1]
f = f.set_index("outcome").loc[order]

fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11, 5.2),
                              gridspec_kw={"width_ratios": [1.55, 1]})
# Panel A: evening-attendee vs morning-attendee contrast / bound
y = range(len(f))
est = f.adj_eve_morn / f.bound
lo = f.adj_eve_morn_lo / f.bound
hi = f.adj_eve_morn_hi / f.bound
colors = ["#c0392b" if v == "MATERIAL" else
          "#e67e22" if v == "INCONCLUSIVE" else "#2471a3"
          for v in f.outcome_verdict]
ax.axvspan(-1, 1, color="#eaf2f8", zorder=0)
ax.axvline(0, color="grey", lw=0.8)
for yi, e, l, h, c in zip(y, est, lo, hi, colors):
    ax.plot([l, h], [yi, yi], color=c, lw=2)
    ax.plot(e, yi, "o", color=c, ms=6)
ax.set_yticks(list(y), [labels[o] for o in f.index], fontsize=8.5)
ax.set_xlabel("Adjusted evening attendees − morning attendees,\nas fraction of pre-stated bound\n"
              "(shaded = inside bound; whiskers = 95% CI)", fontsize=9)
ax.set_title("A. Falsification battery: evening-attendee contrast vs bound", fontsize=10)
ax.set_xlim(-2.6, 2.6)

# Panel B: anti-TPO decomposition by cycle
ax2.axhspan(-2, 2, color="#eaf2f8", zorder=0)
ax2.axhline(0, color="grey", lw=0.8)
ax2.bar(tpo.cycle, tpo.adj_eve_morn_pp,
        color=["#2471a3", "#c0392b", "#2471a3"], width=0.55)
for _, r in tpo.iterrows():
    ax2.annotate(f"{r.adj_eve_morn_pp:+.2f} pp",
                 (r.cycle, r.adj_eve_morn_pp),
                 ha="center", va="top" if r.adj_eve_morn_pp < 0 else "bottom",
                 fontsize=9)
ax2.annotate("20 events among\nevening attendees", ("2009-10", -10.04),
             xytext=(0.4, -6), fontsize=8.5,
             arrowprops=dict(arrowstyle="->", lw=0.8))
ax2.set_ylabel("Adjusted evening attendees − morning attendees\nanti-TPO >9 (pp)", fontsize=9)
ax2.set_title("B. Failing cell decomposed by cycle\n(shaded = ±2.0 pp; pooled −2.28, p=.040)", fontsize=10)
ax2.set_ylim(-12, 3)

fig.tight_layout()
out = ROOT / "figures" / "fig1_falsification_nulls.png"
fig.savefig(out, dpi=200)
print("wrote", out)
