"""Reproduce WFDB index, header and file-selection behavior on public sources.

No waveform or annotation downloads. The only transfer calls permitted via
the PhysioNet downloader are dry runs. Do not use this with an unpinned WFDB.
"""

import argparse
import importlib
import os
import warnings
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.parse import quote

from audit_indexes import BASE, fetch, public, releases, require


def header(project, name, manifest, expected):
    path = name + ".hea"
    try:
        body = public(BASE + project + "/" + quote(path), 65536)
    except HTTPError as error:
        if error.code != 404:
            raise
        status = 404
    else:
        require(
            sha256(body).hexdigest() == manifest[path.removeprefix("./")],
            "Header digest mismatch",
        )
        status = 200
    try:
        obj = wfdb.read_header("physionet://" + project + "/" + path)
        outcome = type(obj).__name__
    except FileNotFoundError:
        outcome = "FileNotFoundError"
    require((status, outcome) == expected, "Header response drift")
    return f"HTTP {status} / {outcome}"


def dry_download(*args, **kwargs):
    # Force the public HTTP source and the backend's own no-transfer mode.
    return download(*args, **kwargs, dry_run=True, source="physionet", retries=0)


def select(project, records, expected, *, keep=True):
    slug, version = project.split("/")
    with (
        TemporaryDirectory() as dest,
        redirect_stdout(StringIO()),
        warnings.catch_warnings(record=True),
        patch.object(physionet, "download", side_effect=dry_download) as backend,
        patch.object(wfdb.io.record, "rdheader", wraps=wfdb.io.record.rdheader) as read,
    ):
        try:
            paths = wfdb.download_records(
                slug, dest, version=version, records=records, keep_subdirs=keep
            )
        except (FileNotFoundError, ValueError) as exc:
            outcome = type(exc).__name__
        else:
            require(len(paths) == 2, "Unexpected selected file count")
            outcome = "planned"
        require(not any(Path(dest).rglob("*")), "Unexpected file creation")
        require(outcome == expected, "Unexpected selection result")
        require(read.call_count == 1, "Expected exactly one header read")
        if records == "all":
            require(backend.call_count == 0, "Failure should precede file selection")
        else:
            require(backend.call_count == 1, "Expected backend file selection")
            request = backend.call_args.kwargs["files"]
            require(len(request) == 2, "Expected two paths")
            require(
                all(key.startswith("./") == (outcome != "planned") for key in request),
                "Unexpected path spelling",
            )
        return f"{outcome} ({read.call_count} header, {backend.call_count} backend)"


def header_plan(project, rows, expect):
    slug, version = project.split("/")
    files = {row + ".hea": row + ".hea" for row in rows}
    require(len(files) == 157, "Unanticipated plan size")
    with TemporaryDirectory() as dest, redirect_stdout(StringIO()):
        try:
            dry_download(
                slug,
                version,
                output_dir=dest,
                files=files,
                verbose=False,
                show_progress=False,
            )
        except ValueError:
            result = "ValueError"
        else:
            result = "planned"
        require(
            result == expect and not any(Path(dest).rglob("*")),
            "Unexpected bulk header plan",
        )
        return result


def run(args):
    version_ok = wfdb.__version__ == "7.2.0" and physionet.__version__ == "0.11.0"
    require(version_ok, "Use the pinned package versions.")
    print(
        "wfdb",
        wfdb.__version__,
        "physionet",
        physionet.__version__,
        "local patch" if args.patched else "reference",
    )
    success = 200, "SingleSegmentHeader"
    missing = 404, "FileNotFoundError"
    for project, pin in releases():
        slug, version = project.split("/")
        if args.only_cded and slug != "cded":
            continue
        raw, manifest = fetch(project, pin, args.local)
        try:
            rows = wfdb.list_records(slug, version=version)
        except UnicodeDecodeError:
            require(
                raw.startswith(b"\xef\xbb\xbf")
                and not any(p.endswith(".hea") for p in manifest),
                "Unexpected encoding failure",
            )
            print(project, "UnicodeDecodeError, non-WFDB control excluded")
            continue
        require(
            rows == raw.decode("ascii").splitlines(),
            "Live list differs from pinned index",
        )
        print(project, len(rows), "rows verified against the pinned RECORDS")
        first = rows[0]
        if slug in ("auricle", "noise-holter-database", "but-pdb"):
            if slug == "auricle":
                candidate = "data/" + first
            elif slug == "noise-holter-database":
                candidate = "wfdb_files/" + first.removeprefix("segments/")
            else:
                candidate = first.zfill(2)
            print("  Listed first", header(project, first, manifest, missing))
            print("  Candidate", header(project, candidate, manifest, success))
            print("  Default selection", select(project, "all", "FileNotFoundError"))
        if slug == "cded":
            plain = [r.removeprefix("./") for r in rows]
            require(all(r.startswith("./") for r in rows), "Missing expected prefix")
            require(
                {p + ".hea" for p in plain}
                == {p for p in manifest if p.endswith(".hea")},
                "Unexpected canonical header set",
            )
            print("  Listed first", header(project, first, manifest, success))
            print("  Canonical first", header(project, plain[0], manifest, success))
            for keep, failure in [(True, "ValueError"), (False, "FileNotFoundError")]:
                expected = "planned" if args.patched else failure
                print(
                    "  Listed first keep_subdirs",
                    keep,
                    select(project, [first], expected, keep=keep),
                )
                print(
                    "  Canonical first keep_subdirs",
                    keep,
                    select(project, [plain[0]], "planned", keep=keep),
                )
            print(
                "  Backend only, 157 header paths, as listed",
                header_plan(project, rows, "ValueError"),
            )
            print(
                "  Backend only, 157 header paths, canonical",
                header_plan(project, plain, "planned"),
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--local",
        type=Path,
        help="Read the two pinned index files locally. API calls remain live.",
    )
    parser.add_argument("--only-cded", action="store_true")
    parser.add_argument(
        "--patched", action="store_true", help="Expect the optional local fix"
    )
    args = parser.parse_args()
    with TemporaryDirectory() as scratch:
        for key in (
            "PHYSIONET_TOKEN",
            "PHYSIONET_USERNAME",
            "PHYSIONET_PASSWORD",
            "PHYSIONET_BASE_URL",
            "NETRC",
        ):
            os.environ.pop(key, None)
        os.environ.update(
            HOME=scratch, PHYSIONET_CONFIG_DIR=scratch, PHYSIONET_CACHE=scratch
        )
        import physionet
        import wfdb

        download = physionet.download
        mod = importlib.import_module("physionet.download")
        try:
            with (
                patch.object(mod, "_download_file", side_effect=AssertionError) as http,
                patch.object(
                    mod, "_download_file_s3", side_effect=AssertionError
                ) as aws,
            ):
                run(args)
                require(
                    http.call_count == aws.call_count == 0,
                    "Unexpected transfer attempt",
                )
                print("No backend transfers. No signals or annotations requested.")
        except Exception as exc:
            raise SystemExit(
                f"Stopped on {type(exc).__name__}. Check connectivity, release hashes and patch mode."
            ) from None
