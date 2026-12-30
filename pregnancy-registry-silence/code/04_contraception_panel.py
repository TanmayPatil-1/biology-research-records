"""Contraception panel figure (classifier v2) from committed aggregate
tables (results/table10, table11) only; regenerate those tables with
code/11_regenerate_contraception_tables.py (classifier:
code/10_contraception_classifier.py v2.0).

Left: share of trials where classifier v2 detects each component in
eligibility text, event trials (drug/biological, n=1,332) vs a random
non-event sample (n=2,500). Fresh held-out validation (n=199, single AI
coder, not human): contraception-required sensitivity 0.988 event /
0.999 non-event, specificity 0.999 / 0.977; required 42.5% vs 43.9%,
difference sign not established. Dual-method (sensitivity 0.716) and
male-partner (0.778) rows undercount and stay descriptive/cautioned.
Right: pregnancy-withdrawal rate by classifier tier WITHIN event
trials only (1,471-trial worked-analysis base; weighted tier agreement
0.973 on fresh held-out) -- still not a causal strictness comparison
and must not be read as evidence that requirements fail or succeed
(see README panel caveats).
"""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

PKG = Path(__file__).resolve().parent.parent
t10 = pd.read_csv(PKG / "results/table10_contraception_strictness.csv")
t11 = pd.read_csv(PKG / "results/table11_tier_distribution_and_rates.csv")

show = ["preg_mention", "contra_required", "highly_effective", "dual_method",
        "pregnancy_test", "wocbp_mention", "male_partner_req",
        "post_tx_duration_specified"]
short = {"preg_mention": "Pregnancy mentioned (validated)",
         "contra_required": "Contraception required (v2)",
         "highly_effective": "'Highly effective' specified (v2)",
         "dual_method": "Dual method detected* (sens. 0.72)",
         "pregnancy_test": "Pregnancy test mentioned (validated)",
         "wocbp_mention": "WOCBP mentioned (validated)",
         "male_partner_req": "Male-partner req. detected* (sens. 0.78)",
         "post_tx_duration_specified": "Post-treatment duration specified (v2)"}
d = t10.set_index("component").loc[show].iloc[::-1]  # top = first listed

fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.8),
                         gridspec_kw={"width_ratios": [1.35, 1]})
y = np.arange(len(d))
axes[0].barh(y + 0.2, d.event_pct, height=0.38, color="#C44E52",
             label="Event trials (n=1,332)")
axes[0].barh(y - 0.2, d.nonevent_pct, height=0.38, color="#4C72B0",
             label="Non-event sample (n=2,500)")
for yi, (_, r) in zip(y, d.iterrows()):
    axes[0].text(r.event_pct + 1, yi + 0.2, f"{r.event_pct:.1f}%",
                 va="center", fontsize=8)
    axes[0].text(r.nonevent_pct + 1, yi - 0.2, f"{r.nonevent_pct:.1f}%",
                 va="center", fontsize=8)
axes[0].set_yticks(y, [short[c] for c in d.index], fontsize=9)
axes[0].set_xlabel("% of trials where classifier v2 detects component\n(* undercount, descriptive only; required sens. 0.988/0.999, spec. 0.999/0.977)")
axes[0].set_xlim(0, 74)
axes[0].set_title("Contraception requirements (classifier v2, fresh-validated)\nrequired 42.5% vs 43.9%, difference sign not established",
                  fontsize=10)
axes[0].legend(fontsize=8, loc="lower right", frameon=False)

x = np.arange(len(t11))
colors = ["#4C72B0", "#4C72B0", "#BBBBBB", "#C44E52", "#C44E52"]
axes[1].errorbar(x, t11.rate_per_1000_women,
                 yerr=[t11.rate_per_1000_women - t11.rate_ci_lo,
                       t11.rate_ci_hi - t11.rate_per_1000_women],
                 fmt="none", ecolor="#333333", capsize=4, lw=1.2)
axes[1].scatter(x, t11.rate_per_1000_women, s=70, c=colors, zorder=3)
for xi, (_, r) in zip(x, t11.iterrows()):
    axes[1].text(xi, r.rate_ci_hi + 0.35,
                 f"{r.rate_per_1000_women:.2f}\n({int(r.rate_base_trials)} trials)",
                 ha="center", fontsize=7.5)
axes[1].set_xticks(x, ["0\nnone", "1\npreg/test\nonly", "2\nmentioned\nno req.",
                       "3\nreq.\ngeneric", "4\nreq.\nspecified"],
                   fontsize=7.5)
axes[1].set_ylabel("Pregnancy-withdrawal events per 1,000\nwomen enrolled (within event trials only)")
# Max rate CI upper bound in table11 is 10.60; 13 leaves room for the
# two-line point labels without the former 0-20.5 empty top half.
axes[1].set_ylim(0, 13)
axes[1].set_xlim(-0.6, 4.6)
axes[1].set_title("Rate by classifier v2 tier (agreement 0.973)\nnot a causal strictness comparison\n(see caveats)",
                  fontsize=9.5)

fig.suptitle("Contraception requirements in eligibility text (classifier v2; snapshot 2026-12-29)",
             fontsize=11)
fig.tight_layout(rect=[0, 0, 1, 0.92])
out = PKG / "figures/fig3_contraception_strictness.png"
fig.savefig(out, dpi=200)
print("wrote", out)
plt.close(fig)
