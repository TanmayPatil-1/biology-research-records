#!/usr/bin/env python3
"""Figure from aggregate results tables (no raw data)."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
RES = os.path.join(BASE, "results"); FIG = os.path.join(BASE, "figures")
os.makedirs(FIG, exist_ok=True)

def read(name):
    with open(os.path.join(RES, name)) as f: return list(csv.DictReader(f))

states = [r for r in read("table1_by_state.csv") if int(r["unique_violations"]) >= 1000]
states.sort(key=lambda r: float(r["naive_allrows_per_real_violation"]))
era = read("table3_by_era.csv")
order = ["pre-1990","1990-1999","2000-2009","2010-2014","2015-2019","2020-2026","blank_year"]
era = [next(r for r in era if r["noncompliance_begin_era"] == o) for o in order
       if any(r["noncompliance_begin_era"] == o for r in era)]
size = read("table4_by_system_size.csv")
sorder = ["<=500","501-3300","3301-10000","10001-100000",">100000","unknown"]
size = [next(r for r in size if r["population_served_bin_current_system_file"] == o)
        for o in sorder if any(r["population_served_bin_current_system_file"] == o for r in size)]

fig, axes = plt.subplots(1, 3, figsize=(13, 5.2),
                         gridspec_kw={"width_ratios": [2.2, 1, 1]})
ax = axes[0]
ax.barh([r["state_pwsid_prefix"] for r in states],
        [float(r["naive_allrows_per_real_violation"]) for r in states], color="#4477aa")
ax.axvline(1, color="black", lw=1)
ax.set_xlabel("Naive file rows per real violation\n(all rows incl. blank-VIOLATION_ID)")
ax.set_title("A. Inflation factor by state/territory\n(>=1,000 unique violations)", fontsize=10)
ax.tick_params(labelsize=7)
for ax, data, key, title in [
        (axes[1], era, "noncompliance_begin_era", "B. By violation era\n(rows with ID per violation)"),
        (axes[2], size, "population_served_bin_current_system_file",
         "C. By current system size\n(rows with ID per violation)")]:
    ax.barh([r[key] for r in data], [float(r["rows_per_violation"]) for r in data],
            color="#228833")
    ax.axvline(1, color="black", lw=1)
    ax.set_title(title, fontsize=10); ax.tick_params(labelsize=8)
    ax.invert_yaxis()
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig1_inflation_by_state_era_size.png"), dpi=200)
print("wrote figure")
