"""Independent arithmetic checks of the aggregate export, standard library only."""
import csv
import itertools
import json
from math import exp, isclose, sqrt
from pathlib import Path

BASE = Path(__file__).resolve().parent


def rows(filename):
    with (BASE / filename).open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def check(value, msg):
    if not value:
        raise ValueError(msg)


def close(a, b, tol=1e-7):
    check(isclose(float(a), float(b), abs_tol=tol, rel_tol=tol), f"{a} vs {b}")


def zero(fn, a, b):
    check(fn(a) > 0 > fn(b), "decreasing root not bracketed")
    for _ in range(58):
        mid = (a+b)/2
        if fn(mid) > 0:
            a = mid
        else:
            b = mid
    return (a+b)/2


def independent_slope(x, w, y):
    # Profile out the intercept. No Newton solver or derivative code is shared.
    def intercept(b):
        return zero(lambda a: sum(y)-sum(k/(1+exp(-a-b*t)) for k,t in zip(w,x)), -30, 30)

    def score(b):
        a = intercept(b)
        return sum(t * (v-k/(1+exp(-a-b*t))) for t,k,v in zip(x,w,y))

    return zero(score, -1, 1)


def main():
    cycles = {int(r["start"]): r for r in rows("data/cycles.csv")}
    ys = [1999, 2001, 2003, 2005, 2009, 2011, 2015, 2017]
    old = {2005, 2009, 2017}
    m = {(r["group"], int(r["start"])): r for r in rows("data/moments.csv")}
    paper = {(r["group"], int(r["start"])): r for r in rows("data/paper.csv")}
    obs = {(r["group"], int(r["start"])): r for r in rows("results/agreement.csv")}
    trends = {(r["coding"], r["group"], r["band"]): r for r in rows("results/trends.csv")}
    grades = ["unilateral", "mild", "moderate", "ge50"]
    errors, exact, cases = [], 0, 0
    for (g,y), r in paper.items():
        records = [m[g,k] for k in ([y] if y else ys) if (g,k) in m]
        for key in ["n", "cases"]:
            if r[key]:
                check(sum(int(d[key]) for d in records) == int(r[key]), (g,y,key))
                if key == "cases":
                    cases += 1
        pct = 100*sum(float(d["Y"]) for d in records)/sum(float(d["W"]) for d in records)
        close(pct, obs[g,y]["pct"])
        if r["percent"]:
            if abs(pct-float(r["percent"])) > .05000001:
                errors.append((g,y))
            else:
                exact += 1
        if g == "all":
            for side in ["low", "high"]:
                close(round(float(obs[g,y]["t_full_df_"+side]), 1), r[side])
    check(set(errors) == {("age70",2009),("work_no",2009),("ge50",2005),("ge50",2009)},
          "unexpected disagreement")
    check((exact,cases)==(211,215), "coverage")
    for y in ys:
        for key in ["cases", "Y"]:
            close(sum(float(m[g,y][key]) for g in grades[1:]), m["all",y][key])
    print("PASS all extracted sample and case counts, 211/215 point cells, nine overall intervals.")
    print("Recorded point discrepancies:", errors)

    w = [float(m["all",y]["W"]) for y in ys]
    h = [float(m["all",y]["Y"]) for y in ys]
    close(sum(h)/sum(w), .1907049012)
    close(sum(v for y,v in zip(ys,w) if y in old)/sum(w), .069462782)
    close(sum(float(cycles[y]["full_mec70"]) for y in ys) /
          sum(float(cycles[y]["full_mec20"]) for y in ys), .1240069897)
    check(sum(int(cycles[y]["df"]) for y in ys) == 122, "masked design")
    context = json.loads((BASE/"data/paper_context.json").read_text())
    scheme = {"printed":context["codes"], "rank":list(range(1,9)),
              "calendar":[1,2,3,4,6,7,9,10]}
    for label,x in scheme.items():
        slope = independent_slope(x,w,h)
        close(slope, trends[label,"all","combined"]["slope"])
        center = sum(a*b for a,b in zip(x,w))/sum(w)
        # Check every rounding corner using the published one-decimal rates.
        smallest = min(sum((t-center)*k*(float(paper["all",y]["percent"])+sign*.05)/100
                           for t,k,y,sign in zip(x,w,ys,signs))/sum(w)
                       for signs in itertools.product([-1,1],repeat=8))
        close(smallest, next(r for r in rows("results/score.csv")
                             if r["coding"] == label)["minimum_score_from_rounded_cells"])
        check(smallest > 0, "possible decrease")
        for band in ("20-69", "70+"):
            ix = [i for i,y in enumerate(ys) if (y in old) == (band == "70+")]
            b = independent_slope(*[[z[i] for i in ix] for z in (x,w,h)])
            close(b, trends[label,"all",band]["slope"])
            check(b < 0, "band sign")
    print("PASS weighted level, older share, nine profile fits and 768 rounding corners.")

    for s in rows("results/selection.csv"):
        year = int(s["start"])
        a,b = m["all",year],m["pta",year]
        def ratio(d):
            p = float(d["Y"])/float(d["W"])
            return p, (float(d["Vyy"])+p*p*float(d["Vww"])-2*p*float(d["Vwy"]))/float(d["W"])**2
        p,v = ratio(a)
        q,u = ratio(b)
        close(s["delta_pp"], 100*(q-p))
        close(s["se_pp"],100*sqrt(v+u-2*float(cycles[year]["cov_7_4"])))
        for field in ("added","added_cases"):
            close(s[field],cycles[year][field])
    check(int(cycles[2017]["added"]) == 189 and int(cycles[2017]["added_cases"]) == 180, "2017")
    close(float(cycles[2017]["added_8k_no_response"]),183)
    print("PASS paired design SEs and seven-to-four frequency contrasts, including overlapping release.")

    z = context["t2_pct_age70to79_among_cases"]
    a = context["t2_pct_age70to79_among_normal"]
    q = float(paper["all",2009]["percent"])
    # Bayes odds relationship, independent of the hearing reconstruction.
    values = []
    for s in itertools.product([-.05,.05],repeat=3):
        odds = ((z+s[0])/(a+s[1])) * (q+s[2])/(100-q-s[2])
        values.append(100/(1+1/odds))
    check(min(values)<float(obs["age70",2009]["pct"])<max(values)<
          float(paper["age70",2009]["percent"])-.05, "cross-table conflict")
    print(f"PASS rounded Table 2/3 envelope {min(values):.4f}–{max(values):.4f}%.")


if __name__ == "__main__":
    main()
