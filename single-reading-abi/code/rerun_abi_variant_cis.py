"""ABI variant CIs raw-XPT rerun (2026-12-29).

Closes S3 figure gap: ABI decomposition variant bars (Fig2) and per-bin
prevalence/SD (Fig1) had no CIs in aggregate sources. Reruns from raw
CDC/NCHS NHANES 1999-2004 XPTs already on disk (downloaded 2026-12-29,
see DATA_PROVENANCE.md in package; hashes recorded in outputs).
Definitions, survey Taylor machinery and Cox implementation adapted
verbatim from package code/analysis_cycle2.py + analysis_appendix_robustness.py
so headline numbers are directly comparable. No download needed.
Survey: 6-yr MEC weights, Taylor linearization, strata SDMVSTRA, PSU nested,
domain estimation, t CI df=#PSU-#strata.
"""
import pandas as pd, numpy as np, json, os, tempfile, hashlib
from scipy import stats
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)  # package root (code/ is one level down)
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
SCRATCH = (os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
           or os.path.join(tempfile.gettempdir(), "single-reading-abi-scratch"))
RAW = os.path.join(SCRATCH, "data")
RAW2 = os.path.join(SCRATCH, "data_cycle2")
RAWX = os.path.join(SCRATCH, "data_extra")
OUT, FIG = os.path.join(PKG, "results"), os.path.join(PKG, "figures")
os.makedirs(OUT, exist_ok=True); os.makedirs(FIG, exist_ok=True)
os.environ.setdefault("MPLCONFIGDIR", os.path.join(SCRATCH, ".mplconfig"))
# Mortality files come from NCHS (auto-downloaded by download_nhanes.py;
# manual fallback in DATA_PROVENANCE.md). If any is missing, run
# everything else and skip mortality gracefully instead of failing;
# mortality-bearing outputs then get a _no_mortality suffix.
MORT_FILES = ["NHANES_1999_2000_MORT_2019_PUBLIC.dat",
              "NHANES_2001_2002_MORT_2019_PUBLIC.dat",
              "NHANES_2003_2004_MORT_2019_PUBLIC.dat"]
MISSING_MORT = [f for f in MORT_FILES
                if not (os.path.exists(os.path.join(RAW2, f))
                        and os.path.getsize(os.path.join(RAW2, f)) > 0)]
MORT_AVAILABLE = not MISSING_MORT
if not MORT_AVAILABLE:
    print("WARNING: NCHS mortality files missing from scratch data_cycle2/: "
          + ", ".join(MISSING_MORT)
          + " - mortality section will be skipped, other results still run.")

# ---------- provenance hashes ----------
hashes = {}
for d in (RAW, RAW2, RAWX):
    for fn in sorted(os.listdir(d)):
        if fn.startswith("."):  # skip .gitkeep etc., hash data files only
            continue
        p = os.path.join(d, fn)
        hashes[os.path.relpath(p, SCRATCH)] = hashlib.sha256(open(p, "rb").read()).hexdigest()

# ---------- load raw XPT ----------
frames = []
for cyc, sfx in [(1999, ""), (2001, "_B"), (2003, "_C")]:
    lex = "LEXABPI" if cyc == 1999 else f"LEXAB{sfx}"
    lab = "LAB18" if cyc == 1999 else f"L40{sfx}"
    a1c = "LAB10" if cyc == 1999 else f"L10{sfx}"
    m = pd.read_sas(os.path.join(RAW, lex + ".xpt"))
    d = pd.read_sas(os.path.join(RAW, f"DEMO{sfx}.xpt"))[["SEQN", "RIDAGEYR", "RIDAGEEX", "RIAGENDR",
        "RIDRETH1", "WTMEC2YR", "SDMVSTRA", "SDMVPSU"] + (["WTMEC4YR"] if cyc < 2003 else [])]
    m = m.merge(d, on="SEQN", how="left")
    m = m.merge(pd.read_sas(os.path.join(RAW2, f"DIQ{sfx}.xpt"))[["SEQN", "DIQ010"]], on="SEQN", how="left")
    lb = pd.read_sas(os.path.join(RAW2, lab + ".xpt"))
    scr = [c for c in lb.columns if c in ("LBXSCR", "LBDSCR")][0]
    m = m.merge(lb[["SEQN", scr]].rename(columns={scr: "SCR"}), on="SEQN", how="left")
    m = m.merge(pd.read_sas(os.path.join(RAW2, a1c + ".xpt"))[["SEQN", "LBXGH"]], on="SEQN", how="left")
    m = m.merge(pd.read_sas(os.path.join(RAWX, f"BMX{sfx}.xpt"))[["SEQN", "BMXBMI"]], on="SEQN", how="left")
    m = m.merge(pd.read_sas(os.path.join(RAWX, f"SMQ{sfx}.xpt"))[["SEQN", "SMQ020", "SMQ040"]], on="SEQN", how="left")
    m = m.merge(pd.read_sas(os.path.join(RAWX, f"BPQ{sfx}.xpt"))[["SEQN", "BPQ020"]], on="SEQN", how="left")
    rows = []
    for line in (open(os.path.join(RAW2, f"NHANES_{cyc}_{cyc+1}_MORT_2019_PUBLIC.dat"))
                 if MORT_AVAILABLE else []):
        if not line.strip(): continue
        def f(a, b):
            s = line[a-1:b].strip(); return np.nan if s in ("", ".") else float(s)
        rows.append((f(1, 6), f(15, 15), f(16, 16), f(17, 19), f(46, 48)))
    m = m.merge(pd.DataFrame(rows, columns=["SEQN", "ELIGSTAT", "MORTSTAT", "UCOD", "PERMTH_EXM"]),
                on="SEQN", how="left")
    m["cycle"] = cyc; frames.append(m)
df = pd.concat(frames, ignore_index=True)
df["wt6"] = np.where(df.cycle <= 2001, (2/3)*df.WTMEC4YR, (1/3)*df.WTMEC2YR)
df = df[df.RIDAGEYR >= 40].copy().reset_index(drop=True)
df["female"] = (df.RIAGENDR == 2).astype(float)
df["diabetes"] = np.where((df.DIQ010 == 1) | (df.LBXGH >= 6.5), 1.0,
                  np.where(df.DIQ010.isin([2, 3]) | (df.LBXGH < 6.5), 0.0, np.nan))
scr = np.where(df.cycle == 1999, 0.960*df.SCR - 0.184, df.SCR)
k = np.where(df.female == 1, 0.7, 0.9); al = np.where(df.female == 1, -0.241, -0.302)
df["eGFR"] = 142*np.minimum(scr/k, 1)**al*np.maximum(scr/k, 1)**-1.200*0.9938**df.RIDAGEYR*np.where(df.female == 1, 1.012, 1.0)
df["bmi"] = np.where(df.BMXBMI.between(10, 80), df.BMXBMI, np.nan)
df["smoke"] = np.where(df.SMQ020 == 2, 0.0, np.where(df.SMQ040.isin([1, 2]), 2.0,
              np.where(df.SMQ040 == 3, 1.0, np.nan)))
df["htn"] = np.where(df.BPQ020 == 1, 1.0, np.where(df.BPQ020 == 2, 0.0, np.nan))

br1, br2 = df.LEXBRP1, df.LEXBRP2; brm = (br1 + br2)/2
df["brmean"] = brm
for s in ["L", "R"]:
    a1, a2 = df[f"LEX{s}PTS1"], df[f"LEX{s}PTS2"]; am = (a1 + a2)/2
    df[f"abi1_{s}"] = a1/br1; df[f"abi2_{s}"] = a2/br2; df[f"abim_{s}"] = am/brm
    df[f"abip_{s}"] = df[f"LEX{s}PTSM"]/df.LEXBRPM
    df[f"abi_brfix_{s}"] = a1/brm
    df[f"abi_anfix_{s}"] = am/br1
    df[f"abi_maxank_{s}"] = np.maximum(a1, a2)/brm
    df[f"abi_maxabi_{s}"] = np.maximum(df[f"abi1_{s}"], df[f"abi2_{s}"])
    df[f"abi_meanabi_{s}"] = (df[f"abi1_{s}"] + df[f"abi2_{s}"])/2
    df[f"abi_debias_{s}"] = a1/(br1 - 1.83)
CATS = ["PAD", "borderline", "normal", "high"]
def classify(mn, mx):
    out = np.full(len(mn), "normal", dtype=object)
    out[(mn > 0.90) & (mn < 1.00)] = "borderline"; out[mx >= 1.40] = "high"; out[mn <= 0.90] = "PAD"
    out[~np.isfinite(mn)] = None; return out
def addcat(dat, prefix, suf):
    mn = dat[[f"{prefix}_L", f"{prefix}_R"]].min(axis=1, skipna=False).values
    mx = dat[[f"{prefix}_L", f"{prefix}_R"]].max(axis=1, skipna=False).values
    dat["min"+suf] = mn; dat["max"+suf] = mx; dat["cat"+suf] = classify(mn, mx); return dat
VARIANTS = [("reading1", "1"), ("debias_brach_minus1.83", "debias"),
            ("brachfix_ankle1_brmean", "brfix"), ("ankfix_ankmean_brach1", "anfix"),
            ("reading2", "2"), ("mean", "m"), ("maxankle", "maxank"),
            ("maxabi", "maxabi"), ("meanabi", "meanabi")]
for p, s in [("abi1", "1"), ("abi2", "2"), ("abim", "m"), ("abip", "p"), ("abi_brfix", "brfix"),
             ("abi_anfix", "anfix"), ("abi_maxank", "maxank"), ("abi_maxabi", "maxabi"),
             ("abi_meanabi", "meanabi"), ("abi_debias", "debias")]:
    df = addcat(df, p, s)

# ---------- survey machinery (second-version verbatim logic) ----------
def psu_meat(scores, strata, psu):
    kk = scores.shape[1]; meat = np.zeros((kk, kk)); npsu = 0; nstra = 0
    key = pd.DataFrame({"h": strata, "i": psu})
    for h, g in key.groupby("h").groups.items():
        idx = np.array(list(g)); ps = np.unique(psu[idx]); nstra += 1; npsu += len(ps)
        if len(ps) < 2: continue
        tots = np.array([scores[idx[psu[idx] == p]].sum(axis=0) for p in ps])
        cen = tots - tots.mean(axis=0)
        meat += len(ps)/(len(ps)-1)*(cen.T @ cen)
    return meat, npsu - nstra
def domain_ratio(dat, y, domain):
    w = dat.wt6.values.astype(float); dom = domain.astype(float)
    yy = np.where(np.isfinite(y), y, 0.0)
    W = np.sum(w*dom); R = np.sum(w*dom*yy)/W
    lin = w*dom*(yy - R)/W
    meat, dof = psu_meat(lin[:, None], dat.SDMVSTRA.values, dat.SDMVPSU.values)
    se = float(np.sqrt(meat[0, 0])); t = stats.t.ppf(0.975, dof)
    return {"est": float(R), "se": se, "ci95": [float(R-t*se), float(R+t*se)], "df": int(dof),
            "n_domain": int(dom.sum()),
            "p_vs0": float(2*stats.t.sf(abs(R/se), dof)) if se > 0 else None}
def pct(r): return {"est_pct": 100*r["est"], "se_pct": 100*r["se"],
                    "ci95_lo_pct": 100*r["ci95"][0], "ci95_hi_pct": 100*r["ci95"][1],
                    "df": r["df"], "n_domain": r["n_domain"], "p_vs0": r["p_vs0"]}

dup_mask = (df.RIDAGEYR.between(40, 59) & df.cat1.notna() & df.catm.notna()).values
dup = df[dup_mask].copy()
assert len(dup) == 2721, len(dup)

# ---------- headline verification ----------
H = {}
H["reclass_overall"] = pct(domain_ratio(df, (df.cat1 != df.catm).astype(float).values, dup_mask))
pb_mask = dup_mask & df.cat1.isin(["PAD", "borderline"]).values
H["reclass_among_single_PADbord"] = pct(domain_ratio(df, (df.cat1 != df.catm).astype(float).values, pb_mask))
exit_y = (df.cat1.isin(["PAD", "borderline"]) & ~df.catm.isin(["PAD", "borderline"])).astype(float).values
H["exit_PADbord_among_single_PADbord"] = pct(domain_ratio(df, exit_y, pb_mask))
for lab, y in [("brachial_alerting_mmHg", (df.LEXBRP1-df.LEXBRP2).values),
               ("ankleL_alerting_mmHg", (df.LEXLPTS1-df.LEXLPTS2).values),
               ("ankleR_alerting_mmHg", (df.LEXRPTS1-df.LEXRPTS2).values),
               ("minABI_mean_minus_single", (df.minm-df.min1).values)]:
    H[lab] = domain_ratio(df, y, dup_mask & np.isfinite(y))
for c in CATS + ["PADbord"]:
    def ind(col, c=c):
        return df[col].isin(["PAD", "borderline"]).astype(float).values if c == "PADbord" \
            else (df[col] == c).astype(float).values
    H[f"prev_single_{c}"] = pct(domain_ratio(df, ind("cat1"), dup_mask))
    H[f"prev_mean_{c}"] = pct(domain_ratio(df, ind("catm"), dup_mask))
    H[f"prev_diff_single_minus_mean_{c}_pp"] = pct(domain_ratio(df, ind("cat1")-ind("catm"), dup_mask))

# ---------- variant CIs (Fig2 + all decomposition variants) ----------
rows = []
for lab, suf in VARIANTS:
    col = "cat" + suf
    for outcome, y in [("PAD", (df[col] == "PAD").astype(float).values),
                       ("borderline", (df[col] == "borderline").astype(float).values),
                       ("PADbord", df[col].isin(["PAD", "borderline"]).astype(float).values),
                       ("normal", (df[col] == "normal").astype(float).values),
                       ("high", (df[col] == "high").astype(float).values)]:
        r = pct(domain_ratio(df, y, dup_mask))
        unw = 100*float(np.mean(y[dup_mask]))
        # paired diffs vs mean and vs reading1 (pp)
        ymean = (df.catm.isin(["PAD", "borderline"]) if outcome == "PADbord"
                 else df.catm == outcome).astype(float).values
        yr1 = (df.cat1.isin(["PAD", "borderline"]) if outcome == "PADbord"
               else df.cat1 == outcome).astype(float).values
        dm = pct(domain_ratio(df, y - ymean, dup_mask))
        d1 = pct(domain_ratio(df, y - yr1, dup_mask))
        rows.append({"variant": lab, "outcome": outcome, "n": int(dup_mask.sum()),
                     "unweighted_pct": unw, **r,
                     "diff_vs_mean_pp": dm["est_pct"], "diff_vs_mean_ci95_lo": dm["ci95_lo_pct"],
                     "diff_vs_mean_ci95_hi": dm["ci95_hi_pct"], "diff_vs_mean_p": dm["p_vs0"],
                     "diff_vs_reading1_pp": d1["est_pct"], "diff_vs_reading1_ci95_lo": d1["ci95_lo_pct"],
                     "diff_vs_reading1_ci95_hi": d1["ci95_hi_pct"], "diff_vs_reading1_p": d1["p_vs0"]})
var_df = pd.DataFrame(rows)
var_df.to_csv(os.path.join(OUT, "fig2_decomposition_variants_with_ci.csv"), index=False)

# brachial-averaging share of weighted PAD excess (point; ratio of paired diffs)
pad = var_df[var_df.outcome == "PAD"].set_index("variant")
share_w = 1 - pad.loc["brachfix_ankle1_brmean", "diff_vs_mean_pp"]/pad.loc["reading1", "diff_vs_mean_pp"]
share_unw = ((pad.loc["reading1", "unweighted_pct"]-pad.loc["brachfix_ankle1_brmean", "unweighted_pct"])
             / (pad.loc["reading1", "unweighted_pct"]-pad.loc["mean", "unweighted_pct"]))

# ---------- Fig1 per-bin CIs (protocol ABI, exact original bins/definitions) ----------
df["PADbord_p"] = (df.minp < 1.00).astype(float)
df["bord_p"] = ((df.minp > 0.90) & (df.minp < 1.00)).astype(float)
bin_rows = []
for center in range(663, 780, 6):
    lo = center - 3
    dom = (df.RIDAGEEX.between(lo, lo+5) & df.minp.notna()).values
    if dom.sum() == 0: continue
    rec = {"bin_center_months": center, "age_minus60_years": (center-720)/12, "n": int(dom.sum())}
    for nm, col in [("PADbord", "PADbord_p"), ("borderline", "bord_p")]:
        r = pct(domain_ratio(df, df[col].values, dom))
        rec[nm+"_wpct"] = r["est_pct"]; rec[nm+"_se_pct"] = r["se_pct"]
        rec[nm+"_ci95_lo"] = r["ci95_lo_pct"]; rec[nm+"_ci95_hi"] = r["ci95_hi_pct"]; rec[nm+"_df"] = r["df"]
    x = df.minp.values; mu = domain_ratio(df, x, dom)["est"]
    var_r = domain_ratio(df, (x-mu)**2, dom)  # linearized, mu treated fixed (approx)
    sd_w = float(np.sqrt(var_r["est"])); sd_se = var_r["se"]/(2*sd_w) if sd_w > 0 else np.nan
    tcrit = stats.t.ppf(0.975, var_r["df"])
    rec.update({"minABI_wmean": mu, "sd_unweighted": float(np.nanstd(x[dom], ddof=1)),
                "sd_weighted": sd_w, "sd_weighted_se_approx": float(sd_se),
                "sd_weighted_ci95_lo_approx": sd_w - tcrit*sd_se,
                "sd_weighted_ci95_hi_approx": sd_w + tcrit*sd_se, "sd_df": var_r["df"]})
    bin_rows.append(rec)
bins = pd.DataFrame(bin_rows)
bins.to_csv(os.path.join(OUT, "fig1_rd_bins_with_ci.csv"), index=False)

# ---------- mortality M0/M1 single-only (appendix Cox, verbatim logic) ----------
def cox(dat, time, event, X, names, weights=None):
    m = np.isfinite(time) & np.isfinite(event) & np.all(np.isfinite(X), axis=1) & (time > 0)
    d = dat[m]; t, e, X = time[m], event[m], X[m]
    w = np.ones(len(t)) if weights is None else weights[m].astype(float)
    w = w/np.mean(w); beta = np.zeros(X.shape[1])
    order = np.argsort(-t); ts, es, Xs, ws = t[order], e[order], X[order], w[order]
    newgrp = np.r_[True, ts[1:] != ts[:-1]]
    gcode = np.cumsum(newgrp)-1; G = gcode[-1]+1
    ends = np.r_[np.where(newgrp)[0][1:]-1, len(ts)-1]
    gtimes = ts[newgrp]; evrows = es == 1
    dW_all = np.zeros(G); np.add.at(dW_all, gcode[evrows], ws[evrows])
    E1_all = np.zeros((G, X.shape[1])); np.add.at(E1_all, gcode[evrows], ws[evrows, None]*Xs[evrows])
    evg = dW_all > 0; ej, dW, E1 = ends[evg], dW_all[evg], E1_all[evg]
    for _ in range(60):
        ex = np.exp(Xs @ beta)*ws
        S0 = np.cumsum(ex); S1 = np.cumsum(Xs*ex[:, None], axis=0)
        S2 = np.cumsum((Xs[:, :, None]*Xs[:, None, :])*ex[:, None, None], axis=0)
        xbar_e = S1[ej]/S0[ej, None]
        grad = np.sum(E1 - dW[:, None]*xbar_e, axis=0)
        hess = -np.einsum('u,ujk->jk', dW, S2[ej]/S0[ej, None, None] - xbar_e[:, :, None]*xbar_e[:, None, :])
        step = np.linalg.pinv(hess) @ grad; beta -= step
        if np.max(np.abs(step)) < 1e-10: break
    cov_model = np.linalg.pinv(-hess)
    xb = X @ beta; exx = np.exp(xb); exs = np.exp(Xs @ beta)*ws
    S0 = np.cumsum(exs); S1 = np.cumsum(Xs*exs[:, None], axis=0)
    eu = gtimes[evg][::-1]; xbar_a = (S1[ej]/S0[ej, None])[::-1]; c_e = (dW/S0[ej])[::-1]
    A_cum = np.cumsum(c_e); B_cum = np.cumsum(c_e[:, None]*xbar_a, axis=0)
    pos = np.searchsorted(eu, t, side="right")-1
    A = np.where(pos >= 0, A_cum[np.maximum(pos, 0)], 0.0)
    B = np.where((pos >= 0)[:, None], B_cum[np.maximum(pos, 0)], 0.0)
    U = -(w*exx)[:, None]*(A[:, None]*X - B)
    pos_e = np.searchsorted(eu, t, side="left"); is_ev = (e == 1)
    U[is_ev] += w[is_ev, None]*(X[is_ev] - xbar_a[pos_e[is_ev]])
    meat, dof = psu_meat(U, d.SDMVSTRA.values, d.SDMVPSU.values)
    cov = cov_model @ meat @ cov_model
    se = np.sqrt(np.maximum(np.diag(cov), 0)); tt = stats.t.ppf(0.975, dof)
    return {"n": int(len(t)), "events": int(e.sum()), "df": int(dof),
            **{names[i]: {"HR": float(np.exp(beta[i])), "se": float(se[i]),
               "ci95_HR": [float(np.exp(beta[i]-tt*se[i])), float(np.exp(beta[i]+tt*se[i]))]}
               for i in range(len(names))}}

if MORT_AVAILABLE:
    dupM = dup[dup.ELIGSTAT == 1].copy()
    pb_s = dupM.cat1.isin(["PAD", "borderline"]).values; pb_m = dupM.catm.isin(["PAD", "borderline"]).values
    grp = np.full(len(dupM), "neither", dtype=object)
    grp[pb_s & pb_m] = "both"; grp[pb_s & ~pb_m] = "single_only"; grp[~pb_s & pb_m] = "mean_only"
    def base_X(dat, kind):
        age10 = (dat.RIDAGEYR.values-50)/10
        if kind == "M0_base":
            return (np.column_stack([age10, dat.female.values, (dat.RIDRETH1.values == 4).astype(float),
                    (dat.RIDRETH1.values == 1).astype(float), (dat.cycle.values == 2001).astype(float),
                    (dat.cycle.values == 2003).astype(float)]),
                    ["age10", "female", "NHB", "MexAm", "cyc2001", "cyc2003"])
        X = np.column_stack([age10, age10**2, dat.female.values,
            (dat.RIDRETH1.values == 1).astype(float), (dat.RIDRETH1.values == 2).astype(float),
            (dat.RIDRETH1.values == 4).astype(float), (dat.RIDRETH1.values == 5).astype(float),
            (dat.cycle.values == 2001).astype(float), (dat.cycle.values == 2003).astype(float),
            dat.diabetes.values, np.minimum(dat.eGFR.values, 120)/15, dat.bmi.values/5,
            (dat.smoke.values == 1).astype(float), (dat.smoke.values == 2).astype(float), dat.htn.values])
        names = ["age10", "age10sq", "female", "MexAm", "OtherHisp", "NHB", "OtherRace", "cyc2001",
                 "cyc2003", "diabetes", "eGFR_per15", "BMI_per5", "former_smoke", "current_smoke", "htn"]
        X[~np.isfinite(dat.smoke.values), 11] = np.nan
        return X, names
    mort = {"n_eligible": int(len(dupM)), "deaths": int(dupM.MORTSTAT.sum()),
            "group_counts": {g: {"n": int((grp == g).sum()),
                                 "deaths": int(dupM.MORTSTAT.values[grp == g].sum())}
                             for g in ["neither", "both", "single_only", "mean_only"]}}
    ev = dupM.MORTSTAT.values.astype(float)
    for kind in ["M0_base", "M1_fuller"]:
        Xb, bn = base_X(dupM, kind); res = {}
        for ename, expo in [("PADbord_single", pb_s.astype(float)), ("PADbord_mean", pb_m.astype(float))]:
            r = cox(dupM, dupM.PERMTH_EXM.values.astype(float), ev,
                    np.column_stack([expo, Xb]), [ename]+bn, weights=dupM.wt6.values)
            res[ename] = {"n": r["n"], "events": r["events"], **r[ename]}
        Xg = np.column_stack([(grp == "both").astype(float), (grp == "single_only").astype(float),
                              (grp == "mean_only").astype(float), Xb])
        r = cox(dupM, dupM.PERMTH_EXM.values.astype(float), ev, Xg,
                ["both", "single_only", "mean_only"]+bn, weights=dupM.wt6.values)
        res["concordance"] = {"n": r["n"], "events": r["events"],
                              **{g: r[g] for g in ["both", "single_only", "mean_only"]}}
        mort[kind] = res
else:
    mort = {"status": "skipped_missing_manual_mortality_files",
            "missing_files": MISSING_MORT,
            "note": "Mortality results were NOT regenerated in this run. "
                    "Run code/download_nhanes.py (public CDC/NCHS URLs, no account; "
                    "manual fallback in DATA_PROVENANCE.md), "
                    "place them in <scratch>/data_cycle2/ (set OPENBIOLOGY_SCRATCH), and re-run for the full record."}
    print("WARNING: mortality section skipped - missing NCHS mortality files: "
          + ", ".join(MISSING_MORT))

# ---------- comparison vs prior packaged results ----------
prior = json.load(open(os.path.join(PKG, "results/results_cycle2.json")))
prior_bins = pd.read_csv(os.path.join(PKG, "results/fig1_rd_bins.csv"))
comp = {
 "n_dup": {"rerun": int(len(dup)), "prior": prior["n_dup"]},
 "reclass_overall_pct": [H["reclass_overall"]["est_pct"], prior["1_survey_headline"]["reclass_overall_pct"]["est"]],
 "reclass_among_single_PADbord_pct": [H["reclass_among_single_PADbord"]["est_pct"],
                                      prior["1_survey_headline"]["reclass_among_single_PADbord_pct"]["est"]],
 "brachial_alerting_mmHg": [H["brachial_alerting_mmHg"]["est"],
                            prior["1_survey_headline"]["brach1_minus_brach2_mmHg"]["est"]],
 "PAD_single_wpct": [H["prev_single_PAD"]["est_pct"], prior["1_survey_headline"]["prev_single_PAD_wpct"]["est"]],
 "PAD_mean_wpct": [H["prev_mean_PAD"]["est_pct"], prior["1_survey_headline"]["prev_mean_PAD_wpct"]["est"]],
 "PAD_excess_pp": [H["prev_diff_single_minus_mean_PAD_pp"]["est_pct"],
                   prior["1_survey_headline"]["prev_diff_single_minus_mean_PAD_pp"]["est"]],
 "variant_PAD_wpct_max_abs_diff_vs_prior": float(max(
     abs(pad.loc[v, "est_pct"] - prior["2_decomposition"][v]["prev_wpct"]["PAD"]) for v in pad.index)),
 "fig1_bins_max_abs_diff_PADbord": float(np.max(np.abs(
     bins.set_index("bin_center_months").loc[prior_bins.bin, "PADbord_wpct"].values - prior_bins.PADbord.values))),
 "fig1_bins_max_abs_diff_sd_unweighted": float(np.max(np.abs(
     bins.set_index("bin_center_months").loc[prior_bins.bin, "sd_unweighted"].values - prior_bins.sd.values))),
 "brachial_averaging_share_weighted": float(share_w),
 "brachial_averaging_share_unweighted": float(share_unw),
}
out = {"provenance_sha256": hashes, "headline": H, "mortality": mort, "comparison_vs_prior": comp,
       "notes": ["Raw XPTs already on disk (CDC download 2026-12-29 per DATA_PROVENANCE.md); no new download.",
                 "Variant CIs: Taylor domain ratio, 6-yr MEC weights, df=44.",
                 "Fig1 SD CI approx: linearized weighted variance, bin mean treated fixed; point SD in CSV both weighted and unweighted (original fig used unweighted).",
                 "Fig1 PADbord = min protocol ABI <1.00 (original definition); Fig2 PADbord = category PAD or borderline (high precedence)."]}
_sfx = "" if MORT_AVAILABLE else "_no_mortality"
json.dump(out, open(os.path.join(OUT, f"results_variant_cis{_sfx}.json"), "w"), indent=1, default=str)
print(f"wrote results/results_variant_cis{_sfx}.json")
pd.DataFrame([{"quantity": k, "rerun": v[0] if isinstance(v, list) else v,
               "prior": v[1] if isinstance(v, list) else ""} for k, v in comp.items()]
             ).to_csv(os.path.join(OUT, f"headline_verification{_sfx}.csv"), index=False)

# ---------- figures (Okabe-Ito, 300 dpi, CIs on every bar/point) ----------
OI = dict(blue="#0072B2", orange="#E69F00", green="#009E73", verm="#D55E00", sky="#56B4E9")
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.alpha": .25, "figure.dpi": 300, "savefig.dpi": 300})
def save(fig, name, rect=None):
    fig.tight_layout(rect=rect)
    for ext in ("png", "pdf"): fig.savefig(os.path.join(FIG, f"{name}.{ext}"), dpi=300)
    plt.close(fig); print(name)

labels = [("reading1", "Reading 1 only\n(≥60 protocol)"), ("debias_brach_minus1.83", "R1, brachial\n−1.83 mmHg"),
          ("brachfix_ankle1_brmean", "Ankle R1 /\nmean brachial"), ("ankfix_ankmean_brach1", "Mean ankle /\nbrachial R1"),
          ("reading2", "Reading 2 only"), ("mean", "Mean of two\n(40–59 protocol)"),
          ("maxankle", "Max ankle /\nmean brachial")]
fig, ax = plt.subplots(figsize=(10, 4.9)); xx = np.arange(len(labels))
for j, (outcome, color, lab) in enumerate([("PAD", OI["verm"], "PAD (≤0.90), weighted %"),
                                           ("PADbord", OI["blue"], "PAD/borderline (<1.00), weighted %")]):
    s = var_df[var_df.outcome == outcome].set_index("variant").loc[[k for k, _ in labels]]
    off = -0.2 if j == 0 else 0.2
    ax.bar(xx+off, s.est_pct, 0.4, color=color, label=lab)
    ax.errorbar(xx+off, s.est_pct, yerr=[s.est_pct-s.ci95_lo_pct, s.ci95_hi_pct-s.est_pct],
                fmt="none", color="k", capsize=3, lw=1.1)
    for i, (v, hi) in enumerate(zip(s.est_pct, s.ci95_hi_pct)):
        ax.text(i+off, hi+0.35, f"{v:.2f}", ha="center", fontsize=8)
ax.set_xticks(xx); ax.set_xticklabels([l for _, l in labels], fontsize=8)
ax.set_ylabel("Weighted prevalence % (ages 40–59, n=2,721)")
ax.set_title("Decomposition: most of the single-reading PAD excess tracks the brachial first reading\n"
             "(error bars: Taylor 95% CI, df=44, all variants; raw-XPT rerun)", fontsize=10)
ax.legend(frameon=False, fontsize=8); ax.set_ylim(0, 13.5)
fig.text(0.01, 0.005, f"Reclassified by mean-of-two: {H['reclass_overall']['est_pct']:.2f}% overall "
         f"(95% CI {H['reclass_overall']['ci95_lo_pct']:.1f}–{H['reclass_overall']['ci95_hi_pct']:.1f}); "
         f"{H['reclass_among_single_PADbord']['est_pct']:.1f}% of single-reading PAD/borderline change category "
         f"({H['reclass_among_single_PADbord']['ci95_lo_pct']:.1f}–{H['reclass_among_single_PADbord']['ci95_hi_pct']:.1f}, n=286), "
         f"of which {H['exit_PADbord_among_single_PADbord']['est_pct']:.1f}% exit PAD/borderline entirely "
         f"(95% CI {H['exit_PADbord_among_single_PADbord']['ci95_lo_pct']:.1f}–{H['exit_PADbord_among_single_PADbord']['ci95_hi_pct']:.1f}).",
         fontsize=8, ha="left", wrap=True)
save(fig, "abi_fig2_decomposition_300dpi", rect=[0, 0.07, 1, 1])

rd = prior["4_RD"]["cut720_bw36"]
fig, ax = plt.subplots(1, 2, figsize=(10, 4.4), sharex=True)
x = bins.age_minus60_years.values
for col, color, mk, lab in [("PADbord", OI["blue"], "o", "PAD/borderline (min ABI <1.00)"),
                            ("borderline", OI["orange"], "s", "Borderline (0.90<min ABI<1.00)")]:
    ax[0].errorbar(x, bins[col+"_wpct"], yerr=[bins[col+"_wpct"]-bins[col+"_ci95_lo"],
                   bins[col+"_ci95_hi"]-bins[col+"_wpct"]], fmt=mk, color=color, ecolor=color,
                   elinewidth=0.9, capsize=2, ms=4, label=lab)
ax[0].axvline(0, color="k", ls="--", lw=1); ax[0].set_xlabel("Age at exam − 60 (years)")
ax[0].set_ylabel("Weighted % (6-month bins, Taylor 95% CI)")
ax[0].legend(frameon=False, fontsize=8, loc="upper left")
ax[0].set_title(f"A. Protocol-ABI prevalence near age 60\nRD jump (PAD/bord., ±36 mo): "
                f"+{rd['PADbord']['jump_pp']:.1f} pp, 95% CI [{rd['PADbord']['ci95_pp'][0]:.1f}, "
                f"{rd['PADbord']['ci95_pp'][1]:.1f}], p={rd['PADbord']['p']:.3f}\n"
                f"n={rd['n']} ({rd['n_below']} below / {rd['n_above']} above) — imprecise, CI includes 0", fontsize=9)
ax[1].errorbar(x, bins.sd_weighted, yerr=[bins.sd_weighted-bins.sd_weighted_ci95_lo_approx,
               bins.sd_weighted_ci95_hi_approx-bins.sd_weighted], fmt="o", color=OI["verm"],
               ecolor=OI["verm"], elinewidth=0.9, capsize=2, ms=4, label="Weighted SD (approx. 95% CI)")
ax[1].scatter(x, bins.sd_unweighted, s=14, color="k", marker="x", label="Unweighted SD (original)")
ax[1].axvline(0, color="k", ls="--", lw=1); ax[1].set_xlabel("Age at exam − 60 (years)")
ax[1].set_ylabel("SD of min ABI (per bin)")
ax[1].legend(frameon=False, fontsize=8)
ax[1].set_title(f"B. Dispersion of min ABI\nbin n={int(bins.n.min())}–{int(bins.n.max())}", fontsize=9)
fig.suptitle("Single- vs duplicate-reading ABI (NHANES 1999–2004): prevalence around the age-60 protocol change",
             fontsize=11)
save(fig, "abi_fig1_rd_age60_300dpi")

print(json.dumps(comp, indent=1))
print(var_df[var_df.outcome.isin(["PAD", "PADbord"])][
    ["variant", "outcome", "est_pct", "ci95_lo_pct", "ci95_hi_pct", "diff_vs_mean_pp",
     "diff_vs_mean_ci95_lo", "diff_vs_mean_ci95_hi", "diff_vs_mean_p"]].to_string(index=False))
print("mortality", json.dumps(mort, indent=1))
print("exit share", H["exit_PADbord_among_single_PADbord"])
