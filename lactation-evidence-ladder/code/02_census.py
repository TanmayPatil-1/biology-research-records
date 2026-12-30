#!/usr/bin/env python3
"""One-command census reproduction (stdlib only).
Input, in order: $OPENBIOLOGY_LABELS_RX (labels_rx.jsonl.gz), else
$OPENBIOLOGY_SCRATCH/labels_rx.jsonl.gz (default scratch: ./scratch outside
results/), else download the 14 openFDA bulk partitions to scratch, stream-
extract harmonized Rx labels, delete partitions. Raw label text is never
written into the package. Asserts headline counts vs results/census_summary.json;
snapshot drift (live bulk moved since 2026-12-29) is reported and exits 2,
not silently absorbed. Exit 0 = headlines reproduced exactly."""
import collections, gzip, json, os, re, sys, urllib.request, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from classifier import classify, lactation_segment, is_repackager, norm_key
PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRATCH = os.environ.get("OPENBIOLOGY_SCRATCH", os.path.join(PKG, "scratch"))
RUNGS = ["R1_no_milk_data","R2_milk_no_infant_data","R3_milk+infant_info",
         "R4_milk_infant_unspecified","R5_residual_no_milk_statement"]

def iter_records(zpath):
    z = zipfile.ZipFile(zpath); dec = json.JSONDecoder(); buf = ""; started = False
    with z.open(z.namelist()[0]) as f:
        while True:
            chunk = f.read(1 << 20).decode("utf-8", "replace")
            if not chunk: break
            buf += chunk
            if not started:
                i = buf.find('"results"')
                if i < 0: buf = buf[-100:]; continue
                j = buf.find("[", i)
                if j < 0: continue
                buf = buf[j+1:]; started = True
            while True:
                s = buf.lstrip(" \t\r\n,")
                if not s: buf = ""; break
                if s.startswith("]"): return
                try: obj, end = dec.raw_decode(s)
                except json.JSONDecodeError: buf = s; break
                yield obj; buf = s[end:]

def download_and_extract(outpath):
    os.makedirs(SCRATCH, exist_ok=True); n_all = n_rx = 0
    with gzip.open(outpath, "wt") as out:
        for i in range(1, 15):
            fn = f"drug-label-{i:04d}-of-0014.json.zip"
            zp = os.path.join(SCRATCH, fn)
            if not os.path.exists(zp):
                print(f"downloading {fn}", flush=True)
                urllib.request.urlretrieve(f"https://download.open.fda.gov/drug/label/{fn}", zp)
            for r in iter_records(zp):
                n_all += 1
                of = r.get("openfda", {}) or {}
                if "HUMAN PRESCRIPTION DRUG" not in (of.get("product_type") or []): continue
                n_rx += 1
                out.write(json.dumps({
                    "id": r.get("id"), "set_id": r.get("set_id"),
                    "effective_time": r.get("effective_time"),
                    "generic_name": of.get("generic_name") or [],
                    "substance_name": of.get("substance_name") or [],
                    "brand_name": of.get("brand_name") or [],
                    "manufacturer_name": of.get("manufacturer_name") or [],
                    "route": of.get("route") or [],
                    "application_number": of.get("application_number") or [],
                    "uisp": " ".join(r.get("use_in_specific_populations") or [])}) + "\n")
            os.remove(zp)
    print(f"bulk labels={n_all} rx={n_rx}")

def shares(rs, label):
    c = collections.Counter(r["rung"] for r in rs); n = len(rs)
    return {"label": label, "n": n, "rungs": {k: {"n": c.get(k,0),
            "pct": round(100*c.get(k,0)/n,2) if n else None} for k in RUNGS}}

def dedupe(rs, keyfn, label):
    groups = collections.defaultdict(list)
    for r in rs:
        k = keyfn(r)
        if k: groups[k].append(r)
    rep, modal, any_r1, disc, both, tie_disc = [], [], 0, 0, 0, 0
    for g in groups.values():
        mx = max((x["effective_time"] or "0") for x in g)
        latest = sorted([x for x in g if (x["effective_time"] or "0") == mx],
                        key=lambda x: x["id"] or "")
        rep.append(latest[0]["rung"])
        modal.append(collections.Counter(x["rung"] for x in latest).most_common(1)[0][0])
        tie_disc += len({x["rung"] for x in latest}) > 1
        rungs = {x["rung"] for x in g}
        any_r1 += "R1_no_milk_data" in rungs; disc += len(rungs) > 1
        both += "R1_no_milk_data" in rungs and any(x["flags"]["milk_data"] for x in g)
    def dist(vals):
        c = collections.Counter(vals); n = len(vals)
        return {k: {"n": c.get(k,0), "pct": round(100*c.get(k,0)/n,2)} for k in RUNGS}
    sizes = sorted(len(g) for g in groups.values())
    return {"label": label, "n_keys": len(groups),
            "labels_per_key_median": sizes[len(sizes)//2], "labels_per_key_max": sizes[-1],
            "keys_with_1_label": sum(s == 1 for s in sizes),
            "representative_rung_dist": dist(rep), "modal_latest_rung_dist": dist(modal),
            "rep_vs_modal_disagree_keys": sum(a != b for a, b in zip(rep, modal)),
            "latest_tie_discordant_keys": tie_disc, "any_R1_keys": any_r1,
            "any_R1_pct": round(100*any_r1/len(groups),2),
            "discordant_keys_gt1_rung": disc,
            "discordant_pct": round(100*disc/len(groups),2),
            "keys_both_R1_and_milkdata_labels": both}

def main():
    src = os.environ.get("OPENBIOLOGY_LABELS_RX") or os.path.join(SCRATCH, "labels_rx.jsonl.gz")
    if not os.path.exists(src):
        download_and_extract(src)
    rows = []
    with gzip.open(src, "rt") as f:
        for line in f: rows.append(json.loads(line))
    lact = []
    for r in rows:
        if "lactation" not in r["uisp"].lower(): continue
        seg, found = lactation_segment(r["uisp"]); rung, flags = classify(seg)
        r.update(seg=seg, seg_found=found, rung=rung, flags=flags,
                 repackager=is_repackager(r["manufacturer_name"]),
                 orig_phrase=("no data" in r["uisp"].lower() and "human milk" in r["uisp"].lower()))
        lact.append(r)
    recent = [r for r in lact if (r["effective_time"] or "") >= "20240101"]
    nonrep = [r for r in lact if not r["repackager"]]
    nonrep24 = [r for r in recent if not r["repackager"]]
    single = [r for r in lact if len(set(r["substance_name"])) == 1]
    exploded = [{**r, "_sub": s.upper()} for r in lact for s in set(r["substance_name"])]
    male = [r for r in lact if re.search(r"not indicated for use in (females|women)", r["seg"].lower())]
    gen_counts = collections.Counter(norm_key(r["generic_name"]) for r in lact)
    res = {
      "counts": {"rx_labels": len(rows), "lactation_labels_bulk_substring": len(lact),
        "orig_phrase_in_lactation": sum(r["orig_phrase"] for r in lact),
        "seg82_found": sum(r["seg_found"] for r in lact),
        "repackager_proxy_labels": sum(r["repackager"] for r in lact),
        "missing_substance_labels": sum(1 for r in lact if not r["substance_name"]),
        "multi_substance_labels": sum(1 for r in lact if len(set(r["substance_name"])) > 1),
        "male_only_labels": len(male),
        "male_only_generics": len({norm_key(r["generic_name"]) for r in male})},
      "label_level": [shares(lact,"all"), shares(recent,"revised>=2024"),
                      shares(nonrep,"excl repackager proxy"), shares(nonrep24,">=2024 excl repackager")],
      "generic_dedupe": [dedupe(lact, lambda r: norm_key(r["generic_name"]), "generic all"),
        dedupe(recent, lambda r: norm_key(r["generic_name"]), "generic >=2024"),
        dedupe(nonrep, lambda r: norm_key(r["generic_name"]), "generic excl repackager")],
      "substance_set_dedupe": [dedupe(lact, lambda r: norm_key(r["substance_name"]), "substance-set all"),
        dedupe(nonrep, lambda r: norm_key(r["substance_name"]), "substance-set excl repackager"),
        dedupe(recent, lambda r: norm_key(r["substance_name"]), "substance-set >=2024")],
      "single_substance_dedupe": [dedupe(single, lambda r: norm_key(r["substance_name"]), "single-substance"),
        dedupe([r for r in single if not r["repackager"]], lambda r: norm_key(r["substance_name"]), "single excl repackager")],
      "ingredient_mention_dedupe": dedupe(exploded, lambda r: r["_sub"], "ingredient-mention"),
      "flags_label_level": {k: sum(1 for r in lact if r["flags"][k]) for k in
        ["r1_no_milk_data","milk_data","eff_nodata","infant_data","mixed_r1_and_milk"]},
      "orig_phrase_x_rung": {f"{a}|{b}": n for (a,b), n in
        sorted(collections.Counter((r["orig_phrase"], r["rung"]) for r in lact).items())},
      "male_only_rungs": dict(collections.Counter(r["rung"] for r in male)),
      "top_generics": gen_counts.most_common(10),
      "generic_label_concentration": {f"top{k}_share_pct":
        round(100*sum(n for _,n in gen_counts.most_common(k))/len(lact),2) for k in [10,50]}}
    os.makedirs(SCRATCH, exist_ok=True)
    json.dump(res, open(os.path.join(SCRATCH, "census_fresh.json"), "w"), indent=1)
    frozen = json.load(open(os.path.join(PKG, "results", "census_summary.json")))
    # headline assertions (exact counts on frozen snapshot)
    checks = [
      ("rx_labels", res["counts"]["rx_labels"], frozen["counts"]["rx_labels"]),
      ("lactation_labels", res["counts"]["lactation_labels_bulk_substring"], frozen["counts"]["lactation_labels_bulk_substring"]),
      ("label_R1_n", res["label_level"][0]["rungs"]["R1_no_milk_data"]["n"],
       frozen["label_level"][0]["rungs"]["R1_no_milk_data"]["n"]),
      ("generic_R1_n", res["generic_dedupe"][0]["representative_rung_dist"]["R1_no_milk_data"]["n"],
       frozen["generic_dedupe"][0]["representative_rung_dist"]["R1_no_milk_data"]["n"]),
      ("generic_keys", res["generic_dedupe"][0]["n_keys"], frozen["generic_dedupe"][0]["n_keys"]),
      ("substance_set_R1_n", res["substance_set_dedupe"][0]["representative_rung_dist"]["R1_no_milk_data"]["n"],
       frozen["substance_set_dedupe"][0]["representative_rung_dist"]["R1_no_milk_data"]["n"]),
      ("substance_set_keys", res["substance_set_dedupe"][0]["n_keys"], frozen["substance_set_dedupe"][0]["n_keys"]),
      ("single_R1_n", res["single_substance_dedupe"][0]["representative_rung_dist"]["R1_no_milk_data"]["n"],
       frozen["single_substance_dedupe"][0]["representative_rung_dist"]["R1_no_milk_data"]["n"]),
      ("single_keys", res["single_substance_dedupe"][0]["n_keys"], frozen["single_substance_dedupe"][0]["n_keys"])]
    drift = [(k, a, b) for k, a, b in checks if a != b]
    for k, a, b in checks: print(f"  {k}: fresh={a} frozen={b} {'OK' if a==b else 'DRIFT'}")
    if drift:
        print("REPRODUCE_STATUS=DRIFT (snapshot moved since 2026-12-29; headlines not asserted)")
        return 2
    print("REPRODUCE_STATUS=FULL headlines asserted exactly")
    return 0
if __name__ == "__main__":
    sys.exit(main())
