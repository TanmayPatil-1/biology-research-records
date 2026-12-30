#!/usr/bin/env python3
"""Falls "increased risk" pool sizing in BRFSS 2023, replicated in 2020.

Primary estimand (common complete-case domain, age >=65): share meeting
USPSTF 2024's pragmatic identification routes as measurable in BRFSS --
history-only (>=1 fall in past 12 months) versus history-or-mobility
(any fall OR current serious difficulty walking/climbing stairs).
Injurious / recurrent / recurrent-or-injurious are severity strata shown
for scale; they are NOT USPSTF eligibility definitions.

Complete case = valid FALL12MN, valid injury item if a faller, valid
DIFFWALK. Weighted with _LLCPWT; Taylor-linearised SEs with _STSTR strata
(respondent is the PSU within stratum in these files; verified against
_PSU-cluster SEs in audit). Ratio CIs use paired linearisation.
Aggregates only; no participant-level output.
Usage: python3 code/analysis.py <scratch_data_dir>
"""
import csv, datetime, hashlib, json, os, sys
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "..", "results")
COLS = ["_STATE", "_AGE80", "SEXVAR", "FALL12MN", "FALLINJ5", "FALLINJ4",
        "DIFFWALK", "_LLCPWT", "_STSTR", "_PSU"]
LABELS = {
    "injurious": "Injurious fall >=1 (severity stratum)",
    "recurrent": "Recurrent falls >=2 (severity stratum)",
    "high_recurrent_or_injurious": "Recurrent or injurious (partial World-high proxy)",
    "any_fall": "Any fall >=1 (history-only)",
    "union_fall_or_diffwalk": "Any fall or serious difficulty walking/climbing stairs (history-or-mobility, partial)",
    "single_noninjurious": "Exactly one fall, not injurious",
    "diffwalk_only_nonfaller": "Serious difficulty walking/climbing, no fall (discordant cell)",
}

def load(path):
    parts = []
    for chunk in pd.read_sas(path, format="xport", chunksize=20000):
        if "FALL12MN" not in chunk.columns:
            raise SystemExit("FALL12MN absent: falls items not fielded this year")
        cols = [c for c in COLS if c in chunk.columns]
        parts.append(chunk[cols].astype("float64").copy())
    df = pd.concat(parts, ignore_index=True)
    if "FALLINJ5" not in df.columns and "FALLINJ4" in df.columns:
        df = df.rename(columns={"FALLINJ4": "FALLINJ5"})
    return df

def design_var(z, strata):
    codes, _ = pd.factorize(strata)
    z = np.asarray(z, float)
    n = np.bincount(codes).astype(float)
    s = np.bincount(codes, weights=z)
    ss = np.bincount(codes, weights=z * z)
    ok = n > 1
    return float((n[ok] / (n[ok] - 1) * (ss[ok] - s[ok] ** 2 / n[ok])).sum())

def wmean(y, w, strata, domain):
    y = np.asarray(y, float); w = np.asarray(w, float)
    domain = np.asarray(domain, bool)
    W = w[domain].sum(); num = (w[domain] * y[domain]).sum()
    p = num / W
    z = np.zeros(len(y)); z[domain] = w[domain] * (y[domain] - p) / W
    se = float(np.sqrt(design_var(z, strata)))
    return (dict(n=int(domain.sum()), weighted_denominator_m=float(W / 1e6),
                 pct=float(100 * p), se_pp=float(100 * se),
                 ci95_lo=float(100 * (p - 1.96 * se)),
                 ci95_hi=float(100 * (p + 1.96 * se)),
                 weighted_people_m=float(num / 1e6)), z, p)

def analyse(year, scratch):
    path = os.path.join(scratch, f"LLCP{year}.XPT")
    df = load(path)
    age = df["_AGE80"].values; w = df["_LLCPWT"].values.astype(float)
    strata = df["_STSTR"].values; fall = df["FALL12MN"].values.astype(float)
    inj = df["FALLINJ5"].values.astype(float); diff = df["DIFFWALK"].values.astype(float)
    sex = df["SEXVAR"].values.astype(float); state = df["_STATE"].values.astype(float)
    ge65 = age >= 65
    valid_fall = np.isin(fall, list(range(1, 77)) + [88])
    faller = (fall >= 1) & (fall <= 76)
    valid_inj = (~faller & valid_fall) | (faller & np.isin(inj, list(range(1, 77)) + [88]))
    valid_diff = np.isin(diff, [1, 2])
    complete = ge65 & valid_fall & valid_inj & valid_diff
    defs = {
        "injurious": (inj >= 1) & (inj <= 76),
        "recurrent": (fall >= 2) & (fall <= 76),
        "any_fall": faller,
        "diffwalk": diff == 1,
    }
    defs["high_recurrent_or_injurious"] = defs["recurrent"] | defs["injurious"]
    defs["union_fall_or_diffwalk"] = defs["any_fall"] | defs["diffwalk"]
    defs["single_noninjurious"] = (fall == 1) & ~defs["injurious"]
    defs["diffwalk_only_nonfaller"] = ~faller & defs["diffwalk"]
    order = ["injurious", "recurrent", "high_recurrent_or_injurious",
             "any_fall", "union_fall_or_diffwalk",
             "single_noninjurious", "diffwalk_only_nonfaller"]
    rows, pools, zs, ps = [], {}, {}, {}
    for name in order:
        r, z, p = wmean(defs[name], w, strata, complete)
        pools[name] = r; zs[name] = z; ps[name] = p
        rows.append(dict(year=year, section="headline_age65_complete_case",
                         definition=name, label=LABELS[name], group="age>=65", **r))
    def ratio(a, b):
        z = zs[a] / ps[a] - zs[b] / ps[b]
        se = float(np.sqrt(design_var(z, strata))); r = ps[a] / ps[b]
        return dict(ratio=float(r), ci95=[float(r * np.exp(-1.96 * se)),
                                          float(r * np.exp(1.96 * se))])
    ratios = {
        "history_or_mobility_over_history_only": ratio("union_fall_or_diffwalk", "any_fall"),
        "any_fall_over_recurrent_or_injurious": ratio("any_fall", "high_recurrent_or_injurious"),
        "cross_construct_union_over_injurious": ratio("union_fall_or_diffwalk", "injurious"),
        "cross_tier_union_over_recurrent_or_injurious": ratio("union_fall_or_diffwalk", "high_recurrent_or_injurious"),
    }
    # Sex: crude + direct age-standardised (65-69/70-74/75-79/80+,
    # standard = pooled complete-case weighted band shares).
    bands = [(65, 69), (70, 74), (75, 79), (80, 200)]
    alpha = np.array([w[complete & (age >= lo) & (age <= hi)].sum() for lo, hi in bands])
    alpha = alpha / alpha.sum()
    sex_out = {}
    for name in order[:5]:
        y = defs[name]; entry = {}; std = {}
        for sx, lab in [(1, "male"), (2, "female")]:
            r, _, _ = wmean(y, w, strata, complete & (sex == sx))
            entry[lab + "_crude"] = r
            rows.append(dict(year=year, section="sex_age65", definition=name,
                             label=LABELS[name], group=lab, **r))
            p_std, z_std = 0.0, np.zeros(len(y))
            for (lo, hi), a in zip(bands, alpha):
                _, zz, pp = wmean(y, w, strata,
                                  complete & (sex == sx) & (age >= lo) & (age <= hi))
                p_std += a * pp; z_std += a * zz
            se = float(np.sqrt(design_var(z_std, strata)))
            entry[lab + "_age_std"] = dict(pct=float(100 * p_std), se_pp=float(100 * se))
            std[lab] = (z_std, p_std)
        entry["f_over_m_crude"] = float(entry["female_crude"]["pct"] / entry["male_crude"]["pct"])
        z = std["female"][0] / std["female"][1] - std["male"][0] / std["male"][1]
        se = float(np.sqrt(design_var(z, strata))); rr = std["female"][1] / std["male"][1]
        entry["f_over_m_age_std"] = dict(ratio=float(rr),
            ci95=[float(rr * np.exp(-1.96 * se)), float(rr * np.exp(1.96 * se))])
        sex_out[name] = entry
    # Age bands, descriptive only.
    for lo, hi in [(45, 54), (55, 59), (60, 64), (65, 69), (70, 74), (75, 79), (80, 200)]:
        dom = (age >= lo) & (age <= hi) & valid_fall & valid_inj & valid_diff
        group = "age80plus" if lo == 80 else f"age{lo}-{hi}"
        for name in order[:5]:
            r, _, _ = wmean(defs[name], w, strata, dom)
            rows.append(dict(year=year, section="age_band", definition=name,
                             label=LABELS[name], group=group, **r))
    missing = {}
    for name, valid in [("FALL12MN", valid_fall), ("DIFFWALK", valid_diff)]:
        m = ge65 & ~valid
        missing[name] = dict(n=int(m.sum()),
            pct_unweighted=float(100 * m.sum() / ge65.sum()),
            pct_weighted=float(100 * w[m].sum() / w[ge65].sum()))
    m = ge65 & faller & ~valid_inj
    missing["injury_item_among_fallers"] = dict(n=int(m.sum()),
        fallers_n=int((ge65 & faller).sum()),
        pct_of_fallers_unweighted=float(100 * m.sum() / max((ge65 & faller).sum(), 1)))
    states = sorted(int(s) for s in np.unique(state[~np.isnan(state)]))
    terr = complete & np.isin(state, [66, 72, 78])
    us = complete & ~np.isin(state, [66, 72, 78])
    us_any, _, _ = wmean(defs["any_fall"], w, strata, us)
    us_union, _, _ = wmean(defs["union_fall_or_diffwalk"], w, strata, us)
    out = dict(year=year, n_records=int(len(df)), states_present=states,
        n_age65plus=int(ge65.sum()), weighted_age65plus_m=float(w[ge65].sum() / 1e6),
        n_complete=int(complete.sum()),
        weighted_complete_m=float(w[complete].sum() / 1e6),
        territories_complete_n=int(terr.sum()),
        territories_weighted_m=float(w[terr].sum() / 1e6),
        pools=pools, ratios=ratios, sex=sex_out, missing_age65=missing,
        union_increment_pp=float(pools["union_fall_or_diffwalk"]["pct"] - pools["any_fall"]["pct"]),
        sensitivity_excluding_territories=dict(
            any_fall_pct=us_any["pct"], union_pct=us_union["pct"],
            ratio=float(us_union["pct"] / us_any["pct"])))
    return out, rows

def main():
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr); return 2
    scratch = sys.argv[1]
    years = {}
    all_rows = []
    for year in (2023, 2020):
        out, rows = analyse(year, scratch)
        years[str(year)] = out; all_rows.extend(rows)
        p = out["pools"]; r = out["ratios"]["history_or_mobility_over_history_only"]
        print(f"{year}: any {p['any_fall']['pct']:.2f}% union "
              f"{p['union_fall_or_diffwalk']['pct']:.2f}% ratio {r['ratio']:.3f} "
              f"[{r['ci95'][0]:.3f}, {r['ci95'][1]:.3f}] n_complete={out['n_complete']}")
    os.makedirs(RESULTS, exist_ok=True)
    fields = ["year", "section", "definition", "label", "group", "n",
              "weighted_denominator_m", "pct", "se_pp", "ci95_lo", "ci95_hi",
              "weighted_people_m"]
    with open(os.path.join(RESULTS, "falls_increased_risk_pool_results.csv"), "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        wr.writeheader()
        for r in all_rows:
            wr.writerow({k: (round(v, 4) if isinstance(v, float) else v)
                         for k, v in r.items()})
    manifest = []
    mp = os.path.join(scratch, "download_manifest.json")
    if os.path.exists(mp):
        manifest = json.load(open(mp))
    summary = dict(
        record="falls-increased-risk-pool", status="Preliminary",
        headline="USPSTF pragmatic history-or-mobility vs history-only pool, BRFSS age>=65 complete case",
        geography="2023: 48 states + DC + Guam/Puerto Rico/US Virgin Islands in public file; Kentucky and Pennsylvania absent. 2020: 50 states + DC + Guam/Puerto Rico. Weighted counts are participating-area complete-case counts, not US totals.",
        denominator="Common complete case per year: valid FALL12MN, valid injury item if faller, valid DIFFWALK; age>=65 (_AGE80).",
        years={y: dict(
            n_age65plus=years[y]["n_age65plus"], n_complete=years[y]["n_complete"],
            weighted_complete_m=round(years[y]["weighted_complete_m"], 3),
            pools={k: dict(pct=round(v["pct"], 2), ci95_lo=round(v["ci95_lo"], 2),
                           ci95_hi=round(v["ci95_hi"], 2),
                           weighted_people_m=round(v["weighted_people_m"], 2))
                   for k, v in years[y]["pools"].items()},
            ratios={k: dict(ratio=round(v["ratio"], 3), ci95_lo=round(v["ci95"][0], 3),
                            ci95_hi=round(v["ci95"][1], 3))
                    for k, v in years[y]["ratios"].items()},
            union_increment_pp=round(years[y]["union_increment_pp"], 2),
            sex_f_over_m_age_std={k: dict(
                ratio=round(v["f_over_m_age_std"]["ratio"], 3),
                ci95_lo=round(v["f_over_m_age_std"]["ci95"][0], 3),
                ci95_hi=round(v["f_over_m_age_std"]["ci95"][1], 3))
                for k, v in years[y]["sex"].items()},
        ) for y in years})
    with open(os.path.join(RESULTS, "summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1)
    meta = dict(record="falls-increased-risk-pool", status="Preliminary",
        datasets="CDC BRFSS 2023 LLCP2023 and 2020 LLCP2020 public-use files",
        download=manifest, years=years,
        weight="_LLCPWT",
        se_method="Taylor linearisation, strata _STSTR, respondent PSU within stratum; paired ratio CIs on log scale",
        generated_utc=datetime.datetime.now(datetime.timezone.utc).date().isoformat(),
        software=dict(python=sys.version.split()[0], numpy=np.__version__,
                      pandas=pd.__version__))
    with open(os.path.join(RESULTS, "meta.json"), "w") as fh:
        json.dump(meta, fh, indent=1)
    print("wrote results CSV, summary.json, meta.json")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
