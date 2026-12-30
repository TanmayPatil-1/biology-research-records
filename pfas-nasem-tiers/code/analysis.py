#!/usr/bin/env python3
"""NASEM PFAS tiers in NHANES 2017-2018 vs Aug 2021-Aug 2023.

Summed serum PFAS = 7 NASEM PFAS measured as 9 analytes (linear+branched
PFOA and PFOS counted separately, then summed): Me-PFOSA-AcOH (MeFOSAA),
PFHxS, n-PFOA, Sb-PFOA, PFDeA (PFDA), PFUA (PFUnDA), n-PFOS, Sm-PFOS, PFNA.
Tiers: <2, 2-<20, >=20 ng/mL (NASEM 2022).

Survey-weighted; Taylor-linearized SEs with masked strata/PSU
(SDMVSTRA/SDMVPSU), domain estimation retaining the full design.
Weights: WTSB2YR (2017-18, one-third subsample), WTSPF2YR (2021-23,
one-half subsample). Below-LLOD values keep the NCHS fill (LLOD/sqrt(2),
LLOD = 0.10 ng/mL for all 9 analytes in both cycles); sensitivities
re-fill with 0 and with LLOD. Aggregates only; no participant-level output.
"""
import argparse, json, math, os
import numpy as np
import pandas as pd

ANAL = ["LBXMPAH", "LBXPFHS", "LBXNFOA", "LBXBFOA", "LBXPFDE",
        "LBXPFUA", "LBXNFOS", "LBXMFOS", "LBXPFNA"]
FLAGS = {"LBXMPAH": "LBDMPAHL", "LBXPFHS": "LBDPFHSL", "LBXNFOA": "LBDNFOAL",
         "LBXBFOA": "LBDBFOAL", "LBXPFDE": "LBDPFDEL", "LBXPFUA": "LBDPFUAL",
         "LBXNFOS": "LBDNFOSL", "LBXMFOS": "LBDMFOSL", "LBXPFNA": "LBDPFNAL"}
NAMES = {"LBXMPAH": "Me-PFOSA-AcOH (MeFOSAA)", "LBXPFHS": "PFHxS",
         "LBXNFOA": "n-PFOA (linear)", "LBXBFOA": "Sb-PFOA (branched)",
         "LBXPFDE": "PFDeA (PFDA)", "LBXPFUA": "PFUA (PFUnDA)",
         "LBXNFOS": "n-PFOS (linear)", "LBXMFOS": "Sm-PFOS (branched)",
         "LBXPFNA": "PFNA"}
LLOD = 0.10


def load(data_dir, name):
    df = pd.read_sas(os.path.join(data_dir, name + ".xpt"), format="xport")
    df.columns = [c.upper() for c in df.columns]
    return df


def taylor_var(df, u):
    """Variance of a total of linearized values u under strata/PSU design."""
    d = pd.DataFrame({"s": df["SDMVSTRA"].values, "p": df["SDMVPSU"].values, "u": u})
    var = 0.0
    for _, g in d.groupby("s"):
        tot = g.groupby("p")["u"].sum()
        m = len(tot)
        if m > 1:
            var += m / (m - 1) * float(((tot - tot.mean()) ** 2).sum())
    return var


def domain_mean(df, y, w, dom):
    """Weighted domain mean/proportion with Taylor SE (full design retained)."""
    d = dom & df[y].notna() & df[w].notna() & (df[w] > 0)
    W = float(df.loc[d, w].sum())
    mu = float((df.loc[d, w] * df.loc[d, y]).sum() / W)
    u = np.zeros(len(df))
    idx = np.where(d.values)[0]
    u[idx] = df[w].values[idx] * (df[y].values[idx] - mu) / W
    se = math.sqrt(taylor_var(df, u))
    return {"n": int(d.sum()), "est": mu, "se": se,
            "lo": mu - 1.96 * se, "hi": mu + 1.96 * se}


def domain_total(df, y, w, dom):
    d = dom & df[y].notna() & df[w].notna() & (df[w] > 0)
    tot = float((df.loc[d, w] * df.loc[d, y]).sum())
    u = np.zeros(len(df))
    idx = np.where(d.values)[0]
    u[idx] = df[w].values[idx] * df[y].values[idx]
    se = math.sqrt(taylor_var(df, u))
    return {"est": tot, "se": se, "lo": tot - 1.96 * se, "hi": tot + 1.96 * se}


def wquantile(vals, wts, q):
    o = np.argsort(vals)
    v, w = np.asarray(vals)[o], np.asarray(wts)[o]
    cw = np.cumsum(w) / np.sum(w)
    return float(np.interp(q, cw, v))


def median_woodruff(df, y, w, dom):
    """Weighted median with Woodruff (CDF-inversion) 95% CI."""
    d = dom & df[y].notna() & df[w].notna() & (df[w] > 0)
    med = wquantile(df.loc[d, y].values, df.loc[d, w].values, 0.5)
    tmp = df.copy()
    tmp["_le"] = (tmp[y] <= med).astype(float)
    cdf = domain_mean(tmp, "_le", w, dom)
    lo_q = max(0.0, 0.5 - 1.96 * cdf["se"])
    hi_q = min(1.0, 0.5 + 1.96 * cdf["se"])
    return {"est": med,
            "lo": wquantile(df.loc[d, y].values, df.loc[d, w].values, lo_q),
            "hi": wquantile(df.loc[d, y].values, df.loc[d, w].values, hi_q),
            "n": int(d.sum())}


def wls(df, y, xcols, w, dom, strata_col="SDMVSTRA"):
    d = df[dom & df[y].notna() & df[w].notna() & (df[w] > 0)].dropna(subset=xcols).copy()
    X = np.column_stack([np.ones(len(d))] + [d[c].astype(float).values for c in xcols])
    yv, wv = d[y].astype(float).values, d[w].astype(float).values
    bread = np.linalg.inv((X.T * wv) @ X)
    beta = bread @ ((X.T * wv) @ yv)
    scores = X * (wv * (yv - X @ beta))[:, None]
    meat = np.zeros((X.shape[1], X.shape[1]))
    sd = pd.DataFrame(scores)
    sd["s"] = d[strata_col].values; sd["p"] = d["SDMVPSU"].values
    for _, g in sd.groupby("s"):
        tot = g.drop(columns=["s"]).groupby("p").sum().values
        m = len(tot)
        if m > 1:
            cen = tot - tot.mean(axis=0)
            meat += m / (m - 1) * (cen.T @ cen)
    se = np.sqrt(np.diag(bread @ meat @ bread))
    out = {name: {"beta": float(beta[i]), "se": float(se[i]),
                  "lo": float(beta[i] - 1.96 * se[i]), "hi": float(beta[i] + 1.96 * se[i])}
           for i, name in enumerate(["intercept"] + xcols)}
    out["_n"] = int(len(d))
    return out


def cycle(data_dir, demo_f, pfas_f, wcol):
    dm, pf = load(data_dir, demo_f), load(data_dir, pfas_f)
    d = dm.merge(pf, on="SEQN", how="inner")
    d["pfas_sum"] = d[ANAL].sum(axis=1, skipna=False)
    # LOD sensitivities: refill below-LLOD analytes with 0 / LLOD
    for lab, fill in [("sum_lod0", 0.0), ("sum_lodfull", LLOD)]:
        parts = []
        for a in ANAL:
            v = d[a].copy()
            v[d[FLAGS[a]] == 1] = fill
            parts.append(v)
        d[lab] = pd.concat(parts, axis=1).sum(axis=1, skipna=False)
    adult = (d["RIDAGEYR"] >= 20) & d["pfas_sum"].notna() & (d[wcol] > 0)
    out = {"pfas_rows": int(len(pf)), "merged_rows": int(len(d)),
           "adults_complete_n": int(adult.sum()),
           "adults_in_pfas_file_n": int((d["RIDAGEYR"] >= 20).sum()),
           # XPT encodes 0 as ~5e-79; weights <1 are zero weights
           "adults_positive_weight_n": int(((d["RIDAGEYR"] >= 20) & (d[wcol] >= 1)).sum()),
           "adults_weighted_no_pfas_n": int(((d["RIDAGEYR"] >= 20) & (d[wcol] >= 1)
                                             & d["pfas_sum"].isna()).sum()),
           "weight": wcol}
    out["median"] = median_woodruff(d, "pfas_sum", wcol, adult)
    ad = d[adult]
    out["p90"] = wquantile(ad["pfas_sum"].values, ad[wcol].values, 0.90)
    out["p95"] = wquantile(ad["pfas_sum"].values, ad[wcol].values, 0.95)
    for lab, cond in [("lt2", d["pfas_sum"] < 2),
                      ("mid_2to20", (d["pfas_sum"] >= 2) & (d["pfas_sum"] < 20)),
                      ("ge20", d["pfas_sum"] >= 20)]:
        d["_t"] = cond.astype(float)
        out[lab] = domain_mean(d, "_t", wcol, adult)
        tot = domain_total(d, "_t", wcol, adult)
        out[lab + "_millions"] = {k: v / 1e6 for k, v in tot.items()}
    d["_one"] = 1.0
    pop = domain_total(d, "_one", wcol, adult)
    out["represented_adult_millions"] = {k: v / 1e6 for k, v in pop.items()}
    # LOD sensitivity tiers/medians
    out["lod_sensitivity"] = {}
    for col in ["sum_lod0", "sum_lodfull"]:
        dd = d[adult]
        out["lod_sensitivity"][col] = {
            "median": wquantile(dd[col].values, dd[wcol].values, 0.5),
            "lt2_pct": 100 * float((dd[wcol] * (dd[col] < 2)).sum() / dd[wcol].sum()),
            "ge20_pct": 100 * float((dd[wcol] * (dd[col] >= 20)).sum() / dd[wcol].sum())}
    # analyte detection + geometric means (adults)
    out["analytes"] = {}
    for a in ANAL:
        d["_det"] = (d[FLAGS[a]] < 0.5).astype(float)  # XPT reads 0 as ~5e-79
        det = domain_mean(d, "_det", wcol, adult)
        dd = ad[ad[a] > 0]
        gm = float(np.exp(np.average(np.log(dd[a]), weights=dd[wcol])))
        out["analytes"][a] = {"name": NAMES[a], "detected_pct": 100 * det["est"],
                              "geometric_mean": gm}
    # subgroups: >=20 share and median (adults)
    d["ge20"] = (d["pfas_sum"] >= 20).astype(float)
    subs = {"male": d["RIAGENDR"] == 1, "female": d["RIAGENDR"] == 2,
            "age20_39": d["RIDAGEYR"] < 40,
            "age40_59": (d["RIDAGEYR"] >= 40) & (d["RIDAGEYR"] < 60),
            "age60p": d["RIDAGEYR"] >= 60,
            "NHWhite": d["RIDRETH3"] == 3, "NHBlack": d["RIDRETH3"] == 4,
            "NHAsian": d["RIDRETH3"] == 6, "Hispanic": d["RIDRETH3"].isin([1, 2])}
    out["subgroups"] = {}
    for k, m in subs.items():
        dom = adult & m
        if dom.sum() >= 50:
            g = domain_mean(d, "ge20", wcol, dom)
            out["subgroups"][k] = {"n": int(dom.sum()), "ge20": g,
                                   "median": wquantile(d.loc[dom, "pfas_sum"].values,
                                                       d.loc[dom, wcol].values, 0.5)}
    # teens 12-19 (context; NASEM tiers not age-specific in this record)
    teen = (d["RIDAGEYR"] >= 12) & (d["RIDAGEYR"] < 20) & d["pfas_sum"].notna() & (d[wcol] > 0)
    if teen.sum() >= 100:
        d["ge2"] = (d["pfas_sum"] >= 2).astype(float)
        out["teens12_19"] = {"n": int(teen.sum()),
                             "median": median_woodruff(d, "pfas_sum", wcol, teen),
                             "ge20": domain_mean(d, "ge20", wcol, teen),
                             "ge2": domain_mean(d, "ge2", wcol, teen)}
    return out, d, adult


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--figures-dir", default=None)
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)

    j, dj, adj = cycle(args.data_dir, "DEMO_J", "PFAS_J", "WTSB2YR")
    l, dl, adl = cycle(args.data_dir, "DEMO_L", "PFAS_L", "WTSPF2YR")
    R = {"nhanes_2017_2018": j, "nhanes_2021_2023": l}

    # pooled age/sex-adjusted cycle contrasts (strata made cycle-unique)
    pool = pd.concat([
        dj[adj].assign(cycle=0.0, wt=dj.loc[adj, "WTSB2YR"], strata2=dj.loc[adj, "SDMVSTRA"] + 1000),
        dl[adl].assign(cycle=1.0, wt=dl.loc[adl, "WTSPF2YR"], strata2=dl.loc[adl, "SDMVSTRA"])],
        ignore_index=True)
    pool["log_sum"] = np.log(pool["pfas_sum"])
    pool["female"] = (pool["RIAGENDR"] == 2).astype(float)
    pool["ge20"] = (pool["pfas_sum"] >= 20).astype(float)
    pool["lt2"] = (pool["pfas_sum"] < 2).astype(float)
    dom_all = pd.Series(True, index=pool.index)
    R["pooled_adjusted"] = {
        "log_sum_cycle": wls(pool, "log_sum", ["cycle", "RIDAGEYR", "female"], "wt", dom_all, "strata2"),
        "ge20_lpm_cycle": wls(pool, "ge20", ["cycle", "RIDAGEYR", "female"], "wt", dom_all, "strata2"),
        "lt2_lpm_cycle": wls(pool, "lt2", ["cycle", "RIDAGEYR", "female"], "wt", dom_all, "strata2")}

    # total cholesterol by tier, 2021-23 (unadjusted context only)
    tc = load(args.data_dir, "TCHOL_L")
    dl2 = dl.merge(tc[["SEQN", "LBXTC"]], on="SEQN", how="left")
    dl2["tc_ge200"] = np.where(dl2["LBXTC"] >= 200, 1.0,
                               np.where(dl2["LBXTC"].notna(), 0.0, np.nan))
    R["cholesterol_by_tier_2021_2023"] = {}
    for lab, cond in [("lt2", dl2["pfas_sum"] < 2),
                      ("mid_2to20", (dl2["pfas_sum"] >= 2) & (dl2["pfas_sum"] < 20)),
                      ("ge20", dl2["pfas_sum"] >= 20)]:
        dom = adl.reindex(dl2.index, fill_value=False) & cond
        R["cholesterol_by_tier_2021_2023"][lab] = {
            "tc_ge200": domain_mean(dl2, "tc_ge200", "WTSPF2YR", dom),
            "mean_tc": domain_mean(dl2, "LBXTC", "WTSPF2YR", dom)}

    with open(os.path.join(args.out_dir, "results.json"), "w") as f:
        json.dump(R, f, indent=1)

    rows = []
    for cyc, v in [("2017-2018", j), ("2021-2023", l)]:
        rows.append({"cycle": cyc, "n_adults": v["adults_complete_n"],
                     "median_ng_ml": v["median"]["est"],
                     "median_lo": v["median"]["lo"], "median_hi": v["median"]["hi"],
                     "p90": v["p90"],
                     "lt2_pct": 100 * v["lt2"]["est"], "lt2_lo": 100 * v["lt2"]["lo"],
                     "lt2_hi": 100 * v["lt2"]["hi"],
                     "mid_pct": 100 * v["mid_2to20"]["est"],
                     "ge20_pct": 100 * v["ge20"]["est"], "ge20_lo": 100 * v["ge20"]["lo"],
                     "ge20_hi": 100 * v["ge20"]["hi"],
                     "represented_adults_m": v["represented_adult_millions"]["est"],
                     "lt2_m": v["lt2_millions"]["est"], "ge20_m": v["ge20_millions"]["est"]})
    pd.DataFrame(rows).to_csv(os.path.join(args.out_dir, "headline.csv"), index=False)

    if args.figures_dir:
        make_figure(R, args.figures_dir)

    # ---- headline assertions (claimed values, rounding tolerance) ----
    def chk(name, got, want, tol):
        ok = abs(got - want) <= tol
        print(f"{'PASS' if ok else 'FAIL'} {name}: got {got:.4f}, claimed {want} (tol {tol})")
        assert ok, name
    chk("median 2017-18", j["median"]["est"], 8.67, 0.05)
    chk("median 2021-23", l["median"]["est"], 5.57, 0.05)
    chk("ge20% 2017-18", 100 * j["ge20"]["est"], 9.3, 0.15)
    chk("ge20% 2021-23", 100 * l["ge20"]["est"], 2.6, 0.15)
    chk("lt2% 2017-18", 100 * j["lt2"]["est"], 2.1, 0.15)
    chk("lt2% 2021-23", 100 * l["lt2"]["est"], 9.2, 0.15)
    chk("ge20 millions 2017-18", j["ge20_millions"]["est"], 21.1, 0.3)
    chk("ge20 millions 2021-23", l["ge20_millions"]["est"], 6.4, 0.3)
    chk("lt2 millions 2017-18", j["lt2_millions"]["est"], 4.7, 0.3)
    chk("lt2 millions 2021-23", l["lt2_millions"]["est"], 22.4, 0.3)
    print("All headline assertions passed.")
    print(json.dumps(rows, indent=1))


def make_figure(R, fig_dir):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    os.makedirs(fig_dir, exist_ok=True)
    j, l = R["nhanes_2017_2018"], R["nhanes_2021_2023"]
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.6))
    # left: tier shares stacked
    tiers = [("lt2", "<2 ng/mL", "#4C9F70"), ("mid_2to20", "2–<20 ng/mL", "#E8B54D"),
             ("ge20", "≥20 ng/mL", "#C0392B")]
    for i, v in enumerate([j, l]):
        bottom = 0
        for key, lab, col in tiers:
            pct = 100 * v[key]["est"]
            axes[0].bar(i, pct, bottom=bottom, color=col, label=lab if i == 0 else None)
            if pct > 4:
                axes[0].text(i, bottom + pct / 2, f"{pct:.1f}%", ha="center",
                             va="center", fontsize=9)
            bottom += pct
    axes[0].set_xticks([0, 1]); axes[0].set_xticklabels(["2017–2018\n(n=1,616)", "2021–2023\n(n=2,194)"])
    axes[0].set_ylabel("Adults ≥20 (%)"); axes[0].set_ylim(0, 100)
    axes[0].set_title("NASEM PFAS tier shares", fontsize=11)
    axes[0].legend(frameon=False, fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=3)
    # right: median + p90
    x = np.arange(2)
    med = [j["median"]["est"], l["median"]["est"]]
    err = [[med[0] - j["median"]["lo"], med[1] - l["median"]["lo"]],
           [j["median"]["hi"] - med[0], l["median"]["hi"] - med[1]]]
    axes[1].bar(x - 0.18, med, width=0.36, color="#2E5E8C", label="Median (95% CI)")
    axes[1].errorbar(x - 0.18, med, yerr=err, fmt="none", ecolor="black", capsize=3)
    axes[1].bar(x + 0.18, [j["p90"], l["p90"]], width=0.36, color="#9DB8D2", label="90th percentile")
    for i, v in enumerate([j, l]):
        axes[1].text(i - 0.18, med[i] + 0.4, f"{med[i]:.2f}", ha="center", fontsize=9)
        axes[1].text(i + 0.18, v["p90"] + 0.4, f"{v['p90']:.2f}", ha="center", fontsize=9)
    axes[1].axhline(20, color="#C0392B", ls="--", lw=1)
    axes[1].text(1.45, 20.4, "20 ng/mL tier cut", color="#C0392B", fontsize=8, ha="right")
    axes[1].axhline(2, color="#4C9F70", ls="--", lw=1)
    axes[1].set_xticks(x); axes[1].set_xticklabels(["2017–2018", "2021–2023"])
    axes[1].set_ylabel("Summed PFAS (ng/mL)"); axes[1].set_ylim(0, 23)
    axes[1].set_title("Median and 90th percentile", fontsize=11)
    axes[1].legend(frameon=False, fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=2)
    fig.tight_layout()
    fig.savefig(os.path.join(fig_dir, "fig1_tiers_median.png"), dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
