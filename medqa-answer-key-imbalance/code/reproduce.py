#!/usr/bin/env python3
"""MedQA answer-key position census. Aggregates only; no question text is written.

Pulls public rows via the Hugging Face datasets-server API (stdlib only),
counts correct-answer positions by dataset/config/split, and writes
aggregate CSVs + summary.json to --out (default: script directory).

One command:  bash reproduce.sh  (or python3 code/reproduce.py --out results)
"""
import argparse, csv, hashlib, json, math, os, re, sys, time
import urllib.parse, urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

API = "https://datasets-server.huggingface.co/rows"
# (label, dataset, config, splits)
SOURCES = [
    ("gbaker_en4", "GBaker/MedQA-USMLE-4-options", "default", ["train", "test"]),
    ("bigbio_en4", "bigbio/med_qa", "med_qa_en_4options_source", ["train", "validation", "test"]),
    ("bigbio_en5", "bigbio/med_qa", "med_qa_en_source", ["train", "validation", "test"]),
    ("bigbio_zh4", "bigbio/med_qa", "med_qa_zh_4options_source", ["train", "validation", "test"]),
    ("bigbio_zh5", "bigbio/med_qa", "med_qa_zh_source", ["train", "validation", "test"]),
    ("bigbio_tw4", "bigbio/med_qa", "med_qa_tw_source", ["train", "validation", "test"]),
    ("openlife_en4", "openlifescienceai/medqa", "default", ["train", "dev", "test"]),
]
LETTERS = "ABCDE"
META_RE = re.compile(r"\b(all|none) of the (above|following)\b", re.I)

def fetch_page(args):
    label, ds, cfg, split, offset = args
    q = urllib.parse.urlencode({"dataset": ds, "config": cfg, "split": split,
                                "offset": offset, "length": 100})
    last = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(f"{API}?{q}", headers={"User-Agent": "medqa-key-census/1.0"})
            with urllib.request.urlopen(req, timeout=90) as r:
                d = json.load(r)
            return label, split, offset, d["num_rows_total"], [x["row"] for x in d["rows"]]
        except Exception as e:  # retry transient API errors
            last = e; time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"{label} {split} offset={offset}: {last}")

def fetch_all():
    # first page of each split to learn totals, then the rest concurrently
    first = [(l, ds, c, s, 0) for l, ds, c, splits in SOURCES for s in splits]
    data = defaultdict(dict)   # label -> split -> list[row]
    totals = {}
    with ThreadPoolExecutor(max_workers=8) as ex:
        for label, split, offset, total, rows in ex.map(fetch_page, first):
            totals[(label, split)] = total
            data[label][split] = {offset: rows}
    rest = []
    for l, ds, c, splits in SOURCES:
        for s in splits:
            for off in range(100, totals[(l, s)], 100):
                rest.append((l, ds, c, s, off))
    print(f"fetching {len(first)+len(rest)} pages...", file=sys.stderr)
    with ThreadPoolExecutor(max_workers=8) as ex:
        for label, split, offset, total, rows in ex.map(fetch_page, rest):
            data[label][split][offset] = rows
    out = {}
    for label, splits in data.items():
        out[label] = {}
        for split, pages in splits.items():
            rows = [r for off in sorted(pages) for r in pages[off]]
            assert len(rows) == totals[(label, split)], (label, split, len(rows), totals[(label, split)])
            out[label][split] = rows
    return out

def normalize(label, row):
    """-> (question, options dict letter->text, answer_idx, meta)"""
    if label == "openlife_en4":
        d = row["data"]
        return d["Question"], dict(d["Options"]), d["Correct Option"], row.get("subject_name") or ""
    opts = row["options"]
    if isinstance(opts, list):  # bigbio: [{key, value}, ...]
        opts = {o["key"]: o["value"] for o in opts}
    return row["question"], dict(opts), row["answer_idx"], row.get("meta_info") or ""

def chi2_sf(x, df):
    if df == 3:
        return math.erfc(math.sqrt(x / 2)) + math.sqrt(2 * x / math.pi) * math.exp(-x / 2)
    if df == 4:
        return math.exp(-x / 2) * (1 + x / 2)
    raise ValueError(df)

def wilson(k, n, z=1.959964):
    if n == 0: return (float("nan"), float("nan"))
    p = k / n; den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (c - h, c + h)

def stats(counts):
    letters = [l for l in LETTERS if counts.get(l, 0) or l in "ABCD"]
    # k = number of options actually offered (E present only in 5-option configs)
    k = 5 if counts.get("E", 0) else 4
    letters = list(LETTERS[:k])
    n = sum(counts[l] for l in letters)
    exp = n / k
    chi2 = sum((counts[l] - exp) ** 2 / exp for l in letters)
    shares = {l: counts[l] / n for l in letters}
    return {"n": n, "k": k, "counts": {l: counts[l] for l in letters},
            "shares": shares, "chi2": chi2, "df": k - 1, "p": chi2_sf(chi2, k - 1),
            "spread_pp": 100 * (max(shares.values()) - min(shares.values())),
            "wilson95": {l: wilson(counts[l], n) for l in letters}}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.dirname(os.path.abspath(__file__)))
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    raw = fetch_all()
    norm = {}   # label -> split -> list of tuples (in-memory only)
    for label, splits in raw.items():
        norm[label] = {s: [normalize(label, r) for r in rows] for s, rows in splits.items()}

    summary = {"sources": {}, "cross_mirror": {}, "en5_to_en4_transition": {},
               "meta_options": {}, "option_length": {}, "subgroups_en4": {},
               "duplicates_en4": {}, "baselines": {}}
    census_rows = []
    for label, splits in norm.items():
        summary["sources"][label] = {}
        for split, rows in splits.items():
            counts = Counter(r[2] for r in rows)
            st = stats(counts)
            assert all(r[2] in r[1] for r in rows), (label, split)
            summary["sources"][label][split] = st
            census_rows.append({"source": label, "split": split, "n": st["n"], "k": st["k"],
                **{f"count_{l}": st["counts"].get(l, "") for l in LETTERS},
                **{f"share_{l}_pct": round(100 * st["shares"][l], 2) if l in st["shares"] else "" for l in LETTERS},
                "chi2": round(st["chi2"], 3), "df": st["df"], "p": st["p"],
                "spread_pp": round(st["spread_pp"], 2)})
            # meta-options + option length (en4 test/train/dev focus, all sources recorded)
            meta_pos, meta_correct, meta_n = Counter(), Counter(), 0
            longest_unique, longest_tie_credit, shortest_unique = Counter(), Counter(), Counter()
            ties = 0
            for q, opts, ans, meta in rows:
                for l, t in opts.items():
                    if META_RE.search(t or ""):
                        meta_n += 1; meta_pos[l] += 1
                        if l == ans: meta_correct[l] += 1
                lens = {l: len(t or "") for l, t in opts.items()}
                mx, mn = max(lens.values()), min(lens.values())
                top = [l for l, v in lens.items() if v == mx]
                bot = [l for l, v in lens.items() if v == mn]
                if len(top) == 1:
                    if top[0] == ans: longest_unique["correct"] += 1
                    longest_unique["unique_max"] += 1
                else:
                    ties += 1
                if ans in top:
                    longest_tie_credit["correct_credit"] += 1 / len(top)
                if len(bot) == 1 and bot[0] == ans: shortest_unique["correct"] += 1
            summary["meta_options"][f"{label}:{split}"] = {
                "meta_option_instances": meta_n, "by_position": dict(meta_pos),
                "correct_by_position": dict(meta_correct)}
            summary["option_length"][f"{label}:{split}"] = {
                "n": len(rows), "unique_longest_is_correct": longest_unique["correct"],
                "unique_longest_n": longest_unique["unique_max"], "longest_ties": ties,
                "longest_correct_tie_credit": round(longest_tie_credit["correct_credit"], 1),
                "unique_shortest_is_correct": shortest_unique["correct"]}

    # cross-mirror agreement (question-hash multisets; hashes never written per-item)
    def qhashes(label, split):
        return Counter(hashlib.sha256(r[0].strip().encode()).hexdigest() for r in norm[label][split])
    def qahashes(label, split):
        return Counter(hashlib.sha256((r[0].strip() + "\x00" + r[2]).encode()).hexdigest()
                       for r in norm[label][split])
    for other, osplit in [("gbaker_en4", None), ("openlife_en4", None)]:
        for split in ["train", "test"] + (["validation"] if other == "openlife_en4" else []):
            bsplit = split
            os_ = "dev" if (other == "openlife_en4" and split == "validation") else split
            if os_ not in norm[other]: continue
            qa, qb = qhashes("bigbio_en4", bsplit), qhashes(other, os_)
            aa, ab = qahashes("bigbio_en4", bsplit), qahashes(other, os_)
            summary["cross_mirror"][f"bigbio_en4:{bsplit} vs {other}:{os_}"] = {
                "n_bigbio": sum(qa.values()), "n_other": sum(qb.values()),
                "question_multiset_overlap": sum((qa & qb).values()),
                "question_plus_key_overlap": sum((aa & ab).values())}

    # 5-option -> 4-option key transition, matched by question hash within split
    for split in ["train", "validation", "test"]:
        m5 = {}
        dup5 = 0
        seen_q = set()
        for q, opts, ans, meta in norm["bigbio_en5"][split]:
            h = hashlib.sha256(q.strip().encode()).hexdigest()
            if h in seen_q: dup5 += 1
            seen_q.add(h)
            # pair duplicates by answer text, not question hash alone
            m5.setdefault((h, (opts.get(ans) or "").strip()), ans)
        trans, matched = Counter(), 0
        for q, opts, ans, meta in norm["bigbio_en4"][split]:
            h = hashlib.sha256(q.strip().encode()).hexdigest()
            key = (h, (opts.get(ans) or "").strip())
            if key in m5:
                matched += 1; trans[(m5[key], ans)] += 1
        summary["en5_to_en4_transition"][split] = {
            "matched": matched, "dup_question_hashes_en5": dup5,
            "matrix_old_to_new": {f"{i}->{j}": trans[(i, j)] for i in LETTERS for j in "ABCD" if trans[(i, j)]}}

    # en4 subgroups by meta_info (step1 vs step2&3) and duplicates across splits
    for split, rows in norm["bigbio_en4"].items():
        by = defaultdict(Counter)
        for q, opts, ans, meta in rows: by[meta][ans] += 1
        summary["subgroups_en4"][split] = {m: stats(c) for m, c in sorted(by.items())}
    seen = {}
    cross_dup = Counter()
    for split, rows in norm["bigbio_en4"].items():
        hs = [hashlib.sha256(r[0].strip().encode()).hexdigest() for r in rows]
        summary["duplicates_en4"][split] = {"n": len(hs), "unique_questions": len(set(hs))}
        for h in set(hs):
            if h in seen: cross_dup[(seen[h], split)] += 1
            else: seen[h] = split
    summary["duplicates_en4"]["cross_split_unique_overlap"] = {f"{i}|{j}": v for (i, j), v in cross_dup.items()}

    # heterogeneity: en4 test vs train+validation pooled (2x4 chi-square, df=3)
    te = summary["sources"]["bigbio_en4"]["test"]["counts"]
    tr = summary["sources"]["bigbio_en4"]["train"]["counts"]
    va = summary["sources"]["bigbio_en4"]["validation"]["counts"]
    rest = {l: tr[l] + va[l] for l in "ABCD"}
    n1, n2 = sum(te.values()), sum(rest.values())
    chi2 = 0.0
    for l in "ABCD":
        tot = te[l] + rest[l]
        for obs, nrow in [(te[l], n1), (rest[l], n2)]:
            e = tot * nrow / (n1 + n2); chi2 += (obs - e) ** 2 / e
    summary["heterogeneity_en4_test_vs_rest"] = {"chi2": chi2, "df": 3, "p": chi2_sf(chi2, 3),
                                                 "test_counts": te, "rest_counts": rest}

    # baselines on en4 test
    sh = summary["sources"]["bigbio_en4"]["test"]["shares"]
    summary["baselines"]["always_letter_test_pct"] = {l: round(100 * sh[l], 2) for l in "ABCD"}
    summary["baselines"]["lift_vs_uniform25_pp"] = {l: round(100 * (sh[l] - 0.25), 2) for l in "ABCD"}
    # model that knows fraction k perfectly and guesses A on the rest, vs balanced key
    summary["baselines"]["guess_A_on_unknown_excess_pp_by_known_fraction"] = {
        str(k): round(100 * (1 - k) * (sh["A"] - 0.25), 3) for k in [0, 0.25, 0.5, 0.75, 0.85, 0.9]}
    summary["baselines"]["guess_D_on_unknown_excess_pp_by_known_fraction"] = {
        str(k): round(100 * (1 - k) * (sh["D"] - 0.25), 3) for k in [0, 0.25, 0.5, 0.75, 0.85, 0.9]}
    # pure guesser with a position-preference vector
    for name, pref in [("A_heavy_40_20_20_20", [.4, .2, .2, .2]),
                       ("early_heavy_35_30_20_15", [.35, .30, .20, .15]),
                       ("D_heavy_20_20_20_40", [.2, .2, .2, .4])]:
        acc = sum(p * sh[l] for p, l in zip(pref, "ABCD"))
        summary["baselines"][f"pure_guesser_{name}_pct"] = round(100 * acc, 2)

    # pooled across splits per source + multiplicity + 5->4 transform prediction
    summary["pooled"] = {}
    derived_rows = []
    for label, splits in summary["sources"].items():
        pool = Counter()
        for st in splits.values(): pool.update(st["counts"])
        pst = stats(pool); summary["pooled"][label] = pst
        derived_rows.append({"quantity": f"pooled_{label}", "n": pst["n"],
            **{f"share_{l}_pct": round(100 * pst["shares"][l], 2) if l in pst["shares"] else "" for l in LETTERS},
            "chi2": round(pst["chi2"], 3), "p": pst["p"], "note": "all splits pooled"})
    # order-preserving deletion of a uniformly random incorrect option predicts:
    # A'=A+B/4, B'=3B/4+C/2, C'=C/2+3D/4, D'=D/4+E  (shares of the 5-option source)
    for split in ["train", "validation", "test"]:
        s5 = summary["sources"]["bigbio_en5"][split]["shares"]
        pred = {"A": s5["A"] + s5["B"] / 4, "B": 3 * s5["B"] / 4 + s5["C"] / 2,
                "C": s5["C"] / 2 + 3 * s5["D"] / 4, "D": s5["D"] / 4 + s5["E"]}
        act = summary["sources"]["bigbio_en4"][split]["shares"]
        summary.setdefault("transform_predicted_en4_shares", {})[split] = pred
        derived_rows.append({"quantity": f"en4_{split}_predicted_from_en5_uniform_deletion",
            "n": summary["sources"]["bigbio_en4"][split]["n"],
            **{f"share_{l}_pct": round(100 * pred[l], 2) for l in "ABCD"}, "share_E_pct": "",
            "chi2": "", "p": "",
            "note": "actual " + " ".join(f"{l}={100*act[l]:.2f}" for l in "ABCD")})
    bigbio_ps = [summary["sources"][l][s]["p"] for l in
                 ["bigbio_en4", "bigbio_en5", "bigbio_zh4", "bigbio_zh5", "bigbio_tw4"]
                 for s in ["train", "validation", "test"]]
    summary["multiplicity"] = {"bigbio_family_splits": len(bigbio_ps),
        "p_lt_0.05": sum(p < 0.05 for p in bigbio_ps),
        "bonferroni_15_alpha": 0.05 / 15,
        "en4_test_p_bonferroni15": min(1.0, 15 * summary["sources"]["bigbio_en4"]["test"]["p"]),
        "en4_test_p_bonferroni3_en4_splits": min(1.0, 3 * summary["sources"]["bigbio_en4"]["test"]["p"])}
    with open(os.path.join(a.out, "derived.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(derived_rows[0].keys())); w.writeheader(); w.writerows(derived_rows)

    with open(os.path.join(a.out, "aggregates.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(census_rows[0].keys())); w.writeheader(); w.writerows(census_rows)
    with open(os.path.join(a.out, "summary.json"), "w") as f:
        json.dump(summary, f, indent=1, default=str)
    for r in census_rows:
        print(f"{r['source']:14s} {r['split']:10s} n={r['n']:6d} "
              + " ".join(f"{l}={r[f'share_{l}_pct']}" for l in LETTERS if r[f"share_{l}_pct"] != "")
              + f"  chi2={r['chi2']} p={r['p']:.4g} spread={r['spread_pp']}pp")
    print("heterogeneity test vs rest:", summary["heterogeneity_en4_test_vs_rest"])
    print("cross-mirror:", json.dumps(summary["cross_mirror"], indent=1))
    print("wrote", os.path.join(a.out, "aggregates.csv"), "and summary.json")

if __name__ == "__main__":
    main()
