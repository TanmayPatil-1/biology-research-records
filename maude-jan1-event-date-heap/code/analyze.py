#!/usr/bin/env python3
"""Aggregate-only audit of openFDA device/event (FDA MAUDE) event-date heaping.
Count/total endpoints only; no report-level records or narratives are saved.
Independent D7 rerun + extension of the D6 Jan-1 heap finding.
"""
import csv, json, pathlib, statistics, time, urllib.error, urllib.parse, urllib.request
from collections import Counter, defaultdict
from datetime import date

BASE = "https://api.fda.gov/device/event.json"
OUT = pathlib.Path(__file__).resolve().parent.parent / "results"
OUT.mkdir(parents=True, exist_ok=True)
YEARS = list(range(2015, 2026))
META = {}

def get(params):
    url = BASE + "?" + urllib.parse.urlencode(params)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=90) as r:
                d = json.load(r)
            META["last_updated"] = d["meta"].get("last_updated")
            time.sleep(0.12)
            return d
        except Exception:
            if attempt == 3:
                raise
            time.sleep(2 * (attempt + 1))

def total(search):
    try:
        return get({"limit": 1, "search": search})["meta"]["results"]["total"]
    except urllib.error.HTTPError as e:
        if e.code == 404: return 0  # openFDA returns 404 for zero matches
        raise

def counts(search, field, limit=100):
    try:
        return get({"search": search, "count": field, "limit": limit})["results"]
    except urllib.error.HTTPError as e:
        if e.code == 404: return []
        raise

def series(search, field):
    return {x["time"]: x["count"] for x in counts(search, field)}

def write_csv(name, rows):
    with open(OUT / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    print(name, len(rows))

def pct(a, b): return round(100 * a / b, 3) if b else ""

# ---------- 1. Per-year rerun (D6) + heap dates + blank share ----------
by_year, field_rows = [], []
dom = Counter(); month_tot = Counter(); specific = Counter()
for yr in YEARS:
    days = series(f"date_of_event:[{yr}0101 TO {yr}1231]", "date_of_event")
    dated = sum(days.values()); jan1 = days.get(f"{yr}0101", 0)
    med = statistics.median(days.values())
    firsts = [v for k, v in days.items() if k.endswith("01")]
    nonfirst_med = statistics.median([v for k, v in days.items() if not k.endswith("01")])
    for k, v in days.items():
        dom[int(k[6:8])] += v; month_tot[int(k[4:6])] += v
    for label, md in [("Jan1", "0101"), ("Dec31", "1231"), ("Jul1", "0701"),
                      ("Jun15", "0615"), ("Jan15", "0115"), ("Dec25", "1225")]:
        specific[label] += days.get(f"{yr}{md}", 0)
    def death(search):
        m = {x["term"]: x["count"] for x in counts(search, "event_type.exact")}
        return m.get("Death", 0), sum(m.values())
    dj, tj = death(f"date_of_event:{yr}0101")
    dy, ty = death(f"date_of_event:[{yr}0101 TO {yr}1231]")
    recv = total(f"date_received:[{yr}0101 TO {yr}1231]")
    recv_dated = total(f"date_received:[{yr}0101 TO {yr}1231] AND _exists_:date_of_event")
    by_year.append({
        "year": yr, "dated_reports": dated, "jan1_reports": jan1,
        "jan1_share_pct": pct(jan1, dated), "median_day": med,
        "jan1_over_median_day": round(jan1 / med, 2),
        "dec31_reports": days.get(f"{yr}1231", 0),
        "dec31_over_median_day": round(days.get(f"{yr}1231", 0) / med, 2),
        "jul1_over_median_day": round(days.get(f"{yr}0701", 0) / med, 2),
        "median_first_of_month": statistics.median(firsts),
        "median_first_over_median_nonfirst": round(statistics.median(firsts) / nonfirst_med, 2),
        "death_share_jan1_pct": pct(dj, tj), "death_share_year_pct": pct(dy, ty),
        "death_share_nonjan1_pct": pct(dy - dj, ty - tj),
        "received_reports": recv,
        "received_missing_event_date_pct": pct(recv - recv_dated, recv)})
    print(by_year[-1])
    # which date field heaps?
    for field in ["date_of_event", "date_received", "date_report", "date_manufacturer_received"]:
        s = series(f"{field}:[{yr}0101 TO {yr}1231]", field)
        if not s: continue
        m = statistics.median(s.values())
        field_rows.append({"field": field, "year": yr, "dated": sum(s.values()),
            "jan1": s.get(f"{yr}0101", 0), "jan1_over_median_day": round(s.get(f"{yr}0101", 0) / m, 2),
            "dec31_over_median_day": round(s.get(f"{yr}1231", 0) / m, 2),
            "jul1_over_median_day": round(s.get(f"{yr}0701", 0) / m, 2),
            "median_first_over_median_day": round(statistics.median(
                [v for k, v in s.items() if k.endswith("01")]) / m, 2)})
write_csv("maude_jan1_by_year.csv", by_year)
write_csv("field_heap_by_year.csv", field_rows)

total_dated = sum(r["dated_reports"] for r in by_year)
med_dom = statistics.median([dom[d] for d in range(2, 29)])
write_csv("day_of_month_pooled.csv", [
    {"day_of_month": d, "reports_2015_2025": dom[d], "share_pct": pct(dom[d], total_dated),
     "over_median_day2_28": round(dom[d] / med_dom, 2)} for d in range(1, 32)])
write_csv("specific_dates_pooled.csv", [
    {"date": k, "reports_2015_2025": v, "per_year_mean": round(v / len(YEARS)),
     "share_of_dated_pct": pct(v, total_dated)} for k, v in specific.items()])

# ---------- 2. Concentration: Jan1 vs non-Jan1 vs firsts ----------
def or_dates(mds):
    return " OR ".join(f"date_of_event:{y}{md}" for y in YEARS for md in mds)
COHORTS = {
    "jan1": f"({or_dates(['0101'])})",
    "first_of_month_excl_jan": f"({or_dates([f'{m:02d}01' for m in range(2, 13)])})",
    "non_jan1_dated": "date_of_event:[20150101 TO 20251231] " +
        " ".join(f"AND NOT date_of_event:{y}0101" for y in YEARS),
    "jun15": f"({or_dates(['0615'])})",
}
DIMS = {"device_manufacturer": "device.manufacturer_d_name.exact",
        "product_code": "device.device_report_product_code.exact",
        "brand": "device.brand_name.exact",
        "medical_specialty": "device.openfda.medical_specialty_description.exact",
        "report_source": "report_source_code.exact",
        "event_type": "event_type.exact"}
conc, tops = [], []
cohort_totals = {}
for cname, search in COHORTS.items():
    cohort_totals[cname] = total(search)
    for dname, field in DIMS.items():
        rows = [r for r in counts(search, field) if r["term"] != ""]
        tot = cohort_totals[cname]  # shares of cohort reports; nested device counts may double-count multi-device reports
        shares = [r["count"] / tot for r in rows] if tot else []
        conc.append({"cohort": cname, "cohort_reports": cohort_totals[cname],
            "dimension": dname, "top100_count_sum": sum(r["count"] for r in rows), "terms_returned": len(rows),
            "top1_share_pct": pct(rows[0]["count"], tot) if rows else "",
            "top5_share_pct": pct(sum(r["count"] for r in rows[:5]), tot),
            "top10_share_pct": pct(sum(r["count"] for r in rows[:10]), tot),
            "hhi_top100_lower_bound": round(sum(s * s for s in shares), 4)})
        for rank, r in enumerate(rows[:15], 1):
            tops.append({"cohort": cname, "dimension": dname, "rank": rank,
                         "term": r["term"], "count": r["count"],
                         "share_of_cohort_reports_pct": pct(r["count"], tot)})
        print(conc[-1])
write_csv("concentration.csv", conc)
write_csv("top_terms.csv", tops)

# ---------- 3. Lag: date_received - event date, Jan1 vs Jun15 vs Dec31 ----------
def lag_dist(md):
    lags = Counter()
    for yr in YEARS:
        ev = date(yr, int(md[:2]), int(md[2:]))
        for k, v in series(f"date_of_event:{yr}{md}", "date_received").items():
            try:
                lags[(date(int(k[:4]), int(k[4:6]), int(k[6:8])) - ev).days] += v
            except ValueError:
                pass
    return lags

def quantile(counter, q):
    n = sum(counter.values()); target = q * n; cum = 0
    for k in sorted(counter):
        cum += counter[k]
        if cum >= target: return k

lag_rows = []
for label, md in [("jan1", "0101"), ("jun15", "0615"), ("dec31", "1231"), ("jul1", "0701")]:
    lags = lag_dist(md); n = sum(lags.values())
    def share(lo, hi=None):
        return pct(sum(v for k, v in lags.items() if k >= lo and (hi is None or k <= hi)), n)
    lag_rows.append({"event_date": label, "reports_with_received_date": n,
        "lag_p10_days": quantile(lags, .10), "lag_median_days": quantile(lags, .50),
        "lag_p90_days": quantile(lags, .90), "lag_p99_days": quantile(lags, .99),
        "received_before_event_pct": pct(sum(v for k, v in lags.items() if k < 0), n),
        "lag_0_30d_pct": share(0, 30), "lag_31_90d_pct": share(31, 90),
        "lag_91_365d_pct": share(91, 365), "lag_over_1y_pct": share(366),
        "lag_over_2y_pct": share(731), "lag_over_5y_pct": share(1826)})
    print(lag_rows[-1])
write_csv("lag_distribution.csv", lag_rows)

# death share by lag bin (2019-2024, Jan1 vs Jun15)
from datetime import timedelta
BINS = [("before_event", None, -1), ("0_30d", 0, 30), ("31_90d", 31, 90),
        ("91_365d", 91, 365), ("1_2y", 366, 730), ("over_2y", 731, None)]
dbl = []
for label, md in [("jan1", "0101"), ("jun15", "0615")]:
    agg = defaultdict(lambda: [0, 0])
    for yr in range(2019, 2025):
        ev = date(yr, int(md[:2]), int(md[2:]))
        for bname, lo, hi in BINS:
            lo_d = "19900101" if lo is None else (ev + timedelta(days=lo)).strftime("%Y%m%d")
            hi_d = "20351231" if hi is None else (ev + timedelta(days=hi)).strftime("%Y%m%d")
            m = {x["term"]: x["count"] for x in counts(
                f"date_of_event:{yr}{md} AND date_received:[{lo_d} TO {hi_d}]",
                "event_type.exact")}
            agg[bname][0] += m.get("Death", 0); agg[bname][1] += sum(m.values())
    for bname, _, _ in BINS:
        d, t = agg[bname]
        dbl.append({"event_date": label, "lag_bin": bname, "reports": t,
                    "deaths": d, "death_share_pct": pct(d, t)})
    print(label, dbl[-len(BINS):])
write_csv("death_by_lag_2019_2024.csv", dbl)

# ---------- 4. Narrative mechanism phrases (counts only) ----------
PHRASES = ['"only event year is known"', '"date of event is unknown"',
           '"exact date of event is unknown"', '"event date was estimated"',
           '"only the year"', '"earliest possible"']
phrase_rows = []
for cname in ["jan1", "jun15", "non_jan1_dated"]:
    for ph in PHRASES:
        n = total(f"{COHORTS[cname]} AND mdr_text.text:{ph}")
        phrase_rows.append({"cohort": cname, "cohort_reports": cohort_totals[cname],
            "phrase": ph.strip('"'), "reports_with_phrase": n,
            "per_100k_reports": round(1e5 * n / cohort_totals[cname], 1) if cohort_totals[cname] else ""})
    print(cname, phrase_rows[-len(PHRASES):])
write_csv("narrative_phrases.csv", phrase_rows)


# ---------- 5. Death composition: HeartWare / product codes / source ----------
comp = []
def comp_row(label, search):
    m = {x["term"]: x["count"] for x in counts(search, "event_type.exact")}
    t = sum(m.values())
    comp.append({"slice": label, "reports": t, "deaths": m.get("Death", 0),
                 "death_share_pct": pct(m.get("Death", 0), t),
                 "injury_share_pct": pct(m.get("Injury", 0), t),
                 "malfunction_share_pct": pct(m.get("Malfunction", 0), t)})
    print(comp[-1])
comp_row("jan1_pooled", COHORTS["jan1"])
comp_row("non_jan1_dated_pooled", COHORTS["non_jan1_dated"])
comp_row("jan1_excl_heartware_brand", COHORTS["jan1"] +
         ' AND NOT device.brand_name:"HEARTWARE VENTRICULAR ASSIST SYSTEM - PUMP"')
comp_row("jan1_heartware_brand_only", COHORTS["jan1"] +
         ' AND device.brand_name:"HEARTWARE VENTRICULAR ASSIST SYSTEM - PUMP"')
for code in ["DSQ", "FTR", "HWE"]:
    comp_row(f"jan1_product_{code}",
             f"{COHORTS['jan1']} AND device.device_report_product_code:{code}")
    comp_row(f"all_dated_product_{code}",
             f"date_of_event:[20150101 TO 20251231] AND device.device_report_product_code:{code}")
write_csv("death_composition.csv", comp)

summary = {"openfda_last_updated": META.get("last_updated"),
           "years": [YEARS[0], YEARS[-1]], "total_dated": total_dated,
           "cohort_totals": cohort_totals,
           "jan1_share_pct_range": [min(r["jan1_share_pct"] for r in by_year),
                                    max(r["jan1_share_pct"] for r in by_year)],
           "jan1_over_median_range": [min(r["jan1_over_median_day"] for r in by_year),
                                      max(r["jan1_over_median_day"] for r in by_year)]}
(OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps(summary, indent=2))
