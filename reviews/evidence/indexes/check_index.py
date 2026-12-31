"""Offline, read-only checks for RECORDS in a local WFDB header tree.

Require a top-level RECORDS and ordinary .hea files. Expand referenced child
indexes as wfdb.list_records does. A listed subset is legitimate. Never read
a signal, infer identity from a basename, or change any listed path on disk.
"""

import argparse
from collections import Counter
from pathlib import Path, PurePosixPath


def inspect(rows, headers):
    """Count line-level findings among expanded, non-folder RECORDS names."""
    counts = Counter()
    names = set()
    for name in rows:
        counts["rows"] += 1
        if not name:
            counts["empty"] += 1
            continue
        if name in names:
            counts["repeats"] += 1
        names.add(name)
    for name in names:
        parts = name.split("/")
        if any(part in ("", "..") for part in parts) or parts[-1] == ".":
            counts["unhandled"] += 1
            continue
        key = str(PurePosixPath(name))
        if key != name:
            counts["dot_names"] += 1
        if key + ".hea" not in headers:
            counts["no_header"] += 1
    counts["distinct"] = len(names)
    return counts


def local(directory):
    """Only open RECORDS files reached by relative folder references."""
    base = Path(directory)
    if not base.is_dir() or not (base / "RECORDS").is_file():
        raise ValueError("Expected a WFDB directory with a root RECORDS file")
    headers = {
        p.relative_to(base).as_posix() for p in base.rglob("*.hea") if p.is_file()
    }
    if not headers:
        raise ValueError(
            "Requires ordinary WFDB headers. Other formats are out of scope."
        )
    rows = []
    pending = [""]
    while pending:
        parent = pending.pop()
        index = base / parent / "RECORDS"
        if index.is_symlink() or not index.is_file():
            raise ValueError("Child index missing or unsupported")
        for row in index.read_bytes().decode("ascii").splitlines():
            if not row.endswith("/"):
                rows.append(parent + row if row else "")
                continue
            folder = row.rstrip("/")
            path = base / parent
            for part in folder.split("/"):
                if part in ("", ".", "..") or "\\" in part or ":" in part:
                    raise ValueError("Unsupported folder entry")
                path /= part
                if path.is_symlink():
                    raise ValueError("Requires ordinary directories")
            pending.append(parent + folder + "/")
    return inspect(rows, headers)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    try:
        counts = local(parser.parse_args().directory)
    except (ValueError, OSError):
        parser.error(
            "Unreadable or unsupported WFDB index. Review format and folder references."
        )
    print(" ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    raise SystemExit(
        int(
            any(
                counts[k]
                for k in ("empty", "unhandled", "no_header", "repeats", "dot_names")
            )
        )
    )
