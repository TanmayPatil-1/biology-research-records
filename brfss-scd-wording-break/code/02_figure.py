#!/usr/bin/env python3
"""Regenerate figures/balanced_panel_changes.png and
results/fig1-data.csv from results/aggregates.csv (single source, so
figure labels cannot drift from the tables)."""
import csv, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(ROOT / "results" / "aggregates.csv")))
want = [
    ("pair 2019-2020", "2019–2020 (same wording)"),
    ("pair 2020-2021", "2020–2021 (same wording)"),
    ("pair 2021-2022", "2021–2022 (same wording)"),
    ("pair 2022-2023", "2022–2023 (WORDING BREAK)"),
    ("pair 2023-2024", "2023–2024 (same wording)"),
    ("pair 2024-2025", "2024–2025 (same wording, do not trend)"),
    ("era pooled", "Era 2019–22 vs 2023–24 (WORDING BREAK)"),
]
picked = []
for prefix, label in want:
    r = next(x for x in rows if x["contrast"].startswith(prefix))
    picked.append((label, float(r["change_pp"]), float(r["ci_lo"]), float(r["ci_hi"])))

with open(ROOT / "results" / "fig1-data.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["contrast", "change_pp", "ci_lo", "ci_hi"])
    for label, ch, lo, hi in picked:
        w.writerow([label, f"{ch:.3f}", f"{lo:.3f}", f"{hi:.3f}"])

fig, ax = plt.subplots(figsize=(9, 4.6))
ys = list(range(len(picked)))[::-1]
for y, (label, ch, lo, hi) in zip(ys, picked):
    brk = "BREAK" in label
    ax.errorbar(ch, y, xerr=[[ch - lo], [hi - ch]], fmt="o",
                color="#b2182b" if brk else "#2166ac",
                ecolor="#b2182b" if brk else "#2166ac", capsize=3)
    ax.text(hi + 0.25, y, f"{ch:+.2f} [{lo:+.2f}, {hi:+.2f}]", va="center", fontsize=8)
ax.axvline(0, color="#999", lw=1)
ax.set_yticks(ys)
ax.set_yticklabels([p[0] for p in picked], fontsize=9)
ax.set_xlabel("Change in subjective cognitive decline prevalence, percentage points (95% CI)")
ax.set_title("BRFSS subjective cognitive decline (age 45+): balanced-panel changes\n"
             "Preliminary, not peer-reviewed. Red/labelled rows cross the 2023 wording revision.",
             fontsize=10)
ax.set_xlim(-4.5, 11.5)
fig.tight_layout()
fig.savefig(ROOT / "figures" / "balanced_panel_changes.png", dpi=200)
print("figure written")
