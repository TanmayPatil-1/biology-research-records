"""Second implementation of age-band selection and main inference.

Use the same public files and download checks as extract.py. No published
aggregates are used to select a participant or define the outcome.
"""
import argparse
import io
import math

import numpy as np
import pandas as pd
from scipy.optimize import root

from extract import accessor, BASE


def variance(d, u):
    # Design as a direct sum over PSUs within strata, retaining domain zeros.
    ps = d.assign(linear=u).groupby(["SDMVSTRA", "SDMVPSU"]).linear.sum()
    return sum(len(z)*z.var(ddof=1) for _,z in ps.groupby(level=0))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--refresh", action="store_true")
    src.add_argument("--inputs")
    args = parser.parse_args()
    raw = accessor(BASE / args.inputs if args.inputs else None)
    table = pd.read_csv(BASE/"results"/"selection.csv").set_index("start")
    blocks = []
    for i, (y, letter) in enumerate(zip([1999,2001,2003,2005,2009,2011,2015,2017], "ABCDFGIJ")):
        def file(stem):
            source = f"{stem}_{letter}" if i else ("AUX1" if stem == "AUX" else stem)
            return pd.read_sas(io.BytesIO(raw(source+".xpt")), format="xport").set_index("SEQN")
        # Explicit within-cycle age rule, DEMO as the left table.
        demo = file("DEMO")
        adult = demo.RIDAGEYR >= 70 if letter in "DFJ" else demo.RIDAGEYR.between(20,69)
        d = demo[adult & (demo.RIDSTATR == 2)].join(file("AUX").filter(regex="^(AUXU|WTSAU)"))
        wt = d["WTSAU4YR"]*2 if i < 2 else d["WTSAU2YR"] if i == 2 else d.WTMEC2YR
        d["mass"] = wt.fillna(0)
        d["position"] = [1,2,3,4,6,7,8,9][i]
        masks = {}
        fails_both = pd.Series(True, index=d.index)
        for ear in ["L","R"]:
            f = [f"AUXU{hz}{ear}" for hz in ("500","1K1","2K","4K")]
            fails_both &= d[f].sum(axis=1, skipna=False) >= 80
            for number in [4,7]:
                cols = f if number == 4 else f+[f"AUXU{k}K{ear}" for k in [3,6,8]]
                ok = d[cols].apply(lambda x: x.between(-10,120)).all(axis=1)
                masks[number] = masks.get(number, True) & ok
        d["event"] = fails_both.astype(float)
        influences = {}
        for number in [4,7]:
            domain = masks[number]
            w = d.mass.where(domain,0.)
            value = np.average(d.event, weights=w)
            influences[number] = w*(d.event-value)/w.sum()
            np.testing.assert_allclose([domain.sum(), (domain & fails_both).sum(), 100*value],
                                       table.loc[y,[f"n{number}", f"cases{number}", f"pct{number}"]].astype(float))
        se = 100*math.sqrt(variance(d, influences[4]-influences[7]))
        np.testing.assert_allclose(se, table.loc[y,"se_pp"])
        blocks.append(d.loc[masks[7], ["mass","position","event","SDMVSTRA","SDMVPSU"]])
    d = pd.concat(blocks, ignore_index=True)
    x = d.position.values
    w = d.mass.values / d.mass.sum()
    y = d.event.values
    design = np.column_stack((np.ones_like(x),x))

    def fitted(b):
        return 1/(1+np.exp(-(design@b)))

    result = root(lambda b: design.T@(w*(y-fitted(b))), [-1,0])
    if not result.success:
        raise RuntimeError("Independent logit solver failed")
    p = fitted(result.x)
    bread = np.linalg.inv((design.T*(w*p*(1-p)))@design)
    slope_se = math.sqrt(variance(d, (design@bread[:,1])*w*(y-p)))
    np.testing.assert_allclose([len(y),sum(y),100*np.average(y,weights=w),result.x[1],slope_se],
                               [15498,3756,19.07049012,.05126979013,.01198182712])
    print("PASS raw replay with separate filters, threshold sums, direct PSU variance and fitted logit.")
    print("PASS both domains and paired standard errors in all eight non-overlapping cycles.")


if __name__ == "__main__":
    main()
