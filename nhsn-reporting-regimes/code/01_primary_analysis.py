#!/usr/bin/env python3
"""NHSN per-100k denominator audit — independent rerun from public CDC data.

Stdlib only. Downloads fresh from CDC Socrata (data.cdc.gov):
  ua7e-t2fy  Weekly Hospital Respiratory Data (HRD) Metrics by Jurisdiction (NHSN)
  vdzy-6i9v  Weekly Hospital Respiratory Admission Levels and Rates by Jurisdiction

Estimands (all descriptive; no causal/clinical claim):
  headline rate   = admissions reported by reporting hospitals that week
                    / total jurisdiction population (Census 2023) * 100,000
                    (CDC's published totalConf*NewAdmPer100k; numerator is
                    reporting-hospitals-only, denominator is NOT scaled by
                    reporting share — verified below via implied population)
  % reporting     = hospitals reporting complete admissions that week /
                    hospitals that have ever reported since Nov 2024
                    (CDC definition; implied roster ~5,758 for USA)
  rescaled rate   = headline rate / (% reporting / 100)   [sensitivity scenario:
                    assumes non-reporting hospitals resemble reporting ones
                    in admissions per hospital; NOT a corrected truth]
  rescale uplift  = rescaled/headline - 1 = 100/%reporting - 1
  adm/hospital    = reported admissions / hospitals reporting

Regimes are assigned by week-ending date (weeks run Sunday-Saturday):
  mandated_pre   week ending <= 2024-04-27  (mandate through 2024-04-30)
  voluntary      2024-05-04 .. 2024-10-26   (voluntary 2024-05-01..10-31;
                 first/last weeks straddle the boundary — sensitivity below)
  mandated_post  week ending >= 2024-11-02  (CMS mandate from 2024-11-01)
Analysis window frozen at week ending <= 2026-12-19 (download 2026-12-30)
so future weeks do not drift the headline medians; CDC backfill revisions
can still move values slightly, hence assert tolerances.
"""
import csv
import json
import math
import os
import statistics as st
import urllib.parse
import urllib.request
from datetime import date, timedelta

ROOT = os.path.join(os.path.dirname(__file__), "..")
FREEZE_END = date(2026, 12, 19)
PATHOGENS = {"c19": "COVID-19", "flu": "Influenza", "rsv": "RSV"}


def fetch(dataset, select, where=None):
    rows, offset = [], 0
    while True:
        params = {"$select": select, "$limit": 50000, "$offset": offset,
                  "$order": "weekendingdate"}
        if where:
            params["$where"] = where
        url = (f"https://data.cdc.gov/resource/{dataset}.json?"
               + urllib.parse.urlencode(params))
        req = urllib.request.Request(url, headers={"User-Agent": "nhsn-denominator-audit/1.0"})
        with urllib.request.urlopen(req, timeout=120) as resp:
            batch = json.load(resp)
        rows.extend(batch)
        offset += len(batch)
        if len(batch) < 50000:
            return rows


def f(row, key):
    try:
        return float(row[key])
    except (KeyError, TypeError, ValueError):
        return None


def wk(row):
    return date.fromisoformat(row["weekendingdate"][:10])


def regime(d):
    if d <= date(2024, 4, 30):
        return "mandated_pre"
    if d <= date(2024, 10, 31):
        return "voluntary"
    return "mandated_post"


def med(vals):
    vals = [v for v in vals if v is not None]
    return st.median(vals) if vals else None


def regime_summary(us, pathogen):
    out = {}
    for reg in ["mandated_pre", "voluntary", "mandated_post"]:
        sub = [r for r in us if regime(wk(r)) == reg]
        pct = [f(r, f"totalconf{pathogen}newadmperchosprep") for r in sub]
        pct = [p for p in pct if p is not None]
        out[reg] = {
            "weeks": len(sub),
            "week_ending_first": str(wk(sub[0])) if sub else None,
            "week_ending_last": str(wk(sub[-1])) if sub else None,
            "weeks_pct_positive": sum(p > 0 for p in pct),
            "pct_reporting_median": round(med(pct), 3),
            "pct_reporting_min": round(min(pct), 2),
            "pct_reporting_max": round(max(pct), 2),
            "hospitals_reporting_median": med(
                [f(r, f"totalconf{pathogen}newadmhosprep") for r in sub]),
            "rescale_uplift_median_pct": round(
                med([100.0 / p - 1 for p in pct if p > 0]) * 100, 2),
            "headline_rate_per100k_median": med(
                [f(r, f"totalconf{pathogen}newadmper100k") for r in sub]),
        }
    return out


def boundary(us, pathogen, cut):
    """4-week medians either side of a regime boundary date."""
    sides = {}
    for label, sub in [
        ("before", [r for r in us if cut - timedelta(weeks=4) <= wk(r) < cut]),
        ("after", [r for r in us if cut <= wk(r) < cut + timedelta(weeks=4)]),
    ]:
        pct = [f(r, f"totalconf{pathogen}newadmperchosprep") for r in sub]
        rate = [f(r, f"totalconf{pathogen}newadmper100k") for r in sub]
        sides[label] = {
            "week_ending": [str(wk(r)) for r in sub],
            "weeks_pct_positive": sum(p > 0 for p in pct),
            "pct_reporting_median": round(med(pct), 3),
            "headline_rate_per100k_median": round(med(rate), 4),
            "adm_per_reporting_hospital_median": round(med([
                f(r, f"totalconf{pathogen}newadm") /
                f(r, f"totalconf{pathogen}newadmhosprep") for r in sub]), 4),
            "rescaled_rate_median": round(med([
                ra / (pc / 100.0) for ra, pc in zip(rate, pct)]), 4),
        }
    sides["headline_ratio_after_over_before"] = round(
        sides["after"]["headline_rate_per100k_median"] /
        sides["before"]["headline_rate_per100k_median"], 3)
    return sides


def elasticity(us, pathogen, reg):
    sub = [r for r in us if regime(wk(r)) == reg]
    pairs = []
    for a, b in zip(sub, sub[1:]):
        ra, rb = (f(a, f"totalconf{pathogen}newadmper100k"),
                  f(b, f"totalconf{pathogen}newadmper100k"))
        pa, pb = (f(a, f"totalconf{pathogen}newadmperchosprep"),
                  f(b, f"totalconf{pathogen}newadmperchosprep"))
        if ra and rb and pa and pb:
            pairs.append((math.log(pb / pa), math.log(rb / ra)))
    if len(pairs) < 9:
        return None
    mx, my = st.mean(x for x, _ in pairs), st.mean(y for _, y in pairs)
    cov = sum((x - mx) * (y - my) for x, y in pairs)
    var = sum((x - mx) ** 2 for x, _ in pairs)
    return {"n_week_pairs": len(pairs),
            "slope_dlog_rate_on_dlog_pct": round(cov / var, 3),
            "corr": round(cov / math.sqrt(
                var * sum((y - my) ** 2 for _, y in pairs)), 3)}


def make_figure(us, path):
    """Two-panel SVG: % reporting (top) and headline vs rescaled COVID-19
    rate (bottom), weeks ending 2024-01-06..2025-03-29."""
    sub = [r for r in us if date(2024, 1, 1) <= wk(r) <= date(2025, 3, 31)]
    xs = [(wk(r) - wk(sub[0])).days / 7.0 for r in sub]
    pct = [f(r, "totalconfc19newadmperchosprep") for r in sub]
    rate = [f(r, "totalconfc19newadmper100k") for r in sub]
    resc = [ra / (pc / 100.0) for ra, pc in zip(rate, pct)]
    W, H, L, R = 900, 560, 70, 20
    panels = [(40, 230, 0, 100, pct, None, "% hospitals reporting (COVID-19)"),
              (310, 500, 0, max(resc) * 1.1, rate, resc,
               "COVID-19 admissions per 100,000: headline vs rescaled")]
    xmax = max(xs)

    def X(x):
        return L + (W - L - R) * x / xmax

    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
             f'viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="13">',
             f'<rect width="{W}" height="{H}" fill="white"/>']
    for top, bot, ymin, ymax, s1, s2, title in panels:
        def Y(v, top=top, bot=bot, ymin=ymin, ymax=ymax):
            return bot - (bot - top) * (v - ymin) / (ymax - ymin)
        parts.append(f'<text x="{L}" y="{top - 12}" font-weight="bold">{title}</text>')
        for gv in [ymin + (ymax - ymin) * q for q in (0, 0.5, 1.0)]:
            parts.append(f'<line x1="{L}" y1="{Y(gv):.1f}" x2="{W - R}" y2="{Y(gv):.1f}" stroke="#ddd"/>')
            parts.append(f'<text x="{L - 6}" y="{Y(gv) + 4:.1f}" text-anchor="end">{gv:.0f}</text>'
                         if ymax > 20 else
                         f'<text x="{L - 6}" y="{Y(gv) + 4:.1f}" text-anchor="end">{gv:.1f}</text>')
        for cut, lab in [(date(2024, 5, 1), "voluntary begins"),
                         (date(2024, 11, 1), "mandate resumes")]:
            cx = X((cut - wk(sub[0])).days / 7.0)
            parts.append(f'<line x1="{cx:.1f}" y1="{top}" x2="{cx:.1f}" y2="{bot}" stroke="#c00" stroke-dasharray="4 3"/>')
            parts.append(f'<text x="{cx + 4:.1f}" y="{top + 14}" fill="#c00">{lab}</text>')
        for series, color in [(s2, "#888"), (s1, "#1455a0")]:
            if series is None:
                continue
            pts = " ".join(f"{X(x):.1f},{Y(v):.1f}" for x, v in zip(xs, series))
            parts.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2"/>')
    parts.append(f'<text x="{L}" y="{H - 28}">Blue: headline per-100k (reporting-only numerator / full population). '
                 f'Grey: rescaled by % reporting (sensitivity scenario, not corrected truth).</text>')
    parts.append(f'<text x="{L}" y="{H - 8}">Weeks ending {wk(sub[0])} to {wk(sub[-1])}, USA, CDC NHSN ua7e-t2fy. '
                 f'CDC flags &lt;80% reporting; voluntary-period data may not be complete or representative.</text>')
    parts.append("</svg>")
    with open(path, "w") as fh:
        fh.write("\n".join(parts) + "\n")


def main():
    cols = ("weekendingdate,jurisdiction,"
            + ",".join(f"totalconf{p}newadm,totalconf{p}newadmper100k,"
                       f"totalconf{p}newadmhosprep,totalconf{p}newadmperchosprep"
                       for p in PATHOGENS))
    us = fetch("ua7e-t2fy", cols, "jurisdiction='USA'")
    us = sorted((r for r in us if wk(r) <= FREEZE_END), key=wk)
    vd = fetch("vdzy-6i9v", cols)
    vd = [r for r in vd if wk(r) <= FREEZE_END]

    summary = {
        "status": "Preliminary",
        "downloaded": "2026-12-30 (analysis window frozen at week ending 2026-12-19)",
        "sources": {
            "ua7e-t2fy": "https://data.cdc.gov/resource/ua7e-t2fy.json",
            "vdzy-6i9v": "https://data.cdc.gov/resource/vdzy-6i9v.json",
            "cdc_data_notes": "https://www.cdc.gov/respiratory-viruses/data/illness-severity.html",
        },
        "usa_weeks": len(us),
        "usa_week_ending_range": [str(wk(us[0])), str(wk(us[-1]))],
        "regimes_by_pathogen": {p: regime_summary(us, p) for p in PATHOGENS},
        "boundary_2024_05_01": {p: boundary(us, p, date(2024, 5, 1)) for p in PATHOGENS},
        "boundary_2024_11_01": {p: boundary(us, p, date(2024, 11, 1)) for p in PATHOGENS},
        "elasticity_voluntary": {p: elasticity(us, p, "voluntary") for p in PATHOGENS},
    }

    # Implied denominators: if the per-100k denominator were scaled by
    # reporting share, implied population would collapse in the voluntary
    # period. It does not (~337.5M throughout; rate rounding to 2dp).
    impl_pop = [f(r, "totalconfc19newadm") / f(r, "totalconfc19newadmper100k") * 1e5
                for r in us if (f(r, "totalconfc19newadmper100k") or 0) >= 1]
    impl_roster = [f(r, "totalconfc19newadmhosprep") /
                   (f(r, "totalconfc19newadmperchosprep") / 100.0)
                   for r in us if f(r, "totalconfc19newadmperchosprep")]
    summary["implied_population_covid_rate_ge_1"] = {
        "n_weeks": len(impl_pop), "median": round(med(impl_pop)),
        "min": round(min(impl_pop)), "max": round(max(impl_pop))}
    summary["implied_ever_reporting_roster_usa"] = {
        "median": round(med(impl_roster), 1),
        "min": round(min(impl_roster), 1), "max": round(max(impl_roster), 1)}

    # Sensitivity: drop boundary-straddling weeks (ending 2024-05-04, 2024-11-02)
    vol_ns = [r for r in us if date(2024, 5, 11) <= wk(r) <= date(2024, 10, 26)]
    pct_ns = [f(r, "totalconfc19newadmperchosprep") for r in vol_ns]
    summary["sensitivity_voluntary_excl_straddle_week"] = {
        "weeks": len(vol_ns), "pct_reporting_median": round(med(pct_ns), 3),
        "rescale_uplift_median_pct": round(med([100.0 / p - 1 for p in pct_ns]) * 100, 2)}

    rsv_ms = [r for r in us if date(2024, 5, 4) <= wk(r) <= date(2024, 9, 28)]
    summary["rsv_voluntary_may_sep_2024"] = {
        "weeks": len(rsv_ms),
        "pct_reporting_median": round(med(
            [f(r, "totalconfrsvnewadmperchosprep") for r in rsv_ms]), 3),
        "headline_rate_per100k_median": med(
            [f(r, "totalconfrsvnewadmper100k") for r in rsv_ms])}
    summary["rsv_boundary_weeks"] = {
        str(wk(r)): {"pct_reporting": f(r, "totalconfrsvnewadmperchosprep"),
                     "headline_rate_per100k": f(r, "totalconfrsvnewadmper100k")}
        for r in us if wk(r) in (date(2024, 10, 26), date(2024, 11, 2),
                                 date(2024, 11, 9))}

    # State-week exposure in vdzy-6i9v (2026 file; first 3 weeks have no
    # % reporting at all — denominator below is non-missing state-weeks).
    state = [r for r in vd if r["jurisdiction"] != "USA"]
    spct = [f(r, "totalconfc19newadmperchosprep") for r in state]
    spct = [p for p in spct if p is not None]
    summary["vdzy_state_weeks"] = {
        "rows": len(state), "with_pct_reporting": len(spct),
        "week_ending_range": [str(min(wk(r) for r in state)),
                              str(max(wk(r) for r in state))],
        "pct_reporting_median": round(med(spct), 3),
        "share_below_80pct_of_nonmissing": round(
            sum(p < 80 for p in spct) / len(spct) * 100, 2),
        "share_below_50pct_of_nonmissing": round(
            sum(p < 50 for p in spct) / len(spct) * 100, 2)}

    # Two-file comparison, USA, weeks where both files carry % reporting.
    # vdzy-6i9v is explicitly not revised/backfilled; ua7e-t2fy is revised.
    # Implied roster is the same (~5,758) in both: the gap is reporting
    # vintage (hospitals counted), not a different % denominator.
    ua_by_week = {wk(r): r for r in us}
    common = [r for r in vd if r["jurisdiction"] == "USA"
              and f(r, "totalconfc19newadmperchosprep") is not None
              and wk(r) in ua_by_week]
    summary["two_file_usa_common_weeks"] = {
        "weeks": len(common),
        "week_ending_range": [str(min(wk(r) for r in common)),
                              str(max(wk(r) for r in common))],
        "vdzy_pct_median": round(med(
            [f(r, "totalconfc19newadmperchosprep") for r in common]), 3),
        "ua7e_pct_median": round(med(
            [f(ua_by_week[wk(r)], "totalconfc19newadmperchosprep")
             for r in common]), 3),
        "vdzy_implied_roster_median": round(med([
            f(r, "totalconfc19newadmhosprep") /
            (f(r, "totalconfc19newadmperchosprep") / 100.0) for r in common]), 1),
        "ua7e_implied_roster_median": round(med([
            f(ua_by_week[wk(r)], "totalconfc19newadmhosprep") /
            (f(ua_by_week[wk(r)], "totalconfc19newadmperchosprep") / 100.0)
            for r in common]), 1)}

    os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
    with open(os.path.join(ROOT, "results", "summary.json"), "w") as fh:
        json.dump(summary, fh, indent=2)
        fh.write("\n")
    with open(os.path.join(ROOT, "results", "regime_summary.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["pathogen", "regime", "weeks", "week_ending_first",
                    "week_ending_last", "pct_reporting_median",
                    "pct_reporting_min", "pct_reporting_max",
                    "hospitals_reporting_median", "rescale_uplift_median_pct",
                    "headline_rate_per100k_median"])
        for p, regs in summary["regimes_by_pathogen"].items():
            for reg, s in regs.items():
                w.writerow([PATHOGENS[p], reg, s["weeks"], s["week_ending_first"],
                            s["week_ending_last"], s["pct_reporting_median"],
                            s["pct_reporting_min"], s["pct_reporting_max"],
                            s["hospitals_reporting_median"],
                            s["rescale_uplift_median_pct"],
                            s["headline_rate_per100k_median"]])
    with open(os.path.join(ROOT, "results", "boundary_windows.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["boundary", "pathogen", "side", "week_ending",
                    "pct_reporting_median", "headline_rate_per100k_median",
                    "adm_per_reporting_hospital_median", "rescaled_rate_median"])
        for bnd, key in [("2024-05-01", "boundary_2024_05_01"),
                         ("2024-11-01", "boundary_2024_11_01")]:
            for p in PATHOGENS:
                for side in ["before", "after"]:
                    s = summary[key][p][side]
                    w.writerow([bnd, PATHOGENS[p], side, ";".join(s["week_ending"]),
                                s["pct_reporting_median"],
                                s["headline_rate_per100k_median"],
                                s["adm_per_reporting_hospital_median"],
                                s["rescaled_rate_median"]])
    make_figure(us, os.path.join(ROOT, "figures", "fig1-reporting-and-rate.svg"))

    # Headline asserts (tolerances allow CDC backfill revision).
    vol = summary["regimes_by_pathogen"]["c19"]["voluntary"]
    nov = summary["boundary_2024_11_01"]["c19"]
    assert summary["usa_weeks"] == 333, summary["usa_weeks"]
    assert vol["weeks"] == 26
    assert abs(vol["pct_reporting_median"] - 34.3) < 0.6, vol
    assert abs(vol["rescale_uplift_median_pct"] - 191.6) < 6, vol
    assert abs(nov["before"]["headline_rate_per100k_median"] - 0.77) < 0.05, nov
    assert abs(nov["after"]["headline_rate_per100k_median"] - 2.35) < 0.08, nov
    assert 2.9 < nov["headline_ratio_after_over_before"] < 3.25, nov
    assert (nov["after"]["adm_per_reporting_hospital_median"]
            < nov["before"]["adm_per_reporting_hospital_median"]), nov
    assert 330e6 < summary["implied_population_covid_rate_ge_1"]["median"] < 345e6
    print(json.dumps({
        "voluntary_covid": vol,
        "nov2024_boundary_covid": nov,
        "vdzy_state_weeks": summary["vdzy_state_weeks"],
        "two_file": summary["two_file_usa_common_weeks"],
    }, indent=2))
    print("HEADLINE_ASSERTS=PASS")


if __name__ == "__main__":
    main()
