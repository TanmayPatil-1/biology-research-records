"""Weighted binary point bounds from aggregate counts only. No survey inference."""
import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STATUS = ("complete", "partial", "not_done")
# Eligibility first, then which component statuses can supply an observed outcome.
TARGETS = {"complete": (1, 1), "complete_or_partial": (2, 2),
           "all_mec": (3, 2), "all_mec_complete_evidence": (3, 1)}
AGES = ("70-74", "75-79", "80+")
YEARS = (2005, 2009, 2017)


def aggregate(path):
    with path.open() as handle:
        data = {}
        for row in csv.DictReader(handle):
            key = (int(row.pop("start")), row.pop("age"), row.pop("status"))
            if key in data:
                raise ValueError(f"Duplicate cell {key}")
            data[key] = {k: float(x) if k.endswith("_wt") else int(x) for k,x in row.items()}
    if len(data)!=27:
        raise ValueError("Expected 27 aggregate cells")
    return data


def counts(cells, k):
    return sum(c[k] for c in cells)


def summarize(data, year, target, mode):
    den, keep = TARGETS[target]
    groups = [[data[year, age, s] for s in STATUS] for age in AGES]
    denom = [counts(g[:den], "total_wt") for g in groups]
    mix = denom if mode=="crude" else [g[0]["reference"] for g in groups]

    def rate(k):
        return 100*sum(q * counts(g[:keep], k+"_wt")/w
                       for q,g,w in zip(mix, groups, denom))/sum(mix)

    def n(k):
        return sum(counts(g[:keep], k+"_n") for g in groups)

    total_n = sum(counts(g[:den], "total_n") for g in groups)
    classified_n = n("positive") + n("negative")
    low, high = rate("positive"), 100-rate("negative")
    return dict(start=year, target=target, mix=mode, denominator_n=total_n,
                seven_n=n("seven"), classified_n=classified_n, positive_n=n("positive"),
                unresolved_n=total_n-classified_n, unresolved_pct=high-low,
                lower=low, upper=high, ear_only_upper=high-rate("extra_negative"),
                le10_lower=rate("manual_positive"), le10_upper=100-rate("manual_negative"))


def flow(data, year):
    groups = [[data[year, a, s] for a in AGES] for s in STATUS]
    total_wt = sum(counts(g, "total_wt") for g in groups)
    for status, g in zip(STATUS, groups):
        n = counts(g, "total_n")
        w = counts(g, "total_wt")
        numeric = counts(g, "numeric4_n")
        classified = counts(g,"positive_n")+counts(g,"negative_n")
        classified_wt = counts(g,"positive_wt")+counts(g,"negative_wt")
        yield dict(start=year, status=status, n=n, share_mec_pct=w/total_wt*100,
                   numeric4_n=numeric, classified_n=classified,
                   missing_numeric_n=n-numeric, failed_qc_numeric_n=numeric-classified,
                   classified_pct=100*classified_wt/w,
                   classified_share_mec_pct=100*classified_wt/total_wt)


def tipping(early, late):
    # Let q0,q1 be case fractions among unresolved weight in the respective mixes.
    # No decline implies q1 - q0 >= c + (s - 1)*q0.
    gap = early["lower"] - late["lower"]
    c = gap / late["unresolved_pct"]
    s = early["unresolved_pct"] / late["unresolved_pct"]
    if not (0<c<1 and s>=1):
        raise ValueError("Expected falling known-positive and unresolved shares")
    return dict(target=early["target"], mix=early["mix"],
                early_unresolved_pct=early["unresolved_pct"],
                late_unresolved_pct=late["unresolved_pct"], known_gap_pp=gap,
                necessary_q1_minus_q0_pp=100*c, slope=s,
                max_possible_q0_pct=100*(1-c)/s)


def change(early, late):
    return dict(start=early["start"], end=late["start"], target=early["target"], mix=early["mix"],
                lower_pp=late["lower"]-early["upper"], upper_pp=late["upper"]-early["lower"],
                ear_only_lower_pp=late["lower"]-early["ear_only_upper"],
                ear_only_upper_pp=late["ear_only_upper"]-early["lower"],
                le10_lower_pp=late["le10_lower"]-early["le10_upper"],
                le10_upper_pp=late["le10_upper"]-early["le10_lower"])


def save(path, rows):
    with path.open("w",newline="") as handle:
        writer=csv.DictWriter(handle,fieldnames=rows[0].keys(),lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k:f"{v:.8f}" if isinstance(v,float) else v for k,v in row.items()})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT/"aggregate.csv")
    parser.add_argument("--out", type=Path, required=True)
    args=parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    data=aggregate(args.input)
    cycles, changes, tips=[], [], []
    for target in TARGETS:
        for mode in ("crude","fixed_2000"):
            rows=[summarize(data, y, target, mode) for y in YEARS]
            cycles.extend(rows)
            if target=="all_mec":
                tips.append(tipping(rows[0],rows[2]))
            changes.extend(change(rows[i],rows[j]) for i,j in [(0,2),(0,1),(1,2)])
    save(args.out/"bounds.csv",cycles)
    save(args.out/"changes.csv",changes)
    save(args.out/"tipping.csv",tips)
    save(args.out/"completion.csv",[r for y in YEARS for r in flow(data,y)])
    print("PASS 24 sets of point bounds, 24 change intervals and 9 status groups.")


if __name__=="__main__":
    main()
