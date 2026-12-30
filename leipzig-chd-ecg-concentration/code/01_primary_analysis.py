#!/usr/bin/env python3
"""Offline analysis from the bundled aggregate tables in data/.
Writes results/ tables + summary.json and figures/fig1-concentration.svg,
and asserts every headline number in README.md. Stdlib only, no network.
Aggregates only: no per-patient or beat-level data are read or written.
"""
import csv, json, os

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))


def read_csv(rel):
    return list(csv.DictReader(open(os.path.join(ROOT, rel))))


def gini_from_shares(shares_pct):
    # shares of 39 patients, percent; Gini on the underlying values equals
    # Gini on shares.
    v = sorted(shares_pct); n = len(v); tot = sum(v)
    return (2 * sum((i + 1) * x for i, x in enumerate(v))) / (n * tot) - (n + 1) / n


def main():
    ranked = read_csv("data/concentration_ranked.csv")
    labels = read_csv("data/label_by_group.csv")
    gd = read_csv("data/group_diagnosis.csv")
    recon = json.load(open(os.path.join(ROOT, "data/duration_reconciliation.json")))
    uptake = read_csv("data/uptake_census.csv")

    beat_shares = [float(r["beat_share_pct"]) for r in ranked]
    dur_shares = [float(r["duration_share_pct"]) for r in ranked]
    cum_beat = [float(r["cum_beat_share_pct"]) for r in ranked]
    cum_dur = [float(r["cum_duration_share_pct"]) for r in ranked]
    total_beats = sum(int(r["beats"]) for r in labels)
    child_beats = sum(int(r["child_beats"]) for r in labels)
    adult_beats = total_beats - child_beats
    big = [r for r in labels if int(r["beats"]) >= 500]
    child_only_big = [r for r in big if float(r["child_share_pct"]) == 100.0]
    child_only_share = 100 * sum(int(r["beats"]) for r in labels
                                 if float(r["child_share_pct"]) == 100.0) / total_beats
    groups = {}
    for g in ("child", "adult"):
        rows = [r for r in gd if r["group"] == g]
        groups[g] = {
            "patients": sum(int(r["patients"]) for r in rows),
            "beats": sum(int(r["beats"]) for r in rows),
            "header_minutes": round(sum(float(r["header_minutes"]) for r in rows), 2),
            "diagnoses": {r["diagnosis"]: int(r["patients"]) for r in rows},
        }
    codable = [r for r in uptake if r["split_codable"] == "yes"]

    summary = {
        "status": "Preliminary", "date": "2026-12-30",
        "dataset": "Leipzig Heart Center ECG-Database v1.0.0 (PhysioNet, ODC-By v1.0)",
        "patients": 39, "total_beats": total_beats,
        "excluded_counts": {"q_beats": recon["counts"]["q"],
                            "quality_marks": recon["counts"]["quality_marks"],
                            "rhythm_annotations": recon["counts"]["rhythm"]},
        "sha256_files_verified": recon["sha256_checked_ok"],
        "top_k_cum_beat_share_pct": {k: round(cum_beat[k - 1], 2)
                                     for k in (1, 3, 5, 10)},
        "top_k_cum_duration_share_pct": {k: round(cum_dur[k - 1], 2)
                                         for k in (1, 3, 5, 10)},
        "top5_all_children_by_beats_and_duration": all(
            ranked[i]["group_at_beat_rank"] == "child" and
            ranked[i]["group_at_duration_rank"] == "child" for i in range(5)),
        "effective_n_patients_beats": round(
            1 / sum((s / 100) ** 2 for s in beat_shares), 2),
        "effective_n_patients_duration": round(
            1 / sum((s / 100) ** 2 for s in dur_shares), 2),
        "hhi_beats": round(sum((s / 100) ** 2 for s in beat_shares), 5),
        "gini_beats": round(gini_from_shares(beat_shares), 4),
        "gini_duration": round(gini_from_shares(dur_shares), 4),
        "groups": groups,
        "child_beat_share_pct": round(100 * child_beats / total_beats, 2),
        "labels_ge_500_beats": len(big),
        "labels_ge_500_child_only": len(child_only_big),
        "beats_in_child_only_labels_share_pct": round(child_only_share, 2),
        "duration": {k: recon[k] for k in (
            "claimed_minutes_abstract_and_paper", "header_minutes_total",
            "subject_csv_minutes_total", "header_minus_claimed_min",
            "paired_quality_section_minutes")},
        "channels_by_group": recon["channels_by_group"],
        "uptake_census_structured_2026_12_30": {
            "works_listed": len(uptake), "split_codable": len(codable),
            "segment_level_split": sum(r["split_unit"].startswith("segment") for r in codable),
            "patient_level_split": sum(r["split_unit"].startswith("patient") for r in codable)},
    }

    # Headline asserts (README numbers).
    assert total_beats == 113924 and child_beats == 96158 and adult_beats == 17766
    assert abs(cum_beat[4] - 61.46) < 0.01 and abs(cum_dur[4] - 61.19) < 0.01
    assert summary["effective_n_patients_beats"] == 12.0
    assert len(big) == 13 and len(child_only_big) == 9
    assert abs(recon["header_minutes_total"] - 1107.02) < 0.01
    assert abs(recon["header_minus_claimed_min"] - 31.17) < 0.01
    assert summary["top5_all_children_by_beats_and_duration"]

    os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
    json.dump(summary, open(os.path.join(ROOT, "results/summary.json"), "w"),
              indent=1)
    with open(os.path.join(ROOT, "results/table1_concentration.csv"), "w",
              newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["top_k_patients", "cum_beat_share_pct",
                    "cum_duration_share_pct"])
        for k in (1, 2, 3, 4, 5, 6, 10, 15, 20, 39):
            w.writerow([k, round(cum_beat[k - 1], 2), round(cum_dur[k - 1], 2)])
    with open(os.path.join(ROOT, "results/table2_label_by_group.csv"), "w",
              newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["label", "beats", "share_pct", "child_share_pct",
                    "n_patients", "top1_share_pct", "top3_share_pct",
                    "eff_n_patients"])
        for r in labels:
            w.writerow([r["label"], r["beats"], r["share_pct"],
                        r["child_share_pct"], r["n_patients"],
                        r["top1_share_pct"], r["top3_share_pct"],
                        r["eff_n_patients"]])
    with open(os.path.join(ROOT, "results/table3_group_diagnosis.csv"), "w",
              newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["group", "diagnosis", "patients", "beats",
                    "header_minutes"])
        for r in gd:
            w.writerow([r["group"], r["diagnosis"], r["patients"],
                        r["beats"], r["header_minutes"]])

    # Figure: cumulative-share curves (SVG, text labels, no external assets).
    W, H, L, B, T = 720, 440, 70, 60, 30
    pw, ph = W - L - 30, H - B - T
    def xy(k, pct):
        return L + pw * k / 39, T + ph * (1 - pct / 100)
    def poly(cum, colour):
        pts = " ".join(f"{xy(i+1, c)[0]:.1f},{xy(i+1, c)[1]:.1f}"
                       for i, c in enumerate(cum))
        return (f'<polyline fill="none" stroke="{colour}" stroke-width="2.5" '
                f'points="{pts}"/>')
    eq = f"{xy(0,0)[0]:.1f},{xy(0,0)[1]:.1f} {xy(39,100)[0]:.1f},{xy(39,100)[1]:.1f}"
    x5, y5 = xy(5, cum_beat[4])
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="fig-title fig-desc">
<title id="fig-title">Cumulative share of beats and recording time by patients ranked largest first</title>
<desc id="fig-desc">Both curves rise steeply: the top 5 of 39 patients reach 61.5 percent of annotated beats and 61.2 percent of recording time, far above the dashed equal-share diagonal. Data in results/table1_concentration.csv.</desc>
<rect width="{W}" height="{H}" fill="white"/>
<line x1="{L}" y1="{T}" x2="{L}" y2="{T+ph}" stroke="#333"/>
<line x1="{L}" y1="{T+ph}" x2="{L+pw}" y2="{T+ph}" stroke="#333"/>
<polyline fill="none" stroke="#999" stroke-dasharray="5,5" points="{eq}"/>
{poly(cum_dur, "#2563eb")}
{poly(cum_beat, "#ea580c")}
<line x1="{x5:.1f}" y1="{T}" x2="{x5:.1f}" y2="{T+ph}" stroke="#666" stroke-dasharray="3,3"/>
<circle cx="{x5:.1f}" cy="{y5:.1f}" r="4" fill="#ea580c"/>
<text x="{x5+8:.1f}" y="{y5-8:.1f}" font-family="sans-serif" font-size="14">top 5: 61.5% of beats, 61.2% of time</text>
<text x="{L+pw-190}" y="{T+70}" font-family="sans-serif" font-size="14" fill="#ea580c">annotated beats</text>
<text x="{L+pw-190}" y="{T+92}" font-family="sans-serif" font-size="14" fill="#2563eb">recording time</text>
<text x="{L+pw-190}" y="{T+114}" font-family="sans-serif" font-size="14" fill="#666">equal-share reference</text>
<text x="{L+pw/2-90}" y="{H-15}" font-family="sans-serif" font-size="14">patients ranked largest first (of 39)</text>
<text x="18" y="{T+ph/2}" font-family="sans-serif" font-size="14" transform="rotate(-90 18 {T+ph/2})">cumulative share (%)</text>
<text x="{L-8}" y="{T+ph+18}" font-family="sans-serif" font-size="12">0</text>
<text x="{xy(39,0)[0]-14:.1f}" y="{T+ph+18}" font-family="sans-serif" font-size="12">39</text>
<text x="{L-34}" y="{T+12}" font-family="sans-serif" font-size="12">100%</text>
</svg>
"""
    os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
    open(os.path.join(ROOT, "figures/fig1-concentration.svg"), "w").write(svg)
    print(json.dumps(summary, indent=1))
    print("HEADLINE_ASSERTS=PASS")


if __name__ == "__main__":
    main()
