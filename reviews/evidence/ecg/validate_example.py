"""Exercise the example before and after the label check. Capture all sample output.

Use --reference PATH and --patched PATH for trusted ECGBench source trees.
Only aggregate statuses are printed. The local example itself prints record data,
so this runner suppresses all subprocess output and uses a private temp tree.
"""

import os
import subprocess
import sys
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

from audit_labels import metadata, read_table
from audit_overlap import SOURCE, parse, released_inputs, require


def exercise(checkout, root, profile, expected):
    program = checkout.resolve() / "examples" / "load_brugada_huca.py"
    env = dict(
        os.environ, PYTHONDONTWRITEBYTECODE="1", HF_HUB_OFFLINE="1", HF_HUB_DISABLE_TELEMETRY="1"
    )
    env["PYTHONPATH"] = str(checkout.resolve()) + os.pathsep + env.get("PYTHONPATH", "")
    result = subprocess.run(
        [
            sys.executable,
            "-B",
            str(program),
            "--data-path",
            str(root),
            "--version",
            profile,
            "--metadata-source",
            "local",
            "--split",
            "test",
            "--batch-size",
            "1",
        ],
        env=env,
        cwd=root,
        capture_output=True,
        timeout=75,
    )
    if expected == "collation-error":
        require(
            result.returncode == 1
            and b"v1.0.0" in result.stdout
            and b"One batch" not in result.stdout
            and b"numpy.bool" in result.stderr
            and b"cannot be interpreted as an integer" in result.stderr,
            "Expected the older Boolean collation failure after the banner",
        )
    elif expected == "accept":
        require(
            result.returncode == 0 and b"v1.0.0" in result.stdout and b"One batch" in result.stdout,
            "Expected the example to finish with its v1.0.0 banner",
        )
    else:
        require(
            result.returncode == 2
            and b"metadata.csv" in result.stderr
            and b"Dataset:" not in result.stdout,
            "Expected a source warning before the version banner",
        )


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, required=True)
    parser.add_argument("--patched", type=Path, required=True)
    parser.add_argument(
        "--legacy-torch",
        action="store_true",
        help="Expect NumPy Boolean collation failure on the unpatched torch 2.7.1 run",
    )
    args = parser.parse_args()
    blobs = released_inputs()
    sums, _ = parse(blobs)
    raw, _ = metadata(blobs)
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for profile in ("clean", "original"):
            file = f"{profile}/folds.csv"
            (root / profile).mkdir()
            (root / file).write_bytes(blobs[file])
            item = next(r for r in read_table(blobs[file]) if r["default_split"] == "test")
            stem = item["signal_path"].removesuffix(".dat")
            for suffix in (".dat", ".hea"):
                name = stem + suffix
                dest = root / name
                if not dest.exists():
                    try:
                        with urlopen(SOURCE + name, timeout=45) as f:
                            content = f.read(1_000_000)
                    except OSError:
                        raise RuntimeError("Check public source availability") from None
                    require(sha256(content).hexdigest() == sums[name], "Signal file changed")
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(content)
            for v in (1, 2):
                (root / "metadata.csv").write_bytes(raw[v])
                expected = "accept" if v == 1 else "reject"
                prior = (
                    "collation-error" if args.legacy_torch and profile == "original" else "accept"
                )
                exercise(args.reference, root, profile, prior)
                exercise(args.patched, root, profile, expected)
                print(
                    profile,
                    "local metadata v" + str(v),
                    "reference v1.0.0 banner, then",
                    prior,
                    "patched example",
                    expected,
                )
    print("Eight local example invocations matched expectations. No per-record output retained.")


if __name__ == "__main__":
    main()
