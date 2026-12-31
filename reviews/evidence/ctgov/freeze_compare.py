"""Compare the new aggregate-only downloads to published artifacts at a pinned repository commit."""

import json, sys, hashlib, csv, argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PIN = "38ff4bad6b628b8c9c733d7f1bb213c2ae060559"


def confirm(root: Path):
    out = []

    def original(k):
        path = root / k
        return json.loads(path.read_text())

    def append(name, status, old, new):
        digest = lambda obj: hashlib.sha256(
            json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()
        ).hexdigest()
        assert old == new, name
        out.append(
            dict(
                record=name,
                checked=status,
                canonical_sha256=digest(old),
                fresh_sha256=digest(new),
                match="yes",
            )
        )

    old = original("ipd-unresolved/results/appendix_aggregates.json")
    new = json.loads((ROOT / "appendix/ipd.json").read_text())
    append(
        "ipd-unresolved", "entire appendix including query totals and counts", old, new
    )
    old = original("dmc-field-validity/results/summary.json")["appendix_a"]
    new = json.loads((ROOT / "appendix/dmc.json").read_text())["appendix_a"]
    for d in (old, new):
        d.pop("snapshot_utc")
    append("dmc-field-validity", "Appendix A except live retrieval timestamp", old, new)
    a = original("ctgov-actual-start-date-heaping/results/appendix_aggregates.json")[
        "B_joint_duration_full_census"
    ]["INTERVENTIONAL"]
    old = dict(
        typed=a["n_typed_both_ACTUAL"],
        day_precision_nonnegative=a["overall"]["n_pairs"],
        first_to_last=a["overall"]["joint_start1_pcdlast_n"],
        both_first_all=a["overall"]["joint_start1_pcd1_n"],
        equal_day_later_month=a["overall"]["exact_whole_calendar_months_n"],
    )
    v = json.loads((ROOT / "dates/summary.json").read_text())
    append(
        "ctgov-actual-start-date-heaping",
        "5 interventional date counts only",
        old,
        {k: v[k] for k in old},
    )
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("repo", type=Path, help="Use a checkout of " + PIN)
    rows = confirm(a.parse_args().repo)
    w = csv.DictWriter(sys.stdout, fieldnames=rows[0])
    w.writeheader()
    w.writerows(rows)
