#!/usr/bin/env python3
# Replication/adversarial-check script packaged 2026-12-29 (PRELIMINARY; see ../README.md).
# Data: run download_nhanes.py first, or set NHANES_DATA_DIR to a directory
# holding the NHANES public-use XPTs. No raw NHANES data are redistributed.
# File outputs (where any) go to OUTPUTS_DIR (default ../outputs/).
"""05 — Redo pooled NHANES anaemia p5 estimates with
CDC-correct pooled weights + design-based domain variance.

CDC weighting (NHANES Tutorials - Weighting Module, Example 5 generalised):
2017-Mar2020 pre-pandemic file represents 3.2 years; other cycles 2 years.
Pooled period here = 2 + 3.2 + 2 = 7.2 years, so
  2015-16      w = (2/7.2)   * WTMEC2YR
  2017-Mar2020 w = (3.2/7.2) * WTMECPRP
  2021-23      w = (2/7.2)   * WTMEC2YR   (primary)
Sensitivity: 2021-23 blood analytes use new phlebotomy weight WTPH2YR
(CBC_L analytic notes); earlier cycles had no phlebotomy weight, MEC stands.
Ferritin variant is single-period (2017-Mar2020): WTMECPRP unscaled.

Variance: stratified delete-one-PSU jackknife (JK1) over the FULL design
(all MEC-examined persons; healthy/age/sex are domain indicators, data are
never subset before variance). Strata = cycle x SDMVSTRA, PSU = SDMVPSU.
Same replicates for both sexes -> sex-gap covariance retained.
Cross-checks: Taylor-linearised SE for % below cutoff; Woodruff CI for p5.

Healthy exclusions and quantile definition identical to script 03 for
comparability. Criteria were pre-stated before running.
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
TOTAL_YEARS = sum(c[3] for c in CYCLES)  # 7.2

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
    df["cycle"] = label
    df["years"] = years
    frames.append(df)
df = pd.concat(frames, ignore_index=True)
# MEC weights are ~0 (5e-79) for interview-only persons; design universe =
# MEC-examined (RIDSTATR==2). This is the weight universe, not domain subsetting.
df = df[df.RIDSTATR == 2].reset_index(drop=True)
df["hb"] = df["LBXHGB"] * 10.0
df["male"] = df["RIAGENDR"] == 1
scr = df["LBXSCR"]; k = np.where(df["male"], 0.9, 0.7)
a = np.where(df["male"], -0.302, -0.241)
df["egfr"] = (142 * np.minimum(scr/k, 1)**a * np.maximum(scr/k, 1)**-1.200
              * 0.9938**df["RIDAGEYR"] * np.where(df["male"], 1, 1.012))
df["stratum"] = df["cycle"] + "_" + df["SDMVSTRA"].astype(int).astype(str)
df["psu"] = df["stratum"] + "_" + df["SDMVPSU"].astype(int).astype(str)

# --- weight schemes ---
df["w_raw"] = df["wt_mec_raw"]                                   # earlier (wrong) pooling
df["w_cdc"] = df["wt_mec_raw"] * df["years"] / TOTAL_YEARS       # CDC pooled MEC
phleb_base = np.where(df.cycle == "2021-23",
                      df["WTPH2YR"].fillna(0), df["wt_mec_raw"])
df["w_cdc_phleb"] = phleb_base * df["years"] / TOTAL_YEARS       # sensitivity
df["w_unwt"] = 1.0

def healthy(d, ferritin=False, mcv=False):
    """Braat-like exclusions, identical to script 03."""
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
    """Earlier definition: linear interp on midpoint weighted CDF."""
    i = np.argsort(x); x, w = x[i], w[i]
    if w.sum() <= 0:
        return np.nan
    return float(np.interp(q, (np.cumsum(w) - 0.5*w)/np.sum(w), x))

def wq_ecdf(x, w, q=0.05):
    """Sensitivity: smallest x with cumulative weight share >= q."""
    i = np.argsort(x); x, w = x[i], w[i]
    cw = np.cumsum(w)/np.sum(w)
    return float(x[np.searchsorted(cw, q)])

def estimands(d, w, variant):
    """All estimands as a function of a weight vector over the full design d.
    variant: 'mcv' (pooled) or 'ferritin' (2017-20 design only)."""
    w = np.asarray(w, float)
    out = {}
    hmask = healthy(d, ferritin=(variant == "ferritin"),
                    mcv=(variant == "mcv")).to_numpy()
    hb = d["hb"].to_numpy(); male = d["male"].to_numpy()
    age = d["RIDAGEYR"].to_numpy()
    for agelab, am in [("18-65", (age >= 18) & (age <= 65)),
                       ("66-80", (age >= 66) & (age <= 80))]:
        for sex, sm, cut in [("men", male, 130), ("women", ~male, 120)]:
            dom = am & sm & hmask
            x, wd = hb[dom], w[dom]
            out[f"{agelab}_{sex}_p5"] = wq(x, wd)
            out[f"{agelab}_{sex}_p5ecdf"] = wq_ecdf(x, wd)
            out[f"{agelab}_{sex}_median"] = wq(x, wd, 0.5)
            out[f"{agelab}_{sex}_pctbelow"] = (
                100*np.sum(wd*(x < cut))/np.sum(wd) if wd.sum() > 0 else np.nan)
            # all-persons (hb measured) % below cutoff, context
            domall = am & sm & ~np.isnan(hb)
            out[f"{agelab}_{sex}_pctbelow_all"] = (
                100*np.sum(w[domall]*(hb[domall] < cut))/np.sum(w[domall]))
        out[f"{agelab}_gap"] = out[f"{agelab}_men_p5"] - out[f"{agelab}_women_p5"]
    return out

def jackknife(d, wcol, variant):
    """Stratified delete-one-PSU jackknife over full design d."""
    w = d[wcol].to_numpy(float)
    theta = estimands(d, w, variant)
    strata = d["stratum"].to_numpy(); psu = d["psu"].to_numpy()
    reps = {key: [] for key in theta}
    rep_meta = []  # (stratum, n_psu_in_stratum)
    for s in np.unique(strata):
        psus = np.unique(psu[strata == s])
        nh = len(psus)
        for p in psus:
            wr = w.copy()
            in_s = strata == s
            wr[in_s] *= nh/(nh-1)
            wr[psu == p] = 0.0
            th = estimands(d, wr, variant)
            for key in theta:
                reps[key].append(th[key])
            rep_meta.append((s, nh))
    se = {}
    for key in theta:
        var = 0.0
        vals = np.array(reps[key])
        for s in np.unique(strata):
            idx = [i for i, (ss, _) in enumerate(rep_meta) if ss == s]
            nh = rep_meta[idx[0]][1]
            var += (nh-1)/nh * np.sum((vals[idx] - theta[key])**2)
        se[key] = float(np.sqrt(var))
    return theta, se, {k: np.array(v) for k, v in reps.items()}

def domain_df(d, dom_mask):
    sub = d[dom_mask]
    return int(sub["psu"].nunique() - sub["stratum"].nunique())

def taylor_ratio_se(d, w, dom_mask, y):
    """Taylor-linearised SE (proportion scale) of weighted domain ratio
    sum(w*d*y)/sum(w*d), full design, strata/PSU with-replacement."""
    w = np.asarray(w, float); dom = np.asarray(dom_mask, float)
    y = np.asarray(y, float)
    W = np.sum(w*dom); p = np.sum(w*dom*y)/W
    z = dom*(y - p)/W * w          # linearised values (already weighted)
    strata = d["stratum"].to_numpy(); psu = d["psu"].to_numpy()
    var = 0.0
    for s in np.unique(strata):
        totals = np.array([z[(strata == s) & (psu == p_)].sum()
                           for p_ in np.unique(psu[strata == s])])
        nh = len(totals)
        var += nh/(nh-1) * np.sum((totals - totals.mean())**2)
    return float(p), float(np.sqrt(var))

def woodruff_ci(d, w, dom_mask, level=0.90):
    """Woodruff interval for domain p5: CI for CDF at p5, inverted."""
    hb = d["hb"].to_numpy(); w = np.asarray(w, float)
    dom = np.asarray(dom_mask)
    q = wq(hb[dom], w[dom])
    _, se_f = taylor_ratio_se(d, w, dom, (hb <= q).astype(float))
    dfr = domain_df(d, dom)
    tcrit = stats.t.ppf(0.5 + level/2, dfr)
    lo_f, hi_f = max(0.05 - tcrit*se_f, 1e-4), min(0.05 + tcrit*se_f, 0.9999)
    return (wq(hb[dom], w[dom], lo_f), wq(hb[dom], w[dom], hi_f), se_f)

def ci(theta, se, dfr, level):
    t = stats.t.ppf(0.5 + level/2, dfr)
    return theta - t*se, theta + t*se

def logit_ci_pct(pct, se_pp, dfr, level):
    p, se = pct/100, se_pp/100
    if not (0 < p < 1) or se <= 0:
        return (np.nan, np.nan)
    t = stats.t.ppf(0.5 + level/2, dfr)
    lo = np.log(p/(1-p)) - t*se/(p*(1-p))
    hi = np.log(p/(1-p)) + t*se/(p*(1-p))
    return 100/(1+np.exp(-lo)), 100/(1+np.exp(-hi))

results = {"design": {}, "schemes": {}}
print(f"Full pooled MEC design: n={len(df)} strata={df.stratum.nunique()} "
      f"PSUs={df.psu.nunique()} df={df.psu.nunique()-df.stratum.nunique()}")
for cyc in ["2015-16", "2017-20", "2021-23"]:
    d = df[df.cycle == cyc]
    print(f"  {cyc}: n_mec={len(d)} strata={d.stratum.nunique()} "
          f"PSUs={d.psu.nunique()} sum_w_raw={d.w_raw.sum()/1e6:.1f}M "
          f"sum_w_cdc={d.w_cdc.sum()/1e6:.1f}M")
print(f"  pooled sum w_raw={df.w_raw.sum()/1e6:.1f}M  "
      f"w_cdc={df.w_cdc.sum()/1e6:.1f}M  w_cdc_phleb={df.w_cdc_phleb.sum()/1e6:.1f}M")
results["design"] = dict(n_mec=int(len(df)), strata=int(df.stratum.nunique()),
                         psus=int(df.psu.nunique()),
                         df=int(df.psu.nunique()-df.stratum.nunique()),
                         sum_w_raw=float(df.w_raw.sum()),
                         sum_w_cdc=float(df.w_cdc.sum()))

# domain bookkeeping (MCV pooled / ferritin single)
def domain_info(d, variant):
    info = {}
    hmask = healthy(d, ferritin=(variant == "ferritin"), mcv=(variant == "mcv"))
    for agelab, am in [("18-65", d.RIDAGEYR.between(18, 65)),
                       ("66-80", d.RIDAGEYR.between(66, 80))]:
        for sex, sm in [("men", d.male), ("women", ~d.male)]:
            dom = (am & sm & hmask).to_numpy()
            info[f"{agelab}_{sex}"] = dict(
                n=int(dom.sum()), df=domain_df(d, dom),
                psus=int(d[dom].psu.nunique()), strata=int(d[dom].stratum.nunique()))
    return info

def run_scheme(name, d, wcol, variant, with_jk=True):
    theta = estimands(d, d[wcol].to_numpy(float), variant)
    entry = {"theta": theta}
    if with_jk:
        _, se, _ = jackknife(d, wcol, variant)
        entry["se_jk"] = se
    results["schemes"][name] = entry
    return entry

# --- MCV pooled: raw (replication), CDC MEC (primary), CDC phleb (sens), unweighted
mcv_info = domain_info(df, "mcv")
print("\nMCV domain info:", json.dumps(mcv_info))
for name, wcol, jk in [("mcv_raw", "w_raw", True), ("mcv_cdc", "w_cdc", True),
                       ("mcv_cdc_phleb", "w_cdc_phleb", True),
                       ("mcv_unweighted", "w_unwt", False)]:
    e = run_scheme(name, df, wcol, "mcv", jk)
    t = e["theta"]
    print(f"{name}: 66-80 men p5={t['66-80_men_p5']:.2f} "
          f"women p5={t['66-80_women_p5']:.2f} gap={t['66-80_gap']:.2f} "
          f"pctbelow men={t['66-80_men_pctbelow']:.2f} "
          f"women={t['66-80_women_pctbelow']:.2f} | 18-65 men p5="
          f"{t['18-65_men_p5']:.2f} women p5={t['18-65_women_p5']:.2f} "
          f"gap={t['18-65_gap']:.2f}")

# sanity: replicate earlier raw-weight numbers
t = results["schemes"]["mcv_raw"]["theta"]
assert abs(t["66-80_men_p5"] - 124.0) < 0.15, t
assert abs(t["66-80_women_p5"] - 122.0) < 0.15, t
assert abs(t["66-80_men_pctbelow"] - 8.2) < 0.15, t
print("SANITY OK: raw pooling replicates script 03 (124.0 / 122.0 / 8.2%)")

# --- Ferritin single-cycle 2017-20 (full P design, WTMECPRP unscaled)
dfp = df[df.cycle == "2017-20"].reset_index(drop=True)
fer_info = domain_info(dfp, "ferritin")
print("\nFerritin domain info:", json.dumps(fer_info))
print(f"Ferritin design: n_mec={len(dfp)} strata={dfp.stratum.nunique()} "
      f"PSUs={dfp.psu.nunique()} df={dfp.psu.nunique()-dfp.stratum.nunique()}")
for name, wcol, jk in [("ferritin_wtmecprp", "wt_mec_raw", True),
                       ("ferritin_unweighted", "w_unwt", False)]:
    e = run_scheme(name, dfp, wcol, "ferritin", jk)
    t = e["theta"]
    print(f"{name}: 66-80 men p5={t['66-80_men_p5']:.2f} "
          f"women p5={t['66-80_women_p5']:.2f} gap={t['66-80_gap']:.2f} "
          f"pctbelow men={t['66-80_men_pctbelow']:.2f} "
          f"women={t['66-80_women_pctbelow']:.2f} | 18-65 men p5="
          f"{t['18-65_men_p5']:.2f} women p5={t['18-65_women_p5']:.2f}")
t = results["schemes"]["ferritin_wtmecprp"]["theta"]
assert abs(t["66-80_men_p5"] - 124.9) < 0.15 and abs(t["66-80_women_p5"] - 124.0) < 0.15
print("SANITY OK: ferritin replicates script 01 (124.9 / 124.0)")

# --- Detailed CI table for primary schemes + cross-checks
rows = []
def detail(scheme, d, wcol, variant, info):
    e = results["schemes"][scheme]; theta, se = e["theta"], e["se_jk"]
    hmask = healthy(d, ferritin=(variant == "ferritin"),
                    mcv=(variant == "mcv")).to_numpy()
    hb = d["hb"].to_numpy(); male = d["male"].to_numpy(); age = d["RIDAGEYR"].to_numpy()
    for agelab, am in [("18-65", (age >= 18) & (age <= 65)),
                       ("66-80", (age >= 66) & (age <= 80))]:
        for sex, sm, cut in [("men", male, 130), ("women", ~male, 120)]:
            dom = am & sm & hmask
            dfr = info[f"{agelab}_{sex}"]["df"]; n = int(dom.sum())
            w = d[wcol].to_numpy(float)
            kish = float(w[dom].sum()**2/np.sum(w[dom]**2))
            p5, se5 = theta[f"{agelab}_{sex}_p5"], se[f"{agelab}_{sex}_p5"]
            lo90, hi90 = ci(p5, se5, dfr, 0.90); lo95, hi95 = ci(p5, se5, dfr, 0.95)
            wlo, whi, se_f = woodruff_ci(d, w, dom, 0.90)
            pct, sep = theta[f"{agelab}_{sex}_pctbelow"], se[f"{agelab}_{sex}_pctbelow"]
            plo90, phi90 = logit_ci_pct(pct, sep, dfr, 0.90)
            plo95, phi95 = logit_ci_pct(pct, sep, dfr, 0.95)
            _, se_taylor = taylor_ratio_se(d, w, dom, (hb < cut).astype(float))
            deff = (sep/100)**2 / ((pct/100)*(1-pct/100)/n) if 0 < pct < 100 else np.nan
            rows.append(dict(scheme=scheme, age=agelab, sex=sex, n=n, df=dfr,
                             kish_eff_n=round(kish, 1), p5=p5, p5_se_jk=se5,
                             p5_ci90_lo=lo90, p5_ci90_hi=hi90,
                             p5_ci95_lo=lo95, p5_ci95_hi=hi95,
                             p5_woodruff90_lo=wlo, p5_woodruff90_hi=whi,
                             p5_ecdf=theta[f"{agelab}_{sex}_p5ecdf"],
                             median=theta[f"{agelab}_{sex}_median"],
                             pct_below=pct, pct_se_jk_pp=sep,
                             pct_se_taylor_pp=100*se_taylor,
                             pct_ci90_lo=plo90, pct_ci90_hi=phi90,
                             pct_ci95_lo=plo95, pct_ci95_hi=phi95,
                             pct_below_all=theta[f"{agelab}_{sex}_pctbelow_all"],
                             deff_pct=deff))
        # gap row
        dfr_gap = min(info[f"{agelab}_men"]["df"], info[f"{agelab}_women"]["df"])
        g, seg = theta[f"{agelab}_gap"], se[f"{agelab}_gap"]
        glo90, ghi90 = ci(g, seg, dfr_gap, 0.90)
        glo95, ghi95 = ci(g, seg, dfr_gap, 0.95)
        rows.append(dict(scheme=scheme, age=agelab, sex="gap_men_minus_women",
                         n=np.nan, df=dfr_gap, p5=g, p5_se_jk=seg,
                         p5_ci90_lo=glo90, p5_ci90_hi=ghi90,
                         p5_ci95_lo=glo95, p5_ci95_hi=ghi95))

detail("mcv_cdc", df, "w_cdc", "mcv", mcv_info)
detail("mcv_raw", df, "w_raw", "mcv", mcv_info)
detail("mcv_cdc_phleb", df, "w_cdc_phleb", "mcv", mcv_info)
detail("ferritin_wtmecprp", dfp, "wt_mec_raw", "ferritin", fer_info)
tab = pd.DataFrame(rows)
pd.set_option("display.width", 250)
print("\n=== DETAIL TABLE ===")
print(tab.round(2).to_string(index=False))
tab.to_csv(os.path.join(OUTPUTS, "05_proper_weights_results.csv"), index=False)

# --- cycle contribution to healthy 66-80 domain weight, raw vs CDC
print("\n=== Healthy 66-80 MCV domain: cycle shares of domain weight ===")
hmask = healthy(df, mcv=True)
for sex, sm in [("men", df.male), ("women", ~df.male)]:
    dom = df.RIDAGEYR.between(66, 80) & sm & hmask
    for cyc in ["2015-16", "2017-20", "2021-23"]:
        m = dom & (df.cycle == cyc)
        print(f"{sex} {cyc}: n={int(m.sum())} "
              f"raw_share={100*df.w_raw[m].sum()/df.w_raw[dom].sum():.1f}% "
              f"cdc_share={100*df.w_cdc[m].sum()/df.w_cdc[dom].sum():.1f}% "
              f"p5_cycle_own_wt={wq(df.hb[m].to_numpy(), df.wt_mec_raw[m].to_numpy()):.1f}")

results["mcv_domain"] = mcv_info; results["ferritin_domain"] = fer_info
with open(os.path.join(OUTPUTS, "05_proper_weights_results.json"), "w") as f:
    json.dump(results, f, indent=1, default=float)
print("\nWrote 05_proper_weights_results.csv / 05_proper_weights_results.json")
