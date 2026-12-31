"""Standard-library audit of the released aggregate tables."""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "results"


def read(name):
    with (ROOT/(name+".csv")).open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def check(ok, message):
    if not ok:
        raise ValueError(message)


def equal(a,b):
    check(math.isclose(float(a),float(b),abs_tol=1e-7,rel_tol=1e-8),f"{a} vs {b}")


def main():
    index = {(r["start"],r["rule"],r["age_adjusted"]):r for r in read("rules")}
    check(len(index)==90,"15 rules by three years and two weightings")
    for (year,rule,adj),r in index.items():
        equal(int(r["n4"])-int(r["n7"]),r["added"])
        equal(float(r["rate4"])-float(r["rate7"]),r["delta_pp"])
        if rule=="strict":
            equal(r["added_with_666"],r["added"])
            equal(index[year,"strict_outside_666_ok",adj]["n7"],r["n4"])
            equal(index[year,"strict_outside_666_ok",adj]["delta_pp"],0)
    for x in read("quality_counts"):
        yr=x["start"]
        equal(x["over_10_or_missing"],0)
        equal(index[yr,"strict_repeat","0"]["n4"],
              int(x["complete_with_pta4"])-int(x["exactly_10"]))
    print("PASS eligibility nesting, 1 kHz exclusions and outside-PTA code-666 accounting.")
    weights=[8725574,7414559,4900234+4259173]
    ref=[n/sum(weights) for n in weights]
    for r,w in zip(read("standard"),ref):
        equal(r["weight"],w)
    cells=read("age_cells")
    for year,rule in {(r["start"],r["rule"]) for r in cells}:
        zz=[r for r in cells if r["start"]==year and r["rule"]==rule]
        check([r["age"] for r in zz]==["70-74","75-79","80+"],"age order")
        for suffix in ("7","4"):
            cum=sum(float(r["W"+suffix]) for r in zz)
            for which,wt in [("0",[float(r["W"+suffix])/cum for r in zz]),("1",ref)]:
                estimate=sum(w*float(r["rate"+suffix]) for r,w in zip(zz,wt))
                equal(estimate,index[year,rule,which]["rate"+suffix])
        variance=sum(a*b*float(z[k]) for a,z in zip(ref,zz)
                     for b,k in zip(ref,["cov70","cov75","cov80"]))
        equal(100*math.sqrt(variance), index[year,rule,"1"]["se_pp"])
    print("PASS direct age standardization and paired variance from all 12 age covariance matrices.")
    for r in read("contrasts"):
        a=index[r["start"],r["rule"],r["age_adjusted"]]
        b=index[r["end"],r["rule"],r["age_adjusted"]]
        equal(float(b["delta_pp"])-float(a["delta_pp"]),r["delta_pp"])
        equal(float(r["change4_pp"])-float(r["change7_pp"]),r["delta_pp"])
        equal(float(a["se_pp"])**2+float(b["se_pp"])**2,float(r["se_pp"])**2)
    print("PASS all 60 cross-cycle paired contrasts and variances.")
    for k,v in zip(["adult_n","pta4_n","invalid_6_or_8"],[10575,9343,315]):
        equal(sum(int(r[k]) for r in read("prior")),v)
    print("PASS Wang et al. 2026 eligibility counts for the separate G, I, P comparison.")
    for key,val in dict(n7=523,n4=657,added=134,added_cases=129,added_with_8k666=133).items():
        equal(index["2017","strict","0"][key],val)
    print("PASS 2017–18 strict case counts and code distribution.")


if __name__=="__main__":
    main()
