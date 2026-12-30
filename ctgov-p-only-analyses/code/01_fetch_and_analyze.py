#!/usr/bin/env python3
"""P-only analysis-row census. ClinicalTrials.gov API v2.

Universe (fixed before querying): interventional studies,
HasResults=true, results first posted 2018-01-01..2025-12-31, fetched in
16 half-year chunks. A row is p-bearing if pValue is present/non-blank;
p-only if it also has neither an effect estimate (paramType+paramValue)
nor a CI (both limits). P-only is a PERMITTED reporting route
(42 CFR 11.48); aggregates describe reporting completeness only.

Usage:
  01_fetch_and_analyze.py SCRATCH_DIR RESULTS_DIR [FROZEN_SUMMARY_JSON]
  01_fetch_and_analyze.py --self-test

Writes aggregates only (aggregates.json, tables_fresh.csv) to RESULTS_DIR.
No trial-level rows are written anywhere. Standard library only.
Polite bounded API use: sequential pagination, pause between requests,
hard stop on HTTP 429.
"""
import collections
import csv
import json
import math
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://clinicaltrials.gov/api/v2/studies"
NI_EXCLUDE_BROAD = {"NON_INFERIORITY", "EQUIVALENCE", "OTHER"}


def present(v):
    return v is not None and str(v).strip() != ""


def wilson(n, d):
    if not d:
        return None
    p, z = n / d, 1.96
    den = 1 + z * z / d
    c = (p + z * z / (2 * d)) / den
    h = z * math.sqrt(p * (1 - p) / d + z * z / (4 * d * d)) / den
    return [round(100 * (c - h), 2), round(100 * (c + h), 2)]


def rate(n, d):
    return {"numerator": n, "denominator": d,
            "percent": round(100 * n / d, 2) if d else None,
            "wilson95": wilson(n, d)}


class Aggregator:
    """Streaming aggregate counters; holds no trial-level rows."""

    def __init__(self):
        self.trials = 0
        self.outcomes = collections.Counter()
        self.analyses = 0
        self.cells = collections.defaultdict(lambda: [0, 0])  # key -> [p_only, p_bearing]
        self.no_ci = 0
        self.ci_without_estimate = 0
        self.trials_any_p_only = 0
        self.trials_any_clean = 0
        self.trials_any_clean_p_only = 0
        # clean-broad standardization cells: (sponsor, phase, status, size) -> [p_only, p_bearing]
        self.std_cells = collections.defaultdict(lambda: [0, 0])

    def _add(self, key, p_only):
        c = self.cells[key]
        c[1] += 1
        c[0] += 1 if p_only else 0

    def add_study(self, s):
        ps = s.get("protocolSection", {}) or {}
        sponsor = ((ps.get("sponsorCollaboratorsModule", {}) or {})
                   .get("leadSponsor", {}) or {}).get("class") or "MISSING"
        design = ps.get("designModule", {}) or {}
        phases = design.get("phases") or []
        phase = phases[0] if phases else "MISSING"
        status = (ps.get("statusModule", {}) or {}).get("overallStatus") or "MISSING"
        enr = (design.get("enrollmentInfo", {}) or {}).get("count")
        size = ("missing" if enr is None else
                "<100" if enr < 100 else "100-499" if enr < 500 else ">=500")
        status3 = status if status in ("COMPLETED", "TERMINATED") else "OTHER_STATUS"
        rfp = ((ps.get("statusModule", {}) or {})
               .get("resultsFirstPostDateStruct", {}) or {}).get("date", "")
        year = int(rfp[:4]) if rfp[:4].isdigit() else None
        era = (None if year is None else
               "2018-19" if year <= 2019 else "2020-21" if year <= 2021
               else "2022-23" if year <= 2023 else "2024-25")

        self.trials += 1
        trial_p_only = trial_clean = trial_clean_p_only = False
        om = ((s.get("resultsSection", {}) or {})
              .get("outcomeMeasuresModule", {}) or {})
        for outcome in om.get("outcomeMeasures", []) or []:
            otype = outcome.get("type") or "MISSING"
            self.outcomes[otype] += 1
            for a in outcome.get("analyses", []) or []:
                self.analyses += 1
                if not present(a.get("pValue")):
                    continue
                estimate = present(a.get("paramType")) and present(a.get("paramValue"))
                ci = present(a.get("ciLowerLimit")) and present(a.get("ciUpperLimit"))
                p_only = not estimate and not ci
                if not ci:
                    self.no_ci += 1
                if ci and not estimate:
                    self.ci_without_estimate += 1
                trial_p_only = trial_p_only or p_only
                groups = a.get("groupIds") or []
                ni = a.get("nonInferiorityType")
                method = (a.get("statisticalMethod") or "").lower()
                clean_broad = (otype in ("PRIMARY", "SECONDARY")
                               and len(groups) >= 2
                               and ni not in NI_EXCLUDE_BROAD
                               and "descriptive" not in method)
                clean_strict = (otype == "PRIMARY" and len(groups) >= 2
                                and ni == "SUPERIORITY")
                self._add("all", p_only)
                if otype == "PRIMARY":
                    self._add("primary", p_only)
                if clean_strict:
                    self._add("clean_strict", p_only)
                if clean_broad:
                    trial_clean = True
                    trial_clean_p_only = trial_clean_p_only or p_only
                    self._add("clean_broad", p_only)
                    self._add(f"clean_sponsor:{sponsor}", p_only)
                    self._add(f"clean_phase:{phase}", p_only)
                    self._add(f"clean_status:{status}", p_only)
                    self._add(f"clean_size:{size}", p_only)
                    if era:
                        self._add(f"clean_era:{era}", p_only)
                    if year:
                        self._add(f"clean_year:{year}", p_only)
                    c = self.std_cells[(sponsor, phase, status3, size)]
                    c[1] += 1
                    c[0] += 1 if p_only else 0
                else:
                    self._add("excluded_from_clean", p_only)
        self.trials_any_p_only += 1 if trial_p_only else 0
        self.trials_any_clean += 1 if trial_clean else 0
        self.trials_any_clean_p_only += 1 if trial_clean_p_only else 0

    def standardized(self, sponsor):
        """Direct standardization to pooled phase x status x size mix
        of clean-broad p-bearing rows (all sponsor classes)."""
        pooled = collections.defaultdict(int)
        total = 0
        for (sp, ph, st, sz), (_, d) in self.std_cells.items():
            pooled[(ph, st, sz)] += d
            total += d
        if not total:
            return None
        acc = 0.0
        for key, d in pooled.items():
            n_s, d_s = self.std_cells.get((sponsor,) + key, [0, 0])
            if d_s:
                acc += (d / total) * (n_s / d_s)
        return round(100 * acc, 2)

    def summary(self):
        def cell(k):
            n, d = self.cells.get(k, [0, 0])
            return rate(n, d)
        out = {
            "trials": self.trials,
            "outcome_measures": dict(self.outcomes),
            "analyses": self.analyses,
            "p_only_all_p_bearing": cell("all"),
            "no_ci_all_p_bearing": rate(self.no_ci, self.cells["all"][1]),
            "ci_without_estimate": self.ci_without_estimate,
            "p_only_clean_broad": cell("clean_broad"),
            "p_only_clean_strict": cell("clean_strict"),
            "p_only_primary": cell("primary"),
            "p_only_excluded_from_clean": cell("excluded_from_clean"),
            "trials_any_p_only": rate(self.trials_any_p_only, self.trials),
            "trials_any_clean_p_only_of_any_clean":
                rate(self.trials_any_clean_p_only, self.trials_any_clean),
            "standardized_clean_percent": {
                sp: self.standardized(sp) for sp in ("OTHER", "INDUSTRY")},
            "strata_clean_broad": {
                k: rate(*v) for k, v in sorted(self.cells.items())
                if k.startswith("clean_") and k not in
                ("clean_broad", "clean_strict")},
        }
        so, si = (out["standardized_clean_percent"]["OTHER"],
                  out["standardized_clean_percent"]["INDUSTRY"])
        out["standardized_clean_difference_pp"] = (
            round(so - si, 2) if so is not None and si is not None else None)
        return out


def get_json(url):
    req = urllib.request.Request(
        url, headers={"User-Agent": "biology-research-records-reproduce/1.0"})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                raise RuntimeError("HTTP 429 rate limit - hard stop")
            print("retry", attempt, e, flush=True)
            time.sleep(5 * (attempt + 1))
        except Exception as e:  # noqa: BLE001 - bounded retry, then raise
            print("retry", attempt, e, flush=True)
            time.sleep(5 * (attempt + 1))
    raise RuntimeError("fetch failed: " + url)


def fetch_chunk(agg, start, end):
    filt = ("AREA[StudyType]INTERVENTIONAL AND AREA[HasResults]true "
            f"AND AREA[ResultsFirstPostDate]RANGE[{start},{end}]")
    token, total, seen = None, None, 0
    while True:
        params = {"countTotal": "true", "pageSize": 1000, "format": "json",
                  "filter.advanced": filt,
                  "fields": ("NCTId,OverallStatus,ResultsFirstPostDate,"
                             "LeadSponsorClass,Phase,EnrollmentCount,"
                             "OutcomeMeasureType,OutcomeAnalysisParamType,"
                             "OutcomeAnalysisParamValue,"
                             "OutcomeAnalysisStatisticalMethod,"
                             "OutcomeAnalysisPValue,"
                             "OutcomeAnalysisCILowerLimit,"
                             "OutcomeAnalysisCIUpperLimit,"
                             "OutcomeAnalysisNonInferiorityType,"
                             "OutcomeAnalysisGroupId")}
        if token:
            params["pageToken"] = token
        data = get_json(BASE + "?" + urllib.parse.urlencode(params))
        if total is None:
            total = data.get("totalCount")
        for study in data.get("studies", []):
            agg.add_study(study)
            seen += 1
        token = data.get("nextPageToken")
        if not token:
            break
        time.sleep(0.3)
    print(start, end, "fetched", seen, "totalCount", total, flush=True)
    if total is not None and seen != total:
        print(f"WARNING: chunk {start}..{end} seen {seen} != totalCount {total}",
              flush=True)
    return seen


def half_year_chunks():
    chunks = []
    for y in range(2018, 2026):
        chunks.append((f"{y}-01-01", f"{y}-06-30"))
        chunks.append((f"{y}-07-01", f"{y}-12-31"))
    return chunks


def self_test():
    def study(analyses, otype="PRIMARY", sponsor="INDUSTRY"):
        return {"protocolSection": {
                    "sponsorCollaboratorsModule": {"leadSponsor": {"class": sponsor}},
                    "designModule": {"phases": ["PHASE3"],
                                     "enrollmentInfo": {"count": 200}},
                    "statusModule": {"overallStatus": "COMPLETED",
                                     "resultsFirstPostDateStruct": {"date": "2024-03-01"}}},
                "resultsSection": {"outcomeMeasuresModule": {"outcomeMeasures": [
                    {"type": otype, "analyses": analyses}]}}}
    agg = Aggregator()
    agg.add_study(study([{"pValue": "0.03", "groupIds": ["a", "b"],
                          "nonInferiorityType": "SUPERIORITY",
                          "statisticalMethod": "t-test"}]))  # p-only clean
    agg.add_study(study([{"pValue": "0.01", "paramType": "MEAN_DIFFERENCE",
                          "paramValue": "1.2", "ciLowerLimit": "0.4",
                          "ciUpperLimit": "2.0", "groupIds": ["a", "b"],
                          "nonInferiorityType": "SUPERIORITY",
                          "statisticalMethod": "ANCOVA"}],
                        sponsor="OTHER"))  # estimate+CI
    agg.add_study(study([{"paramType": "ODDS_RATIO", "paramValue": "2.0"}],
                        otype="SECONDARY"))  # no p-value: not p-bearing
    s = agg.summary()
    assert s["trials"] == 3 and s["analyses"] == 3, s
    assert s["p_only_all_p_bearing"]["numerator"] == 1
    assert s["p_only_all_p_bearing"]["denominator"] == 2
    assert s["p_only_clean_broad"]["percent"] == 50.0
    assert s["ci_without_estimate"] == 0
    print("self-test OK:", json.dumps(s["p_only_all_p_bearing"]))


def main(argv):
    if argv[1:] == ["--self-test"]:
        self_test()
        return 0
    if len(argv) not in (3, 4):
        raise SystemExit("usage: 01_fetch_and_analyze.py SCRATCH_DIR RESULTS_DIR "
                         "[FROZEN_SUMMARY_JSON] | --self-test")
    scratch, results = os.path.abspath(argv[1]), os.path.abspath(argv[2])
    os.makedirs(scratch, exist_ok=True)
    os.makedirs(results, exist_ok=True)
    agg = Aggregator()
    for start, end in half_year_chunks():
        fetch_chunk(agg, start, end)
        time.sleep(0.5)
    summary = agg.summary()
    with open(os.path.join(results, "aggregates.json"), "w") as fh:
        json.dump(summary, fh, indent=2)
    with open(os.path.join(results, "tables_fresh.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["estimand", "numerator", "denominator", "percent",
                    "ci_low", "ci_high"])
        for key, val in summary.items():
            if isinstance(val, dict) and "numerator" in val:
                ci = val["wilson95"] or ["", ""]
                w.writerow([key, val["numerator"], val["denominator"],
                            val["percent"], ci[0], ci[1]])
        for key, val in summary["strata_clean_broad"].items():
            ci = val["wilson95"] or ["", ""]
            w.writerow([key, val["numerator"], val["denominator"],
                        val["percent"], ci[0], ci[1]])
    print(json.dumps({k: summary[k] for k in
                      ("trials", "p_only_all_p_bearing", "p_only_clean_broad",
                       "p_only_clean_strict", "p_only_primary")}, indent=2))
    if len(argv) == 4 and os.path.exists(argv[3]):
        frozen = json.load(open(argv[3]))
        print("\nFrozen (2026-12-30) vs fresh - drift is expected:")
        for key in ("p_only_all_p_bearing", "p_only_clean_broad",
                    "p_only_clean_strict", "p_only_primary"):
            f = frozen["headline"][key]["percent"]
            n = summary[key]["percent"]
            print(f"  {key}: frozen {f}%  fresh {n}%  "
                  f"{'MATCH' if f == n else 'DRIFT'}")
        fstd = frozen["sponsor_clean_broad_descriptive_only_not_a_quality_ranking"]["standardized_phase_status_size_percent"]
        for sp in ("OTHER", "INDUSTRY"):
            n = summary["standardized_clean_percent"][sp]
            print(f"  standardized_{sp}: frozen {fstd[sp]}%  fresh {n}%  "
                  f"{'MATCH' if fstd[sp] == n else 'DRIFT'}")
    print("Aggregates written to", results)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
