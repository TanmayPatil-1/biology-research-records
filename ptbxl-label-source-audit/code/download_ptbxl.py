#!/usr/bin/env python3
"""Download the PTB-XL v1.0.3 metadata files used by this audit.

Raw PTB-XL data are NOT redistributed in this package. This script fetches
only the two metadata CSVs (no waveforms) from PhysioNet into scratch
outside this package tree (never ../data/; $OPENBIOLOGY_SCRATCH or a
temp-dir folder, see DATA below). PTB-XL is open access under CC BY 4.0; cite Wagner et al.
(see README) and check the PhysioNet page for current terms before reuse:

  https://physionet.org/content/ptb-xl/1.0.3/
  DOI: 10.13026/kfzx-aw45

Download robustness (a single whole-body read used to die with
http.client.IncompleteRead on a dropped connection, with no retry):
each file is streamed in chunks to a ``.part`` file in bounded HTTP
Range segments, transient failures (dropped/short reads, timeouts,
HTTP 429/5xx) are retried with backoff for as long as attempts keep
making progress (giving up only after five minutes without gaining
a byte, or an absolute attempt cap; after a failed attempt, retries
alternate between the canonical PhysioNet URL and the same object in
PhysioNet's public S3 bucket via its path-style URL, which some
proxies handle better than the virtual-hosted redirect target --
the SHA-256 check makes the two sources interchangeable), a retry
resumes the
``.part`` file where it stopped when the server honours Range (and
restarts cleanly when it does not), and the
finished file is verified against the SHA-256 published in PhysioNet's
SHA256SUMS.txt for v1.0.3 before being renamed into place. A partial
file is therefore never mistaken for a complete one: if every attempt
fails the script exits nonzero and only the ``.part`` file remains, so
re-running resumes instead of silently analysing truncated data.
"""
import hashlib
import http.client
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH") or os.environ.get("PTBXL_DATA_DIR")
            or Path(tempfile.gettempdir()) / "ptbxl-label-source-audit-scratch")
DATA.mkdir(parents=True, exist_ok=True)

FILES = ["ptbxl_database.csv", "scp_statements.csv"]
URL = "https://physionet.org/files/ptb-xl/1.0.3/{name}"
# PhysioNet redirects the canonical URL to its public S3 bucket
# (physionet-open.s3.amazonaws.com). Some proxies stall that
# virtual-hosted target while serving the same object fine via the
# path-style URL below (observed 2026-12-29), so failed attempts
# alternate between the two; SHA-256 verification below makes the
# sources interchangeable.
MIRROR_URL = "https://s3.amazonaws.com/physionet-open/ptb-xl/1.0.3/{name}"
# SHA-256 from PhysioNet's SHA256SUMS.txt for PTB-XL v1.0.3
# (https://physionet.org/files/ptb-xl/1.0.3/SHA256SUMS.txt), checked
# 2026-12-29. A versioned release's files should never change; if a
# download does not match, it is corrupt or truncated, not new data.
EXPECTED_SHA256 = {
    "ptbxl_database.csv": "7600de9c1b27d181d850b3c6038a35d7c3ddb6bb33b702e3a20252a6859d216b",
    "scp_statements.csv": "ad05b0b1fcae83bb1230755ad9cfc7c96f303feddc08a4a9ad5bdc9ca63bac8f",
}

CHUNK = 256 * 1024
# Fetch in bounded Range segments, with a progress-based retry budget.
# Observed against PhysioNet 2026-12-29: connections dropped every
# ~2 s / ~0.5-1.2 MB and some resumed requests returned zero bytes,
# so even 12 open-ended resumed attempts reached only 6.42 of
# 6.59 MB, and a later run stalled 10,791 bytes short. A fixed small
# attempt count therefore fails a stranger's run on a merely flaky
# connection. Bounded segments keep each request small enough to
# finish inside one connection's lifetime; keep retrying while
# attempts gain bytes, and give up only after STALL_LIMIT_SECONDS
# without gaining a byte (server down, or resume impossible), with
# MAX_ATTEMPTS as an absolute cap. A time budget rather than an
# attempt count, because a small file can draw many consecutive
# zero-byte responses (10/10 observed for the 9.7 KB
# scp_statements.csv) before one succeeds.
SEGMENT = 1024 * 1024
MAX_ATTEMPTS = 200
STALL_LIMIT_SECONDS = 300
TIMEOUT = 60  # seconds per socket operation, not for the whole file


class _Retryable(Exception):
    """A transient download failure worth another attempt."""


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(CHUNK), b""):
            h.update(block)
    return h.hexdigest()


def _response_sizes(resp, resume_from: int):
    """(total file size, last byte index this response should deliver).

    Either may be None when the server does not say. On a 206,
    Content-Length is this segment's byte count; on a 200 it is the
    whole file."""
    content_range = resp.headers.get("Content-Range", "")
    m = re.match(r"bytes (\d+)-(\d+)/(\d+|\*)$", content_range.strip())
    if m:
        start, end, total = m.groups()
        if int(start) != resume_from:
            raise _Retryable(
                f"server resumed at byte {start}, expected {resume_from}; "
                "discarding partial file and restarting")
        return (None if total == "*" else int(total)), int(end)
    length = resp.headers.get("Content-Length")
    if length is not None and length.isdigit():
        if resp.status == 206:
            return None, resume_from + int(length) - 1
        return int(length), int(length) - 1
    return None, None


def _attempt(url: str, part: Path, expected_sha256, total_hint=None):
    """Fetch the next segment into ``part``.

    Returns (total, complete): total is the file size if known, and
    complete is True only when the whole file is on disk and verified.
    Raises _Retryable on a transient failure, leaving ``part`` in
    place for resume."""
    resume_from = part.stat().st_size if part.exists() else 0
    segment_end = resume_from + SEGMENT - 1
    if total_hint is not None:
        segment_end = min(segment_end, total_hint - 1)
    headers = {"User-Agent": "ptbxl-label-source-audit reproduce script (urllib)",
               "Accept-Encoding": "identity",
               "Range": f"bytes={resume_from}-{segment_end}"}
    req = urllib.request.Request(url, headers=headers)
    try:
        resp = urllib.request.urlopen(req, timeout=TIMEOUT)
    except urllib.error.HTTPError as exc:
        if exc.code == 416 and resume_from:
            # Range not satisfiable: the .part file is at/past the end
            # of the remote file. Keep it only if it verifies whole.
            if expected_sha256 is None or _sha256(part) == expected_sha256:
                return total_hint, True
            part.unlink()
            raise _Retryable("partial file does not verify; restarting from scratch")
        if exc.code == 429 or exc.code >= 500:
            raise _Retryable(f"HTTP {exc.code} {exc.reason}")
        raise  # other 4xx will not fix themselves; fail loudly at once
    except (urllib.error.URLError, http.client.HTTPException,
            ConnectionError, TimeoutError) as exc:
        raise _Retryable(f"{type(exc).__name__}: {exc}")

    with resp:
        if resp.status == 200 and resume_from:
            # Server ignored the Range header; restart cleanly rather
            # than appending a second copy of the file to the partial.
            print(f"  server ignored resume request; restarting {part.name} from scratch",
                  flush=True)
            resume_from = 0
        elif resp.status not in (200, 206):
            raise _Retryable(f"unexpected HTTP status {resp.status}")
        try:
            total, segment_end = _response_sizes(resp, resume_from)
        except _Retryable:
            part.unlink(missing_ok=True)
            raise
        if total is None:
            total = total_hint
        mode = "ab" if resume_from else "wb"
        received = resume_from
        try:
            with open(part, mode) as fh:
                while True:
                    block = resp.read(CHUNK)
                    if not block:
                        break
                    fh.write(block)
                    received += len(block)
                fh.flush()
                os.fsync(fh.fileno())
        except (http.client.HTTPException, ConnectionError, TimeoutError) as exc:
            # Includes IncompleteRead: keep the .part file; the next
            # attempt resumes from the bytes already on disk.
            raise _Retryable(
                f"{type(exc).__name__} after {received:,} bytes: {exc}")

    size = part.stat().st_size
    if size == 0:
        part.unlink(missing_ok=True)
        raise _Retryable("empty download")
    if total is not None and size > total:
        part.unlink(missing_ok=True)
        raise _Retryable(f"oversized download: {size:,} bytes, expected {total:,}; restarting")
    if segment_end is not None and size <= segment_end and (total is None or size < total):
        # The connection ended before this segment was fully delivered
        # (including zero-byte responses); resume from what is on disk.
        raise _Retryable(
            f"short download: {size:,} of {total:,} bytes" if total is not None
            else f"short download: {size:,} bytes so far")
    if total is not None and size < total:
        return total, False  # segment complete; more segments to fetch
    if total is None and segment_end is not None and size == segment_end + 1:
        # Segment complete but the server never stated a total, so we
        # cannot yet tell complete from corrupt; fetch on (a request
        # past the end returns 416, handled above, and verifies).
        return None, False
    if expected_sha256 and _sha256(part) != expected_sha256:
        # Resuming corrupt bytes would never converge; start over.
        part.unlink(missing_ok=True)
        raise _Retryable("SHA-256 mismatch vs PhysioNet SHA256SUMS.txt; restarting from scratch")
    return total, True


def fetch(url, dest: Path, expected_sha256=None) -> None:
    urls = [url] if isinstance(url, str) else list(url)
    if expected_sha256 is None:
        expected_sha256 = EXPECTED_SHA256.get(dest.name)
    if dest.exists() and dest.stat().st_size > 0:
        if expected_sha256 is None or _sha256(dest) == expected_sha256:
            print(f"skip (exists, verified) {dest.name}")
            return
        print(f"existing {dest.name} fails SHA-256 verification; re-downloading")
        dest.unlink()
    print(f"download {urls[0]}", flush=True)
    # Write to a .part file first so an interrupted download is never
    # mistaken for a complete file by the skip-if-exists check above.
    part = dest.with_suffix(dest.suffix + ".part")
    attempt = 0
    stalled = 0
    total = None
    url_index = 0
    last_progress = time.monotonic()
    while True:
        attempt += 1
        before = part.stat().st_size if part.exists() else 0
        try:
            total, complete = _attempt(urls[url_index], part, expected_sha256, total)
            if complete:
                break
            stalled = 0
            last_progress = time.monotonic()
            have = part.stat().st_size
            print(f"  downloaded {have:,} of {total:,} bytes" if total is not None
                  else f"  downloaded {have:,} bytes", flush=True)
            if attempt >= MAX_ATTEMPTS:
                raise RuntimeError(
                    f"download incomplete after {attempt} attempts: {urls[0]}\n"
                    f"  partial file kept for resume: {part} ({have:,} bytes); "
                    "no complete file was left in place. Re-run to resume, "
                    "or fetch the file by hand (see README).")
            continue
        except _Retryable as exc:
            have = part.stat().st_size if part.exists() else 0
            progressed = have > before
            if progressed:
                stalled = 0
                last_progress = time.monotonic()
            else:
                stalled += 1
            if (time.monotonic() - last_progress >= STALL_LIMIT_SECONDS
                    or attempt >= MAX_ATTEMPTS):
                raise RuntimeError(
                    f"download failed after {attempt} attempts "
                    f"({stalled} consecutive with no progress): {urls[0]}\n"
                    f"  last error: {exc}\n"
                    f"  partial file kept for resume: {part} "
                    f"({have:,} bytes); "
                    "no complete file was left in place. Re-run to resume, "
                    "or fetch the file by hand (see README).") from exc
            # Resume promptly while progress is being made; back off
            # exponentially only when attempts gain nothing. Alternate
            # source URL after each failure (see MIRROR_URL).
            delay = 1 if progressed else min(2 ** stalled, 10)
            url_index = (url_index + 1) % len(urls)
            print(f"  attempt {attempt} failed ({exc}); "
                  f"retrying in {delay}s" + (f", resuming at {have:,} bytes" if have else "")
                  + (f" via {urls[url_index]}" if len(urls) > 1 else ""),
                  flush=True)
            time.sleep(delay)
    part.replace(dest)
    print(f"  saved {dest.name} ({dest.stat().st_size:,} bytes"
          + (", SHA-256 verified)" if expected_sha256 else ")"))


def main() -> int:
    try:
        for name in FILES:
            fetch([URL.format(name=name), MIRROR_URL.format(name=name)], DATA / name)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print("done:", [p.name for p in sorted(DATA.glob("*.csv"))])
    return 0


if __name__ == "__main__":
    sys.exit(main())
