#!/usr/bin/env python3
"""08: Systematic duplicate-registration search over the event-trial cohort.

Closes the reproducibility residual of the 2026-12-29 duplicate search:
exact-key groups (NCT id; normalized brief/official title; org study id
with sponsor and alone; acronym+sponsor; shared secondary ids; numeric
fingerprints enrollment+women+events and women+events+flow arm-split;
sponsor+enrollment+start month), NCT cross-references in
titles/descriptions, scored near-duplicate candidate pairs (blocking on
sponsor / enrollment / rare title token), a shared-RESULT-PMID
duplicate-publication proxy, and worst-case removal impact bounds on
the headline rate / visibility / live-birth / accounted bound.

Snapshot result (2026-12-29, 1,571 event trials): exactly 1
exact-fingerprint pair (the known substudy pair, one member already
removed as the duplicate record in code/07), 0 org-study-id duplicate
groups, 117 near-duplicate candidate pairs (twin/replicate trials on
adjudication), worst-case removal of one record per candidate pair
(92 records, greedy disjoint) moves the rate to 7.29/1,000 and
visibility to 375/1,457 = 25.7%, live-birth AE term 0 unchanged.
Aggregate record: results/table17_duplicate_search.csv (no NCT ids).

Provenance: adapted 2026-12-29 from the audit scripts
(duplicate_audit.py + impact.py) that produced
the snapshot numbers above; checks, scoring, and impact formulas are
carried over unchanged. The adaptation is I/O only:

- cohort inputs are the shipped pipeline's scratch files instead of
  the audit's internal frozen files: <scratch>/event_trials.csv
  (code/01; nct, events_max_period, female_denominator) is required;
  <scratch>/audited_rate_trial_level.csv (code/07; audit_code,
  prim_true_pregnancy) and
  <scratch>/contamination_audit_trial_level.csv (code/03;
  adverse_refined, live_birth_ae, ae_affected_cell_sum) are used when
  present -- without them the search still runs, but audited-rate /
  visibility impact rows are marked not_computed rather than silently
  rebased; <scratch>/flow_details.json.gz (code/07 cache) supplies
  the flow arm-split signature when present;
- registry metadata (org/secondary ids, titles, acronym, lead
  sponsor, start date, enrollment, brief/detailed description,
  RESULT-reference PMIDs) is fetched from the ClinicalTrials.gov
  API v2 in batches of 100 NCT ids and cached at
  <scratch>/duplicate_metadata.json.gz (trial-level, outside the
  package, not redistributed); an existing cache is reused unless
  --refresh-metadata is given, and --metadata-cache accepts a frozen
  cache so the snapshot can be reproduced offline. With --offline
  and no cache the script exits 2 without writing anything; a live
  fetch that is unavailable (connection/timeout error, HTTP 403/429/
  5xx, or invalid JSON, after retries) exits 75 (EX_TEMPFAIL)
  without writing anything. reproduce.sh treats this step as
  must-succeed-for-FULL: exit 2/75 degrades the run to PARTIAL
  (exit 3), while any other failure here (deterministic HTTP error,
  bad/missing inputs, assertion) is a hard failure (exit 1);
- outputs: the aggregate table17 rows are compared against the
  committed results/table17_duplicate_search.csv and never overwrite
  it on drift (a differing rerun writes
  <scratch>/table17_duplicate_search_rerun.csv for re-audit;
  --write-results forces the in-package write, e.g. at a freeze).
  Trial-level audit lists (candidate pairs, NCT cross-references)
  go to scratch only, like every other trial-level file in this
  package; the shipped aggregate table contains no NCT ids.

Adjudication note: candidate pairs are machine-generated for human
reading (titles, org ids, dates, descriptions). The snapshot
adjudication (all 117 pairs twin/replicate or otherwise disjoint;
exact-title groups are sequential-protocol twin trials; the one
shared-protocol pair is an explicitly disjoint regional cohort) was
single-coder and is documented in README Limitations; this script
reproduces the candidate generation and the impact bounds, not the
adjudication. A duplicate with altered counts, dissimilar title,
sponsor-name variant, and no shared id or cross-reference cannot be
excluded in principle; the worst-case bounds quantify its maximum
possible effect. Extension/long-term trials re-enroll parent-cohort
participants: women are counted per trial enrollment, not as unique
women (estimand caveat, not a duplicate correction).
"""
import argparse
import collections
import csv
import gzip
import itertools
import json
import os
import re
import tempfile
import time
from pathlib import Path

import requests

PKG = Path(__file__).resolve().parent.parent
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
            or Path(tempfile.gettempdir()) / "pregnancy-registry-silence-scratch")
RESULTS = PKG / "results"
API = "https://clinicaltrials.gov/api/v2/studies"
H = {"User-Agent": "pregnancy-registry-silence research (polite batched pull)"}
FIELDS = ("NCTId,OrgStudyId,SecondaryId,BriefTitle,OfficialTitle,Acronym,"
          "LeadSponsorName,StartDate,EnrollmentCount,BriefSummary,"
          "DetailedDescription,ReferencePMID,ReferenceType")
# The one duplicate record already removed from the headline rate
# (code/07 DUPLICATE); used only for a boolean aggregate check.
KNOWN_DUPLICATE = "NCT02563327"


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def norm_id(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


STOP = set("a an the of in for with and or to study trial phase randomized "
           "double blind placebo controlled efficacy safety evaluation "
           "patients subjects treatment".split())


def tokens(s):
    return set(norm(s).split()) - STOP


# ---------------- inputs ----------------
def read_csv_rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def load_cohort(event_trials, audited_path, ae_path, flow_cache):
    if not event_trials.exists():
        raise SystemExit(f"{event_trials} not found (run "
                         "code/01_fetch_and_primary.py first)")
    rows, seen = [], set()
    for r in read_csv_rows(event_trials):
        nct = r["nct"].strip()
        if nct in seen:
            raise SystemExit(f"{event_trials}: duplicate NCT row {nct}")
        seen.add(nct)
        denom = (r.get("female_denominator") or "").strip()
        rows.append({
            "nct": nct,
            "events_max_i": int(float(r["events_max_period"])),
            "female_f": float(denom) if denom else None,
            # filled below when the code/07 / code/03 files are present
            "prim_true_i": None, "audit_code": None,
            "adverse_refined": None, "live_birth_ae": None, "cell": None,
            "arm_sig": None,
        })
    by = {r["nct"]: r for r in rows}
    have = {"audited": False, "ae": False, "flow": False}
    if audited_path.exists():
        for r in read_csv_rows(audited_path):
            if r["nct"] in by:
                by[r["nct"]]["prim_true_i"] = int(float(r["prim_true_pregnancy"]))
                by[r["nct"]]["audit_code"] = r["audit_code"]
        have["audited"] = all(r["prim_true_i"] is not None for r in rows)
    if ae_path.exists():
        for r in read_csv_rows(ae_path):
            if r["nct"] in by:
                by[r["nct"]]["adverse_refined"] = int(float(r["adverse_refined"]))
                by[r["nct"]]["live_birth_ae"] = int(float(r["live_birth_ae"]))
                by[r["nct"]]["cell"] = int(float(r["ae_affected_cell_sum"]))
        have["ae"] = all(r["adverse_refined"] is not None for r in rows)
    if flow_cache.exists():
        # flow arm-split signature: sorted pregnan* arm counts (all periods)
        with gzip.open(flow_cache, "rt") as f:
            flow = json.load(f)
        for s in flow:
            nct = s["protocolSection"]["identificationModule"]["nctId"]
            if nct not in by:
                continue
            pf = (s.get("resultsSection") or {}).get("participantFlowModule") or {}
            arm_counts = []
            for per in pf.get("periods") or []:
                for dw in per.get("dropWithdraws") or []:
                    if re.search(r"pregnan", dw.get("type", ""), re.I):
                        for rs in dw.get("reasons") or []:
                            n = int(float(rs.get("numSubjects") or 0))
                            if n > 0:
                                arm_counts.append(n)
            by[nct]["arm_sig"] = tuple(sorted(arm_counts, reverse=True))
        have["flow"] = any(r["arm_sig"] is not None for r in rows)
    return rows, by, have


# Exit 75 (EX_TEMPFAIL): registry-metadata fetch unavailable.
# reproduce.sh degrades only exit 2 (offline/no cache) and exit 75
# to PARTIAL; every other non-zero exit is a deterministic hard
# failure (exit 1), so a bug cannot hide as an optional skip.
FETCH_UNAVAILABLE_EXIT = 75


def get(params, tries=4):
    for i in range(tries):
        try:
            r = requests.get(API, params=params, headers=H, timeout=180)
        except (requests.ConnectionError, requests.Timeout,
                requests.exceptions.ChunkedEncodingError) as e:
            # Transient transport failure; other RequestExceptions
            # (bad URL/schema/header: programming errors) propagate
            # and exit 1. Do not print params: they carry NCT ids.
            print(f" fetch error try{i + 1}: {type(e).__name__}",
                  flush=True)
        else:
            if r.status_code == 200:
                try:
                    return r.json()
                except ValueError:
                    print(f" invalid JSON try{i + 1}", flush=True)
            elif r.status_code in (403, 429) or r.status_code >= 500:
                # Blocked / rate-limited / server error: unavailable.
                print(f" HTTP {r.status_code} try{i + 1}: "
                      f"{r.text[:200]}", flush=True)
            else:
                # Deterministic client error (e.g. 400 bad request):
                # retrying cannot help and degrading would hide a bug.
                raise SystemExit(
                    f"registry metadata fetch failed deterministically: "
                    f"HTTP {r.status_code}: {r.text[:200]}")
        if i + 1 < tries:
            time.sleep(5 * (i + 1))
    print("registry metadata fetch unavailable after "
          f"{tries} tries; nothing written", flush=True)
    raise SystemExit(FETCH_UNAVAILABLE_EXIT)


def load_metadata(ncts, cache_path, refresh, offline):
    if cache_path.exists() and not refresh:
        print(f"using cached registry metadata: {cache_path} "
              "(--refresh-metadata to refetch live)")
        with gzip.open(cache_path, "rt") as f:
            studies = json.load(f)
    elif offline:
        print(f"offline and no metadata cache at {cache_path}: "
              "duplicate search needs registry metadata "
              "(org/secondary ids, titles, sponsors); nothing written")
        raise SystemExit(2)
    else:
        studies = []
        for i in range(0, len(ncts), 100):
            batch = ncts[i:i + 100]
            d = get({"filter.ids": ",".join(batch), "format": "json",
                     "pageSize": 1000, "fields": FIELDS})
            studies += d.get("studies", [])
            print(f"batch {i // 100 + 1}/{(len(ncts) + 99) // 100} "
                  f"cum={len(studies)}", flush=True)
            time.sleep(0.3)
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        tmp = cache_path.with_suffix(cache_path.suffix + ".tmp")
        with gzip.open(tmp, "wt") as f:
            json.dump(studies, f)
        tmp.rename(cache_path)
        print("saved", len(studies), "->", cache_path)
    meta = {}
    for s in studies:
        p = s["protocolSection"]
        im = p["identificationModule"]
        sm = p.get("statusModule") or {}
        sp = p.get("sponsorCollaboratorsModule") or {}
        desc = p.get("descriptionModule") or {}
        refs = (p.get("referencesModule") or {}).get("references") or []
        meta[im["nctId"]] = {
            "org_id": (im.get("orgStudyIdInfo") or {}).get("id", ""),
            "secondary_ids": [x.get("id", "")
                              for x in im.get("secondaryIdInfos") or []],
            "brief_title": im.get("briefTitle", ""),
            "official_title": im.get("officialTitle", ""),
            "acronym": im.get("acronym", ""),
            "sponsor": (sp.get("leadSponsor") or {}).get("name", ""),
            "start": (sm.get("startDateStruct") or {}).get("date", ""),
            "enrollment_i": ((p.get("designModule") or {})
                             .get("enrollmentInfo") or {}).get("count"),
            "desc_text": (desc.get("briefSummary", "") + " "
                          + desc.get("detailedDescription", "")),
            "result_pmids": sorted({x["pmid"] for x in refs
                                    if x.get("pmid")
                                    and x.get("type") == "RESULT"}),
        }
    missing = [n for n in ncts if n not in meta]
    if missing:
        raise SystemExit(f"metadata missing for {len(missing)} cohort "
                         f"trials (first: {missing[:5]}); refusing to "
                         "treat them as non-duplicates -- refresh the "
                         "cache or check the cohort file")
    return meta


# ---------------- duplicate checks ----------------
def exact_groups(rows):
    def groups(keyfn, min_len=1):
        g = collections.defaultdict(list)
        for r in rows:
            k = keyfn(r)
            if k and (not isinstance(k, (str, tuple))
                      or len(str(k)) >= min_len):
                g[k].append(r["nct"])
        return {str(k): sorted(v) for k, v in g.items() if len(v) > 1}

    exact = {}
    exact["nct_id"] = groups(lambda r: r["nct"])
    exact["exact_normalized_brief_title"] = groups(
        lambda r: norm(r.get("brief_title")))
    exact["exact_normalized_official_title"] = groups(
        lambda r: norm(r.get("official_title")), 20)
    exact["org_study_id_plus_sponsor"] = groups(
        lambda r: (norm_id(r.get("sponsor")), norm_id(r.get("org_id")))
        if len(norm_id(r.get("org_id"))) >= 3 else None)
    exact["org_study_id_alone_len>=6"] = groups(
        lambda r: norm_id(r.get("org_id"))
        if len(norm_id(r.get("org_id"))) >= 6 else None)
    exact["acronym_plus_sponsor"] = groups(
        lambda r: (norm_id(r.get("sponsor")), norm_id(r.get("acronym")))
        if len(norm_id(r.get("acronym"))) >= 3 else None)
    sec = collections.defaultdict(list)
    for r in rows:
        for sid in r.get("secondary_ids") or []:
            if len(norm_id(sid)) >= 4:
                sec[norm_id(sid)].append(r["nct"])
    exact["secondary_id_shared"] = {k: sorted(set(v)) for k, v in sec.items()
                                    if len(set(v)) > 1}
    # numeric fingerprints (events>=2 / >=5 floors avoid trivial
    # low-event collisions dominating)
    exact["fingerprint_enroll_female_eventsmax_primtrue_ev>=2"] = groups(
        lambda r: (r["enrollment_i"], r["female_f"], r["events_max_i"],
                   r["prim_true_i"])
        if r["events_max_i"] >= 2 and r["female_f"]
        and r["prim_true_i"] is not None else None)
    exact["fingerprint_enroll_female_eventsmax_ev>=5"] = groups(
        lambda r: (r["enrollment_i"], r["female_f"], r["events_max_i"])
        if r["events_max_i"] >= 5 and r["female_f"] else None)
    exact["fingerprint_female_eventsmax_armsig_ev>=5"] = groups(
        lambda r: (r["female_f"], r["events_max_i"], r.get("arm_sig"))
        if r["events_max_i"] >= 5 and r["female_f"]
        and len(r.get("arm_sig") or ()) >= 2 else None)
    exact["sponsor_enrollment_startmonth"] = groups(
        lambda r: (norm_id(r.get("sponsor")), r["enrollment_i"],
                   (r.get("start") or "")[:7])
        if r.get("sponsor") and r["enrollment_i"] and r.get("start")
        else None)
    return exact


def cross_references(rows, by):
    cohort = set(by)
    xref = []
    for r in rows:
        text = " ".join([r.get("brief_title", ""),
                         r.get("official_title", ""),
                         r.get("desc_text", "")])
        for m in sorted(set(re.findall(r"NCT\d{8}", text)) - {r["nct"]}):
            if m in cohort:
                xref.append({"from": r["nct"], "to": m,
                             "from_audit": r["audit_code"],
                             "to_audit": by[m]["audit_code"]})
    return xref


def candidate_pairs(rows, by, xref):
    # blocking: same sponsor, or shared rare title token, or same enrollment
    title_toks = {r["nct"]: tokens((r.get("brief_title") or "") + " "
                                   + (r.get("official_title") or ""))
                  for r in rows}
    df = collections.Counter(t for toks in title_toks.values() for t in toks)
    pairs = set()
    by_sponsor = collections.defaultdict(list)
    by_enroll = collections.defaultdict(list)
    by_token = collections.defaultdict(list)
    for r in rows:
        if r.get("sponsor"):
            by_sponsor[norm_id(r["sponsor"])].append(r["nct"])
        if r["enrollment_i"]:
            by_enroll[r["enrollment_i"]].append(r["nct"])
        for t in title_toks[r["nct"]]:
            if 2 <= df[t] <= 25:
                by_token[t].append(r["nct"])
    for block in (list(by_sponsor.values()) + list(by_enroll.values())
                  + list(by_token.values())):
        if len(block) <= 400:
            for a, b in itertools.combinations(sorted(set(block)), 2):
                pairs.add((a, b))
    xref_set = {(x["from"], x["to"]) for x in xref}

    def jacc(a, b):
        A, B = title_toks[a], title_toks[b]
        return len(A & B) / len(A | B) if A | B else 0.0

    cand = []
    for a, b in pairs:
        ra, rb = by[a], by[b]
        j = jacc(a, b)
        same_sponsor = bool(ra.get("sponsor")) and \
            norm_id(ra["sponsor"]) == norm_id(rb.get("sponsor"))
        same_enroll = ra["enrollment_i"] is not None and \
            ra["enrollment_i"] == rb["enrollment_i"]
        same_female = ra["female_f"] is not None and \
            ra["female_f"] == rb["female_f"]
        same_events = ra["events_max_i"] == rb["events_max_i"]
        same_start = bool(ra.get("start")) and \
            ra["start"][:7] == (rb.get("start") or "")[:7]
        same_org = len(norm_id(ra.get("org_id"))) >= 3 and \
            norm_id(ra.get("org_id")) == norm_id(rb.get("org_id"))
        shared_sec = bool({norm_id(x) for x in ra.get("secondary_ids") or []}
                          & {norm_id(x) for x in rb.get("secondary_ids") or []}
                          - {""})
        same_acronym = len(norm_id(ra.get("acronym"))) >= 3 and \
            norm_id(ra.get("acronym")) == norm_id(rb.get("acronym"))
        xref_pair = (a, b) in xref_set or (b, a) in xref_set
        score = (4 * same_org + 4 * shared_sec + 3 * xref_pair
                 + 2 * same_acronym + 2 * (j >= 0.8)
                 + 1 * (0.6 <= j < 0.8)
                 + 2 * (same_enroll and same_female and same_events
                        and ra["events_max_i"] >= 2)
                 + 1 * (same_sponsor and same_enroll)
                 + 1 * (same_sponsor and same_start and j >= 0.4))
        if score >= 3 or j >= 0.75:
            cand.append({
                "nct_a": a, "nct_b": b, "score": score,
                "title_jaccard": round(j, 3),
                "same_sponsor": same_sponsor,
                "same_enrollment": same_enroll,
                "same_female": same_female, "same_events_max": same_events,
                "same_start_month": same_start, "same_org_id": same_org,
                "shared_secondary_id": shared_sec,
                "same_acronym": same_acronym, "nct_xref": xref_pair,
                "audit_a": ra["audit_code"], "audit_b": rb["audit_code"],
                "events_a": ra["events_max_i"], "events_b": rb["events_max_i"],
                "prim_true_a": ra["prim_true_i"],
                "prim_true_b": rb["prim_true_i"],
                "female_a": ra["female_f"], "female_b": rb["female_f"],
                "enroll_a": ra["enrollment_i"], "enroll_b": rb["enrollment_i"],
                "adverse_refined_a": ra["adverse_refined"],
                "adverse_refined_b": rb["adverse_refined"],
                "sponsor_a": ra.get("sponsor", ""),
                "sponsor_b": rb.get("sponsor", ""),
                "org_a": ra.get("org_id", ""), "org_b": rb.get("org_id", ""),
                "acronym_a": ra.get("acronym", ""),
                "acronym_b": rb.get("acronym", ""),
                "start_a": ra.get("start", ""), "start_b": rb.get("start", ""),
                "title_a": ra.get("brief_title", ""),
                "title_b": rb.get("brief_title", ""),
            })
    # deterministic order (NCT tie-break) so the greedy worst-case
    # removal below is reproducible run to run
    cand.sort(key=lambda c: (-c["score"], -c["title_jaccard"],
                             -min(c["events_a"], c["events_b"]),
                             c["nct_a"], c["nct_b"]))
    return cand


# ---------------- impact bounds (source: impact.py) ----------------
def impact_rows(rows, by, cand, exact, xref, have):
    """Worst-case removal scenarios on the headline bases: rate =
    audited prim_true / women (definite + duplicate removed),
    visibility = refined adverse (definite removed, duplicate
    retained), accounted bound = sum min(events_max, AE cell sum)
    over the visibility base. Requires code/07 + code/03 inputs."""
    if not (have["audited"] and have["ae"]):
        return None
    primary = [r for r in rows if r["audit_code"]
               not in ("definite_contamination", "duplicate_record")]
    vis = [r for r in rows if r["audit_code"] != "definite_contamination"]
    den = [r for r in primary if r["female_f"]]

    def impact(remove, label):
        remove = set(remove)
        d = [r for r in den if r["nct"] not in remove]
        v = [r for r in vis if r["nct"] not in remove]
        rate = 1000 * sum(r["prim_true_i"] for r in d) / \
            sum(r["female_f"] for r in d)
        acc = sum(min(r["events_max_i"], r["cell"]) for r in v)
        evmax = sum(r["events_max_i"] for r in v)
        return {"scenario": label, "n_removed": len(remove),
                "rate_per_1000": round(rate, 4),
                "rate_events_women":
                    f"{sum(r['prim_true_i'] for r in d)}/"
                    f"{int(sum(r['female_f'] for r in d))}",
                "visibility":
                    f"{sum(r['adverse_refined'] for r in v)}/{len(v)}",
                "visibility_pct":
                    round(100 * sum(r["adverse_refined"] for r in v)
                          / len(v), 3),
                "live_birth":
                    f"{sum(r['live_birth_ae'] for r in v)}/{len(v)}",
                "accounted_bound_pct": round(100 * acc / evmax, 2)}

    scen = [impact(set(), "headline (no removal)")]
    # greedy: remove the smaller-events member of each candidate pair
    # if neither member has been used yet (disjoint worst case)
    removed, seen = set(), set()
    for c in cand:
        a, b = c["nct_a"], c["nct_b"]
        if a not in seen and b not in seen:
            removed.add(b if c["events_b"] <= c["events_a"] else a)
            seen.add(a)
            seen.add(b)
    scen.append(impact(removed, "worst-case: one per candidate pair, "
                                f"greedy disjoint ({len(cand)} pairs)"))
    rem2 = {min(g, key=lambda n: by[n]["prim_true_i"])
            for g in exact["exact_normalized_official_title"].values()}
    scen.append(impact(rem2, "worst-case: one per exact-official-title "
                             "group"))
    xref_nodes = {x["from"] for x in xref} | {x["to"] for x in xref}
    scen.append(impact(xref_nodes, "remove all NCT-cross-referenced "
                                   "trials (overkill)"))
    ext = [r for r in rows if re.search(
        r"extension|long[- ]term|continuation|open[- ]label extension",
        r.get("brief_title") or "", re.I)]
    scen.append(impact({r["nct"] for r in ext},
                       "remove all extension/long-term/continuation-"
                       "titled trials (estimand change, not a "
                       "duplicate correction)"))

    # adversarial thresholds: how many maximally skewed undetected
    # duplicates would be needed to leave the sensitivity band
    def threshold(sort_key, target, below=True):
        rem, d = set(), list(den)
        for r in sorted(den, key=sort_key, reverse=below):
            rate = 1000 * sum(x["prim_true_i"] for x in d) / \
                sum(x["female_f"] for x in d)
            if (below and rate < target) or (not below and rate > target):
                break
            rem.add(r["nct"])
            d = [x for x in d if x["nct"] != r["nct"]]
        rate = 1000 * sum(x["prim_true_i"] for x in d) / \
            sum(x["female_f"] for x in d)
        return len(rem), round(rate, 3)

    def vis_thr(remove_adverse, target_pct):
        v, n = list(vis), 0
        while (100 * sum(r["adverse_refined"] for r in v) / len(v)
               > target_pct if remove_adverse else
               100 * sum(r["adverse_refined"] for r in v) / len(v)
               < target_pct):
            v.pop(next(i for i, r in enumerate(v)
                       if r["adverse_refined"]
                       == (1 if remove_adverse else 0)))
            n += 1
        return n, round(100 * sum(r["adverse_refined"] for r in v)
                        / len(v), 2)

    thr = [
        ("adversarial: remove highest-rate denominator trials until "
         "rate <7.0/1,000",) + threshold(
            lambda r: r["prim_true_i"] / r["female_f"], 7.0, True),
        ("adversarial: remove lowest-rate denominator trials until "
         "rate >7.4/1,000",) + threshold(
            lambda r: r["prim_true_i"] / r["female_f"], 7.4, False),
        ("adversarial: remove adverse-visibility trials until "
         "visibility <=25.4%",) + vis_thr(True, 25.4),
        ("adversarial: remove non-adverse-visibility trials until "
         "visibility >=27.4%",) + vis_thr(False, 27.4),
    ]
    # average duplicates are rate-neutral by construction
    avg_ev = sum(r["prim_true_i"] for r in den) / len(den)
    avg_f = sum(r["female_f"] for r in den) / len(den)
    base_ev = sum(r["prim_true_i"] for r in den)
    base_f = sum(r["female_f"] for r in den)
    avg = [(k, round(1000 * (base_ev - k * avg_ev)
                     / (base_f - k * avg_f), 4))
           for k in (1, 10, 50)]
    ext_stats = {"extension_titled_trials": len(ext),
                 "extension_events_max": sum(r["events_max_i"] for r in ext),
                 "extension_women": int(sum(r["female_f"] or 0 for r in ext))}
    return scen, thr, avg, ext_stats


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--event-trials", type=Path,
                    default=DATA / "event_trials.csv",
                    help="cohort CSV from code/01 "
                         "(default <scratch>/event_trials.csv)")
    ap.add_argument("--audited-trial-level", type=Path,
                    default=DATA / "audited_rate_trial_level.csv",
                    help="code/07 trial-level CSV (default scratch)")
    ap.add_argument("--ae-trial-level", type=Path,
                    default=DATA / "contamination_audit_trial_level.csv",
                    help="code/03 trial-level CSV (default scratch)")
    ap.add_argument("--flow-cache", type=Path,
                    default=DATA / "flow_details.json.gz",
                    help="code/07 flow cache for arm-split signature "
                         "(default scratch; optional)")
    ap.add_argument("--metadata-cache", type=Path,
                    default=DATA / "duplicate_metadata.json.gz",
                    help="registry-metadata cache (default scratch)")
    ap.add_argument("--refresh-metadata", action="store_true",
                    help="refetch metadata live instead of using cache")
    ap.add_argument("--offline", action="store_true",
                    help="never fetch; exit 2 if no metadata cache")
    ap.add_argument("--out-dir", type=Path, default=DATA,
                    help="output directory for trial-level audit lists "
                         "(default scratch)")
    ap.add_argument("--write-results", action="store_true",
                    help="write results/table17_duplicate_search.csv "
                         "in-package even on drift (freeze only)")
    args = ap.parse_args()

    rows, by, have = load_cohort(args.event_trials,
                                 args.audited_trial_level,
                                 args.ae_trial_level, args.flow_cache)
    print(f"cohort trials: {len(rows)} from {args.event_trials} "
          f"(audited inputs: {have['audited']}, AE inputs: {have['ae']}, "
          f"flow cache: {have['flow']})")
    meta = load_metadata([r["nct"] for r in rows], args.metadata_cache,
                         args.refresh_metadata, args.offline)
    for r in rows:
        r.update(meta[r["nct"]])

    exact = exact_groups(rows)
    xref = cross_references(rows, by)
    cand = candidate_pairs(rows, by, xref)
    impact = impact_rows(rows, by, cand, exact, xref, have)

    # shared RESULT PMIDs (duplicate-publication proxy; does not
    # replace the sampled-publication check)
    pmid_to = collections.defaultdict(list)
    n_ref_trials = 0
    for r in rows:
        if r["result_pmids"]:
            n_ref_trials += 1
        for pm in r["result_pmids"]:
            pmid_to[pm].append(r["nct"])
    shared = {pm: sorted(set(v)) for pm, v in pmid_to.items()
              if len(set(v)) > 1}

    fp = exact["fingerprint_enroll_female_eventsmax_ev>=5"]
    table = []

    def row(section, item, value, note=""):
        table.append({"section": section, "item": item,
                      "value": value, "note": note})

    row("cohort", "event_trials", len(rows))
    row("cohort", "unique_nct_ids", len(by))
    row("cohort", "with_org_study_id",
        sum(1 for r in rows if r.get("org_id")))
    row("cohort", "with_secondary_ids",
        sum(1 for r in rows if r.get("secondary_ids")))
    row("cohort", "with_acronym", sum(1 for r in rows if r.get("acronym")))
    row("cohort", "with_lead_sponsor",
        sum(1 for r in rows if r.get("sponsor")))
    for name, g in exact.items():
        note = ""
        if name.startswith("fingerprint_enroll_female_eventsmax_primtrue") \
                and not have["audited"]:
            note = "not_computed: code/07 audited inputs absent"
        if name.startswith("fingerprint_female_eventsmax_armsig") \
                and not have["flow"]:
            note = "not_computed: code/07 flow cache absent"
        row("exact_duplicate_groups", name, len(g), note)
    row("exact_duplicate_groups",
        "fingerprint_pair_includes_known_duplicate_record",
        int(any(KNOWN_DUPLICATE in g for g in fp.values())),
        "boolean only; the duplicate record is named in code/07")
    row("near_duplicate_candidates",
        "candidate_pairs_score>=3_or_title_jaccard>=0.75", len(cand),
        "trial-level list in scratch duplicate_candidate_pairs.csv; "
        "adjudication single-coder, see README Limitations")
    row("near_duplicate_candidates", "candidate_pairs_same_org_study_id",
        sum(1 for c in cand if c["same_org_id"]))
    row("near_duplicate_candidates", "nct_cross_references_directed",
        len(xref), "trial-level list in scratch "
                   "duplicate_nct_cross_references.csv")
    row("near_duplicate_candidates", "nct_cross_referenced_trials",
        len({x["from"] for x in xref} | {x["to"] for x in xref}))
    row("shared_result_pmids", "trials_with_result_pmid", n_ref_trials)
    row("shared_result_pmids", "distinct_result_pmids", len(pmid_to))
    row("shared_result_pmids", "result_pmids_shared_by_>1_cohort_trial",
        len(shared), "normal twin/sibling reporting pattern; proxy only")
    row("shared_result_pmids", "cohort_trials_in_shared_pmid_groups",
        len({n for v in shared.values() for n in v}))
    if impact is None:
        row("impact", "removal_scenarios", "not_computed",
            "code/07 audited and/or code/03 AE trial-level inputs absent")
    else:
        scen, thr, avg, ext_stats = impact
        for s in scen:
            row("impact", s["scenario"],
                f"removed={s['n_removed']}; rate={s['rate_per_1000']}/1000 "
                f"({s['rate_events_women']}); "
                f"visibility={s['visibility']}={s['visibility_pct']}%; "
                f"live_birth_ae={s['live_birth']}; "
                f"accounted_bound<={s['accounted_bound_pct']}%")
        for label, n, val in thr:
            row("impact", label, f"trials_removed={n}; resulting={val}")
        for k, rate in avg:
            row("impact", f"remove {k} average duplicate(s)",
                f"rate={rate}/1000",
                "rate-neutral by construction")
        row("extension_census", "extension_titled_trials",
            ext_stats["extension_titled_trials"],
            "women counted per trial enrollment, not unique women")
        row("extension_census", "extension_maximum_period_events",
            ext_stats["extension_events_max"])
        row("extension_census", "extension_women_enrolled",
            ext_stats["extension_women"])

    # trial-level audit lists: scratch only, never in-package
    args.out_dir.mkdir(parents=True, exist_ok=True)
    cand_path = args.out_dir / "duplicate_candidate_pairs.csv"
    with open(cand_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(cand[0].keys()) if cand
                           else ["nct_a", "nct_b"])
        w.writeheader()
        w.writerows(cand)
    xref_path = args.out_dir / "duplicate_nct_cross_references.csv"
    with open(xref_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["from", "to", "from_audit",
                                          "to_audit"])
        w.writeheader()
        w.writerows(xref)
    print(f"wrote {cand_path} ({len(cand)} pairs) and {xref_path} "
          f"({len(xref)} directed) (trial-level, scratch only)")

    # aggregate table: compare with committed snapshot, never
    # silently overwrite it on drift (code/03 convention)
    for t in table:
        print(f"{t['section']} | {t['item']} | {t['value']}"
              + (f" | {t['note']}" if t["note"] else ""))
    committed = RESULTS / "table17_duplicate_search.csv"
    if args.write_results:
        RESULTS.mkdir(exist_ok=True)
        with open(committed, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["section", "item", "value",
                                              "note"])
            w.writeheader()
            w.writerows(table)
        print(f"wrote {committed} (--write-results)")
    elif committed.exists():
        old = read_csv_rows(committed)
        norm_old = [{k: (r.get(k) or "") for k in
                     ("section", "item", "value", "note")} for r in old]
        norm_new = [{k: str(t[k]) for k in
                     ("section", "item", "value", "note")} for t in table]
        if norm_old == norm_new:
            print("SNAPSHOT MATCH: table17 aggregate reproduced exactly")
        else:
            rerun = args.out_dir / "table17_duplicate_search_rerun.csv"
            with open(rerun, "w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=["section", "item",
                                                  "value", "note"])
                w.writeheader()
                w.writerows(table)
            print(f"SNAPSHOT DRIFT: rerun differs from committed "
                  f"table17; wrote {rerun} for re-audit, committed "
                  "table not overwritten")
    else:
        rerun = args.out_dir / "table17_duplicate_search_rerun.csv"
        with open(rerun, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["section", "item", "value",
                                              "note"])
            w.writeheader()
            w.writerows(table)
        print(f"no committed table17 yet; wrote {rerun} "
              "(use --write-results at a freeze to ship it)")


if __name__ == "__main__":
    main()
