#!/usr/bin/env python3
"""Fetch DailyMed vaccine SPL frame + frame-audit queries + SPL XML.
Stdlib only, no key. 429 = hard stop. Raw XML -> ../scratch/ (never staged).
Definitions frozen in ../PRESTATE.md before fetching.
"""
import json, os, sys, time, urllib.request, urllib.error

BASE = "https://dailymed.nlm.nih.gov/dailymed/services/v2"
HERE = os.path.dirname(os.path.abspath(__file__))
SCRATCH = os.path.join(HERE, "..", "scratch")
os.makedirs(os.path.join(SCRATCH, "xml"), exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (research census; contact via repo)"}

def get(url, binary=False):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
    except urllib.error.HTTPError as e:
        if e.code == 429:
            print("429 HARD STOP", url); sys.exit(2)
        raise
    time.sleep(0.25)
    return data if binary else json.loads(data)

def fetch_query(name):
    url = f"{BASE}/spls.json?drug_name={name}&pagesize=100"
    out, page = [], 1
    while True:
        d = get(url if page == 1 else f"{url}&page={page}")
        out += d["data"]
        meta = d["metadata"]
        print(name, "page", page, "total", meta["total_elements"])
        if page >= meta["total_pages"]:
            return out, meta
        page += 1

def main():
    frames = {}
    for q in ["vaccine", "toxoid", "immunization"]:
        data, meta = fetch_query(q)
        frames[q] = {"data": data, "db_published_date": meta.get("db_published_date"),
                     "total_elements": meta["total_elements"]}
    with open(os.path.join(SCRATCH, "frames.json"), "w") as f:
        json.dump(frames, f, indent=1)
    setids = sorted({d["setid"] for fr in frames.values() for d in fr["data"]})
    print("unique setids", len(setids))
    for i, sid in enumerate(setids):
        path = os.path.join(SCRATCH, "xml", sid + ".xml")
        if os.path.exists(path) and os.path.getsize(path) > 1000:
            continue
        data = get(f"{BASE}/spls/{sid}.xml", binary=True)
        with open(path, "wb") as f:
            f.write(data)
        if i % 20 == 0:
            print("xml", i, "/", len(setids))
    print("done")

if __name__ == "__main__":
    main()
