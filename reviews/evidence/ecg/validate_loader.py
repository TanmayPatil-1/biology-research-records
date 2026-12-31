"""Exercise the patched upstream ECGBench loader using eight public recordings.

Call with the patched checkout on PYTHONPATH. With --local, read an existing
v1 dataset root containing its checksum file and both versions' folds.csv.
Otherwise files are fetched to a private, automatically removed temp directory.
Outputs are aggregate counts. Verification requires torch and wfdb.
"""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

import pandas as pd
import torch
from ecgbench import ECGDataset
from ecgbench.manifest import fold_digest
from ecgbench.splitting.strategies.brugada_huca import signal_disjoint_train_indices
from torch.utils.data import Subset

from audit_overlap import FILES, PARTITION, SOURCE, parse, released_inputs, require, rotations


def pairs_and_files(sums, folds):
    by_digest = defaultdict(list)
    for path in folds:
        by_digest[sums[path]].append(path)
    pairs = [g for g in by_digest.values() if len(g) > 1]
    require(len(pairs) == 4 and all(len(p) == 2 for p in pairs), "Unexpected multiplicity")
    names = [path.removesuffix(".dat") + e for g in pairs for path in g for e in (".hea", ".dat")]
    return pairs, names


def verify_signals(root, names, pairs, sums, download):
    def get(path):
        target = root / path
        try:
            if download:
                with urlopen(SOURCE + path, timeout=45) as fp:
                    raw = fp.read(1_000_000)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(raw)
            require(sha256(target.read_bytes()).hexdigest() == sums[path], "Raw digest changed")
        except OSError:
            raise RuntimeError("Check availability of the public source files") from None

    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(get, names))
    for x, y in pairs:
        require((root / x).read_bytes() == (root / y).read_bytes(), "Signal bytes differ")


def load(root, version, roles=None, selected=None):
    return ECGDataset(
        "brugada_huca",
        data_path=root,
        version=version,
        metadata_source="local",
        split=roles,
        fold_numbers=selected,
    )


def paths(df):
    return [str(s).removesuffix(".dat") + ".dat" for s in df.signal_path]


def verify_partition(root, version, sums, pairs, assignments):
    all_folds = list(range(1, 11))
    ds = load(root, version, selected=all_folds)
    df = ds.metadata_df
    require(fold_digest(df, "patient_id") == PARTITION, "Upstream fold digest mismatch")
    index = {k: i for i, k in enumerate(paths(df))}
    require(len(index) == len(df) == 363, "Record coverage")
    for a, b in pairs:
        x, y = [ds[index[path]]["signal"] for path in [a, b]]
        require(x.shape == (12, 1200) and torch.equal(x, y), "Loader returned different tensors")
        require(torch.isfinite(x).all().item(), "Nonfinite sample")
        require((x.max(dim=1).values > x.min(dim=1).values).all().item(), "Constant channel")
    print(version, "verified upstream fold digest and all 4 identical nonconstant tensor pairs")

    manifest = root / "SHA256SUMS.txt"
    train, val, test = [load(root, version, roles=s) for s in ("train", "val", "test")]
    args = [d.metadata_df for d in (train, val, test)]
    keep = signal_disjoint_train_indices(*args, manifest)
    subset = Subset(train, keep)
    sizes = tuple(map(len, (train, subset, val, test)))
    require(sizes == (291, 290, 36, 36), "Default split counts changed")
    test_sigs = {sums[k]: pos for pos, k in enumerate(paths(test.metadata_df))}
    bad = [
        (i, test_sigs[sums[k]])
        for i, k in enumerate(paths(train.metadata_df))
        if sums[k] in test_sigs
    ]
    require(len(bad) == 1 and bad[0][0] not in subset.indices, "Subset excluded the wrong row")
    train_i, test_i = bad[0]
    require(
        torch.equal(train[train_i]["signal"], test[test_i]["signal"]), "Cross-split tensor mismatch"
    )
    print(version, "default train, Subset, validation, test", sizes, "matching test copy excluded")

    summary = Counter()
    for r in assignments:
        u, v = r["val_fold"], r["test_fold"]
        selected = [[i for i in all_folds if i not in (u, v)], [u], [v]]
        frames = [load(root, version, selected=fs).metadata_df for fs in selected]
        before = [f.copy(deep=True) for f in frames]
        require(
            [len(f) for f in frames] == [r[k] for k in ("n_train", "n_val", "n_test")],
            "Loader split sizes",
        )
        for frame, fs in zip(frames, selected):
            require(set(frame["fold"]) == set(fs), "Unexpected role")
        tr, va, te = [[sums[path] for path in paths(f)] for f in frames]
        try:
            keep = signal_disjoint_train_indices(*frames, manifest)
        except ValueError as e:
            require(
                "Validation and test" in str(e)
                and set(va) & set(te)
                and r["status"] == "held_out_conflict",
                "Unhandled held-out collision",
            )
            summary["held_out_conflict"] += 1
        else:
            held = set(va) | set(te)
            wanted = [i for i, k in enumerate(tr) if k not in held]
            require(
                not (set(va) & set(te)) and wanted == keep and len(keep) == r["train_size_after"],
                "Unexpected retained positions",
            )
            after = [sums[path] for path in paths(frames[0].iloc[keep])]
            require(not (set(after) & held), "Train-to-holdout overlap remained")
            summary["filter_train" if len(keep) < len(tr) else "unchanged"] += 1
        for old, new in zip(before, frames):
            pd.testing.assert_frame_equal(old, new)
    require(
        summary == Counter(unchanged=20, filter_train=62, held_out_conflict=8), "Rotation mismatch"
    )
    print(
        version,
        "90 ordered fold choices checked, all metadata frames preserved",
        dict(sorted(summary.items())),
    )


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("--local", type=Path)
    a = p.parse_args()
    with TemporaryDirectory() as td:
        root = a.local or Path(td)
        blobs = released_inputs(a.local)
        if not a.local:
            for k, b in blobs.items():
                (root / k).parent.mkdir(exist_ok=True, parents=True)
                (root / k).write_bytes(b)
        sums, folds = parse(blobs)
        pairs, files = pairs_and_files(sums, folds)
        verify_signals(root, files, pairs, sums, download=a.local is None)
        print("Verified 8 signal files and 8 headers against the pinned v1 manifest")
        assignments = rotations(sums, folds)
        for version in ("clean", "original"):
            verify_partition(root, version, sums, pairs, assignments)
        require(
            all((root / name).read_bytes() == blobs[name] for name in FILES), "Frozen input changed"
        )
        print("Both fold CSV files and the checksum manifest unchanged. No model fitted.")


if __name__ == "__main__":
    main()
