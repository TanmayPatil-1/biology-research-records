#!/usr/bin/env python3
# Replication/adversarial-check script packaged 2026-12-29 (PRELIMINARY; see ../README.md).
# Data: run download_nhanes.py first, or set NHANES_DATA_DIR to a directory
# holding the NHANES public-use XPTs. No raw NHANES data are redistributed.
# File outputs (where any) go to OUTPUTS_DIR (default ../outputs/).
"""06 — Quantile variance done properly.
Delete-one-PSU jackknife is non-smooth for a discrete (1 g/L) quantile:
in script 05 it gave SE=0.00 (women CDC, every replicate p5=122.0) and
SE=7.4 (ferritin men). Standard design-based quantile inference is the
Woodruff interval (invert Taylor CI for the CDF; SAS SURVEYMEANS default).
This script computes, on the FULL design with domain indicators:
 1. Woodruff 90/95% CIs for p5 (primary for p5).
 2. Influence-function (linearisation, density at q) SE/CI for p5 and for
    the sex gap (keeps men/women covariance via shared PSU totals),
    density by CDF-slope window h=2,3,5 g/L (sensitivity).
 3. Paired Rao-Wu PSU bootstrap (resample n_h-1 PSUs within cycle-strata
    with rescaled replicate weights, same multipliers for both sexes,
    full design, B=2000). Naive resample-n_h bootstrap is under-dispersed
    when n_h=2 (multiplier variance 0.5 not 1) -- that flaw also affected
    the original CIs. Rao-Wu SE + t CI reported; percentile shown as approx.
Data loading / healthy definition identical to script 05.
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
            "COT": ["SEQN", "LBXCOT"], "MCQ": ["SEQN", "MCQ220", "MCQ160B"],
            "KIQ_U": ["SEQN", "KIQ022"], "DIQ": ["SEQN", "DIQ010"]}
    for comp, cols in keep.items():
        d = load(affix, comp)
        df = df.merge(d[[c for c in cols if c in d.columns]],
                      on="SEQN", how="left")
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
df["w_raw"] = df["wt_mec_raw"]
df["w_cdc"] = df["wt_mec_raw"] * df["years"] / 7.2
df["w_cdc_phleb"] = np.where(df.cycle == "2021-23",
                             df["WTPH2YR"].fillna(0),
                             df["wt_mec_raw"]) * df["years"] / 7.2

def healthy(d, ferritin=False, mcv=False):
    m = (d["hb"].notna() & d["LBXHSCRP"].notna() & (d["LBXHSCRP"] <= 5)
         & (d["egfr"] >= 60) & (d["LBXCOT"].fillna(0) < 3)
         & (d["MCQ220"] != 1) & (d["MCQ160B"] != 1) & (d["KIQ022"] != 1)
         & d["BMXBMI"].between(18.5, 29.999))
    if ferritin:
        m &= (d["LBXFER"].notna() & (d["LBXFER"] >= 15)
              & np.where(d["male"], d["LBXFER"] <= 200, d["LBXFER"] <= 150))
    if mcv:
        m &= (d["LBXMCVSI"] >= 80)
    return m

def wq(x, w, q=0.05):
    i = np.argsort(x); x, w = x[i], w[i]
    return float(np.interp(q, (np.cumsum(w) - 0.5*w)/np.sum(w), x))

def design_var(d, a):
    """Taylor variance of total of linearised values a, strata/PSU."""
    strata = d["stratum"].to_numpy(); psu = d["psu"].to_numpy()
    var = 0.0
    for s in np.unique(strata):
        totals = np.array([a[(strata == s) & (psu == p)].sum()
                           for p in np.unique(psu[strata == s])])
        nh = len(totals)
        var += nh/(nh-1) * np.sum((totals - totals.mean())**2)
    return float(var)

def domain_df(d, dom):
    sub = d[dom]
    return int(sub.psu.nunique() - sub.stratum.nunique())

def cdf_se(d, w, dom, q):
    hb = d["hb"].to_numpy()
    W = w[dom].sum(); p = np.sum(w[dom]*(hb[dom] <= q))/W
    z = np.where(dom, w*((hb <= q) - p)/W, 0.0)
    return float(p), float(np.sqrt(design_var(d, z)))

def woodruff(d, w, dom, level):
    hb = d["hb"].to_numpy()
    q = wq(hb[dom], w[dom])
    _, se_f = cdf_se(d, w, dom, q)
    t = stats.t.ppf(0.5+level/2, domain_df(d, dom))
    lo_f = max(0.05 - t*se_f, 1e-4); hi_f = min(0.05 + t*se_f, 0.9999)
    return q, wq(hb[dom], w[dom], lo_f), wq(hb[dom], w[dom], hi_f), se_f

def density_window(d, w, dom, q, h):
    hb = d["hb"].to_numpy(); W = w[dom].sum()
    F = lambda t: np.sum(w[dom]*(hb[dom] <= t))/W
    return (F(q+h) - F(q-h))/(2*h)

def if_values(d, w, dom, q, f):
    """Linearised contributions a_i with sum a_i ~= theta_hat - theta."""
    hb = d["hb"].to_numpy(); W = w[dom].sum()
    return np.where(dom, w*(0.05 - (hb <= q))/(f*W), 0.0)

def analyse(name, d, wcol, variant):
    w = d[wcol].to_numpy(float)
    hmask = healthy(d, ferritin=(variant == "ferritin"),
                    mcv=(variant == "mcv")).to_numpy()
    hb = d["hb"].to_numpy(); male = d["male"].to_numpy()
    age = d["RIDAGEYR"].to_numpy()
    out = {}
    print(f"\n=== {name} ===")
    for agelab, am in [("18-65", (age >= 18) & (age <= 65)),
                       ("66-80", (age >= 66) & (age <= 80))]:
        doms, qs = {}, {}
        for sex, sm in [("men", male), ("women", ~male)]:
            dom = am & sm & hmask; doms[sex] = dom
            q, lo90, hi90, se_f = woodruff(d, w, dom, 0.90)
            _, lo95, hi95, _ = woodruff(d, w, dom, 0.95)
            qs[sex] = q
            rec = dict(p5=q, woodruff90=[lo90, hi90], woodruff95=[lo95, hi95],
                       se_cdf_at_p5=se_f, df=domain_df(d, dom), n=int(dom.sum()))
            for h in (2, 3, 5):
                f = density_window(d, w, dom, q, h)
                se_if = np.sqrt(design_var(d, if_values(d, w, dom, q, f)))
                rec[f"density_h{h}"] = f; rec[f"se_if_h{h}"] = float(se_if)
            out[f"{agelab}_{sex}"] = rec
            print(f"{agelab} {sex}: p5={q:.2f} Woodruff90[{lo90:.2f},{hi90:.2f}] "
                  f"95[{lo95:.2f},{hi95:.2f}] SE_CDF={se_f:.4f} "
                  f"SE_IF h2/3/5={rec['se_if_h2']:.2f}/{rec['se_if_h3']:.2f}/"
                  f"{rec['se_if_h5']:.2f} df={rec['df']} n={rec['n']}")
        gap = qs["men"] - qs["women"]
        dfr = min(domain_df(d, doms["men"]), domain_df(d, doms["women"]))
        rec = dict(gap=gap, df=dfr)
        for h in (2, 3, 5):
            fm = density_window(d, w, doms["men"], qs["men"], h)
            fw = density_window(d, w, doms["women"], qs["women"], h)
            a = (if_values(d, w, doms["men"], qs["men"], fm)
                 - if_values(d, w, doms["women"], qs["women"], fw))
            se = float(np.sqrt(design_var(d, a)))
            t90 = stats.t.ppf(0.95, dfr); t95 = stats.t.ppf(0.975, dfr)
            rec[f"se_if_h{h}"] = se
            rec[f"ci90_h{h}"] = [gap-t90*se, gap+t90*se]
            rec[f"ci95_h{h}"] = [gap-t95*se, gap+t95*se]
        out[f"{agelab}_gap"] = rec
        print(f"{agelab} GAP={gap:.2f} SE_IF h2/3/5="
              f"{rec['se_if_h2']:.2f}/{rec['se_if_h3']:.2f}/{rec['se_if_h5']:.2f} "
              f"90%CI(h3)[{rec['ci90_h3'][0]:.2f},{rec['ci90_h3'][1]:.2f}] "
              f"95%CI(h3)[{rec['ci95_h3'][0]:.2f},{rec['ci95_h3'][1]:.2f}] df={dfr}")
    return out

def bootstrap(name, d, wcol, variant, B=2000, seed=20261229):
    rng = np.random.default_rng(seed)
    w = d[wcol].to_numpy(float)
    hmask = healthy(d, ferritin=(variant == "ferritin"),
                    mcv=(variant == "mcv")).to_numpy()
    hb = d["hb"].to_numpy(); male = d["male"].to_numpy(); age = d["RIDAGEYR"].to_numpy()
    strata = d["stratum"].to_numpy(); psu = d["psu"].to_numpy()
    psu_index = {p: np.where(psu == p)[0] for p in np.unique(psu)}
    strata_psus = {}
    for p, idx in psu_index.items():
        strata_psus.setdefault(strata[idx[0]], []).append(p)
    doms = {}
    for agelab, am in [("18-65", (age >= 18) & (age <= 65)),
                       ("66-80", (age >= 66) & (age <= 80))]:
        for sex, sm, cut in [("men", male, 130), ("women", ~male, 120)]:
            doms[f"{agelab}_{sex}"] = (am & sm & hmask, cut)
    vals = {k: np.empty(B) for k in list(doms) + ["66-80_gap", "18-65_gap",
            "66-80_men_pct", "66-80_women_pct"]}
    for b in range(B):
        # Rao-Wu: draw m=n_h-1 PSUs, factor_j = 1+sqrt(m/(n_h-1))*((n_h/m)*count_j-1)
        mult = np.ones(len(d))
        for psus in strata_psus.values():
            nh = len(psus); m = nh - 1
            drawn = rng.choice(psus, size=m, replace=True)
            for p in psus:
                cnt = int(np.sum(drawn == p))
                factor = 1 + np.sqrt(m/(nh-1)) * ((nh/m)*cnt - 1)
                mult[psu_index[p]] = factor
        wr = w*mult
        for key, (dom, cut) in doms.items():
            vals[key][b] = wq(hb[dom], wr[dom])
            if key.startswith("66-80"):
                vals[key+"_pct"][b] = 100*np.sum(wr[dom]*(hb[dom] < cut))/np.sum(wr[dom])
        vals["66-80_gap"][b] = vals["66-80_men"][b] - vals["66-80_women"][b]
        vals["18-65_gap"][b] = vals["18-65_men"][b] - vals["18-65_women"][b]
    out = {}
    print(f"\n--- paired Rao-Wu PSU bootstrap {name} B={B} (full design) ---")
    for key, v in vals.items():
        lo90, hi90 = np.percentile(v, [5, 95])
        lo95, hi95 = np.percentile(v, [2.5, 97.5])
        out[key] = dict(se=float(v.std(ddof=1)), ci90=[float(lo90), float(hi90)],
                        ci95=[float(lo95), float(hi95)], mean=float(v.mean()))
        print(f"{key}: bootSE={v.std(ddof=1):.2f} 90%CI[{lo90:.2f},{hi90:.2f}] "
              f"95%CI[{lo95:.2f},{hi95:.2f}]")
    return out

# Hb mass near p5 (explains Woodruff asymmetry / density instability)
for variant, d, wcol in [("mcv", df, "w_cdc")]:
    hmask = healthy(d, mcv=True)
    for sex, sm in [("men", d.male), ("women", ~d.male)]:
        dom = d.RIDAGEYR.between(66, 80) & sm & hmask
        sub = d[dom]
        print(f"\nHealthy 66-80 {sex} weighted CDF (CDC wt) by Hb:")
        W = sub[wcol].sum()
        for v in range(112, 136):
            print(f"  Hb<={v}: n={int((sub.hb<=v).sum())} "
                  f"F={100*sub.loc[sub.hb<=v, wcol].sum()/W:.2f}%")

res = {}
res["mcv_cdc"] = analyse("MCV pooled, CDC MEC weights", df, "w_cdc", "mcv")
res["mcv_raw"] = analyse("MCV pooled, RAW weights (script 03)", df, "w_raw", "mcv")
res["mcv_cdc_phleb"] = analyse("MCV pooled, CDC + 2021-23 phlebotomy wt",
                               df, "w_cdc_phleb", "mcv")
dfp = df[df.cycle == "2017-20"].reset_index(drop=True)
res["ferritin"] = analyse("Ferritin 2017-Mar2020, WTMECPRP", dfp,
                          "wt_mec_raw", "ferritin")
res["boot_mcv_cdc"] = bootstrap("MCV CDC", df, "w_cdc", "mcv")
res["boot_mcv_raw"] = bootstrap("MCV raw", df, "w_raw", "mcv")
res["boot_ferritin"] = bootstrap("Ferritin", dfp, "wt_mec_raw", "ferritin")
with open(os.path.join(OUTPUTS, "06_quantile_variance_results.json"), "w") as f:
    json.dump(res, f, indent=1, default=float)
print("\nWrote 06_quantile_variance_results.json")
