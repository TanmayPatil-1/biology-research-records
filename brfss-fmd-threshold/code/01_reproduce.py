#!/usr/bin/env python3
"""Reproduce / verify the BRFSS frequent mental distress (FMD) threshold record.

Two modes:
  python3 code/01_reproduce.py
      Aggregates-only verification (standard library only, no download):
      checks that results/summary.json, results/per_year_headline.csv,
      results/day_distribution_2022_2024.csv and results/disparity_ratios.csv
      are internally consistent and match the headline numbers in README.md.
  python3 code/01_reproduce.py --download [--years 2022 2023 2024]
      Full re-derivation: downloads the public CDC BRFSS LLCP SAS-transport
      zips, recomputes pooled headline shares and the income disparity swing
      (point estimates only — design SEs are NOT recomputed by this script;
      Taylor-linearization SE code from the independent rerun is bundled as
      code/03_taylor_se_rerun.py), and asserts
      agreement with results/summary.json. Requires pandas + numpy.
      CDC may rate-limit/block some networks (HTTP 403 was observed from the
      packaging network on 2026-12-30); if so, download the zips in a browser from the
      URLs printed by --download and pass --zip-dir DIR with LLCP<year>XPT.zip
      files. No respondent-level data are redistributed in this package; the
      script writes only aggregate JSON to results/reproduced_summary.json.

Definitions (identical to the record): 50 states + DC; MENTHLTH 88 -> 0 days,
1-30 kept, 77/99/missing excluded; weight _LLCPWT; FMD = >=14 days.
"""
import argparse, csv, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CDC_ZIP = "https://www.cdc.gov/brfss/annual_data/{y}/files/LLCP{y}XPT.zip"
STATES51 = [1, 2, 4, 5, 6, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20, 21,
            22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37,
            38, 39, 40, 41, 42, 44, 45, 46, 47, 48, 49, 50, 51, 53, 54, 55, 56]

# Headline numbers as printed in README.md (pooled 2022-2024 unless noted).
HEADLINES = {
    "share30_of_FMD_pct": 43.26, "share152030_of_FMD_pct": 83.10,
    "prev_ge14_pct": 15.63, "income_swing_fold": 2.208,
    "age_swing_fold": 0.607, "n_pooled_2011_2024": 6127447,
    "n_pooled_2022_2024": 1286331,
}


def close(name, got, want, tol):
    ok = abs(got - want) <= tol
    print(f"{'OK ' if ok else 'FAIL'} {name}: got {got} want {want} (tol {tol})")
    return ok


def aggregates_only():
    ok = True
    summary = json.load(open(os.path.join(ROOT, "results", "summary.json")))
    p = summary["pooled_2022_2024_pct"]
    ok &= close("share30_of_FMD", p["share30_of_FMD"]["est"],
                HEADLINES["share30_of_FMD_pct"], 0.005)
    ok &= close("share152030_of_FMD", p["share152030_of_FMD"]["est"],
                HEADLINES["share152030_of_FMD_pct"], 0.005)
    ok &= close("prev_ge14", p["prev_ge14"]["est"], HEADLINES["prev_ge14_pct"], 0.005)
    d = summary["disparity_ratios_pooled_2022_2024"]
    inc = d["income_lt15k_vs_200kplus_INCOMG1_1v7"]
    ok &= close("income swing (stored)", inc["swing_fold_eq30_over_ge6"],
                HEADLINES["income_swing_fold"], 0.0005)
    ok &= close("income swing (ratio of ratios)",
                inc["crude"]["eq30"] / inc["crude"]["ge6"],
                HEADLINES["income_swing_fold"], 0.002)
    age = d["age_18_24_vs_65plus_AGE_G_1v6"]
    ok &= close("age swing", age["swing_fold_eq30_over_ge6"],
                HEADLINES["age_swing_fold"], 0.0005)
    ok &= close("n 2022-2024", summary["n_pooled_2022_2024"],
                HEADLINES["n_pooled_2022_2024"], 0)
    # per-year table: 14 years, n sums to pooled 2011-2024, ranges as in README
    rows = list(csv.DictReader(open(os.path.join(
        ROOT, "results", "per_year_headline.csv"))))
    assert [int(r["year"]) for r in rows] == list(range(2011, 2025)), "years"
    ok &= close("sum per-year n", sum(int(r["n"]) for r in rows),
                HEADLINES["n_pooled_2011_2024"], 0)
    s30 = [float(r["share30_of_FMD_pct"]) for r in rows]
    ok &= close("share30 min 2011-24", min(s30), 42.62, 0.01)
    ok &= close("share30 max 2011-24", max(s30), 48.93, 0.01)
    s152030 = [float(r["share152030_of_FMD_pct"]) for r in rows]
    ok &= close("share152030 min 2011-24", min(s152030), 83.04, 0.01)
    ok &= close("share152030 max 2011-24", max(s152030), 84.97, 0.01)
    # day distribution sums to ~100 and reproduces eq30 / FMD shares
    dist = {int(r["days"]): float(r["weighted_pct"]) for r in csv.DictReader(
        open(os.path.join(ROOT, "results", "day_distribution_2022_2024.csv")))}
    ok &= close("day distribution sum", sum(dist.values()), 100.0, 0.05)
    fmd = sum(v for k, v in dist.items() if k >= 14)
    ok &= close("FMD from distribution", fmd, HEADLINES["prev_ge14_pct"], 0.05)
    ok &= close("share30 from distribution", 100 * dist[30] / fmd,
                HEADLINES["share30_of_FMD_pct"], 0.05)
    ok &= close("share152030 from distribution",
                100 * (dist[15] + dist[20] + dist[30]) / fmd,
                HEADLINES["share152030_of_FMD_pct"], 0.05)
    print("AGGREGATES_CHECK=" + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


def download_mode(years, zip_dir):
    import io, urllib.request, zipfile
    try:
        import numpy as np, pandas as pd
    except ImportError:
        print("Full mode needs pandas + numpy: pip install -r requirements.txt")
        return 2
    frames = []
    for y in years:
        if zip_dir:
            raw = open(os.path.join(zip_dir, f"LLCP{y}XPT.zip"), "rb").read()
        else:
            url = CDC_ZIP.format(y=y)
            print("downloading", url)
            try:
                raw = urllib.request.urlopen(url, timeout=120).read()
            except Exception as e:  # e.g. HTTP 403 from some networks
                print(f"Download failed ({e}). Download {url} in a browser and "
                      f"rerun with --zip-dir DIR containing LLCP{y}XPT.zip.")
                return 2
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            name = [n for n in z.namelist() if n.strip().upper().endswith(".XPT")][0]
            d = pd.read_sas(io.BytesIO(z.read(name)), format="xport")
        d.columns = [c.upper() for c in d.columns]
        keep = ["_STATE", "MENTHLTH", "_LLCPWT", "_STSTR", "_PSU", "_INCOMG1"]
        d = d[[c for c in keep if c in d.columns]].copy()
        d["year"] = y
        frames.append(d)
        print(y, "rows", len(d))
    d = pd.concat(frames, ignore_index=True)
    for c in d.columns:
        d[c] = pd.to_numeric(d[c], errors="coerce")
    d = d[d._STATE.isin(STATES51)].copy()
    d["days"] = np.where(d.MENTHLTH == 88, 0, d.MENTHLTH)
    d = d[d.days.between(0, 30) & (d._LLCPWT > 0)].reset_index(drop=True)
    w, days = d._LLCPWT.values, d.days.values

    def wpct(mask, dom=None):
        dom = np.ones(len(d), bool) if dom is None else dom
        return 100 * np.average(mask[dom], weights=w[dom])

    out = {"years": years, "n": int(len(d)),
           "prev_ge14_pct": wpct(days >= 14),
           "share30_of_FMD_pct": wpct(days == 30, days >= 14),
           "share152030_of_FMD_pct": wpct(np.isin(days, [15, 20, 30]), days >= 14)}
    if "_INCOMG1" in d:
        def prev(g, y):
            return np.average(y[g], weights=w[g])
        lo, hi = d._INCOMG1.values == 1, d._INCOMG1.values == 7
        out["income_ratio_ge6"] = prev(lo, days >= 6) / prev(hi, days >= 6)
        out["income_ratio_eq30"] = prev(lo, days == 30) / prev(hi, days == 30)
        out["income_swing_fold"] = out["income_ratio_eq30"] / out["income_ratio_ge6"]
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(ROOT, "results",
                                     "reproduced_summary.json"), "w"), indent=1)
    if years == [2022, 2023, 2024]:
        ok = True
        ok &= close("n", out["n"], HEADLINES["n_pooled_2022_2024"], 0)
        ok &= close("prev_ge14", out["prev_ge14_pct"], HEADLINES["prev_ge14_pct"], 0.02)
        ok &= close("share30", out["share30_of_FMD_pct"],
                    HEADLINES["share30_of_FMD_pct"], 0.02)
        ok &= close("share152030", out["share152030_of_FMD_pct"],
                    HEADLINES["share152030_of_FMD_pct"], 0.02)
        if "income_swing_fold" in out:
            ok &= close("income swing", out["income_swing_fold"],
                        HEADLINES["income_swing_fold"], 0.005)
        print("FULL_REPRODUCE=" + ("PASS" if ok else "FAIL"))
        return 0 if ok else 1
    print("FULL_REPRODUCE=DONE (non-default years; no headline assert)")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", action="store_true",
                    help="re-derive from public CDC LLCP zips (needs pandas)")
    ap.add_argument("--years", nargs="+", type=int, default=[2022, 2023, 2024])
    ap.add_argument("--zip-dir", default=None,
                    help="directory with pre-downloaded LLCP<year>XPT.zip files")
    a = ap.parse_args()
    sys.exit(download_mode(a.years, a.zip_dir) if (a.download or a.zip_dir)
             else aggregates_only())
