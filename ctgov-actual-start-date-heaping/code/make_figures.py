import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows=[r for r in csv.DictReader(open(os.path.join(root,"results/day_of_month.csv"))) if r["field"]=="start" and r["date_type"]=="ACTUAL" and r["study_type"]=="INTERVENTIONAL"]
rows.sort(key=lambda r:int(r["day_of_month"]))
days=[int(r["day_of_month"]) for r in rows]; shares=[float(r["share_pct"]) for r in rows]
fig,ax=plt.subplots(figsize=(9,4.2)); ax.bar(days,shares,color="#3366aa")
ax.axhline(3.29,color="#cc3311",ls="--",label="Uniform expectation ~3.29%")
ax.set_xlabel("Recorded day of month"); ax.set_ylabel("Share of ACTUAL day-precision interventional starts (%)")
ax.set_title("Recorded ACTUAL interventional start dates: share on day 1 = 21.14%")
ax.set_xticks(range(1,32,2)); ax.legend(frameon=False); fig.tight_layout()
os.makedirs(os.path.join(root,"figures"),exist_ok=True)
fig.savefig(os.path.join(root,"figures/fig1_day_of_month.png"),dpi=200)
print("fig1_day_of_month.png",len(rows),"bars; day1",shares[0])
