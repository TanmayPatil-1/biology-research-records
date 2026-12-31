"""Recheck only the pinned public manifests. No signals or headers are fetched."""

from argparse import ArgumentParser
from collections import Counter
from csv import DictReader
from hashlib import sha256
from pathlib import Path
from random import Random
from urllib.request import Request, urlopen

from check_index import inspect

ROOT = Path(__file__).resolve().parent
BASE = "https://physionet.org/files/"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def public(url, limit):
    req = Request(url, headers={"User-Agent": "wfdb-index-replay/1.0"})
    with urlopen(req, timeout=90) as response:
        body = response.read(limit + 1)
    require(len(body) <= limit, "Response exceeds bound")
    return body


def releases():
    with (ROOT / "releases.csv").open(encoding="utf8") as stream:
        for pin in DictReader(stream):
            yield pin["slug"] + "/" + pin["version"], pin


def fetch(project, pin, folder=None):
    def get(name, key):
        size = int(pin[key + "_bytes"])
        url = BASE + project + "/" + name
        data = (folder / project / name).read_bytes() if folder else public(url, size)
        digest = pin["RECORDS_sha256" if key == "records" else "SHA256SUMS_sha256"]
        require(
            sha256(data).hexdigest() == digest,
            "Release drift. Review the current version.",
        )
        return data

    raw = get("RECORDS", "records")
    manifest = {}
    for row in get("SHA256SUMS.txt", "manifest").decode("utf8").splitlines():
        if row.strip():
            digest, name = row.split(maxsplit=1)
            name = name.removeprefix("*")
            require(name not in manifest, "Duplicate manifest key")
            manifest[name] = digest
    require(sha256(raw).hexdigest() == manifest["RECORDS"], "Index checksum mismatch")
    return raw, manifest


def split_count(rows):
    work = list(rows)
    Random(0).shuffle(work)
    cut = int(0.8 * len(work))
    return len(set(work[:cut]) & set(work[cut:]))


def main(folder):
    print("project rows nonempty_distinct extra empty dot_names no_header header_files")
    for project, pin in releases():
        raw, manifest = fetch(project, pin, folder)
        headers = {n for n in manifest if n.endswith(".hea")}
        if not headers:
            require(raw.startswith(b"\xef\xbb\xbf"), "Unexpected control format")
            print(project, "no .hea files, non-WFDB control, UTF-8 BOM")
            continue
        rows = raw.decode("ascii").splitlines()
        require(
            all(not r.endswith("/") for r in rows),
            "Child index needs separate expansion",
        )
        v = inspect(rows, headers)
        require(not v["unhandled"], "Unsupported name format")
        keys = ["rows", "distinct", "repeats", "empty", "dot_names", "no_header"]
        print(project, *(v[k] for k in keys), len(headers))
        stems = {n[:-4] for n in headers}
        require(
            stems == {n[:-4] for n in manifest if n.endswith(".dat")},
            "Header/data names differ",
        )
        slug = project.split("/")[0]
        if slug == "grabmyo":
            unique = list(dict.fromkeys(rows))
            require(
                rows[::2] == rows[1::2] and set(Counter(rows).values()) == {2},
                "Pairing changed",
            )
            k = int(len(rows) * 0.8)
            print(
                "  Seed 0 shared names. Published order",
                split_count(rows),
                "two blocks",
                split_count(unique * 2),
                "fixed-size expectation",
                round(k * (len(rows) - k) / (len(rows) - 1), 3),
            )
        elif slug == "brugada-huca":
            if project.endswith("/1.0.0"):
                deduplicated = list(dict.fromkeys(rows))
            else:
                require(rows == deduplicated, "Deduplication control changed")
                print("  v2 matches order-preserving unique v1 names")
        elif slug in ("auricle", "but-pdb", "cded", "noise-holter-database"):
            if slug == "auricle":
                suggested = ["data/" + r for r in rows]
            elif slug == "but-pdb":
                require(
                    stems == {f"{i:02d}" for i in range(1, 51)},
                    "Unexpected documented IDs",
                )
                suggested = [r.zfill(2) for r in rows]
            elif slug == "cded":
                suggested = [r.removeprefix("./") for r in rows]
            else:
                suggested = ["wfdb_files/" + r.removeprefix("segments/") for r in rows]
            require(len(suggested) == len(set(suggested)), "Name collision")
            print(
                "  Candidate names in manifest",
                len(stems & set(suggested)),
                "residual",
                len(set(suggested) - stems),
            )
            require(stems <= set(suggested), "Unmatched shipped names")
    print(
        "All pinned manifest checks passed. Path agreement cannot establish recording identity."
    )


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--local",
        type=Path,
        help="Local root with slug/version/{RECORDS,SHA256SUMS.txt}",
    )
    main(parser.parse_args().local)
