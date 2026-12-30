"""Diet/activity documented-vs-measured pool, NHANES 2021-23 (Preliminary record).

Usage: python3 code/compute.py <data_dir_with_xpt> <out_dir>
Writes <out_dir>/aggregates.csv (aggregate rows only; no participant data)
and asserts the committed headline values, printing MATCH/MISMATCH per
headline and exiting non-zero on any mismatch.

Estimand: complete-case adults (age >=18 with BMI, BP, total cholesterol and
HDL observed; denominator 221.27M weighted, n=5,496 -- NOT all US adults).
Documented/known risk factor = told or medicated hypertension or cholesterol
(BPQ020/BPQ150/BPQ080/BPQ101D). Measured risk factor = documented, or mean
BP >=120/80 (readings 2-3, fallback 1), or total cholesterol >=200 mg/dL, or
low HDL (<40 men, <50 women). MEC weights (WTMEC2YR; fasting arm WTSAF2YR);
Taylor-linearized SEs with SDMVSTRA/SDMVPSU.
"""
import math
import os
import sys

import numpy as np
import pandas as pd

FILES = ["DEMO_L", "BMX_L", "BPQ_L", "BPXO_L", "TCHOL_L", "HDL_L",
         "DIQ_L", "SMQ_L", "TRIGLY_L"]

# Committed headlines: quantity -> (pct, se_pp, millions, denom_m, n_dom)
HEADLINES = {
    "denominator_complete_case": (100.0, 0.0, 221.27, 221.27, 5496),
    "known": (48.54, 1.12, 107.40, 221.27, 5496),
    "measured": (83.22, 0.85, 184.14, 221.27, 5496),
    "band_measured_not_known": (34.68, 0.74, 76.74, 221.27, 5496),
    "symmetric_strict": (72.53, 1.28, 160.48, 221.27, 5496),
    "pce_ge7p5_not_measured_increment": (0.97, 0.20, 1.27, 131.71, 3694),
}


def load(data_dir):
    d = pd.read_sas(os.path.join(data_dir, "DEMO_L.xpt"))
    for name in FILES[1:]:
        d = d.merge(pd.read_sas(os.path.join(data_dir, name + ".xpt")),
                    on="SEQN", how="left", suffixes=("", "_dup"))
    d = d[[c for c in d.columns if not c.endswith("_dup")]]
    for kind in ("SY", "DI"):
        d[kind] = d[[f"BPXO{kind}2", f"BPXO{kind}3"]].mean(axis=1)
        miss = d[kind].isna()
        d.loc[miss, kind] = d.loc[miss, f"BPXO{kind}1"]
    return d


def main():
    data_dir, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    d = load(data_dir)

    def estimate(y, domain, weight="WTMEC2YR"):
        keep = domain & d[weight].notna() & (d[weight] > 0)
        sub = d.loc[keep]
        w = sub[weight].to_numpy(float)
        yy = y.loc[keep].to_numpy(float)
        den, num = w.sum(), (w * yy).sum()
        r = num / den

        def se_of(z):
            frame = pd.DataFrame({"s": sub["SDMVSTRA"].to_numpy(),
                                  "p": sub["SDMVPSU"].to_numpy(), "z": z})
            psu = frame.groupby(["s", "p"])["z"].sum().reset_index()
            var = 0.0
            for _, g in psu.groupby("s"):
                t = g["z"].to_numpy()
                if len(t) > 1:
                    var += len(t) / (len(t) - 1) * ((t - t.mean()) ** 2).sum()
            return math.sqrt(var)

        return dict(pct=round(100 * r, 2),
                    se_pp=round(100 * se_of(w * (yy - r) / den), 2),
                    millions=round(num / 1e6, 2),
                    se_m=round(se_of(w * yy) / 1e6, 2),
                    denom_m=round(den / 1e6, 2),
                    n_dom=int(keep.sum()), n_num=int(yy.sum()))

    adult = d.RIDAGEYR >= 18
    known = (d.BPQ020 == 1) | (d.BPQ150 == 1) | (d.BPQ080 == 1) | (d.BPQ101D == 1)
    low_hdl = ((d.RIAGENDR == 1) & (d.LBDHDD < 40)) | ((d.RIAGENDR == 2) & (d.LBDHDD < 50))
    measured = ((d.BPQ020 == 1) | (d.BPQ150 == 1) | (d.SY >= 120) | (d.DI >= 80)
                | (d.BPQ080 == 1) | (d.BPQ101D == 1) | (d.LBXTC >= 200) | low_hdl)
    cc = adult & d.BMXBMI.notna() & d.SY.notna() & d.LBXTC.notna() & d.LBDHDD.notna()
    # Symmetric strict rung: told/medicated in BOTH arms, BP >=130/80, TC >=240/low HDL.
    strict = ((d.BPQ020 == 1) | (d.BPQ150 == 1) | (d.SY >= 130) | (d.DI >= 80)
              | (d.BPQ080 == 1) | (d.BPQ101D == 1) | (d.LBXTC >= 240) | low_hdl)
    # Asymmetric variant kept only as a labelled check; NOT quotable (see README).
    asym = ((d.BPQ020 == 1) | (d.BPQ150 == 1) | (d.SY >= 130) | (d.DI >= 80)
            | (d.LBXTC >= 240) | low_hdl)

    rows = {}

    def add(key, y, dom, weight="WTMEC2YR"):
        rows[key] = estimate(y, dom, weight)

    add("denominator_complete_case", cc, cc)
    add("known", known, cc)
    add("measured", measured, cc)
    add("band_measured_not_known", measured & ~known, cc)
    add("band_share_of_measured", measured & ~known, cc & measured)
    add("no_rf_clean", ~measured & ~(d.BMXBMI >= 30)
        & ~d.SMQ040.isin([1, 2]) & ~(d.DIQ010 == 1), cc)
    add("symmetric_strict", strict, cc)
    add("asymmetric_strict_NOT_QUOTABLE_check", asym, cc)
    for lo, hi in [(18, 39), (40, 64), (65, 120)]:
        dom = cc & d.RIDAGEYR.between(lo, hi)
        add(f"measured_{lo}_{hi}", measured, dom)
        add(f"known_{lo}_{hi}", known, dom)
    add("complete_case_share_of_all_adults", cc, adult)
    add("all_adults_total", adult, adult)
    for lo, hi in [(18, 39), (40, 64), (65, 120)]:
        add(f"cc_share_age_{lo}_{hi}", cc, adult & d.RIDAGEYR.between(lo, hi))
    add("cc_share_female", cc, adult & (d.RIAGENDR == 2))
    add("cc_share_male", cc, adult & (d.RIAGENDR == 1))
    add("known_all_adults_no_lab_req", known, adult)

    # PCE: Goff et al. 2013 pooled cohort equations, ages 40-79.
    age, tc, hdl, sbp = d.RIDAGEYR, d.LBXTC, d.LBDHDD, d.SY
    la, lt, lh, ls = np.log(age), np.log(tc), np.log(hdl), np.log(sbp)
    tr = (d.BPQ150 == 1).astype(float)
    sm = d.SMQ040.isin([1, 2]).astype(float)
    di = (d.DIQ010 == 1).astype(float)
    blk, fem = d.RIDRETH3 == 4, d.RIAGENDR == 2
    risk = pd.Series(np.nan, index=d.index)
    groups = [
        (fem & ~blk, -29.799 * la + 4.884 * la**2 + 13.540 * lt - 3.114 * la * lt
         - 13.578 * lh + 3.149 * la * lh + np.where(tr == 1, 2.019, 1.957) * ls
         + 7.574 * sm - 1.665 * la * sm + 0.661 * di, 0.9665, -29.18),
        (fem & blk, 17.114 * la + 0.940 * lt - 18.920 * lh + 4.475 * la * lh
         + np.where(tr == 1, 29.291 - 6.432 * la, 27.820 - 6.087 * la) * ls
         + 0.691 * sm + 0.874 * di, 0.9533, 86.61),
        (~fem & ~blk, 12.344 * la + 11.853 * lt - 2.664 * la * lt - 7.990 * lh
         + 1.769 * la * lh + np.where(tr == 1, 1.797, 1.764) * ls
         + 7.837 * sm - 1.795 * la * sm + 0.658 * di, 0.9144, 61.18),
        (~fem & blk, 2.469 * la + 0.302 * lt - 0.307 * lh
         + np.where(tr == 1, 1.916, 1.809) * ls + 0.549 * sm + 0.645 * di,
         0.8954, 19.54),
    ]
    for mask, s, s0, mean in groups:
        risk.loc[mask] = 1 - s0 ** np.exp(s[mask] - mean)
    d["PCE"] = risk.where(age.between(40, 79) & tc.notna() & hdl.notna() & sbp.notna())
    pdom = cc & age.between(40, 79) & d.PCE.notna()
    add("pce_ge7p5_age40_79", d.PCE >= 0.075, pdom)
    add("pce_ge7p5_not_measured_increment", (d.PCE >= 0.075) & ~measured, pdom)
    add("pce_ge7p5_not_known", (d.PCE >= 0.075) & ~known, pdom)
    add("measured_or_pce_age40_79", measured | (d.PCE >= 0.075), pdom)
    add("measured_age40_79", measured, pdom)
    add("pce_ge20_age40_79", d.PCE >= 0.20, pdom)
    add("pce_ge7p5_share_of_measured40_79", d.PCE >= 0.075, pdom & measured)

    # Fasting LDL/TG arm (WTSAF2YR): percentage points only -- fasting weights
    # rescale the millions; do not quote fasting millions as population counts.
    fast = cc & d.WTSAF2YR.notna() & (d.WTSAF2YR > 0) & d.LBDLDL.notna() & d.LBXTLG.notna()
    add("fasting_measured", measured, fast, "WTSAF2YR")
    for nm, cond in [("ldl_ge130", d.LBDLDL >= 130), ("ldl_ge160", d.LBDLDL >= 160),
                     ("tg_ge150", d.LBXTLG >= 150), ("tg_ge200", d.LBXTLG >= 200),
                     ("ldl130_or_tg150", (d.LBDLDL >= 130) | (d.LBXTLG >= 150)),
                     ("ldl160_or_tg200", (d.LBDLDL >= 160) | (d.LBXTLG >= 200))]:
        add(f"fast_{nm}", cond, fast, "WTSAF2YR")
        add(f"fast_{nm}_increment_beyond_measured", cond & ~measured, fast, "WTSAF2YR")
        add(f"fast_measured_or_{nm}", measured | cond, fast, "WTSAF2YR")
    mets = ((d.LBXTLG >= 150).astype(int) + low_hdl.astype(int)
            + ((d.SY >= 130) | (d.DI >= 85)).astype(int)
            + (d.BMXBMI >= 30).astype(int) + (d.DIQ010 == 1).astype(int)) >= 3
    add("fast_mets_proxy_ge3of5", mets, fast, "WTSAF2YR")
    add("fast_mets_proxy_increment", mets & ~measured, fast, "WTSAF2YR")

    out = pd.DataFrame([dict(quantity=k, **v) for k, v in rows.items()])
    out.to_csv(os.path.join(out_dir, "aggregates.csv"), index=False)

    ok = True
    for key, (pct, se, mil, den, n) in HEADLINES.items():
        r = rows[key]
        match = (abs(r["pct"] - pct) <= 0.05 and abs(r["se_pp"] - se) <= 0.05
                 and abs(r["millions"] - mil) <= 0.1
                 and abs(r["denom_m"] - den) <= 0.1 and r["n_dom"] == n)
        print(f"{'MATCH' if match else 'MISMATCH'} {key}: {r['pct']}+/-{r['se_pp']}% "
              f"{r['millions']}M of {r['denom_m']}M complete-case adults (n={r['n_dom']})")
        ok = ok and match
    print("ALL HEADLINES MATCH" if ok else "HEADLINE MISMATCH -- see above")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
