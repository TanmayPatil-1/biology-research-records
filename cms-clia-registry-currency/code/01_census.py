#!/usr/bin/env python3
"""CMS CLIA registry-currency census, Q4 2025-Q3 2026.

Streams the quarterly CMS Provider of Services File - Clinical Laboratories
CSVs from data.cms.gov (needed columns only, in chunks) and writes
AGGREGATES ONLY (results.json). No row-level data are saved; laboratory
identifiers are held only as salted hashes in memory to compute
cross-quarter transition counts, then discarded.

Definitions (every denominator):
  rows            = all records in the quarterly file (active + terminated
                    history back to the 1990s).
  active-coded    = PGM_TRMNTN_CD == '00' AND CLIA_TRMNTN_CD == '00'
                    (data dictionary: 00 = ACTIVE PROVIDER for both fields).
  expired         = active-coded AND TRMNTN_EXPRTN_DT < period_end, where
                    period_end is the calendar quarter-end date. For active
                    labs the dictionary defines TRMNTN_EXPRTN_DT as "the
                    expiration date of the current CLIA certificate".
                    days_past = (period_end - expiration).days (>=1).
  term_days       = TRMNTN_EXPRTN_DT - CRTFCT_EFCTV_DT ("start date of the
                    certificate"). Certificates are valid <=2 years
                    (42 CFR 493.37/45/47/49/61), so term > 761 days
                    (2 years + 31 days) is the long-term flag.
  certificate types (CRTFCT_TYPE_CD): 1=Compliance, 2=Waiver,
                    3=Accreditation, 4=PPM, 9=Registration.
  exempt class    = CURRENT_CLIA_LAB_CLSFCTN_CD: 00=CLIA lab,
                    05=CLIA-exempt lab, 10=VA lab.

Registry currency as published is NOT evidence of illegal testing or
patient harm: renewal-in-process and snapshot lag are benign explanations,
especially for recent expirations. QCOR (weekly, active-only) is the
authoritative current-status check.

Requires: pandas. Usage: python3 code/01_census.py [output.json]
(default: results/results.json in this package)
Note: CMS bandwidth is slow (~0.35 MB/s/connection observed 2026-12-30);
four quarters in parallel took ~15 minutes.
"""
import collections, hashlib, json, os, sys
from datetime import date

QUARTERS = [
    ("Q4_2025", date(2025, 12, 31),
     "https://data.cms.gov/sites/default/files/2026-06/6d3223d7-b015-4400-8e38-34f4d596e7d8/POS_CLIA_Q4_2025.csv"),
    ("Q1_2026", date(2026, 3, 31),
     "https://data.cms.gov/sites/default/files/2026-06/0c33e40b-2941-4653-979d-658b28afb523/POS_CLIA_Q1_2026.csv"),
    ("Q2_2026", date(2026, 6, 30),
     "https://data.cms.gov/sites/default/files/2026-07/633ce84d-b9ba-4ef2-aff5-d5cde49db4c6/Clia_DATA.Q2_2026.csv"),
    ("Q3_2026", date(2026, 9, 30),
     "https://data.cms.gov/sites/default/files/2026-10/fb46beda-9e19-4141-882e-7da5fd35b6da/Clia_Data.Q3_2026.csv"),
]
TYPES = {"1": "Compliance", "2": "Waiver", "3": "Accreditation",
         "4": "PPM", "9": "Registration"}
SALT = "cms-clia-registry-currency"  # in-memory hashing only; hashes never written out
COLS = ["PRVDR_NUM", "STATE_CD", "PGM_TRMNTN_CD", "TRMNTN_EXPRTN_DT",
        "CMPLNC_STUS_CD", "GNRL_FAC_TYPE_CD", "CRTFCT_EFCTV_DT",
        "CRTFCT_MAIL_DT", "CRTFCT_TYPE_CD", "CURRENT_CLIA_LAB_CLSFCTN_CD",
        "CLIA_TRMNTN_CD"] + [f"{a}_ACRDTD_Y_MATCH_SW" for a in
                             ("A2LA", "AABB", "AOA", "ASHI", "CAP", "COLA", "JCAHO")]

def bucket(d):
    return ("1-30d" if d <= 30 else "31-90d" if d <= 90 else
            "91-180d" if d <= 180 else "181-365d" if d <= 365 else
            "366-730d" if d <= 730 else ">730d")

def analyse(label, period_end, url):
    import pandas as pd
    c = collections.Counter()
    by_type, by_type_exp, by_type_exp90 = (collections.Counter() for _ in range(3))
    by_state, by_state_exp90 = collections.Counter(), collections.Counter()
    by_fac, by_fac_exp90 = collections.Counter(), collections.Counter()
    by_class, by_class_exp = collections.Counter(), collections.Counter()
    buckets, termlens = collections.Counter(), collections.Counter()
    longterm_by_type, longterm_eff_decade = collections.Counter(), collections.Counter()
    longterm_mail_recent = collections.Counter()
    exp_compliance_status, exp_accreditor_match = collections.Counter(), collections.Counter()
    exp_term_normal = collections.Counter()
    seen_ids = set(); dup = 0
    max_mail = max_eff = None
    status = {}
    pe = pd.Timestamp(period_end)
    for df in pd.read_csv(url, usecols=COLS, dtype=str, chunksize=100000,
                          keep_default_na=False):
        c["rows"] += len(df)
        df["_h"] = [hashlib.sha256((SALT + v).encode()).hexdigest()[:16]
                    for v in df["PRVDR_NUM"]]
        for h in df["_h"]:
            if h in seen_ids:
                dup += 1
            seen_ids.add(h)
        for col in ("TRMNTN_EXPRTN_DT", "CRTFCT_EFCTV_DT", "CRTFCT_MAIL_DT"):
            df[col] = pd.to_datetime(df[col], format="%Y%m%d", errors="coerce")
        active = ((df["PGM_TRMNTN_CD"].str.strip() == "00")
                  & (df["CLIA_TRMNTN_CD"].str.strip() == "00"))
        term = df[~active]
        for h, code, exp in zip(term["_h"], term["CLIA_TRMNTN_CD"],
                                term["TRMNTN_EXPRTN_DT"]):
            status[h] = ("terminated", code.strip(),
                         "" if pd.isna(exp) else str(exp.date()))
        a = df[active].copy()
        c["active"] += len(a)
        a["t"] = a["CRTFCT_TYPE_CD"].str.strip()
        by_type.update(a["t"]); by_state.update(a["STATE_CD"].str.strip())
        by_fac.update(a["GNRL_FAC_TYPE_CD"].str.strip())
        by_class.update(a["CURRENT_CLIA_LAB_CLSFCTN_CD"].str.strip())
        if a["CRTFCT_MAIL_DT"].notna().any():
            m = a["CRTFCT_MAIL_DT"].max()
            max_mail = m if max_mail is None or m > max_mail else max_mail
        if a["CRTFCT_EFCTV_DT"].notna().any():
            m = a["CRTFCT_EFCTV_DT"].max()
            max_eff = m if max_eff is None or m > max_eff else max_eff
        c["active_mail_after_period_end"] += int((a["CRTFCT_MAIL_DT"] > pe).sum())
        c["active_eff_after_period_end"] += int((a["CRTFCT_EFCTV_DT"] > pe).sum())
        c["active_no_exp_date"] += int(a["TRMNTN_EXPRTN_DT"].isna().sum())
        c["active_no_eff_date"] += int(a["CRTFCT_EFCTV_DT"].isna().sum())
        a["days_past"] = (pe - a["TRMNTN_EXPRTN_DT"]).dt.days
        a["term"] = (a["TRMNTN_EXPRTN_DT"] - a["CRTFCT_EFCTV_DT"]).dt.days
        termlens.update(a["term"].dropna().astype(int))
        c["eff_after_exp"] += int((a["term"] < 0).sum())
        e = a[a["days_past"] >= 1]
        c["expired"] += len(e)
        by_type_exp.update(e["t"])
        by_class_exp.update(e["CURRENT_CLIA_LAB_CLSFCTN_CD"].str.strip())
        buckets.update(bucket(int(d)) for d in e["days_past"])
        e90 = e[e["days_past"] > 90]
        c["expired_gt90d"] += len(e90)
        by_type_exp90.update(e90["t"])
        by_state_exp90.update(e90["STATE_CD"].str.strip())
        by_fac_exp90.update(e90["GNRL_FAC_TYPE_CD"].str.strip())
        c["expired_gt365d"] += int((e["days_past"] > 365).sum())
        c["expired_gt730d"] += int((e["days_past"] > 730).sum())
        c["expired_mail_after_expiration"] += int(
            (e["CRTFCT_MAIL_DT"] > e["TRMNTN_EXPRTN_DT"]).sum())
        exp_compliance_status.update(
            e.loc[e["t"] == "1", "CMPLNC_STUS_CD"].str.strip().replace("", "(blank)"))
        ea = e[e["t"] == "3"]
        if len(ea):
            match = (ea[[f"{x}_ACRDTD_Y_MATCH_SW" for x in
                         ("A2LA", "AABB", "AOA", "ASHI", "CAP", "COLA", "JCAHO")]]
                     .apply(lambda s: s.str.strip() == "Y").any(axis=1))
            exp_accreditor_match["any_match_Y"] += int(match.sum())
            exp_accreditor_match["no_match_Y"] += int((~match).sum())
        exp_term_normal["term_700_761d"] += int(e["term"].between(700, 761).sum())
        exp_term_normal["term_other"] += int((~e["term"].between(700, 761)).sum())
        lt = a[a["term"] > 761]
        c["term_gt2y31d"] += len(lt)
        c["term_gt2y31d_not_expired"] += int((lt["days_past"] < 1).sum())
        longterm_by_type.update(lt["t"])
        longterm_eff_decade.update(
            (lt["CRTFCT_EFCTV_DT"].dt.year // 10 * 10).dropna().astype(int))
        recent = (pe - lt["CRTFCT_MAIL_DT"]).dt.days <= 761
        longterm_mail_recent["mail_within_761d_of_period_end"] += int(recent.sum())
        longterm_mail_recent["mail_older"] += int(
            (lt["CRTFCT_MAIL_DT"].notna() & ~recent).sum())
        longterm_mail_recent["no_mail_date"] += int(lt["CRTFCT_MAIL_DT"].isna().sum())
        for h, t, exp, dp in zip(a["_h"], a["t"], a["TRMNTN_EXPRTN_DT"],
                                 a["days_past"]):
            status[h] = ("active_no_exp" if pd.isna(exp) else
                         "active_expired_gt90" if dp > 90 else
                         "active_expired_le90" if dp >= 1 else "active_current",
                         t, "" if pd.isna(exp) else str(exp.date()))
    total_tl = sum(termlens.values())
    def pct(p):
        need, acc = total_tl * p, 0
        for tl in sorted(termlens):
            acc += termlens[tl]
            if acc >= need:
                return tl
    out = {
        "quarter": label, "period_end": str(period_end), "source_url": url,
        "counts": dict(c), "duplicate_provider_numbers": dup,
        "max_certificate_mail_date_active":
            None if max_mail is None else str(max_mail.date()),
        "max_certificate_effective_date_active":
            None if max_eff is None else str(max_eff.date()),
        "active_by_cert_type":
            {TYPES.get(k, k): v for k, v in sorted(by_type.items())},
        "expired_by_cert_type":
            {TYPES.get(k, k): v for k, v in sorted(by_type_exp.items())},
        "expired_gt90_by_cert_type":
            {TYPES.get(k, k): v for k, v in sorted(by_type_exp90.items())},
        "expired_buckets_days_past": dict(buckets),
        "active_by_lab_class": dict(by_class),
        "expired_by_lab_class": dict(by_class_exp),
        "term_days_common": termlens.most_common(8),
        "term_days_quantiles":
            {str(p): pct(p) for p in (0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99)},
        "longterm_by_cert_type":
            {TYPES.get(k, k): v for k, v in sorted(longterm_by_type.items())},
        "longterm_effective_decade":
            {str(k): v for k, v in sorted(longterm_eff_decade.items())},
        "longterm_mail_recency": dict(longterm_mail_recent),
        "expired_compliance_status_code": dict(exp_compliance_status),
        "expired_accreditation_accreditor_match": dict(exp_accreditor_match),
        "expired_term_length_class": dict(exp_term_normal),
        "state_expired_gt90_rate_top": sorted(
            ((s, by_state_exp90[s], by_state[s],
              round(100 * by_state_exp90[s] / by_state[s], 3))
             for s in by_state if by_state[s] >= 1000),
            key=lambda x: -x[3])[:10],
        "facility_expired_gt90": {k: [by_fac_exp90[k], by_fac[k]]
                                  for k in sorted(by_fac) if by_fac_exp90[k]},
    }
    return out, status

def transitions(prev, curr):
    """Where did last quarter's >90d-expired active labs go? Aggregates only."""
    dest = collections.Counter(); same_exp = collections.Counter()
    for h, (st, t, exp) in prev.items():
        if st != "active_expired_gt90":
            continue
        if h not in curr:
            dest["absent_next_quarter"] += 1
        else:
            dest[curr[h][0]] += 1
            same_exp["same_expiration_date" if curr[h][2] == exp
                     else "different_expiration_date"] += 1
    origin = collections.Counter()
    for h, (st, t, exp) in curr.items():
        if st != "active_expired_gt90":
            continue
        origin[prev[h][0] if h in prev else "absent_prev_quarter"] += 1
    return {"prev_gt90_destination": dict(dest),
            "prev_gt90_expiration_date": dict(same_exp),
            "curr_gt90_origin": dict(origin)}

if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=4) as ex:
        analysed = [f.result() for f in
                    [ex.submit(analyse, *q) for q in QUARTERS]]
    results, prev_status, prev_label = [], None, None
    for (label, _, _), (out, status) in zip(QUARTERS, analysed):
        if prev_status is not None:
            out["transition_from_" + prev_label] = transitions(prev_status, status)
        results.append(out)
        prev_status, prev_label = status, label
        print(label, json.dumps(out["counts"]), file=sys.stderr)
    payload = {"generated": date.today().isoformat(), "quarters": results}
    dest = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "results", "results.json")
    with open(dest, "w") as f:
        json.dump(payload, f, indent=1)
    print(f"wrote {dest}", file=sys.stderr)
