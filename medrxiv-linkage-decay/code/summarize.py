#!/usr/bin/env python3
"""Combine census + validation aggregates; proper sensitivity correction.
Detection channel for unlinked-but-published = title/Europe only: Crossref
relation is the server's own link (199-200/200 controls, 0-2/300 unpub), so
union sensitivity in controls must NOT be used. p_true_unpub =
detected_title_europe / title_europe_sensitivity_controls + relation_only."""
import json, math, random
B = "../results/"
census = json.load(open(B+"census_checkpoint.json"))
V = {y: json.load(open(f"{B}validation_{y}.json")) for y in (2021,2022,2023,2024)}
rng = random.Random(1); rows = {}
for y, v in V.items():
    u, c, raw = v["unpub"], v["pub_controls"], v["raw_rate"]
    det = (u["union"]-u["rel_only"])/u["n"]; sens = (c["union"]-c["rel_only"])/c["n"]
    p_true = det/sens + u["rel_only"]/u["n"]; corr = raw+(1-raw)*p_true
    sims = []
    for _ in range(20000):
        du = sum(rng.random() < det for _ in range(u["n"]))/u["n"]
        se = sum(rng.random() < sens for _ in range(c["n"]))/c["n"]
        if se: sims.append(raw+(1-raw)*(du/se+u["rel_only"]/u["n"]))
    sims.sort()
    rows[y] = dict(n_cohort=v["n_cohort"], raw_rate=raw,
        unpub_n=u["n"], unpub_union=u["union"], unpub_union_rate=u["union_rate"],
        unpub_union_ci95=u["union_ci95"], relation_unpub=u["relation"],
        title_strict_unpub=u["title_strict"], europe_unpub=u["europe"],
        controls_n=c["n"], relation_controls=c["relation"],
        title_europe_sensitivity_controls=round(sens,4),
        p_true_published_among_unpub_est=round(p_true,4),
        corrected_lower_bound=v["corrected_lower"],
        corrected_sens_adj=round(corr,4),
        corrected_ci95_bootstrap=[round(sims[500],4), round(sims[19500],4)],
        match_year_unpub=u["match_year_dist"], match_year_controls=c["match_year_dist"],
        failed_calls_unpub=u["failed_calls"], failed_calls_controls=c["failed_calls"])
def fisher(a,b,c,d):
    n=a+b+c+d
    def prob(x): return math.comb(a+c,x)*math.comb(b+d,a+b-x)/math.comb(n,a+b)
    lo,hi=max(0,a-d),min(a+b,a+c); p0=prob(a)
    return sum(prob(x) for x in range(lo,hi+1) if prob(x)<=p0*1.0000001)
raw_gap = rows[2021]["raw_rate"]-rows[2023]["raw_rate"]
corr_gap = rows[2021]["corrected_sens_adj"]-rows[2023]["corrected_sens_adj"]
lb_gap = rows[2021]["corrected_lower_bound"]-rows[2023]["corrected_lower_bound"]
out = dict(pull_date="2026-12-30", cohorts=rows,
    census_monthly={y: census[str(y)]["by_doi_month"] for y in rows},
    category_standardized=census["category_standardized"],
    decomposition_2021_vs_2023=dict(
        raw_gap_pp=round(100*raw_gap,2), corrected_gap_pp=round(100*corr_gap,2),
        corrected_gap_lower_bound_pp=round(100*lb_gap,2),
        linkage_component_pp=round(100*(raw_gap-corr_gap),2),
        linkage_share_of_raw_gap=round((raw_gap-corr_gap)/raw_gap,4),
        fisher_unpub_union_p=fisher(16,284,90,210)))
json.dump(out, open(B+"results.json","w"), indent=1)
print(json.dumps(out["decomposition_2021_vs_2023"], indent=1))
for y,r in rows.items(): print(y, r["raw_rate"], r["corrected_lower_bound"], r["corrected_sens_adj"], r["corrected_ci95_bootstrap"])
