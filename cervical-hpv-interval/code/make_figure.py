# Regenerates Figure 1 from results/aggregates.csv (aggregates only)
# and verifies headline arithmetic. No participant data.
import csv, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
rows = {r["band"]: r for r in
        csv.DictReader(open(ROOT / "results" / "aggregates.csv"))}
r = rows["30-65"]
assert abs(float(r["elig_M"]) - 63.778) < 0.01, r
assert abs(float(r["q5_Myr"]) - 12.756) < 0.01
assert abs(float(r["q3_Myr"]) - 21.259) < 0.01
assert abs(float(r["delta_Myr"]) - 8.504) < 0.01
for band in ["30-39", "40-49", "50-65"]:
    b = rows[band]
    assert abs(float(b["q3_Myr"]) / float(b["q5_Myr"]) - 5 / 3) < 1e-6
print("headline arithmetic OK: elig 63.8M, q5y 12.8, q3y 21.3, delta 8.5")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
bands = ["30-39", "40-49", "50-65"]
q5 = [float(rows[b]["q5_Myr"]) for b in bands]
q3 = [float(rows[b]["q3_Myr"]) for b in bands]
x = range(len(bands)); wdt = 0.38
fig, ax = plt.subplots(figsize=(7, 4.2))
b1 = ax.bar([i - wdt / 2 for i in x], q5, wdt,
            label="q5y (USPSTF draft / HRSA)", color="#4477AA")
b2 = ax.bar([i + wdt / 2 for i in x], q3, wdt,
            label="q3y (ACS / Enduring / ACOG)", color="#EE6677")
for b in b2:
    b.set_hatch("///"); b.set_edgecolor("black")
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.18,
                f"{b.get_height():.1f}M", ha="center", fontsize=10)
ax.set_xticks(list(x)); ax.set_xticklabels(bands)
ax.set_xlabel("Age band (women, hysterectomy-excluded)")
ax.set_ylabel("Steady-state tests, millions/year (100% ceiling)")
ax.set_title("Self-collected HPV interval pool by age band\n"
             "q3y = 1.67x q5y in every band; ceiling, not a forecast")
ax.set_ylim(0, 9.6); ax.legend(frameon=False, fontsize=9)
fig.tight_layout()
fig.savefig(ROOT / "figures" / "fig1_interval_pool.png", dpi=200)
print("MATCH")
