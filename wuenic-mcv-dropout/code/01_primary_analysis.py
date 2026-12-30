#!/usr/bin/env python3
"""WUENIC same-year MCV1-MCV2 'dropout' artifact: deepened quantification.

Fresh downloads (public, no credential) into data/ if absent:
  - UNICEF SDMX IMMUNISATION (WUENIC 2025 revision): DTP1/DTP3/MCV1/MCV2
  - World Bank total population + crude birth rate (birth-cohort weights)
Primary window 2015-2024; eras and 2015-2025 / 2000-2024 sensitivities.
Scheduled MCV2 age = AGE field of each country-year MCV2 row.
Same-year gap = MCV1(t) - MCV2(t) [pp]; relative dropout = gap/MCV1.
Lag-aligned gap = MCV1(t-(age-1)) - MCV2(t), MCV1 assumed at ~age 1.
Outputs aggregate tables + summary.json + SVG figures. Raw data are not
redistributed. Stdlib only.

CAVEAT (inseparable): a negative same-year gap is an artifact of the
definition applied across different birth cohorts and nationally varying
MCV2 schedule ages. It is not evidence of coverage fraud or error by any
country, and neither the same-year nor the lag-aligned gap is cohort
dropout (MCV2 is also a second opportunity for MCV1-missed children).
"""
import csv, collections, statistics, math, json, os, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL_WUENIC = ("https://sdmx.data.unicef.org/ws/public/sdmxapi/rest/data/"
              "UNICEF,IMMUNISATION,1.0/.IM_DTP1+IM_DTP3+IM_MCV1+IM_MCV2.?format=csv")
URL_POP = ("https://api.worldbank.org/v2/country/all/indicator/SP.POP.TOTL"
           "?date=2000:2025&per_page=20000&format=json")
URL_CBR = ("https://api.worldbank.org/v2/country/all/indicator/SP.DYN.CBRT.IN"
           "?date=2000:2025&per_page=20000&format=json")
FILES = {"wuenic.csv": URL_WUENIC, "wb_pop.json": URL_POP, "wb_cbr.json": URL_CBR}
os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
for fn, url in FILES.items():
    p = os.path.join(ROOT, "data", fn)
    if not os.path.exists(p):
        urllib.request.urlretrieve(url, p)

rows = list(csv.DictReader(open(os.path.join(ROOT, "data", "wuenic.csv"))))
data, age = {}, {}
for r in rows:
    if len(r["REF_AREA"]) != 3:  # drop regional aggregates
        continue
    y, v = int(r["TIME_PERIOD"]), float(r["OBS_VALUE"])
    data[(r["REF_AREA"], r["INDICATOR"], y)] = v
    age[(r["REF_AREA"], r["INDICATOR"], y)] = r["AGE"]

# Birth-cohort weights: population * crude birth rate / 1000 (approx. births)
def wb(fn):
    d = json.load(open(os.path.join(ROOT, "data", fn)))
    return {(x["countryiso3code"], int(x["date"])): x["value"]
            for x in d[1] if x["value"] is not None and len(x["countryiso3code"]) == 3}
pop, cbr = wb("wb_pop.json"), wb("wb_cbr.json")
births = {k: pop[k] * cbr[k] / 1000.0 for k in pop if k in cbr}

def ay(a):
    return 1 if a == "M12T23" else int(a[1:])

def wilson(k, n):
    if n == 0:
        return (None, None)
    p, z = k / n, 1.96
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (round(100 * (c - h), 1), round(100 * (c + h), 1))

def pairs_for(y0, y1):
    out = []
    for (c, i, y), v in data.items():
        if i != "IM_MCV2" or not (y0 <= y <= y1) or (c, "IM_MCV1", y) not in data:
            continue
        a = ay(age[(c, i, y)])
        lag = data[(c, "IM_MCV1", y - (a - 1))] - v if (c, "IM_MCV1", y - (a - 1)) in data else None
        out.append(dict(country=c, year=y, sched_age=a, mcv1=data[(c, "IM_MCV1", y)],
                        mcv2=v, same=data[(c, "IM_MCV1", y)] - v, lag=lag,
                        births=births.get((c, y))))
    return sorted(out, key=lambda p: (p["country"], p["year"]))

GROUPS = [("<=2y", lambda a: a <= 2), ("3-5y", lambda a: 3 <= a <= 5), (">=6y", lambda a: a >= 6)]
def band(a):
    return "<=2y" if a <= 2 else ("3-5y" if a <= 5 else ">=6y")

def quantiles(xs, qs=(0.1, 0.25, 0.5, 0.75, 0.9)):
    xs = sorted(xs)
    return {f"p{int(q*100)}": round(xs[min(len(xs) - 1, int(q * len(xs)))], 2) for q in qs}

summary, table_band, table_era, table_age = {}, [], [], []
for label, (y0, y1) in {"2015-2024": (2015, 2024), "2015-2025": (2015, 2025),
                        "2000-2024": (2000, 2024)}.items():
    ps = pairs_for(y0, y1)
    neg = [p for p in ps if p["same"] < 0]
    lp = [p for p in ps if p["lag"] is not None]
    flips = [p for p in lp if (p["same"] < 0) != (p["lag"] < 0)]
    wp = [p for p in ps if p["births"]]
    summary[label] = dict(
        n=len(ps), countries=len({p["country"] for p in ps}),
        negative=len(neg), negative_pct=round(100 * len(neg) / len(ps), 2),
        negative_wilson95=wilson(len(neg), len(ps)),
        countries_ever_negative=len({p["country"] for p in neg}),
        median_same_year_gap_pp=statistics.median(p["same"] for p in ps),
        mean_same_year_gap_pp=round(statistics.mean(p["same"] for p in ps), 2),
        most_negative=min(ps, key=lambda p: p["same"]),
        lag_n=len(lp), lag_negative_pct=round(100 * sum(p["lag"] < 0 for p in lp) / len(lp), 2),
        sign_flip_pct=round(100 * len(flips) / len(lp), 2),
        mean_abs_same_vs_lag_pp=round(statistics.mean(abs(p["same"] - p["lag"]) for p in lp), 2),
        birth_weighted=dict(
            n_with_weight=len(wp), weight_coverage_pct=round(100 * len(wp) / len(ps), 1),
            negative_share_of_births_pct=round(
                100 * sum(p["births"] for p in wp if p["same"] < 0) / sum(p["births"] for p in wp), 2),
            mean_gap_raw_pp=round(sum(p["births"] * p["same"] for p in wp) / sum(p["births"] for p in wp), 2),
            mean_gap_truncated_pp=round(
                sum(p["births"] * max(p["same"], 0) for p in wp) / sum(p["births"] for p in wp), 2)))
    for g, cond in GROUPS:
        s = [p for p in ps if cond(p["sched_age"])]
        ng = sum(p["same"] < 0 for p in s)
        sl = [p for p in s if p["lag"] is not None]
        table_band.append(dict(window=label, sched_group=g, n=len(s), negative=ng,
                          negative_pct=round(100 * ng / len(s), 1),
                          wilson_lo=wilson(ng, len(s))[0], wilson_hi=wilson(ng, len(s))[1],
                          median_gap_pp=statistics.median(p["same"] for p in s),
                          mean_gap_pp=round(statistics.mean(p["same"] for p in s), 2),
                          mean_gap_lag_pp=round(statistics.mean(p["lag"] for p in sl), 2),
                          lag_negative_pct=round(100 * sum(p["lag"] < 0 for p in sl) / len(sl), 1),
                          sign_flip_pct=round(100 * sum((p["same"] < 0) != (p["lag"] < 0) for p in sl) / len(sl), 1)))

# Magnitude distribution of negative gaps (primary window)
ps = pairs_for(2015, 2024)
neg = [p for p in ps if p["same"] < 0]
bins = [(0, 1), (1, 3), (3, 5), (5, 10), (10, 20), (20, 1e9)]
summary["negative_magnitude_2015_2024"] = dict(
    n_negative=len(neg),
    gap_pp_abs_quantiles=quantiles([-p["same"] for p in neg]),
    relative_dropout_pct_quantiles=quantiles(
        [100 * p["same"] / p["mcv1"] for p in neg if p["mcv1"] > 0]),
    bins=[dict(bin_pp=f"{lo}-{hi if hi < 1e9 else '+'}",
               k=sum(lo < -p["same"] <= hi if lo else -p["same"] <= hi for p in neg),
               pct_of_negative=round(100 * sum(lo < -p["same"] <= hi if lo else -p["same"] <= hi
                                               for p in neg) / len(neg), 1))
          for lo, hi in bins],
    share_negative_gt5pp_pct=round(100 * sum(p["same"] < -5 for p in neg) / len(neg), 1),
    share_negative_gt10pp_pct=round(100 * sum(p["same"] < -10 for p in neg) / len(neg), 1))

# By era and by exact scheduled age
for era, (y0, y1) in {"2000-2004": (2000, 2004), "2005-2009": (2005, 2009),
                      "2010-2014": (2010, 2014), "2015-2019": (2015, 2019),
                      "2020-2024": (2020, 2024), "2025": (2025, 2025)}.items():
    s = pairs_for(y0, y1)
    ng = sum(p["same"] < 0 for p in s)
    table_era.append(dict(era=era, n=len(s), countries=len({p["country"] for p in s}),
                     negative=ng, negative_pct=round(100 * ng / len(s), 1) if s else None,
                     wilson_lo=wilson(ng, len(s))[0], wilson_hi=wilson(ng, len(s))[1],
                     median_gap_pp=statistics.median(p["same"] for p in s) if s else None,
                     share_sched_ge6y_pct=round(100 * sum(p["sched_age"] >= 6 for p in s) / len(s), 1) if s else None))
    for g, cond in GROUPS:
        sg = [p for p in s if cond(p["sched_age"])]
        table_era[-1][f"neg_pct_{g}"] = (round(100 * sum(p["same"] < 0 for p in sg) / len(sg), 1)
                                         if sg else None)
for a in sorted({p["sched_age"] for p in ps}):
    s = [p for p in ps if p["sched_age"] == a]
    ng = sum(p["same"] < 0 for p in s)
    table_age.append(dict(sched_age_years=a, n=len(s), negative=ng,
                     negative_pct=round(100 * ng / len(s), 1),
                     median_gap_pp=statistics.median(p["same"] for p in s)))

# ---- Consequence / falsification -------------------------------------------
def ranks(items, key):
    """Average ranks, ascending (smallest gap = rank 1)."""
    order = sorted(items, key=lambda p: p[key])
    r, i = {}, 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and order[j + 1][key] == order[i][key]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]["country"]] = (i + j) / 2 + 1
        i = j + 1
    return r

def spearman(xs, ys):
    n = len(xs)
    mx, my = statistics.mean(xs), statistics.mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return round(num / den, 3) if den else None

def rank_contrast(items, key_a, key_b):
    ra, rb = ranks(items, key_a), ranks(items, key_b)
    shifts = [abs(ra[c] - rb[c]) for c in ra]
    return dict(n=len(items),
                spearman=spearman([ra[c] for c in ra], [rb[c] for c in ra]),
                median_abs_rank_shift=statistics.median(shifts),
                mean_abs_rank_shift=round(statistics.mean(shifts), 1),
                max_abs_rank_shift=max(shifts),
                share_shift_ge10_pct=round(100 * sum(s >= 10 for s in shifts) / len(shifts), 1),
                share_shift_ge20_pct=round(100 * sum(s >= 20 for s in shifts) / len(shifts), 1))

cons = {}
for yr in (2019, 2024):
    s = [dict(p, trunc=max(p["same"], 0)) for p in pairs_for(yr, yr) if p["lag"] is not None]
    cons[f"rankings_{yr}"] = dict(
        raw_vs_truncated=rank_contrast(s, "same", "trunc"),
        raw_vs_lag=rank_contrast(s, "same", "lag"),
        # WHO measles risk-tool style threshold: relative dropout > 10%
        rel_gt10_raw=sum(p["mcv1"] > 0 and p["same"] / p["mcv1"] > 0.10 for p in s),
        rel_gt10_lag=sum(p["mcv1"] > 0 and p["lag"] / p["mcv1"] > 0.10 for p in s),
        rel_gt10_class_changes=sum(
            (p["same"] / p["mcv1"] > 0.10) != (p["lag"] / p["mcv1"] > 0.10)
            for p in s if p["mcv1"] > 0),
        pp_gt10_raw=sum(p["same"] > 10 for p in s),
        pp_gt10_lag=sum(p["lag"] > 10 for p in s),
        pp_gt10_class_changes=sum((p["same"] > 10) != (p["lag"] > 10) for p in s),
        negative_countries=sum(p["same"] < 0 for p in s))
# Pooled handling variants + yearly trend
lp = [p for p in ps if p["lag"] is not None]
cons["pooled_2015_2024_mean_gap_pp"] = dict(
    raw=round(statistics.mean(p["same"] for p in ps), 2),
    truncated_at_zero=round(statistics.mean(max(p["same"], 0) for p in ps), 2),
    excluding_negatives=round(statistics.mean(p["same"] for p in ps if p["same"] >= 0), 2),
    lag_aligned=round(statistics.mean(p["lag"] for p in lp), 2),
    median_raw=statistics.median(p["same"] for p in ps),
    median_truncated=statistics.median(max(p["same"], 0) for p in ps),
    median_lag=statistics.median(p["lag"] for p in lp))
trend = []
for y in range(2015, 2025):
    s = [p for p in ps if p["year"] == y]
    sl = [p for p in s if p["lag"] is not None]
    trend.append(dict(year=y, n=len(s),
                      negative_pct=round(100 * sum(p["same"] < 0 for p in s) / len(s), 1),
                      mean_raw=round(statistics.mean(p["same"] for p in s), 2),
                      mean_truncated=round(statistics.mean(max(p["same"], 0) for p in s), 2),
                      mean_lag=round(statistics.mean(p["lag"] for p in sl), 2),
                      median_raw=statistics.median(p["same"] for p in s)))
def slope(ys):
    xs = list(range(len(ys))); mx, my = statistics.mean(xs), statistics.mean(ys)
    return round(sum((x - mx) * (y - my) for x, y in zip(xs, ys)) /
                 sum((x - mx) ** 2 for x in xs), 3)
cons["trend_2015_2024"] = dict(
    yearly=trend,
    slope_pp_per_year_raw=slope([t["mean_raw"] for t in trend]),
    slope_pp_per_year_truncated=slope([t["mean_truncated"] for t in trend]),
    slope_pp_per_year_lag=slope([t["mean_lag"] for t in trend]),
    change_2015_to_2024_raw=round(trend[-1]["mean_raw"] - trend[0]["mean_raw"], 2),
    change_2015_to_2024_truncated=round(trend[-1]["mean_truncated"] - trend[0]["mean_truncated"], 2),
    change_2015_to_2024_lag=round(trend[-1]["mean_lag"] - trend[0]["mean_lag"], 2))
summary["consequence"] = cons

# Ceiling / DTP contrast (documented WUENIC practice; context, not novelty)
ceil = {}
for ind in ["IM_DTP1", "IM_DTP3", "IM_MCV1", "IM_MCV2"]:
    v = [x for (c, i, y), x in data.items() if i == ind and 2015 <= y <= 2024]
    ceil[ind] = dict(n=len(v), eq99=sum(x == 99 for x in v),
                     eq99_pct=round(100 * sum(x == 99 for x in v) / len(v), 1), max=max(v))
dtp = [(c, y) for (c, i, y), v in data.items()
       if i == "IM_DTP3" and 2015 <= y <= 2024 and (c, "IM_DTP1", y) in data]
summary["ceiling_2015_2024"] = ceil
summary["dtp3_gt_dtp1_2015_2024"] = dict(
    k=sum(data[(c, "IM_DTP3", y)] > data[(c, "IM_DTP1", y)] for c, y in dtp), n=len(dtp))
ages = collections.defaultdict(set)
for (c, i, y), a in age.items():
    if i == "IM_MCV2" and 2015 <= y <= 2024:
        ages[c].add(a)
summary["mcv2_countries_changing_sched_age_2015_2024"] = dict(
    k=sum(len(v) > 1 for v in ages.values()), n=len(ages))
summary["source"] = dict(
    wuenic_url=URL_WUENIC,
    revision="WHO/UNICEF estimates of national immunization coverage, 2025 revision (DATA_SOURCE field)",
    wuenic_rows=len(rows),
    weights="World Bank SP.POP.TOTL x SP.DYN.CBRT.IN/1000 (approx. annual births)",
    weights_urls=[URL_POP, URL_CBR])

os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
def write_csv(fn, table):
    with open(os.path.join(ROOT, "results", fn), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(table[0].keys())); w.writeheader(); w.writerows(table)
write_csv("table1_by_schedule_age.csv", table_band)
write_csv("table2_by_era.csv", table_era)
write_csv("table3_by_exact_age.csv", table_age)
write_csv("table4_yearly_trend.csv", trend)
json.dump(summary, open(os.path.join(ROOT, "results", "summary.json"), "w"), indent=2)

# Figure 1: negative share by scheduled-age band, 2015-2024
t = [r for r in table_band if r["window"] == "2015-2024"]
W, H, base, top = 640, 400, 330, 60
bars = ""
for i, r in enumerate(t):
    x = 110 + i * 170; h = (base - top) * r["negative_pct"] / 35
    lo_h = (base - top) * r["wilson_lo"] / 35; hi_h = (base - top) * r["wilson_hi"] / 35
    bars += (f'<rect x="{x}" y="{base-h:.0f}" width="90" height="{h:.0f}" fill="#3366aa"/>'
             f'<line x1="{x+45}" y1="{base-hi_h:.0f}" x2="{x+45}" y2="{base-lo_h:.0f}" stroke="black"/>'
             f'<text x="{x+45}" y="{base-h-12:.0f}" text-anchor="middle" font-size="16">{r["negative_pct"]}%</text>'
             f'<text x="{x+45}" y="{base+24}" text-anchor="middle" font-size="15">{r["sched_group"]} (n={r["n"]})</text>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" role="img" '
       f'aria-label="Bar chart: negative same-year MCV1 minus MCV2 gap in '
       f'{t[0]["negative_pct"]} percent of country-years where MCV2 is scheduled at age 2 or '
       f'younger, {t[1]["negative_pct"]} percent at ages 3 to 5, and {t[2]["negative_pct"]} '
       f'percent at age 6 or older, WUENIC 2015-2024.">'
       f'<rect width="{W}" height="{H}" fill="white"/>'
       f'<text x="{W//2}" y="32" text-anchor="middle" font-size="17" font-weight="bold">'
       f'Negative same-year MCV1-MCV2 gap, by scheduled MCV2 age (2015-2024)</text>'
       f'<line x1="70" y1="{base}" x2="{W-40}" y2="{base}" stroke="black"/>{bars}'
       f'<text x="{W//2}" y="{H-12}" text-anchor="middle" font-size="12">'
       f'Whiskers: Wilson 95% CI. Source: WUENIC 2025 revision via UNICEF SDMX.</text></svg>')
os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
open(os.path.join(ROOT, "figures", "fig1_negative_by_schedule_age.svg"), "w").write(svg)

# Figure 2: yearly mean gap under raw / truncated / lag handling
W, H, base, top, left, right = 680, 400, 340, 60, 70, 640
vals = [t[k] for t in trend for k in ("mean_raw", "mean_truncated", "mean_lag")]
vmin, vmax = min(vals) - 0.5, max(vals) + 0.5
def X(i): return left + i * (right - left) / (len(trend) - 1)
def Y(v): return base - (base - top) * (v - vmin) / (vmax - vmin)
series = [("mean_raw", "#3366aa", "raw same-year"), ("mean_truncated", "#cc6633", "negatives truncated at 0"),
          ("mean_lag", "#339966", "lag-aligned")]
lines = ""
for key, col, lab in series:
    pts = " ".join(f"{X(i):.0f},{Y(t[key]):.0f}" for i, t in enumerate(trend))
    lines += f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.5"/>'
    lines += "".join(f'<circle cx="{X(i):.0f}" cy="{Y(t[key]):.0f}" r="3" fill="{col}"/>'
                     for i, t in enumerate(trend))
legend = "".join(f'<text x="{left + i*200}" y="48" font-size="13" fill="{col}">{lab}</text>'
                 for i, (_, col, lab) in enumerate(series))
xlab = "".join(f'<text x="{X(i):.0f}" y="{base+20}" text-anchor="middle" font-size="12">{t["year"]}</text>'
               for i, t in enumerate(trend) if i % 2 == 0)
svg2 = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" role="img" '
        f'aria-label="Line chart: mean same-year MCV1 minus MCV2 gap by year 2015 to 2024 under '
        f'three handlings of negative values: raw, truncated at zero, and lag-aligned. '
        f'Truncation raises the mean every year; lag alignment moves it by a smaller, '
        f'year-varying amount. See table4_yearly_trend.csv for values.">'
        f'<rect width="{W}" height="{H}" fill="white"/>'
        f'<text x="{W//2}" y="28" text-anchor="middle" font-size="16" font-weight="bold">'
        f'Mean MCV1-MCV2 gap (pp) by handling of negatives, 2015-2024</text>{legend}'
        f'<line x1="{left}" y1="{base}" x2="{right}" y2="{base}" stroke="black"/>'
        f'<line x1="{left}" y1="{top}" x2="{left}" y2="{base}" stroke="black"/>{lines}{xlab}'
        f'<text x="{W//2}" y="{H-10}" text-anchor="middle" font-size="12">'
        f'Unweighted country mean. Source: WUENIC 2025 revision via UNICEF SDMX.</text></svg>')
open(os.path.join(ROOT, "figures", "fig2_trend_by_handling.svg"), "w").write(svg2)
print(json.dumps(summary, indent=2))
