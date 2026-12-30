"""FibroScan wand mix in NHANES: CAP elevation and LSM distribution crossing. Downloads public CDC XPTs fresh
(to NHANES_SCRATCH or a temp dir outside the package), computes Taylor-
linearized survey estimates in the BMI 30-<40 overlap band, writes aggregate
results + figure, asserts headlines. No participant-level data are written.
Descriptive association only: wand is assigned by body habitus and the
assignment variable (skin-capsule distance) is not released."""
import os, json, tempfile, urllib.request
import numpy as np, pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRATCH = os.environ.get("NHANES_SCRATCH") or tempfile.mkdtemp(
    prefix="nhanes-fibro-", dir=os.path.expanduser("~/.cache"))
os.makedirs(SCRATCH, exist_ok=True)
FILES = {"2017-Mar2020": (2017, ["P_LUX", "P_DEMO", "P_BMX", "P_BIOPRO", "P_GHB"], "WTMECPRP"),
         "2021-23": (2021, ["LUX_L", "DEMO_L", "BMX_L", "BIOPRO_L", "GHB_L"], "WTMEC2YR")}

def load(year, names):
    out = None
    for n in names:
        p = os.path.join(SCRATCH, n + ".xpt")
        if not os.path.exists(p):
            urllib.request.urlretrieve(
                f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{n}.xpt", p)
        df = pd.read_sas(p, format="xport")
        out = df if out is None else out.merge(df, on="SEQN", how="left", suffixes=("", "_dup"))
    return out

def prep(df, wcol):
    df = df.copy()
    # LUXSIQRM stored as ~5.4e-79 is a true 0 (complete exams); keep it.
    # Dropping IQR=0 rows removed 8/12 valid adults, mostly XL at LSM cap.
    df["wand"] = df["LUAPNME"].apply(lambda x: x.decode() if isinstance(x, bytes) else x)
    df["XL"] = (df["wand"] == "XL").astype(float)
    df["male"] = (df["RIAGENDR"] == 1).astype(float)
    df["logLSM"] = np.log(df["LUXSMED"]); df["logALT"] = np.log(df["LBXSATSI"])
    for nm, cond in [("ge6", df.LUXSMED >= 6), ("ge8", df.LUXSMED >= 8), ("ge97", df.LUXSMED >= 9.7), ("ge12", df.LUXSMED >= 12),
                     ("cap248", df.LUXCAPM >= 248), ("cap274", df.LUXCAPM >= 274), ("cap285", df.LUXCAPM >= 285), ("cap302", df.LUXCAPM >= 302)]:
        df[nm] = cond.astype(float)
    df["W"] = df[wcol]
    valid = ((df.RIDAGEYR >= 18) & (df.LUANMVGP >= 10) & (df.LUXSIQRM < 30)
             & df.LUXSMED.notna() & df.wand.isin(["M", "XL"]))
    return df[valid].copy()

def covX(d, extra=()):
    b = d.BMXBMI.values - 35
    cols = [np.ones(len(d)), b, b**2 / 10, d.BMXWAIST.values, d.RIDAGEYR.values,
            d.male.values, d.BMXHT.values]
    for r in [2, 3, 4, 6, 7]:
        cols.append((d.RIDRETH3.values == r).astype(float))
    for c in extra:
        cols.append(d[c].values.astype(float))
    return np.column_stack(cols)

def taylor(full, mask, y, X, w):
    idx = np.where(mask)[0]; Xd, yd, wd = X[idx], y[idx], w[idx]
    bread = np.linalg.pinv((Xd.T * wd) @ Xd); beta = bread @ ((Xd.T * wd) @ yd)
    score = np.zeros((len(full), X.shape[1])); score[idx] = Xd * (wd * (yd - Xd @ beta))[:, None]
    meat = np.zeros((X.shape[1], X.shape[1])); strata, psu = full.SDMVSTRA.values, full.SDMVPSU.values
    npsu = 0
    for s in np.unique(strata):
        T = np.array([score[(strata == s) & (psu == p)].sum(0) for p in np.unique(psu[strata == s])])
        npsu += len(T)
        if len(T) > 1:
            C = T - T.mean(0); meat += len(T) / (len(T) - 1) * (C.T @ C)
    V = bread @ meat @ bread
    return beta, np.sqrt(np.diag(V)), npsu - len(np.unique(strata))

def ci(b, se, dfree):
    t = stats.t.ppf(0.975, dfree); return b - t * se, b + t * se

def wlogit(X, y, w):
    beta = np.zeros(X.shape[1])
    for _ in range(60):
        p = 1 / (1 + np.exp(-np.clip(X @ beta, -30, 30)))
        step = np.linalg.solve((X.T * (w * p * (1 - p))) @ X + 1e-8 * np.eye(len(beta)), X.T @ (w * (y - p)))
        beta += step
        if np.max(np.abs(step)) < 1e-9: break
    return 1 / (1 + np.exp(-np.clip(X @ beta, -30, 30)))

OUTCOMES = ["logLSM", "LUXCAPM", "ge6", "ge8", "ge97", "ge12", "cap248", "cap274", "cap285", "cap302"]
rows, share_rows, meta = [], [], {}
for label, (year, names, wcol) in FILES.items():
    d = prep(load(year, names), wcol)
    ov = d[(d.BMXBMI >= 30) & (d.BMXBMI < 40)]
    meta[label] = dict(valid_n=int(len(d)), xl_n=int(d.XL.sum()),
                       xl_wtd_pct=round(100 * np.average(d.XL, weights=d.W), 2),
                       overlap_n=int(len(ov)), overlap_xl_wtd_pct=round(100 * np.average(ov.XL, weights=ov.W), 2),
                       pregnant_valid=int((d.RIDEXPRG == 1).sum()) if "RIDEXPRG" in d else None)
    # XL share by BMI (Taylor SE)
    dd = d.dropna(subset=["BMXBMI"]).reset_index(drop=True)
    cats = pd.cut(dd.BMXBMI, [0, 25, 27.5, 30, 32.5, 35, 37.5, 40, 45, 100])
    for cat in cats.cat.categories:
        m = (cats == cat).values
        if m.sum() < 30: continue
        b, se, _ = taylor(dd, m, dd.XL.values, np.ones((len(dd), 1)), dd.W.values)
        share_rows.append(dict(cycle=label, bmi_band=str(cat), n=int(m.sum()),
                               xl_share_pct=round(100 * b[0], 2), se_pp=round(100 * se[0], 2)))
    def add(method, outcome, b, se, dfree, n):
        lo, hi = ci(b, se, dfree)
        rows.append(dict(cycle=label, method=method, outcome=outcome, n=int(n),
                         estimate=b, se=se, ci_lo=lo, ci_hi=hi))
    # WLS B (+C sensitivity) and sensitivities: complete exam, age>=20 (WLS B)
    for method, extra, filt in [("wlsB", (), lambda x: x), ("wlsC", ("logALT", "LBXGH"), lambda x: x),
                                ("wlsB_complete_exam", (), lambda x: x[x.LUAXSTAT == 1]),
                                ("wlsB_age20plus", (), lambda x: x[x.RIDAGEYR >= 20])]:
        base = filt(d).dropna(subset=["BMXBMI", "BMXWAIST", "RIDAGEYR", "BMXHT"] + list(extra)).reset_index(drop=True)
        mask = ((base.BMXBMI >= 30) & (base.BMXBMI < 40)).values
        Xc = covX(base, extra); X = np.column_stack([Xc[:, :1], base.XL.values, Xc[:, 1:]])
        for o in OUTCOMES:
            ok = base[o].notna().values
            b, se, dfree = taylor(base[ok].reset_index(drop=True), mask[ok],
                                  base.loc[ok, o].values.astype(float), X[ok], base.loc[ok, "W"].values)
            add(method, o, b[1], se[1], dfree, mask[ok].sum())
    # Overlap weights (propensity: BMI quad + waist + age + sex + race + height)
    dd = ov.dropna(subset=["BMXBMI", "BMXWAIST", "RIDAGEYR", "BMXHT"]).reset_index(drop=True)
    ps = wlogit(covX(dd), dd.XL.values, dd.W.values)
    ow = np.where(dd.XL.values == 1, 1 - ps, ps) * dd.W.values
    o = np.argsort(ps); yv, wv = dd.XL.values[o], dd.W.values[o]
    auc = float(1 - np.sum(wv * (1 - yv) * np.cumsum(wv * yv)) / (np.sum(wv * yv) * np.sum(wv * (1 - yv))))
    meta[label].update(ps_n=int(len(dd)), ps_auc=round(auc, 3),
                       ps_frac_outside_05_95=round(float(np.mean((ps < .05) | (ps > .95))), 4))
    for o_ in OUTCOMES:
        ok = dd[o_].notna().values
        X2 = np.column_stack([np.ones(ok.sum()), dd.XL.values[ok]])
        b, se, dfree = taylor(dd[ok].reset_index(drop=True), np.ones(ok.sum(), bool),
                              dd.loc[ok, o_].values.astype(float), X2, ow[ok])
        add("overlap_weighted", o_, b[1], se[1], dfree, ok.sum())
    # Sex-split CAP (WLS B within sex) + CAP-IQR quality by wand in overlap
    for sx, sl in [(1, "men"), (0, "women")]:
        base = d[d.male == sx].dropna(subset=["BMXBMI", "BMXWAIST", "RIDAGEYR", "BMXHT", "LUXCAPM"]).reset_index(drop=True)
        mask = ((base.BMXBMI >= 30) & (base.BMXBMI < 40)).values
        Xc = covX(base); X = np.column_stack([Xc[:, :1], base.XL.values, Xc[:, 1:]])
        b, se, dfree = taylor(base, mask, base.LUXCAPM.values.astype(float), X, base.W.values)
        lo, hi = ci(b[1], se[1], dfree)
        meta[label][f"cap_wlsB_{sl}"] = [round(float(b[1]), 1), round(float(lo), 1), round(float(hi), 1)]
    if "LUXCPIQR" in ov:
        for xl, sl in [(0, "M"), (1, "XL")]:
            g = ov[(ov.XL == xl) & ov.LUXCPIQR.notna()]
            meta[label][f"cap_iqr_mean_{sl}"] = round(float(np.average(g.LUXCPIQR, weights=g.W)), 1)
            meta[label][f"cap_iqr_lt30_pct_{sl}"] = round(100 * float(np.average(g.LUXCPIQR < 30, weights=g.W)), 1)
    # Prevalence sensitivity (all valid adults): shift XL CAP / scale XL LSM
    for shift in [0, -10, -15, -20]:
        cap = d.LUXCAPM + np.where(d.XL == 1, shift, 0)
        meta[label][f"cap274_prev_xl_shift_{shift}"] = round(100 * np.average(cap >= 274, weights=d.W), 2)
    for f in [1.0, 1.05, 1.10, 1.20]:
        lsm = d.LUXSMED * np.where(d.XL == 1, f, 1)
        meta[label][f"lsm8_prev_xl_scale_{f}"] = round(100 * np.average(lsm >= 8, weights=d.W), 2)

res = pd.DataFrame(rows)
# Pooled fixed-effect IVW of Taylor estimates across the two independent cycles
pool = []
for (method, outcome), g in res[res.method.isin(["wlsB", "overlap_weighted"])].groupby(["method", "outcome"]):
    w = 1 / g.se.values**2; b = float(np.sum(w * g.estimate) / np.sum(w)); se = float(np.sqrt(1 / np.sum(w)))
    pool.append(dict(cycle="pooled_IVW", method=method, outcome=outcome, n=int(g.n.sum()),
                     estimate=b, se=se, ci_lo=b - 1.96 * se, ci_hi=b + 1.96 * se))
res = pd.concat([res, pd.DataFrame(pool)], ignore_index=True).round(6)
os.makedirs(f"{PKG}/results", exist_ok=True); os.makedirs(f"{PKG}/figures", exist_ok=True)
res.to_csv(f"{PKG}/results/wand_contrasts.csv", index=False)
pd.DataFrame(share_rows).to_csv(f"{PKG}/results/xl_share_by_bmi.csv", index=False)
json.dump(meta, open(f"{PKG}/results/summary.json", "w"), indent=1)
print(json.dumps(meta, indent=1)); print(res[res.method == "overlap_weighted"].to_string(index=False))

# Figure: XL share by BMI; overlap-weighted label differences (pp)
fig, axes = plt.subplots(2, 1, figsize=(7, 7))
sh = pd.DataFrame(share_rows)
for cyc, g in sh.groupby("cycle"):
    axes[0].errorbar(range(len(g)), g.xl_share_pct, yerr=1.96 * g.se_pp, marker="o", capsize=3, label=cyc)
axes[0].set_xticks(range(len(sh[sh.cycle == '2017-Mar2020'])))
axes[0].set_xticklabels(sh[sh.cycle == "2017-Mar2020"].bmi_band, rotation=30, ha="right", fontsize=8)
axes[0].set_ylabel("XL wand share (%)"); axes[0].set_xlabel("BMI band (kg/m2)")
axes[0].set_title("XL share rises smoothly with BMI (no threshold jump)"); axes[0].legend(); axes[0].grid(alpha=.3)
lab = res[(res.method == "overlap_weighted") & res.outcome.isin(["cap274", "cap285", "ge8", "ge97"])].copy()
lab["est_pp"], lab["lo_pp"], lab["hi_pp"] = lab.estimate * 100, lab.ci_lo * 100, lab.ci_hi * 100
names = {"cap274": "CAP >=274", "cap285": "CAP >=285", "ge8": "LSM >=8 kPa", "ge97": "LSM >=9.7 kPa"}
y = 0; ticks, labels = [], []
for o_ in ["cap274", "cap285", "ge8", "ge97"]:
    for cyc in ["2017-Mar2020", "2021-23", "pooled_IVW"]:
        r = lab[(lab.outcome == o_) & (lab.cycle == cyc)].iloc[0]
        axes[1].errorbar(r.est_pp, y, xerr=[[r.est_pp - r.lo_pp], [r.hi_pp - r.est_pp]], fmt="o", capsize=3)
        ticks.append(y); labels.append(f"{names[o_]} — {cyc}"); y += 1
axes[1].axvline(0, color="k", lw=1); axes[1].set_yticks(ticks); axes[1].set_yticklabels(labels, fontsize=8)
axes[1].set_xlabel("Overlap-weighted XL minus M difference (percentage points, BMI 30-<40)")
axes[1].set_title("CAP labels higher with XL; LSM labels cross by threshold (see table)"); axes[1].grid(alpha=.3)
fig.tight_layout(); fig.savefig(f"{PKG}/figures/fig1_wand_mix.png", dpi=200)

# Headline asserts (tolerances cover CDC file re-issues, not sign flips)
def get(cyc, method, outcome):
    return float(res[(res.cycle == cyc) & (res.method == method) & (res.outcome == outcome)].estimate.iloc[0])
assert abs(get("2017-Mar2020", "overlap_weighted", "LUXCAPM") - 17.0) < 1.5, "CAP headline"
assert abs(get("2017-Mar2020", "overlap_weighted", "cap274") * 100 - 13.4) < 1.5, "CAP>=274 headline"
assert abs(get("pooled_IVW", "overlap_weighted", "logLSM") + 0.057) < 0.02, "pooled log-LSM borderline"
assert get("2017-Mar2020", "overlap_weighted", "ge6") < -0.03, "LSM>=6 depressed (crossing)"
assert get("pooled_IVW", "overlap_weighted", "ge12") > 0, "LSM>=12 higher (crossing)"
assert abs(meta["2017-Mar2020"]["xl_wtd_pct"] - 25.6) < 1.0, "XL share"
print("HEADLINE_ASSERTS=PASS")
