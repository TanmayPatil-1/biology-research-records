"""Read only the requested numeric fields in six digest-locked public NHANES XPTs."""

from __future__ import annotations

import csv
from hashlib import sha256
from math import ldexp
from pathlib import Path
import struct

HERE = Path(__file__).resolve().parent


def require(test, message):
    if not test:
        raise ValueError(message)


def numeric(field):
    """Decode an eight-byte IBM hexadecimal number, a SAS missing value or zero."""
    mantissa = int.from_bytes(field[1:], "big")
    if not mantissa:
        if field[0] in b".ABCDEFGHIJKLMNOPQRSTUVWXYZ_":
            return None
        require(field == bytes(8), "Unexpected zero encoding")
        return 0.0
    exp2 = 4 * ((field[0] & 127) - 64) - 56
    return ldexp(-mantissa if field[0] & 128 else mantissa, exp2)


def read(source, fields):
    """Narrow XPORT v5 reader. Ignore unrelated fields, including character fields."""
    require(
        source[560:588].startswith(b"HEADER RECORD*******NAMESTR"), "Expected NAMESTR"
    )
    require(int(source[315:318]) == 140, "Unexpected descriptor length")
    n = int(source[614:618])
    fields = set(fields) | {"SEQN"}
    offsets = {}
    row_width = 0
    for i in range(n):
        d = source[640 + i * 140 : 780 + i * 140]
        kind, _, width, seq = struct.unpack(">4H", d[:8])
        name = d[8:16].decode("ascii").strip()
        start = int.from_bytes(d[84:88], "big")
        require(seq == i + 1 and start == row_width, "Unexpected descriptor offset")
        row_width += width
        if name in fields:
            require(
                kind == 1 and width == 8 and name not in offsets, "Nonstandard field"
            )
            offsets[name] = start
    require(fields == set(offsets), "Missing variables")
    block = (640 + n * 140 + 79) // 80 * 80
    require(source[block:].startswith(b"HEADER RECORD*******OBS "), "Expected OBS")
    data = source[block + 80 :]
    nrows, pad = divmod(len(data), row_width)
    require(
        row_width > 80 and pad < 80 and data[nrows * row_width :].strip(b" ") == b"",
        "Unexpected padding",
    )
    for pos in range(0, nrows * row_width, row_width):
        yield {
            key: numeric(data[pos + off : pos + off + 8])
            for key, off in offsets.items()
        }


def records(folder, name, fields):
    with (HERE / "sources.csv").open(newline="") as stream:
        receipt = next(r for r in csv.DictReader(stream) if r["file"] == name)
    buf = (Path(folder) / name).read_bytes()
    require(
        sha256(buf).hexdigest() == receipt["sha256"], "Input digest changed for " + name
    )
    result = {}
    for row in read(buf, fields):
        key = row.pop("SEQN")
        require(key and key not in result, "Missing or duplicate participant key")
        result[key] = row
    require(len(result) == int(receipt["records"]), "Unexpected source row count")
    return result
