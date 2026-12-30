#!/usr/bin/env python3
"""Download BRFSS 2023 + 2020 public-use data from CDC into scratch.

Usage: python3 download_data.py <scratch_dir>
Raw participant-level data are NOT redistributed in this package.
Falls items are rotating-core: present in 2023 and 2020, absent from
the 2021, 2022, 2024 and 2025 public files (header-checked 2026-12-30).
Parallel range requests with single-stream fallback. Do not set a
browser-like User-Agent: CDC returned 403 for those on 2026-12-30.
"""
import hashlib, json, os, sys, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor

FILES = [(2023, "https://www.cdc.gov/brfss/annual_data/2023/files/LLCP2023XPT.zip"),
         (2020, "https://www.cdc.gov/brfss/annual_data/2020/files/LLCP2020XPT.zip")]

def _request(url, headers=None):
    return urllib.request.urlopen(urllib.request.Request(url, headers=headers or {}), timeout=300)

def _probe(url):
    with _request(url, {"Range": "bytes=0-0"}) as resp:
        if resp.status == 206:
            total = (resp.headers.get("Content-Range") or "").rsplit("/", 1)[-1]
            resp.read()
            return (int(total) if total.isdigit() else None), True, None
        blob = resp.read()
        return len(blob), False, blob

def _fetch_range(args):
    url, start, end = args
    with _request(url, {"Range": f"bytes={start}-{end}"}) as resp:
        if resp.status != 206:
            raise RuntimeError(f"range request not honoured (HTTP {resp.status})")
        data = resp.read()
    if len(data) != end - start + 1:
        raise RuntimeError(f"range {start}-{end}: got {len(data)} bytes")
    return start, data

def download(url, dest):
    workers = int(os.environ.get("FALLS_DOWNLOAD_WORKERS", "8"))
    total, ranges_ok, blob = _probe(url)
    if blob is None and total and ranges_ok and workers > 1:
        chunk = (total + workers - 1) // workers
        spans = [(url, i * chunk, min(total, (i + 1) * chunk) - 1)
                 for i in range(workers) if i * chunk < total]
        print(f"downloading {url} ({total} bytes, {len(spans)} range requests)")
        with ThreadPoolExecutor(max_workers=len(spans)) as pool:
            parts = dict(pool.map(_fetch_range, spans))
        blob = b"".join(parts[s] for s in sorted(parts))
        if len(blob) != total:
            raise RuntimeError(f"assembled {len(blob)} bytes, expected {total}")
    elif blob is None:
        print(f"downloading {url} (single stream)")
        with _request(url) as resp:
            blob = resp.read()
    with open(dest, "wb") as fh:
        fh.write(blob)
    return blob

def main():
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr); return 2
    scratch = sys.argv[1]
    os.makedirs(scratch, exist_ok=True)
    manifest = []
    for year, url in FILES:
        zip_name, xpt_name = f"LLCP{year}XPT.zip", f"LLCP{year}.XPT"
        zip_path = os.path.join(scratch, zip_name)
        xpt_path = os.path.join(scratch, xpt_name)
        if os.path.exists(zip_path) and zipfile.is_zipfile(zip_path):
            print(f"reusing existing {zip_path}")
            blob = open(zip_path, "rb").read()
        else:
            blob = download(url, zip_path)
        with zipfile.ZipFile(zip_path) as zf:
            match = [n for n in zf.namelist() if n.strip().upper() == xpt_name]
            if not match:
                raise RuntimeError(f"{xpt_name} not in zip; contents: {zf.namelist()}")
            with zf.open(match[0]) as src, open(xpt_path, "wb") as out:
                while True:
                    block = src.read(1024 * 1024)
                    if not block:
                        break
                    out.write(block)
        entry = dict(year=year, source_url=url, zip_file=zip_name,
                     zip_bytes=len(blob), zip_sha256=hashlib.sha256(blob).hexdigest(),
                     xpt_file=xpt_name, xpt_bytes=os.path.getsize(xpt_path))
        manifest.append(entry)
        print(f"{zip_name}: {entry['zip_bytes']} bytes sha256={entry['zip_sha256']}")
    with open(os.path.join(scratch, "download_manifest.json"), "w") as fh:
        json.dump(manifest, fh, indent=1)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
