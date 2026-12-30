#!/usr/bin/env python3
# Replication/adversarial-check script packaged 2026-12-29 (PRELIMINARY; see ../README.md).
# Data: run download_nhanes.py first, or set NHANES_DATA_DIR to a directory
# holding the NHANES public-use XPTs. No raw NHANES data are redistributed.
# File outputs (where any) go to OUTPUTS_DIR (default ../outputs/).
"""13 — (a) Age-band design CIs, (b) Braat-exact-feasibility audit.
Definitions identical to scripts 05-07 where labelled.
Weights: duration-pooled (2/7.2, 3.2/7.2, 2/7.2); primary uses 2021-23
phlebotomy weight WTPH2YR (CDC CBC_L notes), MEC-pooled shown alongside.
Variance: full design (all MEC-examined), strata=cycle x SDMVSTRA,
PSU=SDMVPSU, domain indicators (never subset first).
 p5 CI primary = Woodruff (Taylor CDF inversion, t with domain df).
 % below cutoff: Taylor-linearised SE, logit CI.
 Cross-check: paired Rao-Wu PSU bootstrap B=2000 (same multipliers all
 cells -> gaps / band differences keep covariance); IF SE h=3 sensitivity.
Definitions:
 braat_like_mcv      = headline (hsCRP<=5, eGFR>=60, cotinine<3 missing
                       passes, BMI 18.5-29.999, no cancer/HF/kidney, MCV>=80)
 +diabetes           = braat_like + DIQ010!=1
 expanded_mcv        = script-07 braat_closest (braat_like + cotinine observed
                       + no diabetes/asthma/arthritis/CHD/angina/MI/stroke/
                       thyroid/liver/chronic-resp)
 expanded_tukey      = expanded + Tukey outliers removed within sex, 66-80
                       pooled (script-07 method; mask treated fixed for variance)
 braat_exact_ferritin= expanded clinical set but iron by ferritin instead of
                       MCV: ferritin required, 15<=fer<=200 (both sexes;
                       WHO overload >200 men & non-menstruating women),
                       variant women<=150 also run. Ferritin at 66-80 exists
                       ONLY in 2017-Mar2020 in these files (0 in 2015-16 /
                       2021-23), so this is single-cycle, WTMECPRP unscaled.
"""
import json, os, tempfile
import numpy as np, pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH or $NHANES_DATA_DIR) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = (os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
       or os.environ.get("NHANES_DATA_DIR")
       or os.path.join(tempfile.gettempdir(), "anaemia-cutoff-over65-scratch"))
OUTPUTS = os.environ.get("OUTPUTS_DIR", os.path.join(REPO, "outputs"))
os.makedirs(OUTPUTS, exist_ok=True)
CYCLES = [("2015-16", "_I", "WTMEC2YR", 2.0),
          ("2017-20", "P_", "WTMECPRP", 3.2),
          ("2021-23", "_L", "WTMEC2YR", 2.0)]

def load(affix, comp):
    name = affix + comp if affix == "P_" else comp + affix
    return pd.read_sas(os.path.join(DATA, name + ".xpt"), format="xport")

frames = []
for label, affix, wtcol, years in CYCLES:
    demo = load(affix, "DEMO")
    df = demo[["SEQN", "RIAGENDR", "RIDAGEYR", "RIDSTATR",
               "SDMVSTRA", "SDMVPSU"]].copy()
    df["wt_mec_raw"] = demo[wtcol]
    keep = {"CBC": ["SEQN", "LBXHGB", "LBXMCVSI", "WTPH2YR"],
            "FERTIN": ["SEQN", "LBXFER"], "HSCRP": ["SEQN", "LBXHSCRP"],
            "BIOPRO": ["SEQN", "LBXSCR"], "BMX": ["SEQN", "BMXBMI"],
            "COT": ["SEQN", "LBXCOT"],
            "MCQ": ["SEQN", "MCQ010", "MCQ160A", "MCQ160B", "MCQ160C",
                    "MCQ160D", "MCQ160E", "MCQ160F", "MCQ160M", "MCQ160L",
                    "MCQ160P", "MCQ160O", "MCQ160K", "MCQ220"],
            "KIQ_U": ["SEQN", "KIQ022"], "DIQ": ["SEQN", "DIQ010"]}
    for comp, cols in keep.items():
        d = load(affix, comp)
        df = df.merge(d[[c for c in cols if c in d.columns]],
                      on="SEQN", how="left")
    for c in ["MCQ160P", "MCQ160O", "MCQ160K", "WTPH2YR"]:
        if c not in df.columns:
            df[c] = np.nan
    df["cycle"] = label; df["years"] = years
    frames.append(df)
df = pd.concat(frames, ignore_index=True)
df = df[df.RIDSTATR == 2].reset_index(drop=True)
df["hb"] = df["LBXHGB"] * 10.0
df["male"] = df["RIAGENDR"] == 1
scr = df["LBXSCR"]; k = np.where(df["male"], 0.9, 0.7)
a = np.where(df["male"], -0.302, -0.241)
df["egfr"] = (142 * np.minimum(scr/k, 1)**a * np.maximum(scr/k, 1)**-1.200
              * 0.9938**df["RIDAGEYR"] * np.where(df["male"], 1, 1.012))
df["stratum"] = df["cycle"] + "_" + df["SDMVSTRA"].astype(int).astype(str)
df["psu"] = df["stratum"] + "_" + df["SDMVPSU"].astype(int).astype(str)
df["resp_chronic"] = ((df["MCQ160P"] == 1) | (df["MCQ160O"] == 1)
                      | (df["MCQ160K"] == 1))
df["w_cdc"] = df["wt_mec_raw"] * df["years"] / 7.2
df["w_phleb"] = np.where(df.cycle == "2021-23", df["WTPH2YR"].fillna(0),
                         df["wt_mec_raw"]) * df["years"] / 7.2

def braat_like(d, iron="mcv", fer_hi_women=150):
    m = (d["hb"].notna() & d["LBXHSCRP"].notna() & (d["LBXHSCRP"] <= 5)
         & (d["egfr"] >= 60) & (d["LBXCOT"].fillna(0) < 3)
         & (d["MCQ220"] != 1) & (d["MCQ160B"] != 1) & (d["KIQ022"] != 1)
         & d["BMXBMI"].between(18.5, 29.999))
    if iron == "mcv":
        m &= (d["LBXMCVSI"] >= 80)
    elif iron == "ferritin":
        m &= (d["LBXFER"].notna() & (d["LBXFER"] >= 15)
              & np.where(d["male"], d["LBXFER"] <= 200,
                         d["LBXFER"] <= fer_hi_women))
    return m

CHRONIC = ["MCQ010", "MCQ160A", "MCQ160C", "MCQ160D", "MCQ160E", "MCQ160F",
           "MCQ160M", "MCQ160L"]
def expanded(d, iron="mcv", fer_hi_women=150):
    m = braat_like(d, iron=iron, fer_hi_women=fer_hi_women) \
        & d["LBXCOT"].notna() & (d["DIQ010"] != 1) & (~d["resp_chronic"])
    for c in CHRONIC:
        m &= (d[c] != 1)
    return m

def tukey_mask(d, base_mask):
    """Keep-mask: Tukey within sex among base & 66-80 (script-07 method)."""
    keep = pd.Series(True, index=d.index)
    old = d.RIDAGEYR.between(66, 80)
    for sm in [d.male, ~d.male]:
        sel = base_mask & old & sm
        x = d.loc[sel, "hb"].to_numpy()
        q1, q3 = np.percentile(x, [25, 75]); iqr = q3 - q1
        bad = sel & ((d.hb < q1 - 1.5*iqr) | (d.hb > q3 + 1.5*iqr))
        keep &= ~bad
        print(f"  Tukey {'men' if sm.iloc[0] else 'women'}: n={int(sel.sum())} "
              f"fences [{q1-1.5*iqr:.1f},{q3+1.5*iqr:.1f}] removed {int(bad.sum())}")
    return keep

# ---------- design machinery (vectorised PSU totals) ----------
class Design:
    def __init__(self, d):
        self.d = d.reset_index(drop=True)
        self.psu_codes, self.psu_uniques = pd.factorize(self.d["psu"])
        # stratum of each PSU
        psu_stratum = (self.d.groupby("psu")["stratum"].first()
                       .reindex(self.psu_uniques))
        self.strata_codes, self.strata_uniques = pd.factorize(psu_stratum)
        self.nh = np.bincount(self.strata_codes)
    def var_total(self, a):
        totals = np.bincount(self.psu_codes, weights=a,
                             minlength=len(self.psu_uniques))
        var = 0.0
        for s in range(len(self.strata_uniques)):
            t = totals[self.strata_codes == s]; nh = len(t)
            if nh > 1:
                var += nh/(nh-1) * np.sum((t - t.mean())**2)
        return float(var)
    def domain_df(self, dom):
        sub = self.d[dom]
        return int(sub.psu.nunique() - sub.stratum.nunique())

def wq(x, w, q=0.05):
    i = np.argsort(x); x, w = x[i], w[i]
    if w.sum() <= 0:
        return np.nan
    return float(np.interp(q, (np.cumsum(w) - 0.5*w)/np.sum(w), x))

def ratio_est(des, w, dom, y):
    """Domain ratio mean + Taylor SE (proportion scale)."""
    W = np.sum(w[dom]); p = np.sum(w[dom]*y[dom])/W
    z = np.where(dom, w*(y - p)/W, 0.0)
    return float(p), float(np.sqrt(des.var_total(z)))

def cell_stats(des, wcol, dom, cut):
    d = des.d; w = d[wcol].to_numpy(float); hb = d["hb"].to_numpy()
    n = int(dom.sum()); dfr = des.domain_df(dom)
    if n == 0:
        return dict(n=0)
    q = wq(hb[dom], w[dom])
    _, se_f = ratio_est(des, w, dom, (hb <= q).astype(float))
    out = dict(n=n, df=dfr, kish=float(w[dom].sum()**2/np.sum(w[dom]**2)),
               p5=q, median=wq(hb[dom], w[dom], 0.5), se_cdf=se_f)
    for lev in (0.90, 0.95):
        t = stats.t.ppf(0.5 + lev/2, dfr)
        lo_f = max(0.05 - t*se_f, 1e-4); hi_f = min(0.05 + t*se_f, 0.9999)
        out[f"wood{int(lev*100)}"] = [wq(hb[dom], w[dom], lo_f),
                                      wq(hb[dom], w[dom], hi_f)]
    # IF SE, density window h=3
    W = w[dom].sum()
    F = lambda t: np.sum(w[dom]*(hb[dom] <= t))/W
    f3 = (F(q+3) - F(q-3))/6.0
    if f3 > 0:
        a = np.where(dom, w*(0.05 - (hb <= q))/(f3*W), 0.0)
        out["se_if_h3"] = float(np.sqrt(des.var_total(a)))
    p, se = ratio_est(des, w, dom, (hb < cut).astype(float))
    out["pct_below"] = 100*p; out["pct_se_pp"] = 100*se
    for lev in (0.90, 0.95):
        t = stats.t.ppf(0.5 + lev/2, dfr)
        if 0 < p < 1 and se > 0:
            lo = np.log(p/(1-p)) - t*se/(p*(1-p))
            hi = np.log(p/(1-p)) + t*se/(p*(1-p))
            out[f"pct_ci{int(lev*100)}"] = [100/(1+np.exp(-lo)),
                                            100/(1+np.exp(-hi))]
        else:
            out[f"pct_ci{int(lev*100)}"] = [np.nan, np.nan]
    out["n_below_unwt"] = int(np.sum(hb[dom] < cut))
    return out

BANDS = [("66-70", 66, 70), ("71-75", 71, 75), ("76-80", 76, 80),
         ("66-80", 66, 80), ("18-65", 18, 65)]
results = {}

def run_definition(name, des, wcol, healthy_mask):
    d = des.d; age = d["RIDAGEYR"].to_numpy(); male = d["male"].to_numpy()
    hm = np.asarray(healthy_mask)
    entry = {}
    print(f"\n=== {name} (weights={wcol}, design n={len(d)}) ===")
    for lab, lo, hi in BANDS:
        for sex, sm, cut in [("men", male, 130), ("women", ~male, 120)]:
            dom = hm & sm & (age >= lo) & (age <= hi)
            cs = cell_stats(des, wcol, dom, cut)
            entry[f"{lab}_{sex}"] = cs
            if cs["n"]:
                print(f"{lab} {sex:5s} n={cs['n']:4d} df={cs['df']:2d} "
                      f"kish={cs['kish']:6.1f} p5={cs['p5']:6.1f} "
                      f"W90[{cs['wood90'][0]:.1f},{cs['wood90'][1]:.1f}] "
                      f"W95[{cs['wood95'][0]:.1f},{cs['wood95'][1]:.1f}] "
                      f"IFse={cs.get('se_if_h3', float('nan')):.2f} "
                      f"med={cs['median']:.1f} %<{cut}={cs['pct_below']:.1f} "
                      f"[{cs['pct_ci90'][0]:.1f},{cs['pct_ci90'][1]:.1f}]90 "
                      f"[{cs['pct_ci95'][0]:.1f},{cs['pct_ci95'][1]:.1f}]95 "
                      f"(unwt below {cs['n_below_unwt']})")
    results[name] = entry
    return entry

print(f"Full pooled design: n={len(df)} strata={df.stratum.nunique()} "
      f"PSUs={df.psu.nunique()}")
print("Ferritin non-missing 66-80 by cycle/sex:")
for cyc in ["2015-16", "2017-20", "2021-23"]:
    sub = df[(df.cycle == cyc) & df.RIDAGEYR.between(66, 80)]
    print(f"  {cyc}: men {int(sub[sub.male].LBXFER.notna().sum())}/"
          f"{int(sub.male.sum())} women "
          f"{int(sub[~sub.male].LBXFER.notna().sum())}/{int((~sub.male).sum())}")

des = Design(df)
# (a) primary + MEC comparison
run_definition("braat_like_mcv_phleb", des, "w_phleb", braat_like(df, "mcv"))
run_definition("braat_like_mcv_mec", des, "w_cdc", braat_like(df, "mcv"))
# (b) definition ladder, phleb weights
run_definition("plus_diabetes_mcv_phleb", des, "w_phleb",
               braat_like(df, "mcv") & (df.DIQ010 != 1))
exp_mask = expanded(df, "mcv")
run_definition("expanded_mcv_phleb", des, "w_phleb", exp_mask)
print("\nTukey step (expanded, within sex 66-80):")
tk = tukey_mask(df, exp_mask)
run_definition("expanded_tukey_mcv_phleb", des, "w_phleb", exp_mask & tk)
# Braat-exact-feasible: ferritin iron criterion -> 2017-20 only
dfp = df[df.cycle == "2017-20"].reset_index(drop=True)
desp = Design(dfp)
print(f"\n2017-20 design: n={len(dfp)} strata={dfp.stratum.nunique()} "
      f"PSUs={dfp.psu.nunique()}")
for nm, mask in [
    ("braat_exact_ferritin200_expanded_2017",
     expanded(dfp, "ferritin", fer_hi_women=200)),
    ("braat_exact_ferritin150w_expanded_2017",
     expanded(dfp, "ferritin", fer_hi_women=150)),
    ("braat_like_ferritin150w_2017", braat_like(dfp, "ferritin", 150)),
]:
    run_definition(nm, desp, "wt_mec_raw", mask)
    print(" Tukey within sex 66-80 on this set:")
    tkp = tukey_mask(dfp, mask)
    run_definition(nm + "_tukey", desp, "wt_mec_raw", mask & tkp)

# ---------- paired Rao-Wu bootstrap, primary definition ----------
def rao_wu(des, wcol, healthy_mask, B=2000, seed=20261229):
    rng = np.random.default_rng(seed)
    d = des.d; w = d[wcol].to_numpy(float); hb = d["hb"].to_numpy()
    age = d["RIDAGEYR"].to_numpy(); male = d["male"].to_numpy()
    hm = np.asarray(healthy_mask)
    doms = {}
    for lab, lo, hi in BANDS[:4]:
        for sex, sm, cut in [("men", male, 130), ("women", ~male, 120)]:
            doms[f"{lab}_{sex}"] = (hm & sm & (age >= lo) & (age <= hi), cut)
    # PSU index lists + strata grouping
    psu_index = [np.where(des.psu_codes == j)[0]
                 for j in range(len(des.psu_uniques))]
    strata_psus = [[j for j in range(len(des.psu_uniques))
                    if des.strata_codes[j] == s]
                   for s in range(len(des.strata_uniques))]
    keys = list(doms) + [f"{lab}_gap" for lab, _, _ in BANDS[:4]] + \
           ["men_76-80_minus_66-70", "women_76-80_minus_66-70",
            "men_71-75_minus_66-70", "women_71-75_minus_66-70"]
    vals = {k: np.empty(B) for k in keys}
    pcts = {k: np.empty(B) for k in doms}
    for b in range(B):
        mult = np.ones(len(d))
        for psus in strata_psus:
            nh = len(psus); m = nh - 1
            drawn = rng.choice(psus, size=m, replace=True)
            for j in psus:
                cnt = int(np.sum(drawn == j))
                mult[psu_index[j]] = 1 + np.sqrt(m/(nh-1)) * ((nh/m)*cnt - 1)
        wr = w * mult
        for key, (dom, cut) in doms.items():
            vals[key][b] = wq(hb[dom], wr[dom])
            pcts[key][b] = 100*np.sum(wr[dom]*(hb[dom] < cut))/np.sum(wr[dom])
        for lab, _, _ in BANDS[:4]:
            vals[f"{lab}_gap"][b] = vals[f"{lab}_men"][b] - vals[f"{lab}_women"][b]
        for sex in ("men", "women"):
            vals[f"{sex}_76-80_minus_66-70"][b] = \
                vals[f"76-80_{sex}"][b] - vals[f"66-70_{sex}"][b]
            vals[f"{sex}_71-75_minus_66-70"][b] = \
                vals[f"71-75_{sex}"][b] - vals[f"66-70_{sex}"][b]
    out = {}
    print(f"\n--- Rao-Wu bootstrap braat_like_mcv phleb B={B} ---")
    for src, tag in [(vals, "p5"), (pcts, "pct")]:
        for key, v in src.items():
            rec = dict(se=float(v.std(ddof=1)),
                       ci90=[float(x) for x in np.percentile(v, [5, 95])],
                       ci95=[float(x) for x in np.percentile(v, [2.5, 97.5])])
            out[f"{key}_{tag}"] = rec
            print(f"{key} {tag}: bootSE={rec['se']:.2f} "
                  f"90%[{rec['ci90'][0]:.1f},{rec['ci90'][1]:.1f}] "
                  f"95%[{rec['ci95'][0]:.1f},{rec['ci95'][1]:.1f}]")
    return out

results["rao_wu_primary"] = rao_wu(des, "w_phleb", braat_like(df, "mcv"))

# sanity vs script 12 / script 05 (MEC weights, braat-like)
m = results["braat_like_mcv_mec"]
assert abs(m["66-80_men"]["p5"] - 124.0) < 0.15, m["66-80_men"]
assert abs(m["66-80_women"]["p5"] - 122.0) < 0.15
assert m["66-80_men"]["n"] == 531 and m["66-80_women"]["n"] == 557
print("\nSANITY OK: MEC braat-like replicates pooled 124.0/122.0 n=531/557")

with open(os.path.join(OUTPUTS, "13_ageband_design_results.json"), "w") as f:
    json.dump(results, f, indent=1, default=float)
rows = []
for name, entry in results.items():
    if name == "rao_wu_primary":
        continue
    for cell, cs in entry.items():
        if cs.get("n"):
            rows.append(dict(definition=name, cell=cell, n=cs["n"],
                             df=cs["df"], kish=round(cs["kish"], 1),
                             p5=round(cs["p5"], 2),
                             wood90_lo=round(cs["wood90"][0], 2),
                             wood90_hi=round(cs["wood90"][1], 2),
                             wood95_lo=round(cs["wood95"][0], 2),
                             wood95_hi=round(cs["wood95"][1], 2),
                             pct_below=round(cs["pct_below"], 2),
                             pct90_lo=round(cs["pct_ci90"][0], 2),
                             pct90_hi=round(cs["pct_ci90"][1], 2)))
pd.DataFrame(rows).to_csv(os.path.join(OUTPUTS, "13_ageband_design_results.csv"), index=False)
print("Wrote 13_ageband_design_results.json / .csv to OUTPUTS_DIR")
