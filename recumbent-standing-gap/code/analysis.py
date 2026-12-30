#!/usr/bin/env python3
"""Recumbent-standing gap ages 2-3, NHANES 1999-2023. Downloads public CDC
XPTs to SCRATCH_DIR (outside package), recomputes README numbers, writes
aggregate results + figure, asserts headlines. No participant rows written."""
import hashlib, json, math, os, urllib.request
import numpy as np, pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SCRATCH = os.environ.get("SCRATCH_DIR") or os.path.join(os.getcwd(), ".scratch")
OUT = os.environ.get("OUTPUTS_DIR", "results")
os.makedirs(SCRATCH, exist_ok=True); os.makedirs(OUT, exist_ok=True)
os.makedirs("figures", exist_ok=True)
BASE = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{}/DataFiles/{}.xpt"
CYCLES = [(1999, "BMX", "DEMO", "1999-00"), (2001, "BMX_B", "DEMO_B", "2001-02"),
          (2003, "BMX_C", "DEMO_C", "2003-04"), (2005, "BMX_D", "DEMO_D", "2005-06"),
          (2007, "BMX_E", "DEMO_E", "2007-08"), (2009, "BMX_F", "DEMO_F", "2009-10"),
          (2011, "BMX_G", "DEMO_G", "2011-12"), (2013, "BMX_H", "DEMO_H", "2013-14"),
          (2015, "BMX_I", "DEMO_I", "2015-16"), (2017, "BMX_J", "DEMO_J", "2017-18"),
          (2021, "BMX_L", "DEMO_L", "2021-23")]
hashes = {}
def load(year, name):
    p = os.path.join(SCRATCH, name + ".xpt")
    if not (os.path.exists(p) and os.path.getsize(p) > 10000):
        urllib.request.urlretrieve(BASE.format(year, name), p)
    hashes[name] = hashlib.sha256(open(p, "rb").read()).hexdigest()
    d = pd.read_sas(p, format="xport")
    assert len(d) > 1000, (name, len(d))  # truncation guard
    return d.rename(columns={"WTMECPRP": "WTMEC2YR"})

def taylor(df, y, domain=None, w="WTMEC2YR"):
    d = df.copy()
    dom = d[y].notna() & d[w].notna() & (d[w] > 0)
    if domain is not None: dom &= domain.fillna(False)
    d["dom"] = dom.astype(float)
    W = (d[w] * d["dom"]).sum()
    mu = (d[w] * d["dom"] * d[y].fillna(0)).sum() / W
    d["z"] = d[w] * d["dom"] * (d[y].fillna(0) - mu) / W
    g = d.groupby(["SDMVSTRA", "SDMVPSU"])["z"].sum().reset_index()
    var = 0.0
    for _, gg in g.groupby("SDMVSTRA"):
        n = len(gg)
        if n > 1: var += n / (n - 1) * ((gg["z"] - gg["z"].mean()) ** 2).sum()
    dfree = len(g) - g["SDMVSTRA"].nunique()
    se = math.sqrt(var); t = stats.t.ppf(.975, dfree)
    return dict(est=float(mu), se=float(se), n=int(dom.sum()),
                lo=float(mu - t * se), hi=float(mu + t * se), df=int(dfree))

frames = {}
for yr, bm, dm, lab in CYCLES:
    d = load(yr, bm).merge(load(yr, dm), on="SEQN", how="left", suffixes=("", "_demo"))
    d["lab"] = lab; frames[lab] = d
# pre-pandemic combined (overlaps 2017-18; disclosed, not in main series)
pre = load(2017, "P_BMX").merge(load(2017, "P_DEMO"), on="SEQN", how="left",
                                suffixes=("", "_demo"))

rows = []
def prep(d):
    d = d.copy()
    d["gap"] = d.BMXRECUM - d.BMXHT
    d["bmi_stand"] = d.BMXWT / (d.BMXHT / 100) ** 2
    d["bmi_rec"] = d.BMXWT / (d.BMXRECUM / 100) ** 2
    d["bmi_corr"] = d.BMXWT / ((d.BMXRECUM - 0.7) / 100) ** 2
    return d

series = []
for lab, d0 in frames.items():
    d = prep(d0); dom = d.RIDAGEYR.isin([2, 3])
    r = taylor(d, "gap", dom)
    paired = d[dom & d.gap.notna()]
    elig = d[dom & d.WTMEC2YR.notna() & (d.WTMEC2YR > 0)]
    series.append(dict(cycle=lab, n=r["n"], gap_cm=round(r["est"], 4),
                       se=round(r["se"], 4), lo=round(r["lo"], 4), hi=round(r["hi"], 4),
                       median_cm=round(float(paired.gap.median()), 3),
                       sd_cm=round(float(paired.gap.std()), 3),
                       pct_negative=round(100 * float((paired.gap < 0).mean()), 2),
                       pct_over_2p5=round(100 * float((paired.gap > 2.5).mean()), 2),
                       completeness_pct=round(100 * len(paired) / max(len(elig), 1), 1),
                       mean_age_months=round(float(paired[
                           "RIDEXAGM" if "RIDEXAGM" in paired
                           and paired.RIDEXAGM.notna().any() else "RIDAGEMN"
                           ].mean()), 2),
                       share_age3_pct=round(100 * float((paired.RIDAGEYR == 3).mean()), 1)))
    print(series[-1])
sdf = pd.DataFrame(series); sdf.to_csv(os.path.join(OUT, "gap_by_cycle.csv"), index=False)

def era(labs):
    parts = []
    for i, lab in enumerate(labs):
        d = prep(frames[lab]).copy()
        d["SDMVSTRA"] = d["SDMVSTRA"] + 1000 * i  # unique strata per cycle
        d["WTMEC2YR"] = d["WTMEC2YR"] / len(labs)
        parts.append(d)
    return pd.concat(parts, ignore_index=True, sort=False)

def add(measure, group, r, scale=1.0):
    rows.append(dict(measure=measure, group=group, n=r["n"],
                     est=round(scale * r["est"], 4), se=round(scale * r["se"], 4),
                     lo=round(scale * r["lo"], 4), hi=round(scale * r["hi"], 4)))
    return r

for name, labs in [("1999-2014 (8 cycles)", [c[3] for c in CYCLES[:8]]),
                   ("2015-18 (2 cycles)", ["2015-16", "2017-18"]),
                   ("2021-23", ["2021-23"])]:
    d = era(labs); add("paired_gap_cm", name, taylor(d, "gap", d.RIDAGEYR.isin([2, 3])))
dpre = prep(pre)
add("paired_gap_cm", "2017-Mar2020pre (overlaps 2017-18)",
    taylor(dpre, "gap", dpre.RIDAGEYR.isin([2, 3])))
# BMI label sensitivity, era-matched, consistent RIDAGEYR 2-3 paired definition
for name, labs in [("1999-2006", [c[3] for c in CYCLES[:4]]),
                   ("2007-18", [c[3] for c in CYCLES[4:10]]),
                   ("2015-23", ["2015-16", "2017-18", "2021-23"]),
                   ("2021-23", ["2021-23"])]:
    d = era(labs); dom = d.RIDAGEYR.isin([2, 3]) & d.gap.notna()
    for thr in [17, 18, 19]:
        for kind, col in [("standing", "bmi_stand"), ("recumbent", "bmi_rec"),
                          ("recumbent_minus_0.7", "bmi_corr")]:
            d["flag"] = np.where(d[col].notna(), (d[col] >= thr).astype(float), np.nan)
            add(f"bmi_ge{thr}_pct", f"{name} {kind}", taylor(d, "flag", dom), scale=100)
        d["flagdiff"] = np.where(d.bmi_stand.notna() & d.bmi_rec.notna(),
                                 (d.bmi_stand >= thr).astype(float)
                                 - (d.bmi_rec >= thr).astype(float), np.nan)
        add(f"bmi_ge{thr}_standing_minus_recumbent_pp", name,
            taylor(d, "flagdiff", dom), scale=100)
    d["bmidiff"] = d.bmi_stand - d.bmi_rec
    add("bmi_standing_minus_recumbent", name, taylor(d, "bmidiff", dom))
# single-year + standardized endpoints
for lab in ["1999-00", "2021-23"]:
    d = prep(frames[lab])
    for age in [2, 3]:
        add("paired_gap_cm", f"{lab} age {age}", taylor(d, "gap", d.RIDAGEYR == age))
out = pd.DataFrame(rows); out.to_csv(os.path.join(OUT, "headline.csv"), index=False)
json.dump(dict(source_sha256=hashes), open(os.path.join(OUT, "results.json"), "w"), indent=1)
print(out.to_string(index=False))

g1999 = sdf[sdf.cycle == "1999-00"].iloc[0]; g2021 = sdf[sdf.cycle == "2021-23"].iloc[0]
g2005 = sdf[sdf.cycle == "2005-06"].iloc[0]
assert abs(g1999.gap_cm - 0.8317) < 0.01 and int(g1999.n) == 382
assert abs(g2021.gap_cm - 1.6434) < 0.01 and int(g2021.n) == 197
assert abs(g2005.gap_cm - 0.9203) < 0.01 and int(g2005.n) == 501
g2015 = sdf[sdf.cycle == "2015-16"].iloc[0]
assert abs(g2015.gap_cm - 1.3354) < 0.01 and int(g2015.n) == 403, g2015

fig, ax = plt.subplots(figsize=(7.5, 4.2))
x = np.arange(len(sdf))
ax.errorbar(x, sdf.gap_cm, yerr=1.96 * sdf.se, marker="o", capsize=3,
            label="Paired gap (95% CI approx.)")
ax.axhline(0.7, linestyle="--", color="gray", label="WHO 0.7 cm correction")
ax.set_xticks(x, sdf.cycle, rotation=40, ha="right", fontsize=8)
ax.set_ylabel("Recumbent minus standing (cm)")
ax.set_title("Length-height gap, ages 2-3 at screening, NHANES (Preliminary)")
ax.legend(frameon=False); fig.tight_layout()
fig.savefig("figures/fig1_gap_by_cycle.png", dpi=200)
print("REPRODUCE_STATUS=MATCH")
