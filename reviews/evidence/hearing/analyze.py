"""Analyze aggregate moments from extract.py. No access to microdata or network."""
import argparse
import csv
import itertools
import json
import math
from pathlib import Path

import numpy as np
from scipy.special import expit
from scipy.stats import t

BASE = Path(__file__).resolve().parent
GRADES = ("unilateral", "mild", "moderate", "ge50")
YOUNG = [1999, 2001, 2003, 2011, 2015]
OLD = [2005, 2009, 2017]
YEARS = sorted(YOUNG + OLD)
EXT = 2020  # separate 2017–March 2020 release


def read(path):
    with path.open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def write(path, items):
    with path.open("w", newline="", encoding="utf8") as f:
        w = csv.DictWriter(f, fieldnames=items[0].keys(), lineterminator="\n")
        w.writeheader()
        for v in items:
            w.writerow({k: format(q, ".10g") if isinstance(q, (float, np.floating)) else q
                        for k, q in v.items()})


def load(directory):
    moments = {}
    for r in read(directory/"moments.csv"):
        year = int(r.pop("start"))
        group = r.pop("group")
        moments[group, year] = {k: float(v) for k, v in r.items()}
    cy = {int(r["start"]): r for r in read(directory/"cycles.csv")}
    pub = {(r["group"], int(r["start"])): r for r in read(directory/"paper.csv")}
    c = json.loads((directory/"paper_context.json").read_text())
    return moments, cy, pub, c


def estimate(cells):
    # Independent NHANES masked variance strata across these cycles.
    v = {k: sum(r[k] for r in cells) for k in cells[0]}
    p = v["Y"] / v["W"]
    variance = (v["Vyy"] - 2*p*v["Vwy"] + p*p*v["Vww"]) / v["W"]**2
    return int(v["n"]), int(v["cases"]), p, variance


def fit(cells, x, df):
    """Weighted logit with design sandwich from per-cycle PSU covariance matrices."""
    x = np.array(x, dtype=float)
    w, y, vww, vwy, vyy = (np.array([v[key] for v in cells])
                            for key in ["W", "Y", "Vww", "Vwy", "Vyy"])
    if len(cells) < 2 or not np.ptp(x):
        raise ValueError("Insufficient support for trend.")
    X = np.column_stack([np.ones(len(x)), x - x.mean()])
    theta = np.zeros(2)
    for _ in range(50):
        p = expit(X @ theta)
        H = (X.T * (w*p*(1-p))) @ X
        step = np.linalg.solve(H, X.T @ (y - p*w))
        theta += step
        if max(abs(step)) < 1e-12:
            break
    else:
        raise ValueError("No logit convergence")
    inv = np.linalg.inv(H)
    meat = (X.T * (vyy - 2*p*vwy + p*p*vww)) @ X
    se = math.sqrt((inv @ meat @ inv)[1, 1])
    slope = theta[1]
    z = slope / se
    critical = t.ppf(.975, df)
    return dict(slope=slope, se=se, odds_ratio=np.exp(slope),
                or_low=np.exp(slope-critical*se), or_high=np.exp(slope+critical*se),
                df=df, p_t=2*t.sf(abs(z), df))


def covariance(x, p, w):
    return np.average((x-np.average(x, weights=w)) * p, weights=w)


def score_decomposition(m, pub, coding):
    """Decompose the intercept-only score per unit weight by the two eligibility bands."""
    x = np.array([coding[y] for y in YEARS], dtype=float)
    w = np.array([m["all", y]["W"] for y in YEARS])
    p = np.array([m["all", y]["Y"] for y in YEARS])/w
    within = 0.
    for band in (YOUNG, OLD):
        k = np.isin(YEARS, band)
        within += w[k].sum()/w.sum() * covariance(x[k], p[k], w[k])
    printed = np.array([float(pub["all", y]["percent"]) for y in YEARS])/100
    bound = np.average(np.abs(x-np.average(x, weights=w)), weights=w)*.0005
    exact = covariance(x, p, w)
    return dict(score=exact, within=within, between=exact-within,
                minimum_score_from_rounded_cells=covariance(x, printed, w)-bound)


def bayes(pub, ctx):
    # T2 conditions on hearing status. Recover prevalence in the age 70–79 domain.
    p = float(pub["all", 2009]["percent"])
    h, n = (ctx["t2_pct_age70to79_among_"+k] for k in ("cases", "normal"))
    corners = [100*a*b/(a*b+(100-a)*c) for i, j, k in itertools.product([-.05, .05], repeat=3)
               for a, b, c in [(p+i, h+j, n+k)]]
    return min(corners), max(corners)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=BASE/"data")
    parser.add_argument("--out", type=Path, default=BASE/"results")
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    m, cycles, pub, ctx = load(args.data)
    printed = dict(zip(YEARS, ctx["codes"]))
    calendar = {y: (y-1999)//2 + 1 for y in YEARS}
    rank = {y: i+1 for i, y in enumerate(YEARS)}

    def rows(group, ys=YEARS):
        return [m[group, y] for y in ys if (group, y) in m]

    def pct(g, y):
        return 100*estimate(rows(g, [y]))[2]

    def design(ys):
        return sum(int(cycles[y]["df"]) for y in ys)

    comparisons = []
    for (group, y), p in pub.items():
        n, cases, value, v = estimate(rows(group, [y] if y else YEARS))
        # Normal approximation is descriptive for comparison with the paper.
        comparisons.append(dict(group=group, start=y, n=n, published_n=p["n"], cases=cases,
                                published_cases=p["cases"], pct=100*value, published_pct=p["percent"],
                                normal_low=100*(value-1.96*math.sqrt(v)),
                                normal_high=100*(value+1.96*math.sqrt(v)),
                                t_full_df_low=100*(value-t.ppf(.975, design(YEARS))*math.sqrt(v)),
                                t_full_df_high=100*(value+t.ppf(.975, design(YEARS))*math.sqrt(v)),
                                paper_low=p["low"], paper_high=p["high"],
                                pct_difference_pp=100*value-float(p["percent"]) if p["percent"] else ""))
    write(args.out/"agreement.csv", comparisons)

    trends, decompositions = [], []
    for code, num in [("printed", printed), ("calendar", calendar), ("rank", rank)]:
        decompositions.append(dict(coding=code, **score_decomposition(m, pub, num)))
        labels = [g for g, y in pub if y == 0] if code == "printed" else ["all"]
        labels += ["pta", "two_year", "mec_only", "strict_age", "repeat7"]
        for band, ys in [("combined", YEARS), ("20-69", YOUNG), ("70+", OLD)]:
            for g in labels:
                use = [y for y in ys if (g, y) in m]
                if len(use) < 2 or (band != "combined" and g.startswith("age")):
                    continue
                pv = pub.get((g, 0), {}).get("p_reported", "") if band == "combined" else ""
                trends.append(dict(group=g, band=band, coding=code, years=len(use),
                                   reported_p=pv, **fit(rows(g, use), [num[y] for y in use],
                                                        design(use))))
    write(args.out/"trends.csv", trends)
    write(args.out/"score.csv", decompositions)

    selection, diffs, interactions = [], {}, []
    for y in YEARS + [EXT]:
        c = cycles[y]
        n, cases, a, va = estimate(rows("all", [y]))
        nn, cc, b, vb = estimate(rows("pta", [y]))
        vd = va + vb - 2*float(c["cov_7_4"])
        delta, se = 100*(b-a), 100*math.sqrt(vd)
        diffs[y] = delta, se**2, va, vb
        crit = t.ppf(.975, int(c["df"]))
        margin = crit*se
        alt = {g: pct(g, y) for g in ("drop8", "only666", "exam7", "exam4", "repeat7", "repeat4")}
        selection.append(dict(start=y, band=c["band"], n7=n, cases7=cases, pct7=100*a, n4=nn,
                              cases4=cc, pct4=100*b, low7=100*(a-crit*math.sqrt(va)),
                              high7=100*(a+crit*math.sqrt(va)), low4=100*(b-crit*math.sqrt(vb)),
                              high4=100*(b+crit*math.sqrt(vb)), delta_pp=delta, se_pp=se, low=delta-margin,
                              high=delta+margin, added=nn-n, added_cases=cc-cases,
                              added_no_response=c["added_no_response"],
                              added_8k_no_response=c["added_8k_no_response"], **alt))
        if c["band"] == "70+":
            for pair, first, second in [("sex", "men", "women"), ("age", "70", "80")]:
                k = f"var_{pair}_"
                a7, b7, a4, b4 = [pct(f"selection{r}_{g}", y) for r in [7, 4]
                                  for g in [first, second]]
                delta = (a4-b4)-(a7-b7)
                margin = t.ppf(.975, int(c["df"]))*100*math.sqrt(float(c[k+"delta"]))
                interactions.append(dict(start=y, first=first, second=second, first7=a7,
                                         second7=b7, first4=a4, second4=b4,
                                         gap7=a7-b7, gap4=a4-b4, gap_change=delta,
                                         low=delta-margin, high=delta+margin))
    write(args.out/"selection.csv", selection)
    write(args.out/"subgroup_sensitivity.csv", interactions)
    contrasts = []
    for y, z in [(2005, 2017), (2009, 2017), (1999, 2015)]:
        for label, change, v in [
            ("all", pct("all", z)-pct("all", y), 10000*(diffs[y][2]+diffs[z][2])),
            ("pta", pct("pta", z)-pct("pta", y), 10000*(diffs[y][3]+diffs[z][3])),
            ("pta_minus_all", diffs[z][0]-diffs[y][0], diffs[z][1]+diffs[y][1]),
        ]:
            margin = t.ppf(.975, design([y, z]))*math.sqrt(v)
            contrasts.append(dict(start=y, end=z, contrast=label, change_pp=change,
                                  low=change-margin, high=change+margin))
    write(args.out/"contrasts.csv", contrasts)

    denominator = []
    for g in ["all", "pta", "strict_age", "two_year", "mec_only", "repeat7"]:
        n, cases, pooled, v = estimate(rows(g))
        older = sum(r["W"] for r in rows(g, OLD)) / sum(r["W"] for r in rows(g))
        denominator.append(dict(group=g, n=n, cases=cases, pct=100*pooled,
                                se=100*math.sqrt(v), weight70_pct=100*older,
                                young_pct=100*estimate(rows(g, YOUNG))[2],
                                old_pct=100*estimate(rows(g, OLD))[2]))
    write(args.out/"weights.csv", denominator)
    def total(name, ys):
        return sum(float(cycles[y][name]) for y in ys)
    full = total("full_mec70", YEARS) / total("full_mec20", YEARS)
    band = total("band_mec", OLD) / total("band_mec", YEARS)
    header = {"pooled_mec_share70_pct": full*100, "restricted_mec_share70_pct": band*100,
              "T2_T3_implied_2009_age70_79_pct_bounds": bayes(pub, ctx),
              "T3_reported_age70_79_2009_pct": float(pub["age70", 2009]["percent"]),
              "T3_reconstructed_age70_79_2009_pct": pct("age70", 2009),
              "full_design_df": design(YEARS)}
    (args.out/"diagnostics.json").write_text(json.dumps(header, indent=2)+"\n")
    print(f"Matched-weight reconstruction {denominator[0]['pct']:.5f}%")
    print(f"Age 70+ pooled mass {denominator[0]['weight70_pct']:.5f}%")
    print(f"2017–18 PTA-only eligibility adds {diffs[2017][0]:.3f} percentage points.")


if __name__ == "__main__":
    main()
