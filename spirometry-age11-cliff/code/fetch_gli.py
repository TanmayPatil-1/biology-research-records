#!/usr/bin/env python3
"""Fetch the GLI Global (2022) spline lookup tables automatically.

PRELIMINARY package - see ../README.md.

Why this exists: script 01 needs the GLI Global M/S spline knots
(Bowerman et al. 2023, doi:10.1164/rccm.202205-0963OC) as
gli_global_lookuptables.xlsx in scratch outside this package tree.
That workbook is NOT redistributed in
this package (GLI lookup material stays under its own terms). Instead of
making every reproducer hunt it down by hand, this script downloads the
open-source rspiro R package (Theodore Lytras; GPL >= 2; CRAN), which
implements the same GLI global equations from the GLI lookup tables,
extracts its GLIgl_lookup table at runtime, and writes the workbook
layout script 01 expects into that scratch directory. Nothing GLI/rspiro
is vendored, copied into this repository, or relicensed here: the tables
land only in the reproducer's own scratch directory, obtained directly
from CRAN under rspiro's GPL (>= 2) / the GLI terms, exactly as a manual
download would. The LMS coefficients script 01 applies to these knots
are the published Bowerman et al. 2023 equations (also printed in
rspiro's getLMS_GLIgl.R); script 01 linearly interpolates the knots on
the 0.25-year grid, as before.

Pinning / verification: rspiro 0.5 source tarball from CRAN, SHA-256
checked before anything is extracted; the extracted table is validated
(2,214 rows = 2 sexes x 3 parameters x 369 age knots, ages 3.00-95.00 in
0.25-year steps, all values finite) before the workbook is written. If
the download, checksum, or validation fails, this script exits non-zero
and reproduce.sh falls back to the documented manual route
(GLI_WORKBOOK=/path/to/gli_global_lookuptables.xlsx) or, without it, the
degraded core-only run (GLI_REQUIRED=1 hard-fails instead).

The .rda reader below is a small original pure-Python parser for the
subset of R's serialization format (RDX2/XDR) present in rspiro's
sysdata.rda; it exists so reproduction needs no R installation and no
extra Python dependency. It was validated cell-for-cell against the
rdata package's reading of the same file (max abs difference 0).

Usage: python3 code/fetch_gli.py [--data-dir DIR] [--force]  (DIR =
scratch outside the package; default $OPENBIOLOGY_SCRATCH or temp dir)
Existing non-empty workbook is kept unless --force.
Requires openpyxl (in requirements.txt) to write the .xlsx.
"""
import argparse
import bz2
import hashlib
import io
import math
import os
import tempfile
import struct
import sys
import tarfile
import urllib.request

RSPIRO_URL = "https://cran.r-project.org/src/contrib/rspiro_0.5.tar.gz"
RSPIRO_SHA256 = "7ceea7912c80940c00d1fae21292d2213a0e0303076690841745eed75e7e8b6f"
SHEETS = {(1, "FEV1"): "Male FEV1", (1, "FVC"): "Male FVC",
          (1, "FEV1FVC"): "Male FEV1 FVC", (2, "FEV1"): "Female FEV1",
          (2, "FVC"): "Female FVC", (2, "FEV1FVC"): "Female FEV1 FVC"}


# --- minimal RDX2/XDR (.rda) reader: only the SEXP types in sysdata.rda ---
class _Rda:
    def __init__(self, data):
        self.d, self.i, self.refs = data, 0, []

    def _int(self):
        v = struct.unpack_from(">i", self.d, self.i)[0]
        self.i += 4
        return v

    def sexp(self):
        flags = self._int()
        typ, has_attr, has_tag = flags & 0xFF, flags & 0x200, flags & 0x400
        if typ in (0, 248, 249, 250, 251, 252, 253, 254):  # nil / env specials
            return None
        if typ == 255:  # back-reference to an earlier symbol
            return self.refs[(flags >> 8) - 1]
        if typ in (2, 6):  # pairlist / language: attr?, tag?, car, cdr
            attr = self.sexp() if has_attr else None
            tag = self.sexp() if has_tag else None
            car, cdr = self.sexp(), self.sexp()
            return ("PAIR", tag, car, cdr, attr)
        if typ == 1:  # symbol
            v = ("SYM", self.sexp())
            self.refs.append(v)
            return v
        if typ == 9:  # character string
            n = self._int()
            if n < 0:
                return None
            s = self.d[self.i:self.i + n]
            self.i += n
            return s.decode("utf-8", "replace")
        if typ in (10, 13, 14, 16, 19, 20, 24):  # logical/int/real/str/vec/expr/raw
            n = self._int()
            if typ in (10, 13):
                vals = [self._int() for _ in range(n)]
            elif typ == 14:
                vals = list(struct.unpack_from(f">{n}d", self.d, self.i))
                self.i += 8 * n
            elif typ == 24:
                vals = self.d[self.i:self.i + n]
                self.i += n
            else:
                vals = [self.sexp() for _ in range(n)]
            attr = self.sexp() if has_attr else None
            return ("VEC", typ, vals, attr)
        raise ValueError(f"unsupported SEXP type {typ} in .rda at byte {self.i}")


def _attrs(attr):
    out, node = {}, attr
    while isinstance(node, tuple) and node[0] == "PAIR":
        tag = node[1][1] if isinstance(node[1], tuple) else node[1]
        out[tag], node = node[2], node[3]
    return out


def gli_lookup_from_rda(raw):
    """Return {(sex, param): [(age, Mspline, Sspline), ...]} from sysdata.rda."""
    data = bz2.decompress(raw) if raw[:2] == b"BZ" else raw
    if data[:5] != b"RDX2\n" or data[5:7] != b"X\n":
        raise ValueError("sysdata.rda is not RDX2/XDR as expected")
    r = _Rda(data)
    r.i = 7
    r._int(); r._int(); r._int()  # format / R / min-R versions
    sys.setrecursionlimit(10000)
    top = r.sexp()
    if r.i != len(data):
        raise ValueError(f".rda parse consumed {r.i} of {len(data)} bytes")
    objs, node = {}, top
    while isinstance(node, tuple) and node[0] == "PAIR":
        objs[node[1][1]], node = node[2], node[3]
    g = objs["GLIgl_lookup"]  # data.frame: VECSXP + names attribute
    names = _attrs(g[3])["names"][2]
    cols = {name: col[2] for name, col in zip(names, g[2])}
    n = len(cols["agebound"])
    if n != 2214 or any(len(cols[c]) != n for c in cols):
        raise ValueError(f"GLIgl_lookup has {n} rows, expected 2214")
    table = {}
    for age, ms, ss, sex, param in zip(cols["agebound"], cols["Mspline"],
                                       cols["Sspline"], cols["gender"], cols["f"]):
        if not all(math.isfinite(v) for v in (age, ms, ss)):
            raise ValueError("non-finite value in GLIgl_lookup")
        table.setdefault((int(sex), param), []).append((age, ms, ss))
    if set(table) != set(SHEETS):
        raise ValueError(f"unexpected sex/parameter combos: {sorted(table)}")
    for key, rows in table.items():
        rows.sort()
        ages = [a for a, _, _ in rows]
        if len(rows) != 369 or ages[0] != 3.0 or ages[-1] != 95.0 or \
                any(abs((b - a) - 0.25) > 1e-9 for a, b in zip(ages, ages[1:])):
            raise ValueError(f"{key}: expected 369 knots, ages 3.00-95.00 step 0.25")
    return table


def main():
    repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap = argparse.ArgumentParser(description=__doc__)
    # Default: scratch outside this package tree (never ../data/).
    ap.add_argument("--data-dir", default=(os.environ.get("OPENBIOLOGY_SCRATCH")
        or os.environ.get("RECORD_SCRATCH") or os.environ.get("NHANES_DATA_DIR")
        or os.path.join(tempfile.gettempdir(), "spirometry-age11-cliff-scratch")),
        help="scratch directory for raw downloads, outside the package "
             "(default: $OPENBIOLOGY_SCRATCH or a temp-dir folder)")
    ap.add_argument("--force", action="store_true",
                    help="re-fetch even if the workbook already exists")
    args = ap.parse_args()
    os.makedirs(args.data_dir, exist_ok=True)
    out = os.path.join(args.data_dir, "gli_global_lookuptables.xlsx")
    if os.path.exists(out) and os.path.getsize(out) > 0 and not args.force:
        print(f"skip (exists) {out}")
        return
    print(f"download {RSPIRO_URL} (rspiro 0.5, GPL >= 2; GLI global tables "
          "fetched at runtime into scratch, not redistributed here)")
    req = urllib.request.Request(RSPIRO_URL, headers={"User-Agent": "Mozilla/5.0"})
    blob = urllib.request.urlopen(req, timeout=90).read()
    digest = hashlib.sha256(blob).hexdigest()
    if digest != RSPIRO_SHA256:
        raise SystemExit(f"SHA-256 mismatch for rspiro tarball:\n"
                         f"  got      {digest}\n  expected {RSPIRO_SHA256}\n"
                         "Refusing to extract. Use the manual GLI_WORKBOOK "
                         "route (see README) or update the pin deliberately.")
    print(f"  {len(blob)} bytes, sha256 verified {digest[:16]}...")
    with tarfile.open(fileobj=io.BytesIO(blob), mode="r:gz") as tf:
        member = tf.extractfile("rspiro/R/sysdata.rda")
        if member is None:
            raise SystemExit("rspiro/R/sysdata.rda not found in tarball")
        table = gli_lookup_from_rda(member.read())
    from openpyxl import Workbook
    wb = Workbook()
    wb.remove(wb.active)
    for key in [(1, "FEV1"), (1, "FVC"), (1, "FEV1FVC"),
                (2, "FEV1"), (2, "FVC"), (2, "FEV1FVC")]:
        ws = wb.create_sheet(SHEETS[key])
        ws.append(["age", "Mspline", "Sspline"])
        for age, ms, ss in table[key]:
            ws.append([age, ms, ss])
    wb.save(out)
    print(f"wrote {out} (6 sheets x 369 knots, ages 3-95; source: rspiro "
          "0.5 GLIgl_lookup, Bowerman et al. 2023 GLI global)")


if __name__ == "__main__":
    main()
