"""SVI 2022 zero-tie percentile floor: independent rerun (aggregates only).

Fetches the public CDC OneMap ArcGIS tract layer for SVI 2022
(CDC_ATSDR_Social_Vulnerability_Index_2022_USA, layer 2), verifies the
published SPL/RPL fields, prints the zero-tie census and the zero-only
midrank counterfactual. No tract rows are saved.

Counterfactual scores are computed in exact integer arithmetic:
SPL is a multiple of 1e-4 and each zero-group midrank is (k-1)/(2(N-1)),
so score * 20000*(N-1) is an integer. This avoids float tie-splitting
at quartile/decile boundaries (a float implementation differed by
1-5 tracts on boundary counts).

Usage: ./reproduce.sh   (or: python3 code/reproduce.py)
REPRODUCE_STATUS: PARTIAL - 2022 census + counterfactual rebuilt and
asserted; vintages, all-ties sensitivity, uptake census not rebuilt.
"""
import concurrent.futures
import json
import time
import statistics
import urllib.parse
import urllib.request

BASE = ("https://onemap.cdc.gov/onemapservices/rest/services/SVI/"
        "CDC_ATSDR_Social_Vulnerability_Index_2022_USA/FeatureServer/2/query")
V = ["POV150", "UNEMP", "HBURD", "NOHSDP", "UNINSUR", "AGE65", "AGE17",
     "DISABL", "SNGPNT", "LIMENG", "MINRTY", "MUNIT", "MOBILE", "CROWD",
     "NOVEH", "GROUPQ"]
THEMES = {1: V[0:5], 2: V[5:10], 3: [V[10]], 4: V[11:16]}
FIELDS = (["GRASP_ID", "E_TOTPOP", "RPL_THEMES", "SPL_THEMES"]
          + [f"RPL_THEME{i}" for i in range(1, 5)]
          + [f"SPL_THEME{i}" for i in range(1, 5)]
          + [f"EP_{v}" for v in V] + [f"EPL_{v}" for v in V])


def page(offset):
    url = BASE + "?" + urllib.parse.urlencode({
        "where": "1=1", "outFields": ",".join(FIELDS),
        "orderByFields": "GRASP_ID", "resultRecordCount": 2000,
        "resultOffset": offset, "f": "json", "returnGeometry": "false"})
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    last = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=120) as fh:
                return [f["attributes"] for f in json.load(fh)["features"]]
        except Exception as exc:  # transient ArcGIS/network failure: retry page
            last = exc
            time.sleep(5 * (attempt + 1))
    raise last


def minrank_pct(vals):
    """CDC tie rule: ties get the smallest rank; percentile=(rank-1)/(N-1)."""
    idx = sorted(range(len(vals)), key=lambda i: vals[i])
    res = [0.0] * len(vals)
    i, n = 0, len(vals)
    while i < n:
        j = i
        while j + 1 < n and vals[idx[j + 1]] == vals[idx[i]]:
            j += 1
        for k in range(i, j + 1):
            res[idx[k]] = i / (n - 1)
        i = j + 1
    return res


def main():
    rows = []
    print("fetching SVI 2022 tract layer in 2,000-row pages "
          "(several minutes is normal; aggregates only are printed)...", flush=True)
    with concurrent.futures.ThreadPoolExecutor(8) as ex:
        for part in ex.map(page, range(0, 86000, 2000)):
            rows += part
    rows = list({r["GRASP_ID"]: r for r in rows}.values())
    ranked = [r for r in rows if r["RPL_THEMES"] is not None
              and r["RPL_THEMES"] >= 0]
    n = len(ranked)
    print("rows", len(rows), "ranked", n, "unranked", len(rows) - n,
          "unranked_pop", sum(r["E_TOTPOP"] or 0 for r in rows
                              if r["RPL_THEMES"] < 0))
    assert all(all(r[f"EPL_{v}"] >= 0 for v in V) for r in ranked)
    print("max|SPL_THEMES-sum(EPL)|",
          max(abs(r["SPL_THEMES"] - sum(r[f"EPL_{v}"] for v in V))
              for r in ranked))
    recon = minrank_pct([round(r["SPL_THEMES"] * 10000) for r in ranked])
    print("max|RPL recon-published|",
          max(abs(a - r["RPL_THEMES"]) for a, r in zip(recon, ranked)))

    zero_k = {}
    for v in V:
        z = [r for r in ranked if r[f"EP_{v}"] == 0]
        k = len(z)
        zero_k[v] = k
        assert {r[f"EPL_{v}"] for r in z} <= {0}
        nxt = min(r[f"EPL_{v}"] for r in ranked if r[f"EP_{v}"] > 0)
        print(v, "zero_n", k, "zero_pct", round(100 * k / n, 2),
              "zero_pop", sum(r["E_TOTPOP"] or 0 for r in z),
              "EPL_next", nxt, "midrank_zero",
              round((k - 1) / (2 * (n - 1)), 4) if k else 0)
    zc = [sum(r[f"EP_{v}"] == 0 for v in V) for r in ranked]
    print("tracts >=1 zero var", sum(c >= 1 for c in zc),
          ">=3", sum(c >= 3 for c in zc))

    def exact_scores(spl_key, variables):
        out = []
        for r in ranked:
            score = round(r[spl_key] * 10000) * 2 * (n - 1)
            score += sum(10000 * (zero_k[v] - 1) for v in variables
                         if r[f"EP_{v}"] == 0 and zero_k[v])
            out.append(score)
        return out

    new_rpl = minrank_pct(exact_scores("SPL_THEMES", V))
    pairs = [(r["RPL_THEMES"], b, r["E_TOTPOP"] or 0)
             for r, b in zip(ranked, new_rpl)]
    print("mean|dRPL|", round(statistics.mean(abs(b - a)
                                               for a, b, _ in pairs), 5),
          "median", round(statistics.median(abs(b - a)
                                            for a, b, _ in pairs), 5),
          "max", round(max(abs(b - a) for a, b, _ in pairs), 5))
    for name, bins in [("quartile", 4), ("quintile", 5), ("decile", 10)]:
        ch = [(a, b, p) for a, b, p in pairs
              if min(bins - 1, int(a * bins)) != min(bins - 1, int(b * bins))]
        print(name, "change", len(ch), "pop", sum(p for _, _, p in ch))
    for thr in (0.5, 0.5001, 0.6, 0.75, 0.7501, 0.8, 0.9):
        up = [(a, b, p) for a, b, p in pairs if a < thr <= b]
        dn = [(a, b, p) for a, b, p in pairs if b < thr <= a]
        print(f"cross {thr}: up {len(up)} (pop {sum(p for _,_,p in up)}) "
              f"down {len(dn)} (pop {sum(p for _,_,p in dn)})")
    # headline checks (MATCH/DRIFT, exit non-zero on drift)
    failures = []
    def check(name, got, want, tol=0):
        ok = abs(got - want) <= tol
        print(f"{'MATCH' if ok else 'DRIFT'} {name}: got {got} expected {want}")
        if not ok:
            failures.append(name)
    check("ranked tracts", n, 83342)
    check("MOBILE zero n", zero_k["MOBILE"], 38501)
    check("GROUPQ zero n", zero_k["GROUPQ"], 30862)
    check("mean|dRPL|", round(statistics.mean(abs(b - a) for a, b, _ in pairs), 4), 0.0154, 0.0001)
    check("quartile change", sum(min(3, int(a * 4)) != min(3, int(b * 4)) for a, b, _ in pairs), 4545)
    check("decile change", sum(min(9, int(a * 10)) != min(9, int(b * 10)) for a, b, _ in pairs), 12453)
    check("cross 0.75", sum((a < 0.75) != (b < 0.75) for a, b, _ in pairs), 1326)
    check("cross 0.90", sum((a < 0.9) != (b < 0.9) for a, b, _ in pairs), 882)
    print("pop-weighted mean|dRPL|",
          round(sum(abs(b - a) * p for a, b, p in pairs) / sum(p for _, _, p in pairs), 4))
    for lo, hi in [(0, 0), (1, 1), (2, 99)]:
        grp = [b - a for (a, b, _), c in zip(pairs, zc) if lo <= c <= hi]
        print(f"mean dRPL, zero-vars {lo}-{hi}:", round(statistics.mean(grp), 4), "n", len(grp))
    for t, vs in THEMES.items():
        rt = minrank_pct(exact_scores(f"SPL_THEME{t}", vs))
        print(f"theme{t} cross0.75",
              sum((r[f"RPL_THEME{t}"] < 0.75) != (b < 0.75)
                  for r, b in zip(ranked, rt)),
              "cross0.90",
              sum((r[f"RPL_THEME{t}"] < 0.9) != (b < 0.9)
                  for r, b in zip(ranked, rt)))
    print("REPRODUCE_STATUS: PARTIAL (vintages/sensitivity/uptake shipped, not rebuilt)")
    if failures:
        print("DRIFT in:", ", ".join(failures))
        raise SystemExit(1)
    print("All headline cells MATCH.")


if __name__ == "__main__":
    main()
