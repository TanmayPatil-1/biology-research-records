#!/usr/bin/env python3
"""NHANES sexual-identity Spanish-ACASI instrument break, 2009-2016.

Reads public NHANES XPT files (DEMO/SXQ, cycles F/G/H/I) from --data
(scratch outside the package), writes aggregate estimates only to
--out/sexual-identity-spanish-break_results.csv. No participant rows
are written. Survey-weighted (WTMEC2YR), Taylor-linearised SEs over
cycle-unique SDMVSTRA strata and SDMVPSU, computed on each domain
subset (see README Limitations for this approximation).
"""
import argparse
import os

import numpy as np
import pandas as pd

CYCLES = [("F", "2009-10"), ("G", "2011-12"), ("H", "2013-14"), ("I", "2015-16")]


def wmean(df, y, w="WTMEC2YR"):
    """Weighted mean with Taylor SE; returns (estimate, se, n) as proportions."""
    d = df.dropna(subset=[y, w])
    d = d[d[w] > 0]
    if len(d) == 0:
        return (np.nan, np.nan, 0)
    total_w = d[w].sum()
    mu = (d[w] * d[y]).sum() / total_w
    u = d[w] * (d[y] - mu) / total_w
    var = 0.0
    for _, idx in d.groupby("STR").groups.items():
        ps = u.loc[idx].groupby(d.loc[idx, "SDMVPSU"]).sum()
        n_psu = len(ps)
        if n_psu > 1:
            var += n_psu / (n_psu - 1) * ((ps - ps.mean()) ** 2).sum()
    return mu, float(np.sqrt(var)), len(d)


def load_cycle(data_dir, suf, label):
    demo = pd.read_sas(os.path.join(data_dir, f"DEMO_{suf}.xpt"))
    sxq = pd.read_sas(os.path.join(data_dir, f"SXQ_{suf}.xpt"))
    d = demo.merge(sxq, on="SEQN", how="left", suffixes=("", "_sx"))
    d["cyc"] = suf
    d["cycle_label"] = label
    d["STR"] = suf + "_" + d["SDMVSTRA"].astype(str)
    if suf == "I":  # 2015-16 harmonised wording: SXQ296 (M) / SXQ295 (F)
        ident = d["SXQ296"].where(d["RIAGENDR"] == 1, d["SXQ295"])
        d["cat"] = np.select(
            [ident == 2, ident == 1, ident == 3, ident == 4,
             ident == 6, ident == 7, ident == 9],
            ["straight", "gayles", "bi", "something",
             "idk_answer", "refused", "dk"], default="missing")
    else:  # 2009-14 wording: SXQ292 (M) / SXQ294 (F)
        ident = d["SXQ292"].where(d["RIAGENDR"] == 1, d["SXQ294"])
        d["cat"] = np.select(
            [ident == 1, ident == 2, ident == 3, ident == 4,
             ident == 5, ident == 7, ident == 9],
            ["straight", "gayles", "bi", "something",
             "notsure", "refused", "dk"], default="missing")
    beh = d["SXQ809"].where(d["RIAGENDR"] == 1, d["SXQ709"])
    d["ever_ss"] = np.where(beh == 1, 1.0, np.where(beh == 2, 0.0, np.nan))
    d["any_nonresp"] = np.where(d["SXD021"].isin([1, 2, 7, 9]),
                                 d["SXD021"].isin([7, 9]).astype(float), np.nan)
    # ACASI language: AIALANG in 2009-10, AIALANGA from 2011-12
    # (1 = English, 2 = Spanish, 3 = other; see README gate note).
    d["acasi_lang"] = d["AIALANG"] if suf == "F" else d["AIALANGA"]
    if suf == "F":
        d["foreign"] = np.where(d["DMDBORN2"].isin([2, 4, 5]), 1.0,
                                 np.where(d["DMDBORN2"] == 1, 0.0, np.nan))
    else:
        d["foreign"] = np.where(d["DMDBORN4"] == 2, 1.0,
                                 np.where(d["DMDBORN4"] == 1, 0.0, np.nan))
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True, help="scratch dir with XPT files")
    ap.add_argument("--out", required=True, help="output dir for aggregate CSV")
    args = ap.parse_args()

    df = pd.concat([load_cycle(args.data, s, lab) for s, lab in CYCLES],
                   ignore_index=True)
    ad = df[(df["RIDAGEYR"] >= 18) & (df["RIDAGEYR"] <= 59)
            & (df["RIDSTATR"] == 2)].copy()  # examined, age 18-59
    ad["resp"] = (ad["cat"] != "missing").astype(float)
    r = ad[ad["cat"] != "missing"].copy()  # identity respondents (incl. refused/DK codes)
    for c in ["straight", "gayles", "bi", "something", "notsure",
              "idk_answer", "refused", "dk"]:
        r[c] = (r["cat"] == c).astype(float)
    r["lgb"] = r["gayles"] + r["bi"]
    r["nonspec"] = r["something"] + r["notsure"] + r["idk_answer"] \
        + r["refused"] + r["dk"]
    r["uncertain"] = r["notsure"] + r["idk_answer"]  # "not sure" -> "I don't know the answer"
    r["span_acasi"] = (r["acasi_lang"] == 2).astype(float)

    rows = []

    def add(measure, group, period, est):
        mu, se, n = est
        rows.append({"measure": measure, "group": group, "period": period,
                     "n": n, "est_pct": round(100 * mu, 4),
                     "se_pct": round(100 * se, 4)})

    def add_diff(measure, group, period, a, b):
        # Independent cycles: SE of difference from component SEs.
        rows.append({"measure": measure, "group": group, "period": period,
                     "n": a[2] + b[2],
                     "est_pct": round(100 * (a[0] - b[0]), 4),
                     "se_pct": round(100 * float(np.hypot(a[1], b[1])), 4)})

    def pooled(d):
        p = d[d["cyc"].isin(list("FGH"))].copy()
        p["WTMEC2YR"] = p["WTMEC2YR"] / 3.0  # 3 cycles pooled
        return p

    cats = ["straight", "gayles", "bi", "lgb", "something", "uncertain",
            "refused", "dk", "nonspec"]
    # Eligibility / response, and overall category shares by cycle.
    for suf, lab in CYCLES:
        add("identity_response_rate", "examined_18_59", lab,
            wmean(ad[ad["cyc"] == suf], "resp"))
        n_exam = len(ad[ad["cyc"] == suf])
        rows.append({"measure": "examined_count", "group": "examined_18_59",
                     "period": lab, "n": n_exam, "est_pct": float(n_exam),
                     "se_pct": np.nan})
        for c in cats:
            add(f"share_{c}", "all_respondents", lab,
                wmean(r[r["cyc"] == suf], c))
        add("ever_same_sex_partner", "all_examined_18_59", lab,
            wmean(ad[ad["cyc"] == suf], "ever_ss"))
        add("placebo_sxd021_dk_refused", "all_examined_18_59", lab,
            wmean(ad[ad["cyc"] == suf], "any_nonresp"))
        gc = r[(r["cyc"] == suf) & ((r["straight"] + r["lgb"]) == 1)]
        add("share_lgb_classified_denominator", "straight_or_lgb_only", lab,
            wmean(gc, "lgb"))
    pre = pooled(r)
    for c in cats:
        add(f"share_{c}", "all_respondents", "pooled_2009_14", wmean(pre, c))
        add_diff(f"change_{c}_pp", "all_respondents",
                 "2015_16_minus_pooled_2009_14",
                 wmean(r[r["cyc"] == "I"], c), wmean(pre, c))
    # Placebo breaks between pre-2015 cycles (nonspecific).
    for a, b, lab in [("G", "F", "2011_12_minus_2009_10"),
                      ("H", "G", "2013_14_minus_2011_12")]:
        add_diff("change_nonspec_pp", "all_respondents", lab,
                 wmean(r[r["cyc"] == a], "nonspec"),
                 wmean(r[r["cyc"] == b], "nonspec"))

    # Headline split: ACASI language.
    lang_groups = {"english_acasi": r[r["acasi_lang"] == 1],
                   "spanish_acasi": r[r["acasi_lang"] == 2],
                   "other_language_acasi": r[r["acasi_lang"] == 3]}
    changes = {}
    for gname, g in lang_groups.items():
        for suf, lab in CYCLES:
            add("share_nonspec", gname, lab, wmean(g[g["cyc"] == suf], "nonspec"))
        gp = pooled(g)
        for c in ["nonspec", "uncertain", "straight", "lgb", "something"]:
            add(f"share_{c}", gname, "pooled_2009_14", wmean(gp, c))
            add(f"share_{c}", gname, "2015-16", wmean(g[g["cyc"] == "I"], c))
            add_diff(f"change_{c}_pp", gname, "2015_16_minus_pooled_2009_14",
                     wmean(g[g["cyc"] == "I"], c), wmean(gp, c))
        a = wmean(g[g["cyc"] == "I"], "nonspec")
        b = wmean(gp, "nonspec")
        changes[gname] = (a[0] - b[0], float(np.hypot(a[1], b[1])))
        # Behaviour within identity group, 2015-16.
        gi = g[g["cyc"] == "I"]
        add("ever_same_sex_partner", gname + "_nonspec_respondents", "2015-16",
            wmean(gi[gi["nonspec"] == 1], "ever_ss"))
        add("ever_same_sex_partner", gname + "_straight_respondents", "2015-16",
            wmean(gi[gi["straight"] == 1], "ever_ss"))
    # Difference-in-differences, Spanish vs English nonspecific change.
    did = changes["spanish_acasi"][0] - changes["english_acasi"][0]
    did_se = float(np.hypot(changes["spanish_acasi"][1],
                            changes["english_acasi"][1]))
    rows.append({"measure": "did_nonspec_spanish_minus_english_pp",
                 "group": "spanish_vs_english_acasi",
                 "period": "2015_16_minus_pooled_2009_14",
                 "n": 1255 + 441 + 9401 + 2904,
                 "est_pct": round(100 * did, 4),
                 "se_pct": round(100 * did_se, 4)})
    # Spanish share of respondents and approximate contribution to national jump.
    share_sp = wmean(r[r["cyc"] == "I"], "span_acasi")
    add("share_spanish_acasi", "all_respondents", "2015-16", share_sp)
    contrib = share_sp[0] * changes["spanish_acasi"][0]
    rows.append({"measure": "approx_contribution_spanish_to_national_jump_pp",
                 "group": "spanish_acasi",
                 "period": "2015_16_minus_pooled_2009_14", "n": share_sp[2],
                 "est_pct": round(100 * contrib, 4), "se_pct": np.nan})

    # Spanish-ACASI by sex.
    for sex, lab in [(1, "spanish_acasi_men"), (2, "spanish_acasi_women")]:
        g = r[(r["acasi_lang"] == 2) & (r["RIAGENDR"] == sex)]
        add("share_nonspec", lab, "pooled_2009_14", wmean(pooled(g), "nonspec"))
        add("share_nonspec", lab, "2015-16",
            wmean(g[g["cyc"] == "I"], "nonspec"))

    # Corroborating gradients (nonspecific, pooled pre vs 2015-16).
    grad = {
        "foreign_born": r[r["foreign"] == 1],
        "us_born": r[r["foreign"] == 0],
        "mexican_american": r[r["RIDRETH1"] == 1],
        "nonhispanic_white": r[r["RIDRETH1"] == 3],
        "english_acasi_foreign_born": r[(r["acasi_lang"] == 1)
                                        & (r["foreign"] == 1)],
    }
    e25 = r[r["RIDAGEYR"] >= 25]
    grad["less_than_high_school_age25_59"] = e25[e25["DMDEDUC2"].isin([1, 2])]
    grad["more_than_high_school_age25_59"] = e25[e25["DMDEDUC2"].isin([4, 5])]
    for gname, g in grad.items():
        add("share_nonspec", gname, "pooled_2009_14",
            wmean(pooled(g), "nonspec"))
        add("share_nonspec", gname, "2015-16",
            wmean(g[g["cyc"] == "I"], "nonspec"))
        add_diff("change_nonspec_pp", gname, "2015_16_minus_pooled_2009_14",
                 wmean(g[g["cyc"] == "I"], "nonspec"),
                 wmean(pooled(g), "nonspec"))

    out = pd.DataFrame(rows, columns=["measure", "group", "period", "n",
                                      "est_pct", "se_pct"])
    # Guard: any duplicated key must carry identical values, then dedupe.
    dup = out[out.duplicated(["measure", "group", "period"], keep=False)]
    for _, grp in dup.groupby(["measure", "group", "period"]):
        assert grp[["n", "est_pct"]].drop_duplicates().shape[0] == 1, grp
    out = out.drop_duplicates(["measure", "group", "period"],
                              keep="first").reset_index(drop=True)
    os.makedirs(args.out, exist_ok=True)
    path = os.path.join(args.out, "sexual-identity-spanish-break_results.csv")
    out.to_csv(path, index=False)
    print(f"wrote {path} ({len(out)} aggregate rows)")
    for _, row in out.iterrows():
        print(f"{row['measure']} | {row['group']} | {row['period']} | "
              f"n={row['n']} | {row['est_pct']:.2f} (SE {row['se_pct']:.2f})"
              if pd.notna(row["se_pct"]) else
              f"{row['measure']} | {row['group']} | {row['period']} | "
              f"n={row['n']} | {row['est_pct']:.2f} (SE n/a)")


if __name__ == "__main__":
    main()
