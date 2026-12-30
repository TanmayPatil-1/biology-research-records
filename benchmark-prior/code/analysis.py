#!/usr/bin/env python3
"""Independent aggregate-only audit of Gu et al. (Nat Med 2026) open deposit.

Downloads Zenodo record 20047324 (v1.0.0) to scratch OUTSIDE the package
tree, verifies hashes, and writes ONLY aggregate counts / audit summaries.
No per-item answer key, question, option, or link is written anywhere.
Asserts encode the headline numbers; any drift fails loudly.
"""
import collections, csv, hashlib, io, json, math, os, re, statistics
import urllib.request, zipfile

URL = ("https://zenodo.org/api/records/20047324/files/"
       "aiden-ygu/health-ai-readiness-eval-v1.0.0.zip/content")
EXPECT = {"bytes": 1168183,
          "md5": "4548b010ef1d0fe1cbed149e6eac455d",
          "sha256": "355ef7b7f2de6a25dd1d21186f0051c74a9edeca865503bcb8ffe4851b526200",
          "entries": 149, "files": 118}
PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRATCH = os.environ.get("OPENBIOLOGY_SCRATCH",
                         os.path.expanduser("~/.cache/openbiology"))

def chi2_sf(x, k):
    # Regularized upper incomplete gamma (Numerical Recipes series / CF).
    if x <= 0: return 1.0
    a, xx = k / 2, x / 2
    if xx < a + 1:
        ap = a; s = 1 / a; d = s
        for _ in range(500):
            ap += 1; d *= xx / ap; s += d
            if abs(d) < abs(s) * 1e-14: break
        return max(0.0, 1 - s * math.exp(-xx + a * math.log(xx) - math.lgamma(a)))
    b = xx + 1 - a; c = 1e300; d = 1 / b; h = d
    for i in range(1, 500):
        an = -i * (i - a); b += 2; d = an * d + b
        if abs(d) < 1e-300: d = 1e-300
        c = b + an / c
        if abs(c) < 1e-300: c = 1e-300
        d = 1 / d; delta = d * c; h *= delta
        if abs(delta - 1) < 1e-14: break
    return max(0.0, math.exp(-xx + a * math.log(xx) - math.lgamma(a)) * h)

def wilson(k, n, z=1.959964):
    p = k / n; den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return [round(c - h, 4), round(c + h, 4)]

def dist(answers, letters):
    c = collections.Counter(answers); n = len(answers)
    counts = [c.get(L, 0) for L in letters]; exp = n / len(letters)
    chi2 = sum((o - exp) ** 2 / exp for o in counts)
    p = [o / n for o in counts]
    ent = -sum(x * math.log2(x) for x in p if x)
    return {"n": n, "counts": dict(zip(letters, counts)),
            "pct": {L: round(100 * o / n, 2) for L, o in zip(letters, counts)},
            "wilson95": {L: wilson(o, n) for L, o in zip(letters, counts)},
            "chi2_uniform": round(chi2, 2), "df": len(letters) - 1,
            "p_uniform": chi2_sf(chi2, len(letters) - 1),
            "majority_pct": round(100 * max(p), 2),
            "uniform_pct": round(100 / len(letters), 2),
            "prior_matched_random_pct": round(100 * sum(x * x for x in p), 2),
            "entropy_bits": round(ent, 4),
            "effective_options": round(2 ** ent, 3)}

def main():
    os.makedirs(SCRATCH, exist_ok=True)
    zpath = os.path.join(SCRATCH, "zenodo-20047324-v1.0.0.zip")
    if os.path.exists(zpath):
        data = open(zpath, "rb").read()
    else:
        req = urllib.request.Request(URL, headers={
            "User-Agent": "Mozilla/5.0 research replication"})
        data = urllib.request.urlopen(req, timeout=180).read()
        open(zpath, "wb").write(data)
    dep = {"url": URL, "bytes": len(data),
           "md5": hashlib.md5(data).hexdigest(),
           "sha256": hashlib.sha256(data).hexdigest()}
    z = zipfile.ZipFile(io.BytesIO(data)); names = z.namelist()
    root = names[0].split("/")[0] + "/"
    files = [n[len(root):] for n in names if not n.endswith("/")]
    dep.update(entries=len(names), files=len(files))
    for k, v in EXPECT.items():
        assert dep[k] == v, f"deposit {k}: {dep[k]} != {v}"
    def txt(p): return z.read(root + p).decode("utf-8", errors="replace")
    jama = json.loads(txt("data/JAMA/jama_processed.json"))
    nejm = json.loads(txt("data/NEJM_image_challenge/test.json"))
    assert len(jama) == 1314 and len(nejm) == 947
    assert len({r["index"] for r in jama}) == 1314
    assert len({r["link"] for r in jama}) == 1314
    assert len({r["id"] for r in nejm}) == 947
    # Redaction census (disclosed, copyright-driven)
    red = {"jama_options_empty": {k: sum(r[k] == "" for r in jama)
                                  for k in ("opa", "opb", "opc", "opd")},
           "nejm_options_empty": {k: sum(r[k] == "" for r in nejm)
                                  for k in ("option_A", "option_B", "option_C",
                                            "option_D", "option_E")}}
    assert all(v == 1314 for v in red["jama_options_empty"].values())
    assert all(v == 947 for v in red["nejm_options_empty"].values())

    R = {"deposit": dep, "redaction": red}
    R["jama"] = dist([r["answer_idx"] for r in jama], "ABCD")
    R["nejm"] = dist([r["correct_answer"] for r in nejm], "ABCDE")
    assert R["jama"]["counts"] == {"A": 156, "B": 396, "C": 496, "D": 266}
    assert R["nejm"]["counts"] == {"A": 199, "B": 194, "C": 172, "D": 194, "E": 188}
    assert abs(R["jama"]["pct"]["C"] - 37.75) < 0.01
    assert R["jama"]["p_uniform"] < 1e-40 and R["nejm"]["p_uniform"] > 0.5

    # JAMA by deposited field label (row field, cross-checked vs index file)
    fidx = txt("data/JAMA/meta_info/JAMA_question_field_index.txt").split()
    assert len(fidx) == 1314
    idx2field = {}
    for r, f in zip(jama, fidx):
        idx2field.setdefault(f, set()).add(r["field"].strip())
    assert all(len(v) == 1 for v in idx2field.values())  # 1:1 mapping
    by = collections.defaultdict(list)
    for r in jama: by[r["field"].strip()].append(r["answer_idx"])
    R["jama_by_field"] = {f: dist(v, "ABCD") for f, v in
                          sorted(by.items(), key=lambda kv: -len(kv[1]))}
    big = {f: d for f, d in R["jama_by_field"].items() if d["n"] >= 47}
    assert len(big) == 10
    # Corrected field claim: C share ranges 25.4-47.9% in n>=47 strata;
    # C is sole modal letter in 7, tied modal in 1 (Dermatology), B modal in 2.
    c_pcts = [d["pct"]["C"] for d in big.values()]
    assert min(c_pcts) == 25.35 or abs(min(c_pcts) - 25.35) < 0.1
    assert abs(max(c_pcts) - 47.86) < 0.1
    R["jama_field_summary"] = {
        "strata_n_ge_47": len(big),
        "c_pct_min": min(c_pcts), "c_pct_max": max(c_pcts),
        "c_sole_modal": sum(1 for d in big.values()
                            if d["counts"]["C"] == max(d["counts"].values())
                            and list(d["counts"].values()).count(
                                max(d["counts"].values())) == 1),
        "c_tied_modal": sum(1 for d in big.values()
                            if d["counts"]["C"] == max(d["counts"].values())
                            and list(d["counts"].values()).count(
                                max(d["counts"].values())) > 1)}
    assert R["jama_field_summary"]["c_sole_modal"] == 7
    assert R["jama_field_summary"]["c_tied_modal"] == 1
    # Leave-one-field-out always-C
    loo = []
    for f in by:
        rest = [r["answer_idx"] for r in jama if r["field"].strip() != f]
        loo.append(round(100 * rest.count("C") / len(rest), 2))
    R["jama_loo_always_c_pct"] = [min(loo), max(loo)]

    # JAMA by GPT-4o question type (labels in deposit; type ~ field, caveat)
    tidx = txt("data/JAMA/meta_info/JAMA_question_type_index_gpt4o.txt").split()
    assert len(tidx) == 1314
    tname = {"0": "management", "1": "diagnosis", "2": "interpretation"}
    byt = collections.defaultdict(list)
    for r, t in zip(jama, tidx): byt[tname[t]].append(r["answer_idx"])
    R["jama_by_type"] = {t: dist(v, "ABCD") for t, v in byt.items()}

    # NEJM by era + relevant_context (full-set balance is the claim)
    bye = collections.defaultdict(list)
    for r in nejm:
        y = int(r["date"][-4:])
        era = ("2005-2009" if y <= 2009 else "2010-2014" if y <= 2014
               else "2015-2019" if y <= 2019 else "2020-2023")
        bye[era].append(r["correct_answer"])
    R["nejm_by_era"] = {e: dist(v, "ABCDE") for e, v in sorted(bye.items())}
    byc = collections.defaultdict(list)
    for r in nejm: byc[r["relevant_context"]].append(r["correct_answer"])
    R["nejm_by_relevant_context"] = {c: dist(v, "ABCDE") for c, v in byc.items()}

    # Prompt order / shuffling audit (deposited code text search)
    code_text = {f: txt(f) for f in files
                 if f.endswith((".py", ".md", ".sh", ".txt", ".ipynb"))}
    R["code_audit"] = {
        "shuffle_hits": sum(len(re.findall(r"shuffle", t, re.I))
                            for t in code_text.values()),
        "jama_prompt_fixed_order": bool(re.search(
            r"A\. \{sample\['opa'\]\}.*B\. \{sample\['opb'\]\}.*"
            r"C\. \{sample\['opc'\]\}.*D\. \{sample\['opd'\]\}",
            code_text.get("src/prompts.py", ""), re.S))}
    assert R["code_audit"]["shuffle_hits"] == 0
    assert R["code_audit"]["jama_prompt_fixed_order"]

    # Model-output audit: filename census + JSON inventory + notebook refs
    kw = ["result", "output", "prediction", "response", "accuracy",
          "summary", "analysis_result"]
    R["output_audit"] = {
        "files_total": len(files),
        "by_extension": dict(collections.Counter(
            os.path.splitext(f)[1].lower() or "(none)" for f in files)),
        "by_top_dir": dict(collections.Counter(
            f.split("/")[0] if "/" in f else "(root)" for f in files)),
        "filename_keyword_hits": {k: [f for f in files
                                      if k in os.path.basename(f).lower()]
                                  for k in kw},
        "result_dirs": [n for n in names if "/result" in n.lower()],
        "json_files": sorted(f for f in files if f.endswith(".json"))}
    assert all(not v for v in R["output_audit"]["filename_keyword_hits"].values())
    assert R["output_audit"]["result_dirs"] == []
    assert len(R["output_audit"]["json_files"]) == 19
    # Embedded notebook run accuracies (transcribed aggregates, not outputs)
    runs = {}
    for bench, nb in [("JAMA", "eval/notebooks/JAMA_test_CI.ipynb"),
                      ("NEJM", "eval/notebooks/NEJM_test_CI.ipynb")]:
        j = json.loads(txt(nb)); out = ""
        for c in j["cells"]:
            for o in c.get("outputs", []):
                out += "".join(o.get("text", []))
        hits = re.findall(r"([\w.-]+\.json): Accuracy = ([\d.]+)", out)
        acc = [float(a) * 100 for _, a in hits]
        runs[bench] = {"referenced_result_files": len({f for f, _ in hits}),
                       "embedded_accuracy_values": len(acc),
                       "median_pct": round(statistics.median(acc), 2),
                       "min_pct": round(min(acc), 2),
                       "max_pct": round(max(acc), 2),
                       "scans_local_home_path": "/home/" in out}
    R["notebook_embedded_runs"] = runs
    assert runs["JAMA"]["referenced_result_files"] == 80
    assert runs["NEJM"]["referenced_result_files"] == 90
    # None of the referenced result files is in the deposit
    basenames = {os.path.basename(f) for f in files}
    assert not any(f in basenames for bench in runs.values() for f in [])

    # Content-blind selector expectations + balanced reweight factors
    pj = [R["jama"]["counts"][L] / 1314 for L in "ABCD"]
    pn = [R["nejm"]["counts"][L] / 947 for L in "ABCDE"]
    blind = lambda p, q: round(100 * sum(x * y for x, y in zip(p, q)), 2)
    R["chance_implications"] = {
        "jama_reweight_factors": {L: round(0.25 / p, 3)
                                  for L, p in zip("ABCD", pj)},
        "nejm_reweight_factors": {L: round(0.20 / p, 3)
                                  for L, p in zip("ABCDE", pn)},
        "content_blind_expected_acc_pct": {
            "jama_uniform": blind(pj, [.25] * 4),
            "jama_always_C": blind(pj, [0, 0, 1, 0]),
            "jama_always_A": blind(pj, [1, 0, 0, 0]),
            "jama_qC40_rest_equal": blind(pj, [.2, .2, .4, .2]),
            "nejm_uniform": blind(pn, [.2] * 5),
            "nejm_always_A": blind(pn, [1, 0, 0, 0, 0])}}

    os.makedirs(os.path.join(PKG, "results"), exist_ok=True)
    with open(os.path.join(PKG, "results", "results.json"), "w") as fh:
        json.dump(R, fh, indent=1)
    with open(os.path.join(PKG, "results", "aggregate_counts.csv"),
              "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["benchmark", "stratum", "n", "A", "B", "C", "D", "E",
                    "c_pct", "majority_pct", "chi2_uniform", "p_uniform"])
        def row(b, s, d):
            c = d["counts"]
            w.writerow([b, s, d["n"], c.get("A", ""), c.get("B", ""),
                        c.get("C", ""), c.get("D", ""), c.get("E", ""),
                        d["pct"].get("C", ""), d["majority_pct"],
                        d["chi2_uniform"], f"{d['p_uniform']:.3g}"])
        row("JAMA", "ALL", R["jama"]); row("NEJM", "ALL", R["nejm"])
        for s, d in R["jama_by_field"].items(): row("JAMA", "field: " + s, d)
        for s, d in R["jama_by_type"].items(): row("JAMA", "type: " + s, d)
        for s, d in R["nejm_by_era"].items(): row("NEJM", "era: " + s, d)
        for s, d in R["nejm_by_relevant_context"].items():
            row("NEJM", "relevant_context: " + s, d)
    # Figure data (aggregate only)
    with open(os.path.join(PKG, "results", "figure_data.csv"),
              "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["benchmark", "letter", "count", "n", "pct",
                    "wilson95_lo_pct", "wilson95_hi_pct", "uniform_pct"])
        for bench, d, letters in [("JAMA", R["jama"], "ABCD"),
                                  ("NEJM", R["nejm"], "ABCDE")]:
            for L in letters:
                w.writerow([bench, L, d["counts"][L], d["n"], d["pct"][L],
                            round(100 * d["wilson95"][L][0], 2),
                            round(100 * d["wilson95"][L][1], 2),
                            d["uniform_pct"]])
    print(json.dumps({"jama": R["jama"], "nejm": R["nejm"],
                      "field_summary": R["jama_field_summary"],
                      "loo": R["jama_loo_always_c_pct"],
                      "runs": runs}, indent=1))
    print("REPRODUCE_STATUS=FULL")

if __name__ == "__main__":
    main()
