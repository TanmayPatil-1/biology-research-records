#!/usr/bin/env python3
"""Download open CDC/NCHS public-use files to scratch OUTSIDE the package.
No account needed. Participant-level files never enter the package tree.
Large files use parallel HTTP range chunks when the server supports them
(single-stream fallback otherwise); each file is zip-validated and hashed."""
import concurrent.futures, hashlib, os, urllib.request, zipfile
SCRATCH = os.environ.get("OPENBIOLOGY_SCRATCH")
assert SCRATCH, "OPENBIOLOGY_SCRATCH must be set (see reproduce.sh)"
DATA = os.path.join(SCRATCH, "data"); os.makedirs(DATA, exist_ok=True)
FILES = {
 "adult23csv.zip": "https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/2023/adult23csv.zip",
 "adult22csv.zip": "https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/2022/adult22csv.zip",
 "LLCP2023XPT.zip": "https://www.cdc.gov/brfss/annual_data/2023/files/LLCP2023XPT.zip",
 "LLCP2022XPT.zip": "https://www.cdc.gov/brfss/annual_data/2022/files/LLCP2022XPT.zip",
}
CHUNKS = 16
def fetch_chunk(args):
    url, start, end = args
    req = urllib.request.Request(url, headers={"Range": f"bytes={start}-{end}"})
    with urllib.request.urlopen(req) as r:
        if r.status != 206: raise IOError(f"range not honored: {r.status}")
        return start, r.read()
def fetch(item):
    name, url = item; dest = os.path.join(DATA, name)
    if not (os.path.exists(dest) and zipfile.is_zipfile(dest)):
        tmp = dest + ".part"
        try:
            req = urllib.request.Request(url, method="HEAD")
            with urllib.request.urlopen(req) as r:
                size = int(r.headers["Content-Length"])
                ranges = "bytes" in (r.headers.get("Accept-Ranges") or "")
            if not ranges or size < 8_000_000: raise IOError("no ranges / small file")
            bounds = [(url, i*size//CHUNKS, (i+1)*size//CHUNKS - 1) for i in range(CHUNKS)]
            bounds[-1] = (url, bounds[-1][1], size - 1)
            with open(tmp, "wb") as f: f.truncate(size)
            with concurrent.futures.ThreadPoolExecutor(max_workers=CHUNKS) as ex:
                for start, blob in ex.map(fetch_chunk, bounds):
                    with open(tmp, "r+b") as f: f.seek(start); f.write(blob)
            if os.path.getsize(tmp) != size: raise IOError("size mismatch")
        except Exception:
            urllib.request.urlretrieve(url, tmp)  # single-stream fallback
        if not zipfile.is_zipfile(tmp):
            os.remove(tmp); raise SystemExit(f"ERROR: {name} download is not a valid zip")
        os.replace(tmp, dest)
    h = hashlib.sha256()
    with open(dest, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""): h.update(b)
    return f"{name}: {os.path.getsize(dest)} bytes sha256={h.hexdigest()}"
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
    for line in ex.map(fetch, FILES.items()): print(line, flush=True)
print("downloads OK (scratch only):", DATA)
