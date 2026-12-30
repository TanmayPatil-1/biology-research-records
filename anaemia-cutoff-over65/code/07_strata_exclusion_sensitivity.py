#!/usr/bin/env python3
# Replication/adversarial-check script packaged 2026-12-29 (PRELIMINARY; see ../README.md).
# Data: run download_nhanes.py first, or set NHANES_DATA_DIR to a directory
# holding the NHANES public-use XPTs. No raw NHANES data are redistributed.
# File outputs (where any) go to OUTPUTS_DIR (default ../outputs/).
"""07 — Anaemia p5 strata + robustness.
(a) race/ethnicity strata, (b) age bands, (c) exclusion-set sensitivity,
(d) MCV>=80 proxy validity vs ferritin in 2017-Mar2020.
Pooled weights = MEC/3 (approximation, labelled;
constant scaling does not change point estimates vs raw pooled MEC).
Bootstrap: PSUs resampled within cycle x strata, domain subset, B=1000.
Criteria were pre-stated before running."""
import os, json, tempfile
import numpy as np, pandas as pd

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
rng = np.random.default_rng(20261229)
CYCLES = [("2015-16", "_I", "WTMEC2YR"), ("2017-20", "P_", "WTMECPRP"),
          ("2021-23", "_L", "WTMEC2YR")]

def load(affix, comp):
    name = affix + comp if affix == "P_" else comp + affix
    return pd.read_sas(os.path.join(DATA, name + ".xpt"), format="xport")

frames = []
for label, affix, wtcol in CYCLES:
    demo = load(affix, "DEMO")
    df = demo[["SEQN", "RIAGENDR", "RIDAGEYR", "RIDRETH3", "SDMVSTRA", "SDMVPSU"]].copy()
    df["wt_raw"] = demo[wtcol]
    keep = {"CBC": ["SEQN", "LBXHGB", "LBXMCVSI"], "FERTIN": ["SEQN", "LBXFER"],
            "HSCRP": ["SEQN", "LBXHSCRP"], "BIOPRO": ["SEQN", "LBXSCR"],
            "BMX": ["SEQN", "BMXBMI"], "COT": ["SEQN", "LBXCOT"],
            "MCQ": ["SEQN", "MCQ010", "MCQ160A", "MCQ160B", "MCQ160C", "MCQ160D",
                    "MCQ160E", "MCQ160F", "MCQ160M", "MCQ160L", "MCQ160P",
                    "MCQ160O", "MCQ160K", "MCQ220"],
            "KIQ_U": ["SEQN", "KIQ022"], "DIQ": ["SEQN", "DIQ010"]}
    for comp, cols in keep.items():
        d = load(affix, comp)
        df = df.merge(d[[c for c in cols if c in d.columns]], on="SEQN", how="left")
    for c in ["MCQ160P", "MCQ160O", "MCQ160K"]:
        if c not in df.columns:
            df[c] = np.nan
    df["cycle"] = label
    frames.append(df)
df = pd.concat(frames, ignore_index=True)
df["hb"] = df["LBXHGB"] * 10.0
df["male"] = df["RIAGENDR"] == 1
df["wt"] = df["wt_raw"] / 3.0  # pooled approximation per task instruction
scr = df["LBXSCR"]; k = np.where(df["male"], 0.9, 0.7)
a = np.where(df["male"], -0.302, -0.241)
df["egfr"] = (142 * np.minimum(scr/k, 1)**a * np.maximum(scr/k, 1)**-1.200
              * 0.9938**df["RIDAGEYR"] * np.where(df["male"], 1, 1.012))
df["resp_chronic"] = ((df["MCQ160P"] == 1) | (df["MCQ160O"] == 1) | (df["MCQ160K"] == 1))

# ---------- exclusion sets ----------
def braat_like(d, iron="mcv"):
    """Headline definition exactly (cotinine missing passes)."""
    m = (d["hb"].notna() & d["LBXHSCRP"].notna() & (d["LBXHSCRP"] <= 5)
         & (d["egfr"] >= 60) & (d["LBXCOT"].fillna(0) < 3)
         & (d["MCQ220"] != 1) & (d["MCQ160B"] != 1) & (d["KIQ022"] != 1)
         & d["BMXBMI"].between(18.5, 29.999))
    if iron == "mcv":
        m &= (d["LBXMCVSI"] >= 80)
    elif iron == "ferritin":
        m &= (d["LBXFER"].notna() & (d["LBXFER"] >= 15)
              & np.where(d["male"], d["LBXFER"] <= 200, d["LBXFER"] <= 150))
    elif iron == "both":
        m &= (d["LBXMCVSI"] >= 80) & (d["LBXFER"].notna() & (d["LBXFER"] >= 15)
              & np.where(d["male"], d["LBXFER"] <= 200, d["LBXFER"] <= 150))
    return m

CHRONIC = ["MCQ010", "MCQ160A", "MCQ160C", "MCQ160D", "MCQ160E", "MCQ160F",
           "MCQ160M", "MCQ160L"]
def braat_closest(d, iron="mcv"):
    """Braat 2024 as far as downloaded NHANES files allow: braat_like +
    any chronic systemic illness available (asthma, arthritis, CHD, angina,
    MI, stroke, thyroid, liver, chronic resp/COPD/emphysema/bronchitis,
    diabetes DIQ010==1) + cotinine must be observed <3.
    NOT available in downloaded files: medications, alcohol, recent acute
    illness/hospitalisation, altitude. Tukey outlier step applied separately
    within sex (66-80) after selection, as Braat did."""
    m = braat_like(d, iron=iron) & d["LBXCOT"].notna() & (d["DIQ010"] != 1) \
        & (~d["resp_chronic"])
    for c in CHRONIC:
        m &= (d[c] != 1)
    return m

def minimal(d, iron="mcv"):
    m = d["hb"].notna()
    if iron == "mcv":
        m &= (d["LBXMCVSI"] >= 80)
    elif iron == "ferritin":
        m &= (d["LBXFER"].notna() & (d["LBXFER"] >= 15)
              & np.where(d["male"], d["LBXFER"] <= 200, d["LBXFER"] <= 150))
    return m

def tukey_keep(x):
    q1, q3 = np.percentile(x, [25, 75]); iqr = q3 - q1
    return (x >= q1 - 1.5*iqr) & (x <= q3 + 1.5*iqr)

# ---------- estimation ----------
def wq(x, w, q=0.05):
    x = np.asarray(x, float); w = np.asarray(w, float)
    i = np.argsort(x); x, w = x[i], w[i]
    return float(np.interp(q, (np.cumsum(w) - 0.5*w)/np.sum(w), x))

def boot_p5(d, B=1000):
    if len(d) < 20:
        return np.array([np.nan])
    x = d["hb"].to_numpy(); w = d["wt"].to_numpy()
    strata = (d["cycle"] + "_" + d["SDMVSTRA"].astype(str)).to_numpy()
    psu = (strata + "_" + d["SDMVPSU"].astype(str)).to_numpy()
    pidx = {p: np.where(psu == p)[0] for p in np.unique(psu)}
    sp = {}
    for p, idx in pidx.items():
        sp.setdefault(strata[idx[0]], []).append(p)
    vals = np.empty(B)
    for b in range(B):
        mult = np.zeros(len(x))
        for psus in sp.values():
            for p in rng.choice(psus, size=len(psus), replace=True):
                mult[pidx[p]] += 1
        vals[b] = wq(x, w*mult)
    return vals

def cell(d, label):
    """d = healthy subset already selected. Returns dict + boot array."""
    if len(d) == 0:
        return {"cell": label, "n_healthy": 0}, np.array([np.nan])
    bv = boot_p5(d)
    sex_male = bool(d["male"].iloc[0]) if d["male"].nunique() == 1 else None
    cutoff = 130 if sex_male else 120
    r = {"cell": label, "n_healthy": int(len(d)),
         "p5_wt": round(wq(d.hb, d.wt), 1),
         "ci90_lo": round(float(np.nanpercentile(bv, 5)), 1),
         "ci90_hi": round(float(np.nanpercentile(bv, 95)), 1),
         "p5_unwt": round(float(np.percentile(d.hb, 5)), 1),
         "median_wt": round(wq(d.hb, d.wt, 0.5), 1),
         "pct_below_cutoff_wt": round(100*float(np.average(d.hb < cutoff, weights=d.wt)), 1)}
    return r, bv

rows = []
old = df[df.RIDAGEYR.between(66, 80)].copy()
print(f"66-80 total n={len(old)} by cycle:\n{old.groupby(['cycle','male']).size()}")

# ===== (c) exclusion sensitivity, pooled =====
print("\n===== (c) EXCLUSION SENSITIVITY pooled 2015-23, 66-80 =====")
sets = {}
for name, fn, iron in [("braat_closest_expanded_mcv", braat_closest, "mcv"),
                       ("braat_like_mcv", braat_like, "mcv"),
                       ("minimal_mcv", minimal, "mcv"),
                       ("all_comers_hb_only", minimal, "none")]:
    for sex, sm in [("men", old.male), ("women", ~old.male)]:
        h = old[sm & fn(old, iron=iron)]
        n_pre_tukey = len(h)
        if name.startswith("braat_closest"):
            h = h[tukey_keep(h["hb"].to_numpy())]
        r, bv = cell(h, f"{name}|{sex}")
        r.update(section="exclusion_pooled", set=name, sex=sex, n_pre_tukey=n_pre_tukey)
        rows.append(r); sets[(name, sex)] = bv
        print(r)

# single-cycle ferritin exclusion sensitivity
print("\n===== (c2) EXCLUSION SENSITIVITY 2017-20 ferritin, 66-80 =====")
p = old[old.cycle == "2017-20"]
for name, fn in [("braat_closest_expanded_ferritin", braat_closest),
                 ("braat_like_ferritin", braat_like),
                 ("minimal_ferritin", minimal)]:
    for sex, sm in [("men", p.male), ("women", ~p.male)]:
        h = p[sm & fn(p, iron="ferritin")]
        n_pre = len(h)
        if name.startswith("braat_closest"):
            h = h[tukey_keep(h["hb"].to_numpy())]
        r, bv = cell(h, f"{name}|{sex}")
        r.update(section="exclusion_2017_ferritin", set=name, sex=sex, n_pre_tukey=n_pre)
        rows.append(r); print(r)

# ===== (a) race/ethnicity strata, braat_like MCV pooled =====
print("\n===== (a) RACE/ETHNICITY STRATA braat-like MCV pooled, 66-80 =====")
RACE = {1: "Mexican American", 2: "Other Hispanic", 3: "NH White",
        4: "NH Black", 6: "NH Asian", 7: "Other/Multiracial"}
healthy_mask = braat_like(old, iron="mcv")
for code, rname in RACE.items():
    for sex, sm in [("men", old.male), ("women", ~old.male)]:
        base = old[(old.RIDRETH3 == code) & sm]
        h = base[braat_like(base, iron="mcv")]
        r, bv = cell(h, f"{rname}|{sex}")
        r.update(section="race", set=rname, sex=sex, n_all=int(len(base)),
                 n_pre_tukey=int(len(h)))
        rows.append(r); print(r, "n_all=", len(base))

# pooled-sex race (secondary, for power context only)
for code, rname in RACE.items():
    base = old[old.RIDRETH3 == code]
    h = base[braat_like(base, iron="mcv")]
    print(f"race pooled-sex {rname}: n_healthy={len(h)} "
          f"p5_wt={wq(h.hb,h.wt):.1f} median={wq(h.hb,h.wt,0.5):.1f}")

# ===== (b) age bands =====
print("\n===== (b) AGE BANDS braat-like MCV pooled =====")
age_boots = {}
for lo, hi in [(66, 70), (71, 75), (76, 80)]:
    for sex, sm in [("men", old.male), ("women", ~old.male)]:
        base = old[old.RIDAGEYR.between(lo, hi) & sm]
        h = base[braat_like(base, iron="mcv")]
        r, bv = cell(h, f"{lo}-{hi}|{sex}")
        r.update(section="ageband", set=f"{lo}-{hi}", sex=sex, n_all=int(len(base)),
                 n_pre_tukey=int(len(h)))
        rows.append(r); age_boots[(lo, sex)] = bv; print(r, "n_all=", len(base))
for sex in ["men", "women"]:
    diff = age_boots[(76, sex)] - age_boots[(66, sex)]
    print(f"age trend {sex}: p5(76-80)-p5(66-70) boot median={np.median(diff):.1f} "
          f"90%CI[{np.percentile(diff,5):.1f},{np.percentile(diff,95):.1f}] "
          f"(independent-cell bootstrap; cells share PSUs so CI approx)")

# ===== (d) MCV proxy validity, 2017-20 =====
print("\n===== (d) MCV PROXY vs FERRITIN, 2017-20, 66-80 =====")
proxy = {}
for scope, base0 in [("all_66_80_with_both", p),
                     ("braat_like_other_exclusions", None)]:
    for sex, sm in [("men", p.male), ("women", ~p.male)]:
        if base0 is not None:
            d = base0[sm & base0["hb"].notna() & base0["LBXFER"].notna()
                      & base0["LBXMCVSI"].notna()]
        else:
            # other exclusions held fixed, iron criterion removed
            d = p[sm & braat_like(p, iron="none") & p["LBXFER"].notna()
                  & p["LBXMCVSI"].notna()]
        upper = 200 if sex == "men" else 150
        replete = (d["LBXFER"] >= 15) & (d["LBXFER"] <= upper)
        notdef = d["LBXFER"] >= 15
        mcv_ok = d["LBXMCVSI"] >= 80
        def sens_spec(cond):
            tp = int((mcv_ok & cond).sum()); fn_ = int((~mcv_ok & cond).sum())
            fp = int((mcv_ok & ~cond).sum()); tn = int((~mcv_ok & ~cond).sum())
            sens = tp/(tp+fn_) if tp+fn_ else np.nan
            spec = tn/(tn+fp) if tn+fp else np.nan
            # weighted versions
            w = d["wt"].to_numpy()
            wsens = w[(mcv_ok & cond).to_numpy()].sum()/w[cond.to_numpy()].sum() if cond.sum() else np.nan
            wspec = w[(~mcv_ok & ~cond).to_numpy()].sum()/w[(~cond).to_numpy()].sum() if (~cond).sum() else np.nan
            return dict(tp=tp, fn=fn_, fp=fp, tn=tn, sens=round(sens,3), spec=round(spec,3),
                        sens_wt=round(float(wsens),3), spec_wt=round(float(wspec),3),
                        ppv_replete_given_mcv_ok=round(tp/(tp+fp),3) if tp+fp else None)
        res = {"scope": scope, "sex": sex, "n": int(len(d)),
               "n_ferritin_lt15": int((d["LBXFER"] < 15).sum()),
               "n_ferritin_gt_upper": int((d["LBXFER"] > upper).sum()),
               "n_mcv_lt80": int((~mcv_ok).sum()),
               "vs_replete_15_upper": sens_spec(replete),
               "vs_not_deficient_ge15": sens_spec(notdef),
               "mcv_lt80_by_ferritin": {
                   "lt15": int(((d["LBXFER"]<15) & ~mcv_ok).sum()),
                   "15_upper": int((replete & ~mcv_ok).sum()),
                   "gt_upper": int(((d["LBXFER"]>upper) & ~mcv_ok).sum())}}
        proxy[f"{scope}|{sex}"] = res
        print(json.dumps(res))

print("\n--- p5 under each iron definition, same 2017-20 sample, other exclusions fixed ---")
for sex, sm in [("men", p.male), ("women", ~p.male)]:
    base = p[sm & braat_like(p, iron="none") & p["LBXFER"].notna() & p["LBXMCVSI"].notna()]
    upper = 200 if sex == "men" else 150
    defs = {"mcv_ge80": base[base["LBXMCVSI"] >= 80],
            "ferritin_replete": base[(base["LBXFER"]>=15) & (base["LBXFER"]<=upper)],
            "both": base[(base["LBXMCVSI"]>=80) & (base["LBXFER"]>=15) & (base["LBXFER"]<=upper)],
            "neither_criterion": base,
            "ferritin_ge15_only": base[base["LBXFER"]>=15]}
    for dn, h in defs.items():
        r, bv = cell(h, f"irondef_{dn}|{sex}")
        r.update(section="iron_definition_2017", set=dn, sex=sex, n_all=int(len(base)),
                 n_pre_tukey=int(len(h)))
        rows.append(r); print(r, "base_n=", len(base))

# also: who does MCV proxy wrongly include/exclude - Hb of discordant groups
print("\n--- discordant groups Hb (braat-like other exclusions, 2017-20) ---")
for sex, sm in [("men", p.male), ("women", ~p.male)]:
    base = p[sm & braat_like(p, iron="none") & p["LBXFER"].notna() & p["LBXMCVSI"].notna()]
    upper = 200 if sex == "men" else 150
    replete = (base["LBXFER"]>=15) & (base["LBXFER"]<=upper)
    for gn, g in [("mcv_ok_ferritin_not_replete_included_by_proxy", base[(base["LBXMCVSI"]>=80) & ~replete]),
                  ("mcv_low_ferritin_replete_excluded_by_proxy", base[(base["LBXMCVSI"]<80) & replete])]:
        if len(g):
            print(sex, gn, "n=", len(g), "hb_median_wt=", round(wq(g.hb,g.wt,0.5),1),
                  "hb_min=", g.hb.min(), "ferritin_median=", round(float(g.LBXFER.median()),1))

out = pd.DataFrame(rows)
out.to_csv(os.path.join(OUTPUTS, "07_strata_results.csv"), index=False)
with open(os.path.join(OUTPUTS, "07_mcv_proxy.json"), "w") as f:
    json.dump(proxy, f, indent=1)
print("\nwrote 07_strata_results.csv", out.shape, "and 07_mcv_proxy.json")
