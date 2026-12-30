"""Geriatric insufficiency census on the cohort from 01_fetch_cohort.py.

Classifier INS65: regulatory insufficiency statement for >=65 in the
geriatric_use section (75-only insufficiency excluded). This regex is the
post-fix version validated on the fresh holdout (05_score_holdout.py);
do not edit it without a new holdout.
"""
import json, re, os, math, csv, tempfile
PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in work/ or data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
SCRATCH = (os.environ.get("OPENBIOLOGY_SCRATCH")
           or os.environ.get("RECORD_SCRATCH")
           or os.path.join(tempfile.gettempdir(), "geriatric-label-insufficiency-scratch"))
os.makedirs(SCRATCH, exist_ok=True)
WORK = SCRATCH
d = json.load(open(f"{WORK}/nme_cohort_labels.json"))
seen, dedup = {}, []
for a in sorted(d, key=lambda x: x["approval_date"]):
    k = tuple(a["ingredients"])
    if k in seen: continue
    seen[k] = a; dedup.append(a)
print(f"apps {len(d)} -> ingredient-deduped {len(dedup)}")

def wilson(k, n):
    if n == 0: return (None, None)
    p, z = k / n, 1.96; den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (round(100 * (c - h), 1), round(100 * (c + h), 1))

INS65 = re.compile(r"did not include (a )?sufficient[^.]{0,80}(65|elderly|geriatric|older adult)|insufficient numbers? of (patients|subjects|elderly|geriatric)[^.]{0,60}(65|elderly|geriatric)|"
                 r"not been studied in (the )?geriatric|no geriatric experience|not studied in patients (aged )?65|"
                 r"(number of (subjects|patients)[^.]{0,80}65[^.]{0,80}not sufficient)|"
                 r"not sufficient to determine whether[^.]{0,80}(respond|differ)|"
                 r"did not include (any )?patients (over|aged) 65|did not include patients 65|"
                 r"insufficient (elderly|geriatric) (patients|subjects)", re.I)
INS75 = re.compile(r"insufficient[^.]{0,60}\b75\b|limited number of patients [≥>]=?\s*75", re.I)
NOOVERALL = re.compile(r"no overall differences?|no differences in (safety|efficacy)[^.]{0,60}(observed|between)|"
                     r"no clinically meaningful differences", re.I)

def flags(a):
    t = a["geriatric_use"]
    return {"ins65": bool(INS65.search(t)), "ins75": bool(INS75.search(t)),
            "no_overall": bool(NOOVERALL.search(t)),
            "mention75": bool(re.search(r"\b75\b", t)),
            "mention85": bool(re.search(r"\b85\b", t)),
            "pct65": bool(re.search(r"\d+(\.\d+)?\s?%[^.]{0,70}\b65\b|\b65\b[^.]{0,70}\d+(\.\d+)?\s?%", t))}

rows = []
for lo, hi in [(2002,2011),(2012,2015),(2016,2019),(2020,2020),(2021,2025),
               (2012,2019),(2012,2025),(2021,2023),(2024,2025)]:
    s = [a for a in dedup if lo <= a["approval_year"] <= hi]
    g = [a for a in s if a["geriatric_use"]]
    f = [flags(a) for a in g]; k = sum(x["ins65"] for x in f)
    r = {"era": f"{lo}-{hi}", "approvals": len(s),
         "label_found": sum(a["label_found"] for a in s),
         "geriatric_section": len(g), "ins65_n": k,
         "ins65_pct": round(100 * k / len(g), 1) if g else None,
         "wilson95": wilson(k, len(g)),
         "ins65_only_pct": round(100 * sum(x["ins65"] and not x["no_overall"] for x in f) / len(g), 1),
         "no_overall_pct": round(100 * sum(x["no_overall"] for x in f) / len(g), 1),
         "mention75_pct": round(100 * sum(x["mention75"] for x in f) / len(g), 1),
         "mention85_pct": round(100 * sum(x["mention85"] for x in f) / len(g), 1),
         "pct65_reported_pct": round(100 * sum(x["pct65"] for x in f) / len(g), 1),
         "ins75_pct": round(100 * sum(x["ins75"] for x in f) / len(g), 1)}
    rows.append(r); print(r)

yr = []
for y in range(2012, 2026):
    g = [a for a in dedup if a["approval_year"] == y and a["geriatric_use"]]
    k = sum(flags(a)["ins65"] for a in g)
    yr.append({"year": y, "n": len(g), "ins65": k,
               "pct": round(100 * k / len(g), 1) if g else None})
    print(yr[-1])

s = [a for a in dedup if 2012 <= a["approval_year"] <= 2025]
g = [a for a in s if a["geriatric_use"]]; k = sum(flags(a)["ins65"] for a in g)
print(f"sensitivity bounds over {len(s)} approvals: "
      f"{100*k/len(s):.1f}% - {100*(k+len(s)-len(g))/len(s):.1f}%")

# era contrast + logistic slope/year (IRLS)
def rate(lo, hi):
    gg = [a for a in dedup if lo <= a["approval_year"] <= hi and a["geriatric_use"]]
    kk = sum(flags(a)["ins65"] for a in gg); return kk, len(gg), kk / len(gg)
a, b = rate(2012, 2019), rate(2021, 2025)
diff = b[2] - a[2]
se = math.sqrt(a[2]*(1-a[2])/a[1] + b[2]*(1-b[2])/b[1])
print(f"2021-25 vs 2012-19 diff {100*diff:+.1f}pp "
      f"95%CI {100*(diff-1.96*se):+.1f} to {100*(diff+1.96*se):+.1f}")
pts = [(a["approval_year"] - 2018, flags(a)["ins65"]) for a in g]
b0 = b1 = 0.0
for _ in range(50):
    gr, H = [0, 0], [[0, 0], [0, 0]]
    for xi, yi in pts:
        p = 1 / (1 + math.exp(-(b0 + b1 * xi))); w = p * (1 - p)
        gr[0] += yi - p; gr[1] += xi * (yi - p)
        H[0][0] += w; H[0][1] += xi * w; H[1][0] += xi * w; H[1][1] += xi * xi * w
    det = H[0][0] * H[1][1] - H[0][1] * H[1][0]
    b0 += (H[1][1] * gr[0] - H[0][1] * gr[1]) / det
    b1 += (-H[1][0] * gr[0] + H[0][0] * gr[1]) / det
se1 = math.sqrt(H[0][0] / det)
print(f"logistic OR/year {math.exp(b1):.3f} "
      f"(95%CI {math.exp(b1-1.96*se1):.3f}-{math.exp(b1+1.96*se1):.3f})")

json.dump({"n2_eras": rows, "n2_yearly": yr},
          open(f"{WORK}/era_summary.json", "w"), indent=1)
with open(f"{WORK}/per_drug_flags_2012_2025.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["application","brand","approval_year","label_found",
                "geriatric_section","ins65","ins75","no_overall",
                "mention75","mention85"])
    for a in s:
        f = flags(a)
        w.writerow([a["application_number"], a["brand"], a["approval_year"],
                    a["label_found"], bool(a["geriatric_use"]),
                    f["ins65"], f["ins75"], f["no_overall"],
                    f["mention75"], f["mention85"]])
