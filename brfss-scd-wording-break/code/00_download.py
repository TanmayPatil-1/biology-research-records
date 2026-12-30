#!/usr/bin/env python3
"""Download the 22 BRFSS source files listed in results/provenance.json
into $BRFSS_SCRATCH using parallel HTTP range chunks (the version-file
mirror is slow single-stream), verifying SHA-256 for every file."""
import concurrent.futures, hashlib, json, os, shutil, subprocess, sys, urllib.request

SCR = os.environ["BRFSS_SCRATCH"]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
prov = json.load(open(os.path.join(ROOT, "results", "provenance.json")))
CH = 16 * 1024 * 1024


def fetch_chunk(job):
    name, url, s, e, part = job
    for _ in range(4):
        if shutil.which("curl"):
            subprocess.run(["curl", "-sL", "-r", f"{s}-{e}", "-o", part + ".tmp", url],
                           capture_output=True)
        else:
            req = urllib.request.Request(
                url, headers={"User-Agent": "Mozilla/5.0", "Range": f"bytes={s}-{e}"})
            try:
                with urllib.request.urlopen(req, timeout=900) as r, open(part + ".tmp", "wb") as f:
                    f.write(r.read())
            except Exception:
                continue
        if os.path.exists(part + ".tmp") and os.path.getsize(part + ".tmp") == e - s + 1:
            os.rename(part + ".tmp", part)
            return name
    return name + " FAIL"


jobs = []
for name, meta in prov.items():
    for i, s in enumerate(range(0, meta["bytes"], CH)):
        e = min(s + CH, meta["bytes"]) - 1
        jobs.append((name, meta["url"], s, e, os.path.join(SCR, f"{name}.chunk{i}")))
print(f"downloading {len(prov)} files in {len(jobs)} range chunks", flush=True)
fails = []
with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
    for i, r in enumerate(ex.map(fetch_chunk, jobs), 1):
        if r.endswith("FAIL"):
            fails.append(r)
        if i % 20 == 0:
            print(f"{i}/{len(jobs)} chunks", flush=True)
if fails:
    print("download failures:", fails, file=sys.stderr)
    sys.exit(1)
for name, meta in prov.items():
    dest = os.path.join(SCR, name)
    n = (meta["bytes"] + CH - 1) // CH
    h = hashlib.sha256()
    with open(dest, "wb") as out:
        for i in range(n):
            data = open(os.path.join(SCR, f"{name}.chunk{i}"), "rb").read()
            out.write(data)
            h.update(data)
    if h.hexdigest() != meta["sha256"]:
        print(f"SHA256 MISMATCH {name}", file=sys.stderr)
        sys.exit(1)
    for i in range(n):
        os.remove(os.path.join(SCR, f"{name}.chunk{i}"))
    print(name, "sha256 verified", flush=True)
print(f"sha256 verified for {len(prov)} files")
