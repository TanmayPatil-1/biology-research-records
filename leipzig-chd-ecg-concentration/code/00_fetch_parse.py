#!/usr/bin/env python3
"""Fetch Leipzig Heart Center ECG-Database v1.0.0 (PhysioNet, open access,
ODC-By v1.0) headers / annotations / subject tables -- NO .dat waveforms --
verify them against the deposit SHA256SUMS.txt, parse the WFDB .atr files
with a stdlib-only parser, and write AGGREGATE tables only.

No per-patient rows, no beat-level rows, and no waveforms are written.
Record identifiers are used in memory only to join files; the outputs are
ranked share vectors (no identifiers), label-by-group counts, and
group/diagnosis totals.

Usage:
  python3 code/00_fetch_parse.py [--local-dir DIR] [--out-dir data]
Without --local-dir, files download to a cache dir next to out-dir
(.cache-leipzig/, not part of the package) and are reused if present.
"""
import argparse, collections, csv, hashlib, json, os, sys, urllib.request

BASE = "https://physionet.org/files/leipzig-heart-center-ecg/1.0.0/"
META = ["RECORDS", "README.md", "LICENSE.txt", "ANNOTATORS", "SHA256SUMS.txt",
        "children-subject-info.csv", "adults-subject-info.csv",
        "dataset_info.csv", "dataset_info_data_dictionary.csv",
        "subject_data_dictionary.csv"]
# WFDB annotation codes -> symbols (standard table; 42/43 are this
# deposit's custom codes, defined in each .atr comment header).
SYM = {1: "N", 2: "L", 3: "R", 4: "a", 5: "V", 6: "F", 7: "J", 8: "A",
       11: "j", 12: "/", 13: "Q", 14: "~", 22: '"', 28: "+", 38: "f",
       42: "X", 43: "b"}
# The deposit's 113,924 "annotated beats" excludes Q (unclassifiable),
# ~ (signal-quality marks), rhythm (+) and comment (") annotations.
NON_BEAT = {13, 14, 22, 28}


def parse_atr(path):
    """WFDB annotation format: sequence of 2-byte words; annotation code =
    top 6 bits of byte 2, interval (samples since previous annotation) =
    remaining 10 bits. Code 59 (SKIP): a 4-byte PDP-11 long interval
    follows. Codes 60/61/62 (NUM/SUB/CHN) do not advance time. Code 63
    (AUX): an auxiliary string of `interval` bytes follows (padded to
    even length) and belongs to the previous annotation."""
    raw = open(path, "rb").read()
    anns, t, i = [], 0, 0
    while i + 1 < len(raw):
        lo, hi = raw[i], raw[i + 1]
        i += 2
        code, interval = hi >> 2, ((hi & 3) << 8) | lo
        if code == 0:                      # EOF / reset padding
            if interval == 0:
                break
            continue
        if code == 59:                     # SKIP
            b = raw[i:i + 4]; i += 4
            v = (b[1] << 24) | (b[0] << 16) | (b[3] << 8) | b[2]
            if v >= 2 ** 31:
                v -= 2 ** 32
            t = 0 if v < 0 else t + v
        elif code in (60, 61, 62):
            pass
        elif code == 63:                   # AUX string
            s = raw[i:i + interval].decode("utf-8", "replace")
            i += interval + (interval % 2)
            if anns:
                anns[-1] = anns[-1] + (s,)
        else:
            t += interval
            anns.append((code, t))
    return anns


def label(ann):
    sym = SYM.get(ann[0], str(ann[0]))
    return f"{sym}:{ann[2]}" if len(ann) > 2 and ann[2] else sym


def hms_to_min(s):
    h, m, sec = s.strip().split(":")
    return int(h) * 60 + int(m) + float(sec) / 60.0


def fetch(src, names):
    for name in names:
        dst = os.path.join(src, name)
        if not os.path.exists(dst):
            urllib.request.urlretrieve(BASE + name, dst)


def gini(values):
    v = sorted(values); n = len(v); tot = sum(v)
    return (2 * sum((i + 1) * x for i, x in enumerate(v))) / (n * tot) - (n + 1) / n


def eff_n(shares):
    return 1.0 / sum(s * s for s in shares)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--local-dir", default=None,
                    help="directory already holding the deposit files")
    ap.add_argument("--out-dir",
                    default=os.path.join(os.path.dirname(__file__), "..", "data"))
    args = ap.parse_args()
    out = os.path.normpath(args.out_dir)
    os.makedirs(out, exist_ok=True)
    src = args.local_dir
    if src is None:
        src = os.path.join(os.path.dirname(out), ".cache-leipzig")
        os.makedirs(src, exist_ok=True)
        fetch(src, META)
        records = open(os.path.join(src, "RECORDS")).read().split()
        fetch(src, [f"{r}.{ext}" for r in records for ext in ("hea", "atr")])
    records = open(os.path.join(src, "RECORDS")).read().split()

    # Integrity: every downloaded non-waveform file vs deposit SHA256SUMS.
    checked = ok = 0
    for line in open(os.path.join(src, "SHA256SUMS.txt")):
        digest, name = line.split()
        if name.endswith(".dat"):
            continue                       # waveforms never downloaded
        path = os.path.join(src, name)
        if not os.path.exists(path):
            continue
        checked += 1
        ok += hashlib.sha256(open(path, "rb").read()).hexdigest() == digest
    assert checked == ok == 87, (checked, ok)

    # Subject tables (in memory only; only group aggregates are written).
    subj = {}
    for group, fname in (("child", "children-subject-info.csv"),
                         ("adult", "adults-subject-info.csv")):
        for row in csv.DictReader(open(os.path.join(src, fname))):
            subj[row["file_name"]] = {
                "group": group, "diagnosis": row["diagnosis"].strip(),
                "age_raw": row["age"].strip(),
                "subject_min": hms_to_min(row["ecg_duration"])}
    assert len(subj) == 39 and set(subj) == set(records)

    per = {}          # record -> aggregates (memory only)
    label_patients = collections.defaultdict(collections.Counter)
    totals = collections.Counter()
    quality_min = 0.0
    for rec in records:
        head = open(os.path.join(src, rec + ".hea")).read().splitlines()
        first = head[0].split()
        n_chan, fs, n_samp = int(first[1]), float(first[2]), int(first[3])
        channels = [ln.split()[-1] for ln in head[1:1 + n_chan]]
        anns = parse_atr(os.path.join(src, rec + ".atr"))
        beats = [a for a in anns if a[0] not in NON_BEAT]
        for a in beats:
            label_patients[label(a)][rec] += 1
        # Paired ~ quality sections: consecutive ~ marks bracket a section.
        q_times = [a[1] for a in anns if a[0] == 14]
        quality_min += sum(q_times[i + 1] - q_times[i]
                           for i in range(0, len(q_times) - 1, 2)) / fs / 60
        totals["beats"] += len(beats)
        totals["q"] += sum(a[0] == 13 for a in anns)
        totals["quality_marks"] += len(q_times)
        totals["rhythm"] += sum(a[0] == 28 for a in anns)
        span_min = (anns[-1][1] - anns[0][1]) / fs / 60 if anns else 0.0
        per[rec] = {**subj[rec], "header_min": n_samp / fs / 60,
                    "n_chan": n_chan, "channels": channels,
                    "beats": len(beats), "span_min": span_min}
    # Exact reconciliation with the deposit/paper counts.
    assert totals["beats"] == 113924, totals
    assert totals["q"] == 1824 and totals["rhythm"] == 2238, totals
    assert totals["quality_marks"] == 228, totals

    total_beats = totals["beats"]
    total_min = sum(p["header_min"] for p in per.values())
    by_beats = sorted(per.values(), key=lambda p: -p["beats"])
    by_dur = sorted(per.values(), key=lambda p: -p["header_min"])

    # 1) Ranked share vectors (no identifiers) for concentration metrics.
    with open(os.path.join(out, "concentration_ranked.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["rank", "beat_share_pct", "cum_beat_share_pct",
                    "duration_share_pct", "cum_duration_share_pct",
                    "group_at_beat_rank", "group_at_duration_rank"])
        cb = cd = 0.0
        for i in range(39):
            bs = 100 * by_beats[i]["beats"] / total_beats
            ds = 100 * by_dur[i]["header_min"] / total_min
            cb += bs; cd += ds
            w.writerow([i + 1, f"{bs:.6f}", f"{cb:.6f}", f"{ds:.6f}",
                        f"{cd:.6f}", by_beats[i]["group"], by_dur[i]["group"]])

    # 2) Label-by-age-group aggregates.
    with open(os.path.join(out, "label_by_group.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["label", "beats", "share_pct", "child_beats", "adult_beats",
                    "child_share_pct", "n_patients", "top1_share_pct",
                    "top3_share_pct", "eff_n_patients"])
        for lab, counter in sorted(label_patients.items(),
                                   key=lambda kv: -sum(kv[1].values())):
            n = sum(counter.values())
            child = sum(c for r, c in counter.items() if per[r]["group"] == "child")
            top = sorted(counter.values(), reverse=True)
            w.writerow([lab, n, f"{100*n/total_beats:.4f}", child, n - child,
                        f"{100*child/n:.4f}", len(counter),
                        f"{100*top[0]/n:.4f}", f"{100*sum(top[:3])/n:.4f}",
                        f"{eff_n([c/n for c in counter.values()]):.4f}"])

    # 3) Group x diagnosis aggregates.
    gd = collections.defaultdict(lambda: [0, 0, 0.0])
    for p in per.values():
        cell = gd[(p["group"], p["diagnosis"])]
        cell[0] += 1; cell[1] += p["beats"]; cell[2] += p["header_min"]
    with open(os.path.join(out, "group_diagnosis.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["group", "diagnosis", "patients", "beats", "header_minutes"])
        for (g, d), (n, b, m) in sorted(gd.items()):
            w.writerow([g, d, n, b, f"{m:.4f}"])

    # 4) Duration reconciliation + channel counts + age ranges (aggregates).
    ages = {}
    for g in ("child", "adult"):
        vals = []
        for p in per.values():
            if p["group"] == g:
                try:
                    vals.append(float(p["age_raw"]))
                except ValueError:
                    pass
        ages[g] = [min(vals), max(vals), len(vals)]
    recon = {
        "claimed_minutes_abstract_and_paper": 1075.85,
        "header_minutes_total": round(total_min, 4),
        "subject_csv_minutes_total": round(
            sum(p["subject_min"] for p in per.values()), 4),
        "max_abs_subject_vs_header_diff_min": round(max(
            abs(p["subject_min"] - p["header_min"]) for p in per.values()), 4),
        "first_to_last_annotation_span_minutes_total": round(
            sum(p["span_min"] for p in per.values()), 4),
        "paired_quality_section_minutes": round(quality_min, 4),
        "header_minus_claimed_min": round(total_min - 1075.85, 4),
        "channels_by_group": dict(sorted(collections.Counter(
            f"{p['group']}_{p['n_chan']}ch" for p in per.values()).items())),
        "age_years_min_max_n_parseable": ages,
        "unparseable_age_values": sorted({p["age_raw"] for p in per.values()
                                          if not _is_float(p["age_raw"])}),
        "counts": dict(totals), "sha256_checked_ok": [ok, checked],
        "median_header_minutes": {
            g: round(sorted(p["header_min"] for p in per.values()
                            if p["group"] == g)[len([p for p in per.values()
                            if p["group"] == g]) // 2] if len(
                            [p for p in per.values() if p["group"] == g]) % 2
                     else (sorted(p["header_min"] for p in per.values()
                                  if p["group"] == g)[4] +
                           sorted(p["header_min"] for p in per.values()
                                  if p["group"] == g)[5]) / 2, 4)
            for g in ("child", "adult")},
        "header_minutes_range": [round(min(p["header_min"] for p in per.values()), 4),
                                 round(max(p["header_min"] for p in per.values()), 4)],
    }
    json.dump(recon, open(os.path.join(out, "duration_reconciliation.json"), "w"),
              indent=1)

    beat_shares = [p["beats"] / total_beats for p in per.values()]
    dur_shares = [p["header_min"] / total_min for p in per.values()]
    child = [p for p in per.values() if p["group"] == "child"]
    child_beats = sum(p["beats"] for p in child)
    child_top5 = sum(sorted((p["beats"] for p in child), reverse=True)[:5])
    print(json.dumps({
        "beats": total_beats, "q": totals["q"], "rhythm": totals["rhythm"],
        "quality_marks": totals["quality_marks"], "sha_ok": f"{ok}/{checked}",
        "header_min": round(total_min, 2),
        "top5_beat_share_pct": round(100 * sum(
            sorted(beat_shares, reverse=True)[:5]), 2),
        "top5_duration_share_pct": round(100 * sum(
            sorted(dur_shares, reverse=True)[:5]), 2),
        "eff_n_beats": round(eff_n(beat_shares), 3),
        "eff_n_duration": round(eff_n(dur_shares), 3),
        "hhi_beats": round(sum(s * s for s in beat_shares), 5),
        "gini_beats": round(gini([p["beats"] for p in per.values()]), 4),
        "gini_duration": round(gini([p["header_min"] for p in per.values()]), 4),
        "child_beats": child_beats,
        "child_top5_share_of_child_beats_pct": round(
            100 * child_top5 / child_beats, 2),
    }, indent=1))
    print("AGGREGATES_WRITTEN", out)


def _is_float(s):
    try:
        float(s); return True
    except ValueError:
        return False


if __name__ == "__main__":
    main()
