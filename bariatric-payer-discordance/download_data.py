"""Download NHANES public-use XPT files from CDC/NCHS into a scratch dir.

Usage: python3 download_data.py <scratch_dir>
Primary cycle: Aug 2021-Aug 2023 (suffix _L).
Pooled sensitivity cycle: 2017-Mar 2020 pre-pandemic (prefix P_).
Raw participant-level data are NOT redistributed in this package.
"""
import hashlib, json, os, sys, urllib.request

FILES = (
    [("2021", f + "_L") for f in
     "DEMO BMX DIQ BPQ GHB BPXO TCHOL HDL HIQ SLQ MCQ LUX".split()]
    + [("2017", "P_" + f) for f in
       "DEMO BMX DIQ BPQ GHB BPXO TCHOL HDL HIQ SLQ MCQ LUX".split()]
)


def main():
    scratch = sys.argv[1]
    os.makedirs(scratch, exist_ok=True)
    manifest = {}
    for year, name in FILES:
        url = (f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}"
               f"/DataFiles/{name}.xpt")
        path = os.path.join(scratch, name + ".xpt")
        if not (os.path.exists(path) and os.path.getsize(path) > 10000):
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = urllib.request.urlopen(req, timeout=120).read()
            if len(data) < 10000 or not data.startswith(b"HEADER RECORD"):
                raise RuntimeError(f"download failed or truncated: {url} ({len(data)} bytes)")
            with open(path, "wb") as fh:
                fh.write(data)
        blob = open(path, "rb").read()
        manifest[name] = {"url": url, "bytes": len(blob),
                          "sha256": hashlib.sha256(blob).hexdigest()}
        print(name, len(blob))
    with open(os.path.join(scratch, "download_manifest.json"), "w") as fh:
        json.dump(manifest, fh, indent=1)


if __name__ == "__main__":
    main()
