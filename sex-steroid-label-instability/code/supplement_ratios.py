#!/usr/bin/env python3
"""Geomean ratios vs 2013-14 by sex x ageband from hormone_distributions.csv
(falsification: children vs adults at assay-era boundaries)."""
import os, pandas as pd
RES = os.path.join(os.path.dirname(__file__), "..", "results")
d = pd.read_csv(os.path.join(RES, "hormone_distributions.csv"))
out = []
for (analyte, sex, ab), g in d.groupby(["analyte", "sex", "ageband"]):
    base = g[g.cycle == "2013-14"]
    if not len(base): continue
    for _, r in g.iterrows():
        out.append(dict(analyte=analyte, sex=sex, ageband=ab, cycle=r.cycle, n=r.n,
                        geomean=r.geomean, ratio_vs_2013_14=round(r.geomean/base.geomean.iloc[0], 3),
                        pct_below_llod=r.pct_below_llod))
pd.DataFrame(out).to_csv(os.path.join(RES, "era_geomean_ratios.csv"), index=False)
print("wrote era_geomean_ratios.csv", len(out))
