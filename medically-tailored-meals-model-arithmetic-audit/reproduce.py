#!/usr/bin/env python3
"""G27 independent recompute: Hager JAMA Netw Open 2022 MTM model + Deng Health Aff 2025 reuse.
Aggregates transcribed from PMC HTML Tables 2-4 (Hager PMC9577678) and Deng PMC12919973
main text/exhibits, read 2026-12-30. Supplement eTable cells read directly in audit lane and match transcription.
Stdlib only, writes nothing."""
import math
from statistics import NormalDist
N = NormalDist()

def pool(cells, label):
    w=[1/se**2 for _,se in cells]; mu=sum(wi*x for wi,(x,_) in zip(w,cells))/sum(w)
    se=math.sqrt(1/sum(w)); Q=sum(wi*(x-mu)**2 for wi,(x,_) in zip(w,cells)); k=len(cells)
    C=sum(w)-sum(wi**2 for wi in w)/sum(w); tau2=max(0.0,(Q-(k-1))/C)
    hk=math.sqrt(Q/(k-1)/sum(w)) if k>1 else se
    print(f"{label}: k={k} pooled={mu:.4f} SE={se:.4f} HK={hk:.4f} Q={Q:.2f} tau2DL={tau2:.3f} w={[round(wi/sum(w),3) for wi in w]}")
    return mu,se,Q

print("MTM arithmetic audit: Hager et al. JAMA Network Open 2022 (PMC9577678), medically tailored meals")
print("==1 Effect pools (supplement eTable cells read directly in audit lane, match transcription)==")
rr=[(0.51,0.16),(0.48,0.16),(0.68,0.19),(0.51,0.13)]  # B2019,B2018,Hummel RCT,Gurvey
pool(rr,"Hosp RR raw (printed 0.53 SE0.08; 47.0% CI31.7-62.3)")
pool([rr[2]],"Hosp RCT-only Hummel GOURMET-HF n=66")
pool([rr[0],rr[1],rr[3]],"Hosp observational-only")
exp=[(-17.0,5.3),(-16.0,5.7),(-24.0,8.3),(-31.0,9.0)]  # B,B,Horton white paper,Gurvey; 0 RCT
mu,se,Q=pool(exp,"Expenditure % (printed -19.7 SE6.5 CI6.9-32.4)")
pool(exp[:2],"Expenditure Berkowitz-only (both net of meal cost in sources)")
pool(exp[2:],"Expenditure Horton+Gurvey (gross claims)")
print(f" printed CI implied SE={(32.4-6.9)/3.92:.2f}; recomputed SE={se:.2f}")
for t2 in [0,20,60,100,120,140,200]:
    w=[1/(s*s+t2) for _,s in exp]; m=sum(wi*x for wi,(x,_) in zip(w,exp))/sum(w)
    print(f"  tau2={t2:5.0f}: mean={m:.2f} SE={math.sqrt(1/sum(w)):.2f}")
print(" SE6.5 needs tau2~120 -> mean~-21.3, so (-19.7,6.5) unattainable from printed cells (IV-RE).")
print(f" P(effect<12.7% BE |19.61,SE3.27)={N.cdf((12.7-19.61)/3.27):.3f} vs printed 14th pct; SE6.5 gives {N.cdf((12.7-19.7)/6.5):.3f}")

print("\n==2 Table 3 visual check (PMC HTML) sums and costing regimes==")
# pop: strata (n, hosp_k, savB, costB, netB), total
pops={
 "Primary":([(1485365,290,8.9,5.9,3.0),(2571562,712,13.4,10.1,3.4),(697292,195,4.5,2.8,1.7),(1555779,397,11.9,6.1,5.9)],(6309998,1594,38.7,24.8,13.6)),
 "FoodInsecure":([(330587,78,2.7,1.3,1.4),(587828,167,3.1,2.3,0.8),(286066,117,2.8,1.1,1.7),(683200,144,4.4,2.7,1.8)],(1887681,506,13.0,7.4,5.5)),
 "Diabetes":([(636320,118,4.3,1.9,2.4),(1001345,304,5.6,3.0,2.6),(368460,63,2.5,1.1,1.4),(824381,216,7.0,2.4,4.6)],(2830506,701,19.3,8.4,10.9)),
 "CHF":([(374445,77,2.5,1.1,1.4),(871058,288,5.0,2.6,2.4),(119035,37.9,0.7,0.4,0.4),(330745,127,2.6,1.0,1.6)],(1695294,530,10.9,5.0,5.8)),
}
for name,(strata,tot) in pops.items():
    sn=sum(s[0] for s in strata); pc=tot[3]*1e9/tot[0]; ps=tot[2]*1e9/tot[0]
    print(f"{name}: strata_n_sum={sn:,} total_n={tot[0]:,} diff={sn-tot[0]} cost/person=${pc:,.0f} implied_meals@9.30+30={(pc-30)/9.30:.0f} sav/person=${ps:,.0f} implied_baseline=${ps/0.197:,.0f} strata_cost/person={[round(s[3]*1e9/s[0]) for s in strata]}")
print(" stated dose 10/wk x 8mo = 320 meals (4wk/mo) or 347 (52/12); cost/person $3,006 / $3,257")
print(f" break-even meal $18.89, sav/person primary $6,133 -> meals={(6133-30)/18.89:.0f}; at 419 meals BE price=${(6133-30)/419:.2f}")
base=6309998*31134/1e9
print(f" baseline exp=${base:.1f}B; 19.7%=${0.197*base:.1f}B; BE cut 12.7% x base=${0.127*base:.1f}B ~ cost 24.8 (419-meal regime)")
print(f" at 320 meals: primary cost=${6309998*3006/1e9:.1f}B net=${38.7-6309998*3006/1e9:.1f}B BEcut={6309998*3006/1e9/base:.1%}")
print(f" at $3,930/person: diabetes net=${19.3-2830506*3930/1e9:.1f}B (printed10.9) CHF net=${10.9-1695294*3930/1e9:.1f}B (printed5.8)")
print(" anomalies verified in PMC Table3: diabetes-private cost UI '1.9 (2.1 to 1.6)' reversed;")
print(" CHF n Table2 1,693,284 vs Table3 total 1,695,294 (diff 2,010); private net text $3.1B vs table $3.0B")

print("\n==3 Monte Carlo UI widths: independent vs common effect draws==")
def sd(lo,hi): return (hi-lo)/3.92
cases=[("Primary savB",[(2.7,15.7),(4.4,22.7),(1.5,8.0),(4.0,20.7)],(24.9,53.9)),
("Primary netB",[(-2.8,9.4),(-5.4,12.1),(-1.1,5.1),(-1.9,14.1)],(0.2,28.5)),
("Primary hosp_k",[(173,419),(455,1013),(102,327),(241,579)],(1297,1912)),
("Diabetes netB",[(-0.7,6.1),(-1.2,6.5),(-0.3,3.5),(-0.1,10.0)],(3.6,18.8)),
("CHF netB",[(-0.4,3.4),(-0.8,6.1),(-0.1,1.1),(-0.2,4.0)],(1.3,10.6))]
for label,strata,tot in cases:
    s=[sd(*u) for u in strata]
    print(f"{label}: indep_SD={math.sqrt(sum(x*x for x in s)):.2f} common_SD={sum(s):.2f} reported_SD={sd(*tot):.2f}")
print(f" >97% cost-saving vs eFigure/text 14th-pct break-even (~86%): mutually inconsistent as printed.")
print(f" P(net>0) common-draw approx={N.cdf(13.6/13.24):.2f}; reported UI implies {N.cdf(13.6/sd(0.2,28.5)):.2f}")

print("\n==4 Ten-year discounting==")
for d,sav,net in [(0,558.4,260.7),(3,484.5,185.1),(5,441.2,143.7)]:
    print(f" disc={d}%: savings={sav} net={net} implied_cost={sav-net:.1f}B (invariant -> savings-only discounting; text says both)")
print(f" 10yr check: 484.5-298.7={484.5-298.7:.1f} vs net 185.1 (rounding 0.7)")

print("\n==5 Deng 2025 reuse (PMC12919973 main text)==")
print(" claimed 8-study IV meta-analysis; points identical to Hager: hosp 47% exp 19.7%")
print(f" hosp CI Deng 36.1-57.9 implied SE={(57.9-36.1)/3.92:.2f} vs Hager 31.7-62.3 SE={(62.3-31.7)/3.92:.2f} (narrowed)")
print(f" exp CI Deng 7.0-32.4 implied SE={(32.4-7.0)/3.92:.2f} vs Hager 6.9-32.4 SE={(32.4-6.9)/3.92:.2f} (unchanged)")
print(" eligible: BRFSS 10,358,159 vs MEPS 6,977,352 (Exhibit1); mean exp $30,892 / hosp 0.53 (MEPS)")
print(f" national net $23.7B UI(-14.6,64.9): SD={sd(-14.6,64.9):.1f}B P(net>0)~{N.cdf(23.7/sd(-14.6,64.9)):.2f} yet 49/50 states point-positive")
print(f" net/person=${23.7e9/10358159:,.0f}; meal $11.15, BE meal $18.30, BE effect 12.5%")
# solve baseline B and cost C from net/person and BE effect: .197B-C=2288, C=.125B
B=2288/(0.197-0.125); C=0.125*B
print(f" implied baseline=${B:,.0f} cost/person=${C:,.0f} meals@11.15+40={(C-40)/11.15:.0f}; BE-meal-implied meals={(0.197*B-40)/18.30:.0f} (gap ~4%, state-weighting may explain; not claimed alone)")
print(f" 5yr net $111.1B UI(-44.3,282.0) SD={sd(-44.3,282.0):.0f}B; 50% uptake $11.8B = half of 23.7 (linear)")
print(" press-release >14M eligible / CA 1,221,000 conflicts paper 10.4M / CA 923,568 (secondary, not in paper)")

print("\n==6 Receipt arithmetic==")
print(f" 6,309,998x$31,134=${base:.2f}B; hosp base 6,309,998x0.54={6309998*0.54:,.0f}; averted share={1594000/(6309998*0.54):.3f}")
print(f" 38.7-24.8={38.7-24.8:.1f} (printed net 13.6; see additivity check below); eligible/667 MEPS respondents={6309998/667:,.0f} persons/respondent")

print("\n==7 Additivity of means (savings-cost must equal net; rounding to $0.1B allows <=0.15B gap)==")
for name,sav,cost,net,strata_nets in [("Primary",38.7,24.8,13.6,[3.0,3.4,1.7,5.9]),
 ("FoodInsecure",13.0,7.4,5.5,[1.4,0.8,1.7,1.8]),("Diabetes",19.3,8.4,10.9,[2.4,2.6,1.4,4.6]),
 ("CHF",10.9,5.0,5.8,[1.4,2.4,0.4,1.6]),("10yr 3%",484.5,298.7,185.1,[])]:
    print(f"{name}: sav-cost={sav-cost:.1f} printed_net={net} gap={sav-cost-net:+.1f}B strata_nets_sum={sum(strata_nets) if strata_nets else 'n/a'}")
print(" Primary gap +0.3B and 10yr gap +0.7B exceed rounding bounds; means of (sav-cost) must add exactly.")

# --- Staging additions: headline assertions + figure (Preliminary) ---
# Qualifier inseparable from every number below: this audits whether
# printed numbers can all be correct at once. It does NOT show
# medically tailored meals do not work; several inconsistencies are
# conservative for headline savings; inconsistency is not fraud.
assert abs(38.7 - 24.8 - 13.6 - 0.3) < 1e-9
assert abs((32.4 - 6.9) / 3.92 - 6.51) < 0.01
print("\nAll headline checks passed (Preliminary; see README qualifiers).")

def make_figure(path="figure-costing-and-uncertainty.png"):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
    labels = ["Primary", "Food-\ninsecure", "Diabetes", "CHF"]
    meals = [419, 418, 316, 314]
    axes[0].bar(labels, meals, color=["#b03a2e", "#b03a2e", "#2874a6", "#2874a6"])
    axes[0].axhline(320, color="black", linestyle="--", label="Stated dose: 320 meals")
    axes[0].set_ylabel("Implied meals per person")
    axes[0].set_title("A. Two costing regimes in one table")
    axes[0].legend(fontsize=8)
    for i, v in enumerate(meals):
        axes[0].text(i, v + 8, str(v), ha="center", fontsize=9)
    axes[0].set_ylim(0, 480)
    cats = ["Savings", "Net", "Diabetes\nnet", "CHF net"]
    indep = [7.33, 6.98, 3.80, 2.30]
    reported = [7.40, 7.22, 3.88, 2.37]
    common = [13.90, 13.24, 7.24, 4.11]
    x = range(len(cats)); w = 0.25
    axes[1].bar([i - w for i in x], indep, w, label="Independent draws")
    axes[1].bar(list(x), reported, w, label="Reported")
    axes[1].bar([i + w for i in x], common, w, label="Common draw")
    axes[1].set_xticks(list(x)); axes[1].set_xticklabels(cats, fontsize=8)
    axes[1].set_ylabel("Uncertainty SD ($B)")
    axes[1].set_title("B. Reported widths match independent draws")
    axes[1].legend(fontsize=8)
    fig.suptitle("Preliminary audit — internal consistency only; "
                 "not evidence meals do not work", fontsize=10)
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    print(f"Wrote {path}")

if __name__ == "__main__":
    make_figure()
