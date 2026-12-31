"""Offline synthetic preflight and selection with real WFDB and PhysioNet APIs."""

import argparse
import importlib
import json
import os
import struct
import sys
import warnings
from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
from io import BytesIO, StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import fsspec
import physionet
import physionet.cli
import requests
import wfdb
import wfdb.cli

from audit_indexes import require
from check_index import local

BACKEND = importlib.import_module("physionet.download")
DOWNLOAD = physionet.download


def record(root, name, value=1):
    target = root / name
    target.parent.mkdir(parents=True, exist_ok=True)
    stem = target.name
    (target.parent / f"{stem}.hea").write_text(
        f"{stem} 1 250 2\n{stem}.dat 16 200 11 0 0 {value} 0 synthetic\n",
        encoding="ascii",
    )
    (target.parent / f"{stem}.dat").write_bytes(struct.pack("<hh", 0, value))


def preflight(root, report):
    argv = ["physionet", "preflight", str(root), "--report", str(report)]
    with (
        redirect_stdout(StringIO()),
        redirect_stderr(StringIO()),
        patch.object(sys, "argv", argv),
    ):
        wfdb_code = wfdb.cli.main(["check", str(root)])
        physio_code = physionet.cli.main()
    status = json.loads(report.read_text())["summary"]["status"]
    require(physio_code == (status == "error"), "Preflight exit status disagrees")
    return wfdb_code, status


def plan(root, destination, version="1.0"):
    manifest = [
        (p.relative_to(root).as_posix(), sha256(p.read_bytes()).hexdigest())
        for p in root.rglob("*")
        if p.is_file()
    ]
    files = {}

    def fake_transfer(*args, **kw):
        files.update(kw["files"])
        return DOWNLOAD(*args, **kw, dry_run=True, source="physionet")

    # The local cache serves the synthetic index and every valid header.
    # The manifest and version are synthetic. Backend selection itself is real.
    with (
        redirect_stdout(StringIO()),
        warnings.catch_warnings(record=True),
        patch.object(wfdb.io._url, "openurl", return_value=BytesIO()),
        patch.object(BACKEND, "_resolve_version", return_value=version),
        patch.object(BACKEND, "_get_file_manifest", return_value=manifest),
        patch.object(physionet, "download", side_effect=fake_transfer),
        patch.object(wfdb.io.record, "rdheader", wraps=wfdb.io.record.rdheader) as read,
    ):
        rows = wfdb.list_records("demo", version=version)
        try:
            saved = wfdb.download_records("demo", destination, version=version)
        except (FileNotFoundError, ValueError) as exc:
            result = type(exc).__name__
        else:
            require(len(saved) == len(files), "Unexpected alias handling")
            result = "planned"
        require(not any(destination.rglob("*")), "Unexpected output file")
        return len(rows), read.call_count, files, result


def run(base, patched):
    print(
        "wfdb",
        wfdb.__version__,
        "physionet",
        physionet.__version__,
        "local patch" if patched else "reference",
    )
    root = base / "physionet.org/demo/1.0"
    record(root, "folder/run")
    (root / "README.md").write_text("Synthetic example for a file index check.\n")
    index = root / "RECORDS"
    cases = [
        ("valid", "folder/run\n", None, "planned"),
        ("duplicate", "folder/run\nfolder/run\n", "repeats", "planned"),
        (
            "prefix",
            "./folder/run\n",
            "dot_names",
            "planned" if patched else "ValueError",
        ),
    ]
    print(
        "case wfdb-check physionet-preflight index-check list-rows header-reads selected-files backend"
    )
    for case, content, flag, want in cases:
        index.write_text(content)
        before = index.read_bytes()
        wfcode, status = preflight(root, base / "preflight.json")
        flags = local(root)
        require(wfcode == 0 and status == "pass", "Unexpected preflight finding")
        if flag:
            require(flags[flag] == 1, "Index finding missing")
        n, reads, selected, result = plan(root, base / "out")
        require(
            (n, reads, len(selected), result) == (content.count("\n"), 1, 2, want),
            "Unexpected file plan",
        )
        require(index.read_bytes() == before, "Index was changed")
        print(case, wfcode, status, flag or "ok", n, reads, len(selected), result)

    # Avoid a network lookup for the missing header. Its live behavior is tested
    # separately. Both preflight programs inspect the valid file tree as is.
    index.write_text("run\n")
    code, status = preflight(root, base / "preflight.json")
    require(
        code == 0 and status == "pass" and local(root)["no_header"] == 1,
        "Unanticipated behavior on the wrong folder",
    )
    print(
        "wrong-folder",
        code,
        status,
        "no_header",
        len(wfdb.list_records("demo", version="1.0")),
        "- - not-attempted",
    )
    index.write_text("folder/run\n")
    (root / "folder/run.dat").unlink()
    code, status = preflight(root, base / "preflight.json")
    require(
        code == 1 and status == "error" and local(root)["no_header"] == 0,
        "The positive control did not detect a missing synthetic signal",
    )
    print("missing-synthetic-signal", code, status, "ok - - - not-attempted")

    second = base / "physionet.org/demo/2.0"
    record(second, "left/a", 2)
    record(second, "right/a", 3)
    record(second, "partA", 4)
    record(second, "partB", 5)
    (second / "whole.hea").write_text("whole/2 1 250 4\npartA 2\npartB 2\n")
    (second / "RECORDS").write_text("left/\nright/\nwhole\n")
    for child in ("left", "right"):
        (second / child / "RECORDS").write_text("a\n")
    require(wfdb.check_dataset(second) == [], "Invalid multi-segment fixture")
    stats = local(second)
    require(
        stats["distinct"] == stats["rows"] == 3 and not stats["no_header"],
        "Repeated basename incorrectly combined",
    )
    rows, reads, plans, result = plan(second, base / "out2", version="2.0")
    correct = {
        p.relative_to(second).as_posix()
        for p in second.rglob("*")
        if p.suffix in (".hea", ".dat")
    }
    require(
        (rows, reads, result) == (3, 5, "planned") and set(plans) == correct,
        "Incomplete segmented or nested selection",
    )
    print(
        "nested-v2-two-basename-matches-and-two-segment-master 0 - ok",
        rows,
        reads,
        len(plans),
        result,
    )
    print(
        "No outside requests or transfers. Entries and synthetic files were temporary."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--patched", action="store_true")
    args = parser.parse_args()
    with TemporaryDirectory() as root:
        os.environ.update(HOME=root, PHYSIONET_CACHE=root, PHYSIONET_CONFIG_DIR=root)
        for name in (
            "PHYSIONET_TOKEN",
            "PHYSIONET_USERNAME",
            "PHYSIONET_PASSWORD",
            "PHYSIONET_BASE_URL",
        ):
            os.environ.pop(name, None)
        with patch.object(
            requests.Session, "send", side_effect=AssertionError("offline")
        ) as blocked:
            fsspec.filesystem("physionet").clear_instance_cache()
            run(Path(root), args.patched)
            require(blocked.call_count == 0, "Unexpected request")
