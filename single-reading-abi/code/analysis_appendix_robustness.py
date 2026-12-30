"""ABI appendix robustness (2026-12-29).
Data: NHANES 1999-2004 public-use files in scratch outside the
package (data/ + data_cycle2/ subfolders of $OPENBIOLOGY_SCRATCH;
see DATA_PROVENANCE.md); BMX/SMQ/BPQ in scratch data_extra/ for fuller mortality
adjustment only. Corrected version run 2026-12-29: transport
uses a conditional second-reading model (r2|r1 regression, preserving
regression to the mean) replacing the unconditional delta resampling in
the first packaged draft, which anchored r2 to the noisy r1.
Survey: Taylor linearization, strata SDMVSTRA, PSU nested, domain estimation
(same machinery as the second version). Cox: weighted Breslow, Lin-Wei PSU-cluster robust.
Transport >=60 = scenario arithmetic (conditional simulation), NOT estimates.
"""
import pandas as pd, numpy as np, json, os, tempfile, time
from scipy import stats
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
SCRATCH = (os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
           or os.path.join(tempfile.gettempdir(), "single-reading-abi-scratch"))
D, D2, DX = os.path.join(SCRATCH, "data"), os.path.join(SCRATCH, "data_cycle2"), os.path.join(SCRATCH, "data_extra")
rng = np.random.default_rng(20261229)
# Mortality files come from NCHS (auto-downloaded by download_nhanes.py;
# manual fallback in DATA_PROVENANCE.md). If any is missing, run
# everything else and skip mortality gracefully instead of failing;
# the output then gets a _no_mortality suffix (see end of file).
MORT_FILES = ["NHANES_1999_2000_MORT_2019_PUBLIC.dat",
              "NHANES_2001_2002_MORT_2019_PUBLIC.dat",
              "NHANES_2003_2004_MORT_2019_PUBLIC.dat"]
MISSING_MORT = [f for f in MORT_FILES
                if not (os.path.exists(os.path.join(D2, f))
                        and os.path.getsize(os.path.join(D2, f)) > 0)]
MORT_AVAILABLE = not MISSING_MORT
if not MORT_AVAILABLE:
    print("WARNING: NCHS mortality files missing from scratch data_cycle2/: "
          + ", ".join(MISSING_MORT)
          + " - mortality section will be skipped, other results still run.")
t0 = time.time()

# ---------------- load (as second version + BMI/smoking/HTN) ----------------
frames = []
for cyc, sfx in [(1999, ""), (2001, "_B"), (2003, "_C")]:
    lex = "LEXABPI" if cyc == 1999 else f"LEXAB{sfx}"
    dem = f"DEMO{sfx}"; diq = f"DIQ{sfx}"
    lab = "LAB18" if cyc == 1999 else f"L40{sfx}"
    a1c = "LAB10" if cyc == 1999 else f"L10{sfx}"
    mort = f"NHANES_{cyc}_{cyc+1}_MORT_2019_PUBLIC"
    m = pd.read_sas(os.path.join(D, lex + ".xpt"))
    d = pd.read_sas(os.path.join(D, dem + ".xpt"))[["SEQN", "RIDAGEYR", "RIDAGEEX", "RIAGENDR",
        "RIDRETH1", "WTMEC2YR", "SDMVSTRA", "SDMVPSU"] + (["WTMEC4YR"] if cyc < 2003 else [])]
    m = m.merge(d, on="SEQN", how="left")
    m = m.merge(pd.read_sas(os.path.join(D2, diq + ".xpt"))[["SEQN", "DIQ010"]], on="SEQN", how="left")
    lb = pd.read_sas(os.path.join(D2, lab + ".xpt"))
    scr = [c for c in lb.columns if c in ("LBXSCR", "LBDSCR")][0]
    m = m.merge(lb[["SEQN", scr]].rename(columns={scr: "SCR"}), on="SEQN", how="left")
    m = m.merge(pd.read_sas(os.path.join(D2, a1c + ".xpt"))[["SEQN", "LBXGH"]], on="SEQN", how="left")
    m = m.merge(pd.read_sas(os.path.join(DX, f"BMX{sfx}.xpt"))[["SEQN", "BMXBMI"]], on="SEQN", how="left")
    m = m.merge(pd.read_sas(os.path.join(DX, f"SMQ{sfx}.xpt"))[["SEQN", "SMQ020", "SMQ040"]], on="SEQN", how="left")
    m = m.merge(pd.read_sas(os.path.join(DX, f"BPQ{sfx}.xpt"))[["SEQN", "BPQ020"]], on="SEQN", how="left")
    rows = []
    for line in (open(os.path.join(D2, mort + ".dat")) if MORT_AVAILABLE else []):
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
df["ckd"] = np.where(df.eGFR.notna(), (df.eGFR < 60).astype(float), np.nan)
df["bmi"] = np.where(df.BMXBMI.between(10, 80), df.BMXBMI, np.nan)
df["smoke"] = np.where(df.SMQ020 == 2, 0.0, np.where(df.SMQ040.isin([1, 2]), 2.0,
              np.where(df.SMQ040 == 3, 1.0, np.nan)))  # 0 never 1 former 2 current
df["htn"] = np.where(df.BPQ020 == 1, 1.0, np.where(df.BPQ020 == 2, 0.0, np.nan))
br1, br2 = df.LEXBRP1, df.LEXBRP2; brm = (br1 + br2)/2
df["brmean"] = brm; df["dbr"] = br1 - br2
for s in ["L", "R"]:
    a1, a2 = df[f"LEX{s}PTS1"], df[f"LEX{s}PTS2"]; am = (a1 + a2)/2
    df[f"abi1_{s}"] = a1/br1; df[f"abi2_{s}"] = a2/br2; df[f"abim_{s}"] = am/brm
    df[f"abip_{s}"] = df[f"LEX{s}PTSM"]/df.LEXBRPM
    df[f"da_{s}"] = a1 - a2
CATS = ["PAD", "borderline", "normal", "high"]

def classify(mn, mx, pad_thr=0.90, pad_incl=True, bord_hi=1.00, bord_hi_incl=False,
             high_thr=1.40, high_first=False):
    mn = np.asarray(mn, float); mx = np.asarray(mx, float)
    out = np.full(len(mn), "normal", dtype=object)
    bord = (mn > pad_thr) & ((mn <= bord_hi) if bord_hi_incl else (mn < bord_hi))
    pad = (mn <= pad_thr) if pad_incl else (mn < pad_thr)
    if not pad_incl: bord = (mn >= pad_thr) & ((mn <= bord_hi) if bord_hi_incl else (mn < bord_hi))
    high = mx >= high_thr
    if high_first:
        out[bord] = "borderline"; out[pad] = "PAD"; out[high] = "high"
    else:
        out[bord] = "borderline"; out[high] = "high"; out[pad] = "PAD"
    out[~np.isfinite(mn)] = None
    return out

def person_abi(dat, prefix, how="min"):
    a = dat[[f"{prefix}_L", f"{prefix}_R"]].values.astype(float)
    both = np.isfinite(a).all(axis=1)
    mn = np.where(both, np.nanmin(np.where(np.isfinite(a), a, np.inf), axis=1), np.nan)
    mx = np.where(both, np.nanmax(np.where(np.isfinite(a), a, -np.inf), axis=1), np.nan)
    mean = np.where(both, a.mean(axis=1), np.nan)
    return {"min": mn, "max": mx, "mean": mean}[how], mn, mx

# ---------------- survey machinery (second version) ----------------
_PSU_CACHE = {}
def _psu_index(strata, psu):
    key = (strata.tobytes(), psu.tobytes())
    if key not in _PSU_CACHE:
        pairs = {}
        code = np.empty(len(strata), dtype=int)
        for i, (h, p) in enumerate(zip(strata, psu)):
            if (h, p) not in pairs: pairs[(h, p)] = len(pairs)
            code[i] = pairs[(h, p)]
        psu_stratum = np.array([h for h, p in pairs])
        # stratum codes + PSU count per stratum
        _, scode = np.unique(psu_stratum, return_inverse=True)
        counts = np.bincount(scode)
        _PSU_CACHE[key] = (code, scode, counts, len(pairs), len(counts))
    return _PSU_CACHE[key]

def psu_meat(scores, strata, psu):
    code, scode, counts, npsu, nstra = _psu_index(np.asarray(strata), np.asarray(psu))
    tots = np.zeros((npsu, scores.shape[1]))
    np.add.at(tots, code, scores)
    ssum = np.zeros((nstra, scores.shape[1]))
    np.add.at(ssum, scode, tots)
    cen = tots - (ssum/counts[:, None])[scode]
    fac = np.where(counts > 1, counts/(counts-1), 0.0)[scode]
    meat = (cen*np.sqrt(fac)[:, None]).T @ (cen*np.sqrt(fac)[:, None])
    return meat, npsu - nstra

def domain_ratio(dat, y, domain):
    w = dat.wt6.values.astype(float); dom = np.asarray(domain, float)
    yy = np.where(np.isfinite(y), y, 0.0); dom = dom*np.isfinite(y)
    W = np.sum(w*dom)
    if W == 0: return {'est': float('nan'), 'se': float('nan'), 'ci95': [float('nan')]*2, 'df': 0, 'n_domain': 0, 'p_vs0': None}
    R = np.sum(w*dom*yy)/W
    lin = w*dom*(yy - R)/W
    meat, dof = psu_meat(lin[:, None], dat.SDMVSTRA.values, dat.SDMVPSU.values)
    se = float(np.sqrt(max(meat[0, 0], 0))); t = stats.t.ppf(0.975, dof)
    return {"est": float(R), "se": se, "ci95": [float(R-t*se), float(R+t*se)], "df": int(dof),
            "n_domain": int(dom.sum()),
            "p_vs0": float(2*stats.t.sf(abs(R/se), dof)) if se > 0 else None}

def pct(r): return {"est_pct": 100*r["est"], "se_pp": 100*r["se"],
                    "ci95_pct": [100*x for x in r["ci95"]], "p": r["p_vs0"], "n": r["n_domain"], "df": r["df"]}

def survey_wls(dat, y, X, names):
    m = np.isfinite(y) & np.all(np.isfinite(X), axis=1)
    d = dat[m]; y, X = y[m], X[m]; w = d.wt6.values.astype(float)
    bread = np.linalg.pinv(X.T @ (X*w[:, None]))
    beta = bread @ (X.T @ (w*y)); r = y - X @ beta
    meat, dof = psu_meat(X*(w*r)[:, None], d.SDMVSTRA.values, d.SDMVPSU.values)
    cov = bread @ meat @ bread; se = np.sqrt(np.diag(cov)); t = stats.t.ppf(0.975, dof)
    return {"n": int(len(y)), "df": int(dof), **{names[i]: {"beta": float(beta[i]), "se": float(se[i]),
        "ci95": [float(beta[i]-t*se[i]), float(beta[i]+t*se[i])],
        "p": float(2*stats.t.sf(abs(beta[i]/se[i]), dof))} for i in range(len(names))}}

dup_mask = (df.RIDAGEYR.between(40, 59) &
            np.isfinite(person_abi(df, "abi1")[0]) & np.isfinite(person_abi(df, "abim")[0])).values
dup = df[dup_mask].copy()
out = {"n_age40plus": int(len(df)), "n_dup_40_59": int(len(dup)),
       "dup_by_cycle": {str(k): int(v) for k, v in dup.cycle.value_counts().sort_index().items()}}

# ============ 1a. definition variants ============
def variant_stats(cat1, catm, domain=dup_mask, label=""):
    reclass = (cat1 != catm).astype(float)
    pb1 = np.isin(cat1, ["PAD", "borderline"])
    r = {"label": label,
         "reclass_w": pct(domain_ratio(df, reclass, domain)),
         "reclass_unw_pct": 100*float(reclass[domain].mean()),
         "reclass_among_single_PADbord_w": pct(domain_ratio(df, reclass, domain & pb1)),
         "n_single_PADbord": int((domain & pb1).sum())}
    for c in ["PAD", "borderline"]:
        r[f"prev_single_{c}_w"] = pct(domain_ratio(df, (cat1 == c).astype(float), domain))
        r[f"prev_mean_{c}_w"] = pct(domain_ratio(df, (catm == c).astype(float), domain))
        r[f"diff_{c}_pp"] = pct(domain_ratio(df, (cat1 == c).astype(float)-(catm == c).astype(float), domain))
    r["diff_PADbord_pp"] = pct(domain_ratio(df, pb1.astype(float)-np.isin(catm, ["PAD", "borderline"]).astype(float), domain))
    return r

min1, _, mx1 = person_abi(df, "abi1"); minm, _, mxm = person_abi(df, "abim")
variants = {}
variants["primary_minleg_PADle0.90_bord0.91-0.99_high1.40"] = variant_stats(
    classify(min1, mx1), classify(minm, mxm), label="primary")
variants["PAD_strict_lt0.90_bord0.90-0.99"] = variant_stats(
    classify(min1, mx1, pad_incl=False), classify(minm, mxm, pad_incl=False))
variants["bord_up_to_1.00_inclusive"] = variant_stats(
    classify(min1, mx1, bord_hi_incl=True), classify(minm, mxm, bord_hi_incl=True))
variants["bord_wide_0.91-1.09"] = variant_stats(
    classify(min1, mx1, bord_hi=1.10), classify(minm, mxm, bord_hi=1.10))
variants["no_high_category"] = variant_stats(
    classify(min1, mx1, high_thr=np.inf), classify(minm, mxm, high_thr=np.inf))
variants["high_threshold_1.30"] = variant_stats(
    classify(min1, mx1, high_thr=1.30), classify(minm, mxm, high_thr=1.30))
variants["high_precedence_over_PAD"] = variant_stats(
    classify(min1, mx1, high_first=True), classify(minm, mxm, high_first=True))
for how in ["mean", "max"]:
    v1, _, _ = person_abi(df, "abi1", how); vm, _, _ = person_abi(df, "abim", how)
    variants[f"person_{how}leg"] = variant_stats(classify(v1, v1), classify(vm, vm))
# binary collapses of primary
c1, cm = classify(min1, mx1), classify(minm, mxm)
for lab, s in [("binary_PAD_only", ["PAD"]), ("binary_PADbord", ["PAD", "borderline"])]:
    b1 = np.where(np.isin(c1, s), "pos", "neg"); bm = np.where(np.isin(cm, s), "pos", "neg")
    b1 = np.where(c1 == None, None, b1); bm = np.where(cm == None, None, bm)  # noqa: E711
    variants[lab] = variant_stats(b1, bm)
# leg-level pooled (unweighted; legs within person correlated, descriptive)
legs = []
for s in ["L", "R"]:
    legs.append(pd.DataFrame({"a1": dup[f"abi1_{s}"].values, "am": dup[f"abim_{s}"].values}))
legs = pd.concat(legs).dropna()
lc1, lcm = classify(legs.a1.values, legs.a1.values), classify(legs.am.values, legs.am.values)
variants["leg_level_pooled_unw"] = {
    "n_legs": int(len(legs)), "reclass_unw_pct": 100*float((lc1 != lcm).mean()),
    "reclass_among_single_PADbord_unw_pct":
        100*float((lc1[np.isin(lc1, ["PAD", "borderline"])] != lcm[np.isin(lc1, ["PAD", "borderline"])]).mean()),
    "PAD_single_unw_pct": 100*float((lc1 == "PAD").mean()), "PAD_mean_unw_pct": 100*float((lcm == "PAD").mean())}
print('STAGE0', round(time.time()-t0,1), flush=True)
out["1a_variants"] = variants

# ============ 1b. strata + cycle stability + exclusions ============
def stratum_stats(mask_series, label):
    dom = dup_mask & mask_series.fillna(False).values.astype(bool)
    if dom.sum() < 30: return {"label": label, "n": int(dom.sum())}
    r = variant_stats(c1, cm, domain=dom, label=label)
    r["alerting_brach_mmHg"] = domain_ratio(df, df.dbr.values, dom)
    r["minABI_mean_minus_single"] = domain_ratio(df, (minm-min1), dom)
    sub = df[dom]
    dleg = np.concatenate([(sub.abi1_L-sub.abi2_L).values, (sub.abi1_R-sub.abi2_R).values])
    dleg = dleg[np.isfinite(dleg)]
    r["within_person_abi_sd_unw"] = float(np.std(dleg, ddof=1)/np.sqrt(2))
    return r

strata = {}
for cyc, lab in [(1999, "cycle_1999-2000"), (2001, "cycle_2001-02"), (2003, "cycle_2003-04")]:
    strata[lab] = stratum_stats(df.cycle == cyc, lab)
# cycle heterogeneity: survey WLS reclass ~ cycle dummies (+age/sex)
Xd = np.column_stack([np.ones(len(dup)), (dup.cycle.values == 2001).astype(float),
                      (dup.cycle.values == 2003).astype(float), dup.RIDAGEYR.values-50, dup.female.values])
strata["cycle_heterogeneity_wls"] = survey_wls(dup, (dup.index.map(lambda i: c1[df.index.get_loc(i)] != cm[df.index.get_loc(i)])).astype(float).values
    if False else (c1[dup_mask] != cm[dup_mask]).astype(float), Xd,
    ["const", "cyc2001_vs1999", "cyc2003_vs1999", "age_yr", "female"])
strata["female"] = stratum_stats(df.female == 1, "female")
strata["male"] = stratum_stats(df.female == 0, "male")
for code, lab in [(1, "MexicanAmerican"), (2, "OtherHispanic"), (3, "NHWhite"), (4, "NHBlack"), (5, "Other")]:
    strata["race_"+lab] = stratum_stats(df.RIDRETH1 == code, lab)
strata["diabetes_yes"] = stratum_stats(df.diabetes == 1, "DM")
strata["diabetes_no"] = stratum_stats(df.diabetes == 0, "noDM")
strata["exclude_diabetes"] = stratum_stats(df.diabetes == 0, "exclDM (=noDM, known status)")
strata["ckd_yes_eGFRlt60"] = stratum_stats(df.ckd == 1, "CKD")
strata["exclude_ckd"] = stratum_stats(df.ckd == 0, "exclCKD")
strata["exclude_diabetes_or_ckd"] = stratum_stats((df.diabetes == 0) & (df.ckd == 0), "exclDMorCKD")
strata["diabetes_or_ckd"] = stratum_stats((df.diabetes == 1) | (df.ckd == 1), "DMorCKD")
print('STAGE1', round(time.time()-t0,1), flush=True)
out["1b_strata"] = strata

# ============ 1c. alerting by age band with CIs ============
bands = []
for lo in range(40, 60, 5):
    dom = dup_mask & df.RIDAGEYR.between(lo, lo+4).values
    sub = df[dom]
    dleg = np.concatenate([(sub.abi1_L-sub.abi2_L).values, (sub.abi1_R-sub.abi2_R).values])
    dleg = dleg[np.isfinite(dleg)]
    # bootstrap CI for within-person SD (persons resampled, legs kept together)
    dl = np.column_stack([(sub.abi1_L-sub.abi2_L).values, (sub.abi1_R-sub.abi2_R).values])
    boots = []
    for _ in range(1000):
        idx = rng.integers(0, len(dl), len(dl)); v = dl[idx].ravel(); v = v[np.isfinite(v)]
        boots.append(np.std(v, ddof=1)/np.sqrt(2))
    bands.append({"band": f"{lo}-{lo+4}", "n": int(dom.sum()),
        "alerting_brach_mmHg": domain_ratio(df, df.dbr.values, dom),
        "ankleL_1minus2": domain_ratio(df, df.da_L.values, dom),
        "ankleR_1minus2": domain_ratio(df, df.da_R.values, dom),
        "minABI_mean_minus_single": domain_ratio(df, minm-min1, dom),
        "within_person_abi_sd": float(np.std(dleg, ddof=1)/np.sqrt(2)),
        "within_person_abi_sd_boot_ci95": [float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))],
        "reclass_w": pct(domain_ratio(df, (c1 != cm).astype(float), dom)),
        "PAD_diff_pp": pct(domain_ratio(df, (c1 == "PAD").astype(float)-(cm == "PAD").astype(float), dom))})
# alerting age trend, survey WLS (adj sex/cycle) + simple weighted fit for transport
Xt = np.column_stack([np.ones(len(dup)), dup.RIDAGEYR.values-50, dup.female.values,
                      (dup.cycle.values == 2001).astype(float), (dup.cycle.values == 2003).astype(float)])
trend = survey_wls(dup, dup.dbr.values, Xt, ["const_at50", "per_yr", "female", "cyc2001", "cyc2003"])
Xs = np.column_stack([np.ones(len(dup)), dup.RIDAGEYR.values-50])
trend_simple = survey_wls(dup, dup.dbr.values, Xs, ["const_at50", "per_yr"])
print('STAGE2', round(time.time()-t0,1), flush=True)
out["1c_alerting_by_age"] = {"bands": bands, "trend_adj": trend, "trend_simple": trend_simple}
alert_5559 = bands[-1]["alerting_brach_mmHg"]["est"]
alert_pooled = domain_ratio(df, df.dbr.values, dup_mask)["est"]

# ============ 2. >=60 transport scenarios (scenario arithmetic) ============
# Conditional second-reading model: r2 | r1 multivariate linear regression fit in
# duplicates (r=(brachial, ankleL, ankleR)); residual draws preserve regression-
# to-the-mean. (Unconditional delta resampling is WRONG here: it anchors r2 to the
# noisy r1 and fails to reduce mean-protocol variance.) Scenario = shift of drawn
# B2 by -(mu_scenario - mu_pooled): absent/flat/gradient alerting mean, conditional
# structure held at 40-59 form. Scenario arithmetic, not estimates.
old_mask = (df.RIDAGEYR >= 60) & np.isfinite(person_abi(df, "abi1")[0])
old = df[old_mask].copy()
w_old = old.wt6.values; w_old = w_old/w_old.sum()
obs_min, _, obs_mx = person_abi(old, "abi1")
obs_cat = classify(obs_min, obs_mx)
def wpct_old(mask): return 100*float(np.sum(w_old*np.asarray(mask, float)))
obs = {"n_both_legs": int(len(old)),
       "n_age60plus_left_leg_protocol_ABI": int(((df.RIDAGEYR >= 60) & df.abip_L.notna()).sum()),  # left-leg protocol ABI present; NOT any-leg (any-leg=3961)
       "PAD_w_pct": wpct_old(obs_cat == "PAD"), "borderline_w_pct": wpct_old(obs_cat == "borderline"),
       "PADbord_w_pct": wpct_old(np.isin(obs_cat, ["PAD", "borderline"])),
       "PAD_unw_pct": 100*float((obs_cat == "PAD").mean())}
R1d = dup[["LEXBRP1", "LEXLPTS1", "LEXRPTS1"]].values
R2d = dup[["LEXBRP2", "LEXLPTS2", "LEXRPTS2"]].values
ok = np.isfinite(R1d).all(axis=1) & np.isfinite(R2d).all(axis=1)
Xd = np.column_stack([np.ones(ok.sum()), R1d[ok]])
Bcoef, *_ = np.linalg.lstsq(Xd, R2d[ok], rcond=None)   # 4 x 3
resid = R2d[ok] - Xd @ Bcoef
resid_cov = np.cov(resid.T)
a50, slope = trend_simple["const_at50"]["beta"], trend_simple["per_yr"]["beta"]
def mu_gradient(ages, cap=80):
    return a50 + slope*(np.minimum(ages, cap)-50)
scen_mu = {
    "S_absent_alerting0": np.zeros(len(old)),
    "S_pooled_40-59": np.full(len(old), alert_pooled),
    "S_flat_55-59": np.full(len(old), alert_5559),
    "S_gradient_cap80": mu_gradient(old.RIDAGEYR.values.astype(float), 80),
    "S_gradient_uncapped_topcode85": mu_gradient(old.RIDAGEYR.values.astype(float), 85),
}
scen_info = {"alert_pooled_40_59_w_mmHg": alert_pooled, "alert_55_59_w_mmHg": alert_5559,
             "gradient_intercept_at50": a50, "gradient_slope_per_yr": slope,
             "gradient_mu_at_60_70_80": [float(mu_gradient(np.array([float(a)]))[0]) for a in (60, 70, 80)],
             "cond_model_n_dup": int(ok.sum()),
             "cond_model_coef_rows_intercept_B1_AL1_AR1_cols_B2_AL2_AR2": Bcoef.tolist(),
             "cond_model_resid_sd": np.sqrt(np.diag(resid_cov)).tolist(),
             "cond_model_resid_corr": (resid_cov/np.outer(np.sqrt(np.diag(resid_cov)),
                                        np.sqrt(np.diag(resid_cov)))).tolist(),
             "mean_daL_dup": float(np.nanmean(dup.da_L)), "mean_daR_dup": float(np.nanmean(dup.da_R))}
B1 = old.LEXBRP1.values; A1L = old.LEXLPTS1.values; A1R = old.LEXRPTS1.values
R1o = np.column_stack([B1, A1L, A1R])
age_old = old.RIDAGEYR.values
NSIM = 1500
def codes(mn, mx):
    c = np.full(mn.shape, 2, dtype=np.int8)  # 0 PAD 1 bord 2 normal 3 high
    c[(mn > 0.90) & (mn < 1.00)] = 1; c[mx >= 1.40] = 3; c[mn <= 0.90] = 0
    return c
def simulate(R1, w, obs_code, mu_shift, nsim=NSIM):
    """mu_shift: per-person alerting minus pooled (B2 shifted down by this)."""
    pred = np.column_stack([np.ones(len(R1)), R1]) @ Bcoef
    keys = ["reclass_w", "PAD_meanproto_w", "PADbord_meanproto_w",
            "share_single_PADbord_reclass_down_w", "share_single_PAD_leaving_PAD_w"]
    sims = {k: [] for k in keys}
    pb_obs = obs_code <= 1; pad_obs = obs_code == 0
    L = np.linalg.cholesky(resid_cov)
    done = 0
    while done < nsim:
        R = min(250, nsim-done); done += R
        eps = rng.standard_normal((R, len(R1), 3)) @ L.T
        R2 = pred[None, :, :] + eps
        R2[:, :, 0] -= mu_shift[None, :]
        brm_s = (R1[None, :, 0] + R2[:, :, 0])/2
        abiL = ((R1[None, :, 1] + R2[:, :, 1])/2)/brm_s
        abiR = ((R1[None, :, 2] + R2[:, :, 2])/2)/brm_s
        cat = codes(np.minimum(abiL, abiR), np.maximum(abiL, abiR))
        pb = cat <= 1; pad = cat == 0
        sims["reclass_w"].extend(100*((cat != obs_code[None, :]) @ w))
        sims["PAD_meanproto_w"].extend(100*(pad @ w))
        sims["PADbord_meanproto_w"].extend(100*(pb @ w))
        sims["share_single_PADbord_reclass_down_w"].extend(
            100*((pb_obs[None, :] & ~pb) @ w)/np.sum(w*pb_obs))
        sims["share_single_PAD_leaving_PAD_w"].extend(
            100*((pad_obs[None, :] & ~pad) @ w)/np.sum(w*pad_obs))
    return {k: np.array(v) for k, v in sims.items()}
summ = lambda v: {"median": float(np.median(v)),
                  "sim_interval_95": [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]}
transport = {"observed_single": obs, "scenario_inputs": scen_info, "scenarios": {}}
# validation: simulate within duplicates (pooled alerting), compare actual mean protocol
w_dup = dup.wt6.values; w_dup = w_dup/w_dup.sum()
dup_min1, _, dup_mx1 = person_abi(dup, "abi1")
vsims = simulate(R1d, w_dup, codes(dup_min1, dup_mx1), np.zeros(len(dup)), nsim=1000)
transport["validation_within_duplicates"] = {
    "actual_reclass_w_pct": variants["primary_minleg_PADle0.90_bord0.91-0.99_high1.40"]["reclass_w"]["est_pct"],
    "actual_PAD_mean_w_pct": variants["primary_minleg_PADle0.90_bord0.91-0.99_high1.40"]["prev_mean_PAD_w"]["est_pct"],
    "actual_PADbord_mean_w_pct": 100*float(np.sum(w_dup*np.isin(cm[dup_mask], ["PAD", "borderline"]))),
    **{k: summ(v) for k, v in vsims.items()}}
obs_code = codes(obs_min, obs_mx)
for name, mu in scen_mu.items():
    # deterministic systematic-only: mean-protocol pressures implied by alerting mu
    # (Bmean = B1-mu/2, ankle mean = A1-mean_da/2), no noise/RTM
    det_cat = classify(np.minimum(A1L-np.nanmean(dup.da_L)/2, A1R-np.nanmean(dup.da_R)/2)/(B1-mu/2),
                       np.maximum(A1L-np.nanmean(dup.da_L)/2, A1R-np.nanmean(dup.da_R)/2)/(B1-mu/2))
    det = {"PAD_w_pct_systematic_only": wpct_old(det_cat == "PAD"),
           "PADbord_w_pct_systematic_only": wpct_old(np.isin(det_cat, ["PAD", "borderline"])),
           "systematic_only_excess_PAD_pp": obs["PAD_w_pct"]-wpct_old(det_cat == "PAD"),
           "systematic_only_excess_PADbord_pp": obs["PADbord_w_pct"]-wpct_old(np.isin(det_cat, ["PAD", "borderline"]))}
    sims = simulate(R1o, w_old, obs_code, mu-alert_pooled)
    entry = {"mu_alerting_mmHg_wmean": float(np.average(mu, weights=w_old)),
             "deterministic_systematic_only": det,
             **{k: summ(v) for k, v in sims.items()},
             "excess_PAD_pp": summ(obs["PAD_w_pct"]-sims["PAD_meanproto_w"]),
             "excess_PADbord_pp": summ(obs["PADbord_w_pct"]-sims["PADbord_meanproto_w"]),
             "by_age_band": {}}
    for b, m in [("60-69", (age_old >= 60) & (age_old <= 69)),
                 ("70-79", (age_old >= 70) & (age_old <= 79)), ("80+", age_old >= 80)]:
        wb = w_old[m]/w_old[m].sum()
        bs = simulate(R1o[m], wb, obs_code[m], (mu-alert_pooled)[m], nsim=500)
        entry["by_age_band"][b] = {"n": int(m.sum()), "reclass_w": summ(bs["reclass_w"]),
            "excess_PAD_pp": summ(100*float(np.sum(wb*(obs_code[m] == 0)))-bs["PAD_meanproto_w"]),
            "share_single_PADbord_reclass_down_w": summ(bs["share_single_PADbord_reclass_down_w"])}
    transport["scenarios"][name] = entry
# cross-check: first-version conditional-delta method (pooled alerting only)
delta_dup = (minm-min1)[dup_mask]; base_dup = min1[dup_mask]
bins = np.array([-np.inf, 0.80, 0.90, 0.95, 1.00, 1.10, 1.20, np.inf])
def binidx(x): return np.clip(np.digitize(x, bins)-1, 0, len(bins)-2)
db, ob = binidx(base_dup), binidx(obs_min)
mx_delta_note = "max leg held at observed; high category approx"
sims_cd = {"reclass_w": [], "PAD_meanproto_w": [], "excess_PAD_pp": []}
for _ in range(1000):
    drawn = np.array([rng.choice(delta_dup[db == b]) if np.any(db == b) else 0.0
                      for b in ob]) if False else None
    # vectorized per bin
    new_min = obs_min.copy()
    for b in range(len(bins)-1):
        m = ob == b
        if m.sum(): new_min[m] = obs_min[m] + rng.choice(delta_dup[db == b], size=m.sum(), replace=True)
    cat = codes(new_min, obs_mx)
    sims_cd["reclass_w"].append(wpct_old(cat != obs_code))
    sims_cd["PAD_meanproto_w"].append(wpct_old(cat == 0))
    sims_cd["excess_PAD_pp"].append(obs["PAD_w_pct"]-wpct_old(cat == 0))
transport["crosscheck_conditional_delta_pooled"] = {k: summ(np.array(v)) for k, v in sims_cd.items()}
transport["crosscheck_note"] = mx_delta_note
out["2_transport_scenarios_ge60"] = transport
print('STAGE3', round(time.time()-t0,1), flush=True)

# ============ 3. mortality robustness ============
def cox(dat, time, event, X, names, weights=None, robust=True):
    m = np.isfinite(time) & np.isfinite(event) & np.all(np.isfinite(X), axis=1) & (time > 0)
    d = dat[m]; t, e, X = time[m], event[m], X[m]
    w = np.ones(len(t)) if weights is None else weights[m].astype(float)
    w = w/np.mean(w); beta = np.zeros(X.shape[1])
    order = np.argsort(-t); ts, es, Xs, ws = t[order], e[order], X[order], w[order]
    # contiguous time groups in desc order
    newgrp = np.r_[True, ts[1:] != ts[:-1]]
    gcode = np.cumsum(newgrp)-1; G = gcode[-1]+1
    ends = np.r_[np.where(newgrp)[0][1:]-1, len(ts)-1]
    gtimes = ts[newgrp]
    evrows = es == 1
    dW_all = np.zeros(G); np.add.at(dW_all, gcode[evrows], ws[evrows])
    E1_all = np.zeros((G, X.shape[1])); np.add.at(E1_all, gcode[evrows], ws[evrows, None]*Xs[evrows])
    evg = dW_all > 0
    ej, dW, E1 = ends[evg], dW_all[evg], E1_all[evg]
    for _ in range(60):
        ex = np.exp(Xs @ beta)*ws
        S0 = np.cumsum(ex); S1 = np.cumsum(Xs*ex[:, None], axis=0)
        S2 = np.cumsum((Xs[:, :, None]*Xs[:, None, :])*ex[:, None, None], axis=0)
        xbar_e = S1[ej]/S0[ej, None]
        grad = np.sum(E1 - dW[:, None]*xbar_e, axis=0)
        hess = -np.einsum('u,ujk->jk', dW, S2[ej]/S0[ej, None, None]
                           - xbar_e[:, :, None]*xbar_e[:, None, :])
        step = np.linalg.pinv(hess) @ grad; beta -= step
        if np.max(np.abs(step)) < 1e-10: break
    cov_model = np.linalg.pinv(-hess)
    if robust:
        xb = X @ beta; exx = np.exp(xb)
        exs = np.exp(Xs @ beta)*ws
        S0 = np.cumsum(exs); S1 = np.cumsum(Xs*exs[:, None], axis=0)
        # event times ascending for cumulative A(t), B(t)
        eu = gtimes[evg][::-1]; xbar_a = (S1[ej]/S0[ej, None])[::-1]; c_e = (dW/S0[ej])[::-1]
        A_cum = np.cumsum(c_e); B_cum = np.cumsum(c_e[:, None]*xbar_a, axis=0)
        pos = np.searchsorted(eu, t, side="right")-1
        A = np.where(pos >= 0, A_cum[np.maximum(pos, 0)], 0.0)
        B = np.where((pos >= 0)[:, None], B_cum[np.maximum(pos, 0)], 0.0)
        U = -(w*exx)[:, None]*(A[:, None]*X - B)
        pos_e = np.searchsorted(eu, t, side="left")
        is_ev = (e == 1)
        U[is_ev] += w[is_ev, None]*(X[is_ev] - xbar_a[pos_e[is_ev]])
        meat, dof = psu_meat(U, d.SDMVSTRA.values, d.SDMVPSU.values)
        cov = cov_model @ meat @ cov_model
    else:
        cov, dof = cov_model, len(t)-X.shape[1]
    se = np.sqrt(np.maximum(np.diag(cov), 0)); tt = stats.t.ppf(0.975, dof)
    return {"n": int(len(t)), "events": int(e.sum()), "df": int(dof),
            **{names[i]: {"HR": float(np.exp(beta[i])), "beta": float(beta[i]), "se": float(se[i]),
               "ci95_HR": [float(np.exp(beta[i]-tt*se[i])), float(np.exp(beta[i]+tt*se[i]))],
               "p": float(2*stats.t.sf(abs(beta[i]/se[i]), dof)) if se[i] > 0 else None}
               for i in range(len(names))}}, beta, m

if MORT_AVAILABLE:
    dupM = dup[dup.ELIGSTAT == 1].copy()
    i1 = np.where(dup_mask)[0]; pos = {v: i for i, v in enumerate(df.index)}
    cat1_d = c1[[pos[i] for i in dupM.index]]; catm_d = cm[[pos[i] for i in dupM.index]]
    min1_d = min1[[pos[i] for i in dupM.index]]; minm_d = minm[[pos[i] for i in dupM.index]]
    pb_s = np.isin(cat1_d, ["PAD", "borderline"]); pb_m = np.isin(catm_d, ["PAD", "borderline"])
    grp = np.full(len(dupM), "neither", dtype=object)
    grp[pb_s & pb_m] = "both"; grp[pb_s & ~pb_m] = "single_only"; grp[~pb_s & pb_m] = "mean_only"

    def base_X(dat, kind):
        age10 = (dat.RIDAGEYR.values-50)/10
        if kind == "M0_base":
            X = np.column_stack([age10, dat.female.values, (dat.RIDRETH1.values == 4).astype(float),
                                 (dat.RIDRETH1.values == 1).astype(float),
                                 (dat.cycle.values == 2001).astype(float), (dat.cycle.values == 2003).astype(float)])
            return X, ["age10", "female", "NHB", "MexAm", "cyc2001", "cyc2003"]
        X = np.column_stack([age10, age10**2, dat.female.values,
                             (dat.RIDRETH1.values == 1).astype(float), (dat.RIDRETH1.values == 2).astype(float),
                             (dat.RIDRETH1.values == 4).astype(float), (dat.RIDRETH1.values == 5).astype(float),
                             (dat.cycle.values == 2001).astype(float), (dat.cycle.values == 2003).astype(float),
                             dat.diabetes.values, np.minimum(dat.eGFR.values, 120)/15,
                             dat.bmi.values/5, (dat.smoke.values == 1).astype(float),
                             (dat.smoke.values == 2).astype(float), dat.htn.values])
        names = ["age10", "age10sq", "female", "MexAm", "OtherHisp", "NHB", "OtherRace",
                 "cyc2001", "cyc2003", "diabetes", "eGFR_per15", "BMI_per5", "former_smoke",
                 "current_smoke", "htn_selfreport"]
        # smoking NaN -> both dummies 0 would misclassify; force NaN rows out via bmi col trick:
        X[~np.isfinite(dat.smoke.values), 11] = np.nan
        if kind == "M2_plus_brachialSBP":
            X = np.column_stack([X, dat.brmean.values/10]); names = names + ["mean_brachial_SBP_per10"]
        return X, names

    EXPOS = [("PADbord_single", pb_s.astype(float)), ("PADbord_mean", pb_m.astype(float)),
             ("PAD_single", (cat1_d == "PAD").astype(float)), ("PAD_mean", (catm_d == "PAD").astype(float)),
             ("minABI_single_per_minus0.1", -min1_d/0.1), ("minABI_mean_per_minus0.1", -minm_d/0.1)]
    mort = {"n_eligible": int(len(dupM)), "deaths": int(dupM.MORTSTAT.sum()),
            "cvd_deaths": int(((dupM.MORTSTAT == 1) & dupM.UCOD.isin([1, 5])).sum()),
            "median_followup_mo": float(dupM.PERMTH_EXM.median()),
            "group_counts": {g: {"n": int((grp == g).sum()),
                                 "deaths": int(dupM.MORTSTAT.values[grp == g].sum()),
                                 "cvd_deaths": int(((dupM.MORTSTAT == 1) & dupM.UCOD.isin([1, 5])).values[grp == g].sum()),
                                 "crude_mort_pct": 100*float(dupM.MORTSTAT.values[grp == g].mean())}
                             for g in ["neither", "both", "single_only", "mean_only"]},
            "PAD_counts": {"single_n": int((cat1_d == "PAD").sum()),
                           "single_deaths": int(dupM.MORTSTAT.values[cat1_d == "PAD"].sum()),
                           "mean_n": int((catm_d == "PAD").sum()),
                           "mean_deaths": int(dupM.MORTSTAT.values[catm_d == "PAD"].sum())},
            "covariate_missing_in_dupM": {c: int(dupM[c].isna().sum())
                                          for c in ["diabetes", "eGFR", "bmi", "smoke", "htn"]}}
    ev_all = dupM.MORTSTAT.values.astype(float)
    ev_cvd = ((dupM.MORTSTAT == 1) & dupM.UCOD.isin([1, 5])).astype(float).values
    for kind in ["M0_base", "M1_fuller", "M2_plus_brachialSBP"]:
        Xb, bn = base_X(dupM, kind)
        for outcome, ev in [("allcause", ev_all), ("cvd", ev_cvd)]:
            if kind == "M2_plus_brachialSBP" and outcome == "cvd": continue
            res = {}
            for ename, expo in EXPOS:
                r, _, _ = cox(dupM, dupM.PERMTH_EXM.values.astype(float), ev,
                              np.column_stack([expo, Xb]), [ename]+bn, weights=dupM.wt6.values)
                res[ename] = {"n": r["n"], "events": r["events"], **r[ename]}
            Xg = np.column_stack([(grp == "both").astype(float), (grp == "single_only").astype(float),
                                  (grp == "mean_only").astype(float), Xb])
            r, _, _ = cox(dupM, dupM.PERMTH_EXM.values.astype(float), ev, Xg,
                          ["both", "single_only", "mean_only"]+bn, weights=dupM.wt6.values)
            res["concordance"] = {"n": r["n"], "events": r["events"],
                                  **{g: r[g] for g in ["both", "single_only", "mean_only"]}}
            mort[f"{kind}_{outcome}"] = res
    # unweighted M1
    Xb, bn = base_X(dupM, "M1_fuller")
    res = {}
    for ename, expo in EXPOS[:2]:
        r, _, _ = cox(dupM, dupM.PERMTH_EXM.values.astype(float), ev_all,
                      np.column_stack([expo, Xb]), [ename]+bn, weights=None)
        res[ename] = {"n": r["n"], "events": r["events"], **r[ename]}
    Xg = np.column_stack([(grp == "both").astype(float), (grp == "single_only").astype(float),
                          (grp == "mean_only").astype(float), Xb])
    r, _, _ = cox(dupM, dupM.PERMTH_EXM.values.astype(float), ev_all, Xg,
                  ["both", "single_only", "mean_only"]+bn, weights=None)
    res["concordance"] = {"n": r["n"], "events": r["events"], **{g: r[g] for g in ["both", "single_only", "mean_only"]}}
    mort["M1_fuller_unweighted_allcause"] = res

    def concordance_subset(mask, label, kind="M0_base"):
        sub = dupM[mask].copy(); g = grp[mask]
        Xb, bn = base_X(sub, kind)
        Xg = np.column_stack([(g == "both").astype(float), (g == "single_only").astype(float),
                              (g == "mean_only").astype(float), Xb])
        r, _, _ = cox(sub, sub.PERMTH_EXM.values.astype(float), sub.MORTSTAT.values.astype(float), Xg,
                      ["both", "single_only", "mean_only"]+bn, weights=sub.wt6.values)
        return {"label": label, "model": kind, "n": r["n"], "events": r["events"],
                "group_n": {x: int((g == x).sum()) for x in ["both", "single_only", "mean_only", "neither"]},
                "group_deaths": {x: int(sub.MORTSTAT.values[g == x].sum()) for x in ["both", "single_only", "mean_only", "neither"]},
                **{x: r[x] for x in ["both", "single_only", "mean_only"]}}

    sens = {}
    for cyc in [1999, 2001, 2003]:
        sens[f"leave_out_cycle_{cyc}_M0"] = concordance_subset((dupM.cycle.values != cyc), f"excl {cyc}")
        sens[f"leave_out_cycle_{cyc}_M1"] = concordance_subset((dupM.cycle.values != cyc), f"excl {cyc}", "M1_fuller")
    early = (dupM.MORTSTAT.values == 1) & (dupM.PERMTH_EXM.values <= 24)
    sens["exclude_deaths_first24mo_M0"] = concordance_subset(~early, "excl early deaths")
    sens["exclude_deaths_first24mo_M1"] = concordance_subset(~early, "excl early deaths", "M1_fuller")
    sens["exclude_diabetes_ckd_M0"] = concordance_subset(
        ((dupM.diabetes.values == 0) & (dupM.ckd.values == 0)), "excl DM/CKD")
    print('STAGE4', round(time.time()-t0,1), flush=True)
    mort["sensitivities_concordance"] = sens

    # PSU cluster bootstrap (resample PSUs within strata), M0: diff logHR mean vs single PADbord
    Xb0, bn0 = base_X(dupM, "M0_base")
    boot = {"diff_logHR_PADbord_mean_minus_single": [], "single_only_beta": [], "both_beta": []}
    strata_vals = dupM.SDMVSTRA.values; psu_vals = dupM.SDMVPSU.values
    psu_index = {}
    for h in np.unique(strata_vals):
        for p in np.unique(psu_vals[strata_vals == h]):
            psu_index[(h, p)] = np.where((strata_vals == h) & (psu_vals == p))[0]
    NB = 200
    for b in range(NB):
        idx = []
        for h in np.unique(strata_vals):
            ps = np.unique(psu_vals[strata_vals == h])
            for p in rng.choice(ps, size=len(ps), replace=True):
                idx.append(psu_index[(h, p)])
        idx = np.concatenate(idx)
        sub = dupM.iloc[idx]
        try:
            betas = {}
            for ename, expo in [("s", pb_s[idx].astype(float)), ("m", pb_m[idx].astype(float))]:
                r, beta, _ = cox(sub, sub.PERMTH_EXM.values.astype(float),
                                 sub.MORTSTAT.values.astype(float),
                                 np.column_stack([expo, Xb0[idx]]), [ename]+bn0,
                                 weights=sub.wt6.values, robust=False)
                betas[ename] = beta[0]
            g = grp[idx]
            Xg = np.column_stack([(g == "both").astype(float), (g == "single_only").astype(float),
                                  (g == "mean_only").astype(float), Xb0[idx]])
            r, beta, _ = cox(sub, sub.PERMTH_EXM.values.astype(float), sub.MORTSTAT.values.astype(float),
                             Xg, ["both", "single_only", "mean_only"]+bn0,
                             weights=sub.wt6.values, robust=False)
            boot["diff_logHR_PADbord_mean_minus_single"].append(betas["m"]-betas["s"])
            boot["single_only_beta"].append(beta[1]); boot["both_beta"].append(beta[0])
        except Exception:
            continue
    mort["psu_bootstrap_M0"] = {"n_boot_ok": len(boot["single_only_beta"]),
        **{k: {"median": float(np.median(v)),
               "ci95_percentile": [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))],
               "frac_le_0": float(np.mean(np.array(v) <= 0))} for k, v in boot.items()}}
    # fragility arithmetic
    so = mort["M1_fuller_allcause"]["concordance"]["single_only"]
    mort["fragility"] = {
        "single_only_deaths": mort["group_counts"]["single_only"]["deaths"],
        "single_only_HR_M1": so["HR"], "single_only_CI_M1": so["ci95_HR"],
        "approx_min_detectable_HR_80pct_power_M1": float(np.exp(2.80*so["se"])),
        "events_per_parameter_M1_concordance": mort["M1_fuller_allcause"]["concordance"]["events"]/18,
        "note": "CI does not establish equivalence to 1; upper bound is the honest limit."}
    print('STAGE5', round(time.time()-t0,1), flush=True)
else:
    mort = {"status": "skipped_missing_manual_mortality_files",
            "missing_files": MISSING_MORT,
            "note": "Mortality results were NOT regenerated in this run. "
                    "Run code/download_nhanes.py (public CDC/NCHS URLs, no account; "
                    "manual fallback in DATA_PROVENANCE.md), "
                    "place them in <scratch>/data_cycle2/ (set OPENBIOLOGY_SCRATCH), and re-run for the full record."}
    print("WARNING: mortality section skipped - missing NCHS mortality files: "
          + ", ".join(MISSING_MORT))
out["3_mortality"] = mort
out["runtime_sec"] = time.time()-t0
os.makedirs(os.path.join(BASE, "results"), exist_ok=True)
_outname = "results_appendix.json" if MORT_AVAILABLE else "results_appendix_no_mortality.json"
with open(os.path.join(BASE, "results", _outname), "w") as f:
    json.dump(out, f, indent=1, default=str)
print("done", out["runtime_sec"], "n_dup", len(dup), "n_old", len(old), "wrote results/" + _outname)
