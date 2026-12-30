"""Recompute aggregate PAQ splice estimates from public CDC/NCHS NHANES files.

Downloads XPT files to a scratch directory outside this package
(OPENBIOLOGY_SCRATCH or PAQ_SCRATCH; default /tmp/paq-reproduce), prints
aggregate estimates only, and checks the headline values against
results/results.csv. No participant-level data are written to the package.
Delete the scratch directory after running if you set it yourself;
reproduce.sh cleans up its own scratch.

Preliminary record: see README.md caveats. The uptake-census counts in
results.csv are hand-coded from the literature census described in the
README; this script does not recompute them.
"""
import os
import urllib.request

import numpy as np
import pandas as pd

SCRATCH = os.environ.get("PAQ_SCRATCH") or os.environ.get(
    "OPENBIOLOGY_SCRATCH", "/tmp/paq-reproduce"
)
os.makedirs(SCRATCH, exist_ok=True)
BASE = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{}/DataFiles/{}.xpt"


def get(name, yr):
    path = os.path.join(SCRATCH, f"{name}.xpt")
    if not os.path.exists(path):
        urllib.request.urlretrieve(BASE.format(yr, name), path)
    return pd.read_sas(path, format="xport")


def wmean(x, w):
    m = x.notna() & w.notna()
    return float((x[m] * w[m]).sum() / w[m].sum()), int(m.sum())


def domain(df, scr, days, mins):
    """Minutes/week for one GPAQ domain; NaN if screener/days/minutes invalid."""
    out = pd.Series(np.nan, index=df.index, dtype=float)
    out[df[scr] == 2] = 0
    valid = (df[scr] == 1) & df[days].between(1, 7) & df[mins].between(1, 1440)
    out[valid] = df.loc[valid, days] * df.loc[valid, mins]
    return out


def analyse_pre(paq, demo, wcol, label, results):
    df = paq.merge(demo, on="SEQN", how="left")
    df = df[df.RIDAGEYR >= 18]
    vig_work = domain(df, "PAQ605", "PAQ610", "PAD615")
    mod_work = domain(df, "PAQ620", "PAQ625", "PAD630")
    transp = domain(df, "PAQ635", "PAQ640", "PAD645")
    vig_rec = domain(df, "PAQ650", "PAQ655", "PAD660")
    mod_rec = domain(df, "PAQ665", "PAQ670", "PAD675")
    series = {
        "all-domain": (mod_work + transp + mod_rec) + 2 * (vig_work + vig_rec),
        "leisure-only": mod_rec + 2 * vig_rec,
        "work-only": mod_work + 2 * vig_work,
        "transport": transp,
    }
    for name, s in series.items():
        meet, n = wmean((s >= 150).where(s.notna()).astype(float), df[wcol])
        any_, _ = wmean((s > 0).where(s.notna()).astype(float), df[wcol])
        mean, _ = wmean(s, df[wcol])
        print(f"{label} {name}: meet>=150 {100*meet:.2f}% (n={n}), "
              f"any {100*any_:.2f}%, mean {mean:.1f} mod-eq min/wk")
        results[(label, name)] = 100 * meet
    sed = df.PAD680.where(df.PAD680.between(0, 1440))
    print(label, "sedentary mean min/day", wmean(sed, df[wcol]))


def freq_week(q, u):
    """Frequency count x unit -> occasions/week. Xport zero-denormals (<0.5) = 0."""
    q = q.mask((q > 0) & (q < 0.5), 0.0)  # denormal zeros only; NaN stays missing
    mult = u.map({b"D": 7, b"W": 1, b"M": 12 / 52.1775, b"Y": 1 / 52.1775,
                  "D": 7, "W": 1, "M": 12 / 52.1775, "Y": 1 / 52.1775})
    out = q.where(q.between(0, 1000)) * mult
    out = np.where(q == 0, 0, out)
    return pd.Series(out, index=q.index, dtype=float)


def analyse_post(paq, demo, wcol, label, results):
    df = paq.merge(demo, on="SEQN", how="left")
    df = df[df.RIDAGEYR >= 18]
    mf = freq_week(df.PAD790Q, df.PAD790U)
    vf = freq_week(df.PAD810Q, df.PAD810U)
    mod = pd.Series(np.nan, index=df.index)
    vig = pd.Series(np.nan, index=df.index)
    mod[mf == 0] = 0
    vig[vf == 0] = 0
    vm = (mf > 0) & df.PAD800.between(1, 1440)
    vv = (vf > 0) & df.PAD820.between(1, 1440)
    mod[vm] = mf[vm] * df.loc[vm, "PAD800"]
    vig[vv] = vf[vv] * df.loc[vv, "PAD820"]
    lei = mod + 2 * vig
    meet, n = wmean((lei >= 150).where(lei.notna()).astype(float), df[wcol])
    any_, _ = wmean((lei > 0).where(lei.notna()).astype(float), df[wcol])
    mean, _ = wmean(lei, df[wcol])
    print(f"{label} leisure-newformat: meet>=150 {100*meet:.2f}% (n={n}), "
          f"any {100*any_:.2f}%, mean {mean:.1f} mod-eq min/wk")
    results[(label, "leisure-newformat")] = 100 * meet
    sed = df.PAD680.where(df.PAD680.between(0, 1440))
    print(label, "sedentary mean min/day", wmean(sed, df[wcol]))
    df20 = df[df.RIDAGEYR >= 20]
    lei20 = lei.loc[df20.index]
    meet20, n20 = wmean((lei20 >= 150).where(lei20.notna()).astype(float), df20[wcol])
    print(f"{label} age>=20 meet>=150 {100*meet20:.2f}% (n={n20})")


def main():
    results = {}
    analyse_pre(get("PAQ_J", 2017), get("DEMO_J", 2017), "WTINT2YR",
                "2017-18 WTINT", results)
    analyse_pre(get("PAQ_J", 2017), get("DEMO_J", 2017), "WTMEC2YR",
                "2017-18 WTMEC", results)
    analyse_pre(get("P_PAQ", 2017), get("P_DEMO", 2017), "WTINTPRP",
                "2017-Mar2020 WTINTPRP", results)
    analyse_post(get("PAQ_L", 2021), get("DEMO_L", 2021), "WTINT2YR",
                 "2021-23 WTINT", results)
    analyse_post(get("PAQ_L", 2021), get("DEMO_L", 2021), "WTMEC2YR",
                 "2021-23 WTMEC", results)
    # Headline check against committed aggregates (tolerance 0.05 pp).
    expected = {
        ("2017-18 WTINT", "all-domain"): 67.39,
        ("2017-18 WTINT", "leisure-only"): 38.11,
        ("2021-23 WTINT", "leisure-newformat"): 54.75,
    }
    for key, want in expected.items():
        got = results[key]
        assert abs(got - want) <= 0.05, f"{key}: got {got:.2f}, expected {want}"
        print(f"CHECK {key}: {got:.2f}% vs committed {want}% OK")


if __name__ == "__main__":
    main()
