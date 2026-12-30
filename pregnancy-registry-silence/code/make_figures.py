"""Figures from committed aggregate tables only (results/table7, table9).

Headline rate is the audited 7.20/1,000 women (4,700/652,907; cohort-mix average; 95% CI
6.99-7.41; sensitivity 7.0-7.4). The superseded unadjusted 6.86/1,000
is not plotted as a headline. Headline visibility is
definite-contamination-adjusted: refined adverse AE term 409/1,549 =
26.4%, live birth 0/1,549; unadjusted 419/1,571 = 26.7% / 0/1,571 is
shown alongside as a labelled comparison. The superseded
strict-substring artifact is not plotted (see CHANGELOG.md).
"""
from pathlib import Path
import math
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PKG = Path(__file__).resolve().parent.parent
t7 = pd.read_csv(PKG / "results/table7_contamination_audit_variants.csv")
t9 = pd.read_csv(PKG / "results/table9_adverse_only_visibility.csv")

def t9row(prefix):
    hit = t9[t9.measure.str.startswith(prefix)]
    assert len(hit) == 1, prefix
    return hit.iloc[0]

def t7row(prefix):
    hit = t7[t7.variant.str.startswith(prefix)]
    assert len(hit) == 1, prefix
    return hit.iloc[0]

primary = t7row("PRIMARY audited")
realistic = t7row("Sensitivity: realistic lower")
probable = t7row("Sensitivity: PRIMARY audited minus probable")
upper = t7row("Sensitivity: upper")
adj_vis = t7row("Definite-contamination-removed visibility")
unadj = t7row("Unadjusted kept cohort")
refined_adj = t9row("Refined adverse term (excl. partner/threatened/imminent) - ADJUSTED")
refined_unadj = t9row("Refined adverse term - unadjusted")
live_adj = t9row("Live birth as AE term - ADJUSTED")
live_pub = t9row("Publication reports live-birth count")
assert int(primary.events_per_1000_women * 100) == 720
assert (int(refined_adj.trials), int(refined_adj.denominator)) == (409, 1549)
assert (int(refined_unadj.trials), int(refined_unadj.denominator)) == (419, 1571)

fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
rates = [float(realistic.events_per_1000_women), float(probable.events_per_1000_women),
         float(primary.events_per_1000_women), float(upper.events_per_1000_women)]
labels = ["Realistic\nlower", "Minus probable\ncontamination",
          "PRIMARY\naudited", "Upper\n(+composite/planned)"]
axes[0].axhspan(7.0, 7.4, color="#4C72B0", alpha=0.12)
axes[0].text(-0.45, 7.48, "sensitivity band 7.0-7.4", ha="left", fontsize=8, color="#4C72B0")
axes[0].bar(range(4), rates, color=["#9db8d9", "#9db8d9", "#4C72B0", "#9db8d9"])
axes[0].errorbar([2], [rates[2]], yerr=[[rates[2] - 6.99], [7.41 - rates[2]]],
                 color="black", capsize=4, linewidth=1.2)
for i, v in enumerate(rates):
    axes[0].text(i, v + 0.18, f"{v:.2f}", ha="center", fontsize=9)
axes[0].set_xticks(range(4), labels, fontsize=8)
axes[0].set_ylabel("Pregnancy-withdrawal events\nper 1,000 women enrolled (audited)")
axes[0].set_ylim(0, 8.4)
axes[0].set_title("Audited rate 7.20/1,000 (cohort-mix average)\n(4,700/652,907) 95% CI 6.99-7.41", fontsize=10)

vals = [float(refined_adj.pct), float(refined_unadj.pct),
        float(live_adj.pct), float(live_pub.pct)]
flabels = ["Adverse AE term\nrefined, ADJUSTED\n409/1,549",
           "Adverse AE term\nrefined, unadjusted\n419/1,571",
           "Live birth AE term\nadjusted\n0/1,549",
           "Live-birth count\nsampled pubs,\nsearched material\n0/24"]
axes[1].bar(range(4), vals, color=["#C44E52", "#e0a3a5", "#4C72B0", "#55A868"])
for i, v in enumerate(vals):
    axes[1].text(i, v + 0.6, f"{v:.1f}%", ha="center", fontsize=9)
axes[1].set_xticks(range(4), flabels, fontsize=7.5)
axes[1].set_ylabel("% of trials (first three bars) / publications (fourth)")
axes[1].set_ylim(0, 32)
axes[1].set_title("Adverse vs live-birth AE terms in safety tables", fontsize=10)

fig.suptitle("In-trial pregnancy in ClinicalTrials.gov: adverse AE terms in safety tables,\nno live-birth AE term (0/1,549 adjusted; AE-term search only; snapshot 2026-12-29)",
             fontsize=11)
fig.tight_layout(rect=[0, 0, 1, 0.88])
out = PKG / "figures/fig1_rate_and_visibility.png"
fig.savefig(out, dpi=200)
print("wrote", out)
plt.close(fig)

def bound_pct_str(pct, upper):
    # Bound labels must round OUTWARD so "at most"/"at least" stay
    # strict-true: nearest 1 dp only when already outward, else
    # outward to 2 dp (726/4,731 = 15.3456% -> "15.35", not "15.3";
    # 4,005/4,731 = 84.6544% -> "84.65", not "84.7"; unadjusted
    # 16.6818% -> "16.7" and 83.3182% -> "83.3" already outward).
    one = round(pct, 1)
    if (upper and one >= pct) or (not upper and one <= pct):
        return f"{one:.1f}"
    v = math.ceil(pct * 100) / 100 if upper else math.floor(pct * 100) / 100
    return f"{v:.2f}"

# Figure 2: accounted-outcome counting bound, adjusted alongside
# unadjusted. Accounted <= sum_i min(events_i, refined AE affected
# cell-sum_i) (table7 accounted_upper_bound_events); complement is a
# lower bound on events with no adverse outcome in AE tables. The
# accounted share itself is not identifiable from registry aggregates.
fig2, ax = plt.subplots(figsize=(10, 3.2))
for j, (row, lab) in enumerate([(adj_vis, "Adjusted (22 definite removed)"),
                                (unadj, "Unadjusted")]):
    events = int(row.events)
    accounted = int(row.accounted_upper_bound_events)
    unaccounted = events - accounted
    acct_pct = 100 * accounted / events
    unacct_pct = 100 * unaccounted / events
    ax.barh([j], [acct_pct], height=0.45, color="#C44E52",
            label=f"{lab}: adverse outcome accounted in AE tables at most {accounted:,}/{events:,} ({bound_pct_str(acct_pct, upper=True)}%)" if j == 0 else None)
    ax.barh([j], [unacct_pct], left=[acct_pct], height=0.45, color="#B0B0B0")
    ax.text(acct_pct / 2, j, f"at most {bound_pct_str(acct_pct, upper=True)}%", ha="center", va="center",
            color="white", fontsize=9.5, fontweight="bold")
    ax.text(acct_pct + unacct_pct / 2, j,
            f"at least {bound_pct_str(unacct_pct, upper=False)}%  ({unaccounted:,}/{events:,})",
            ha="center", va="center", fontsize=11, fontweight="bold")
ax.set_xlim(0, 100)
ax.set_yticks([0, 1], ["Adjusted\n1,549 trials", "Unadjusted\n1,571 trials"], fontsize=9)
ax.invert_yaxis()
ax.set_xlabel("% of maximum-period pregnancy-withdrawal events")
ax.set_title("Most pregnancy-withdrawal events have no adverse outcome in AE tables (lower bound)\n"
             "(accounted share is an upper bound, not an estimate \u2014 AE-term search only;\n"
             "AE counts cannot be linked to individual withdrawals)",
             fontsize=10)
fig2.subplots_adjust(left=0.14, right=0.98, top=0.80, bottom=0.16)
out2 = PKG / "figures/fig2_accounted_outcomes.png"
fig2.savefig(out2, dpi=200, bbox_inches="tight")
print("wrote", out2)
