#!/usr/bin/env python3
"""Download the three public figshare metadata workbooks to scratch.

Raw workbooks are NEVER written into this package tree. Destination is
$OPENBIOLOGY_SCRATCH (set by reproduce.sh; must be outside the package).
Each file is verified against the figshare API md5 recorded below; a
mismatch aborts. No waveforms (ECGData*.zip) are downloaded.
"""
import hashlib
import os
import pathlib
import sys
import urllib.request

FILES = {
    # name: (figshare file id, md5 from api.figshare.com/v2/articles/<id>, bytes)
    "Diagnostics.xlsx": (15653771, "f9795256cd8590f8b22f2f8f6762d89e", 975796),
    "AttributesDictionary.xlsx": (15653762, "7c12a7053721aadb292d2d56e9d7d372", 9960),
    "ConditionNames.xlsx": (15651293, "a37bbf63b9a179a89866f1879c6f824b", 9906),
}
PKG = pathlib.Path(__file__).resolve().parents[1]


def md5_of(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    scratch = os.environ.get("OPENBIOLOGY_SCRATCH")
    if not scratch:
        sys.exit("OPENBIOLOGY_SCRATCH is not set; run via reproduce.sh, or set it "
                 "to a directory OUTSIDE this package.")
    dest = pathlib.Path(scratch).expanduser().resolve()
    if dest == PKG or PKG in dest.parents:
        sys.exit(f"OPENBIOLOGY_SCRATCH must be outside this package: {dest}")
    dest.mkdir(parents=True, exist_ok=True)
    for name, (fid, want_md5, want_size) in FILES.items():
        path = dest / name
        if path.exists() and md5_of(path) == want_md5:
            print(f"present, md5 ok: {name}")
            continue
        url = f"https://ndownloader.figshare.com/files/{fid}"
        print(f"downloading {name} from {url}")
        tmp = dest / (name + ".part")
        urllib.request.urlretrieve(url, tmp)
        got = md5_of(tmp)
        if got != want_md5 or tmp.stat().st_size != want_size:
            tmp.unlink(missing_ok=True)
            sys.exit(f"hash/size mismatch for {name}: md5 {got} (want {want_md5})")
        tmp.replace(path)
        print(f"verified md5 {got}: {name}")
    print(f"scratch: {dest}")


if __name__ == "__main__":
    main()
