#!/usr/bin/env python3
"""EPA SDWIS (ECHO bulk) join-multiplicity census, fresh pull.

Reads SDWA_latest_downloads.zip (not redistributed), streams
SDWA_VIOLATIONS_ENFORCEMENT.csv + SDWA_PUB_WATER_SYSTEMS.csv, writes
aggregate tables only. Violation key = (PWSID, VIOLATION_ID).
Rows with blank VIOLATION_ID are enforcement-only rows: counted
separately and excluded from unique violations; a blank-key-compatible
count (blank key treated as a violation per PWS) is also reported.
Usage: python3 01_analyze.py /path/to/SDWA_latest_downloads.zip [outdir]
"""
import csv, io, json, os, sys, zipfile
from collections import Counter, defaultdict

ZIP = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "results")
os.makedirs(OUT, exist_ok=True)
csv.field_size_limit(10_000_000)

def era(y):
    if y is None: return "blank_year"
    if y < 1990: return "pre-1990"
    if y < 2000: return "1990-1999"
    if y < 2010: return "2000-2009"
    if y < 2015: return "2010-2014"
    if y < 2020: return "2015-2019"
    return "2020-2026"

def size_bin(pop):
    if pop is None: return "unknown"
    if pop <= 500: return "<=500"
    if pop <= 3300: return "501-3300"
    if pop <= 10000: return "3301-10000"
    if pop <= 100000: return "10001-100000"
    return ">100000"

zf = zipfile.ZipFile(ZIP)
print("members:", zf.namelist(), flush=True)

# --- phase 1: cut/sort/uniq fast pipeline (compact-extraction, C tools) ---
# Fields (1-based): 1 quarter,2 PWSID,3 VIOLATION_ID,
# 7 NON_COMPL_PER_BEGIN_DATE,10 VIOLATION_CODE,11 CATEGORY,12 HEALTH,
# 21 STATUS,35 ENF_ACTION_CATEGORY. All quoted comma-free code/date
# fields; python phase checks every uniq line splits into exactly 9
# fields, so an embedded comma upstream would abort the run.
TMP = os.environ.get("SDWIS_TMP", os.path.join(os.path.dirname(OUT), "raw_tmp"))
os.makedirs(TMP, exist_ok=True)
COMPACT = os.path.join(TMP, "compact.csv"); UNIQ = os.path.join(TMP, "uniq.txt")
import subprocess
def run(cmd):
    print("+", cmd, flush=True)
    subprocess.run("set -o pipefail; "+cmd, shell=True, check=True, executable="/bin/bash")
if os.environ.get("SDWIS_REUSE_COMPACT") and os.path.exists(COMPACT):
    print("reusing existing compact extract", flush=True)
else:
    run(f"unzip -p {ZIP} SDWA_VIOLATIONS_ENFORCEMENT.csv | tail -n +2 | "
        f"cut -d, -f1,2,3,7,10,11,12,21,35 | tr -d '\"' > {COMPACT}")
run(f"LC_ALL=C sort --parallel=2 -S 512M -T {TMP} {COMPACT} | uniq -c > {UNIQ}")
os.remove(COMPACT)
# --- systems (compact, proper csv parse: names may contain commas) ---
systems = {}
with zf.open("SDWA_PUB_WATER_SYSTEMS.csv") as fh:
    rdr = csv.reader(io.TextIOWrapper(fh, encoding="utf-8", errors="replace", newline=""))
    hdr = next(rdr); print("systems fields:", hdr, flush=True)
    ix = {n: hdr.index(n) for n in ["PWSID","PWS_ACTIVITY_CODE","PWS_TYPE_CODE","POPULATION_SERVED_COUNT"]}
    for r in rdr:
        pop = r[ix["POPULATION_SERVED_COUNT"]].strip()
        try: pop = int(float(pop)) if pop else None
        except ValueError: pop = None
        systems[r[ix["PWSID"]].strip()] = (pop, r[ix["PWS_TYPE_CODE"]].strip(),
                                           r[ix["PWS_ACTIVITY_CODE"]].strip())
print("systems:", len(systems), flush=True)
# --- phase 2: weighted row counters + grouped unique violations ---
total_rows=blank_rows=bad_nf=0; quarters=Counter(); row_state=Counter()
row_state_cat=defaultdict(Counter); row_cat=Counter(); row_era=Counter()
row_enfcat=Counter(); row_health=Counter(); row_code=Counter()
blank_enf=Counter(); blank_cat=Counter(); blank_pws=set()
inconsistent=Counter(); n_uniq=0
def grouped():
    global total_rows, blank_rows, bad_nf, n_uniq
    cur_key=None; cur=None
    with open(UNIQ) as fh:
        for line in fh:
            cnt_s, rest = line.strip().split(None, 1); cnt=int(cnt_s)
            f = rest.split(",")
            if len(f) != 9:
                bad_nf += cnt; continue
            q,pws,vid,bd,code,cat,health,status,enf = f
            cat=cat or "(blank)"; code=code or "(blank)"
            health=health or "(blank)"; enf=enf or "(blank)"
            status=status or "(blank)"; st=pws[:2]
            year=int(bd[-4:]) if len(bd)>=4 and bd[-4:].isdigit() else None
            total_rows+=cnt; quarters[q]+=cnt; row_state[st]+=cnt
            row_state_cat[st][cat]+=cnt; row_cat[cat]+=cnt
            row_era[era(year)]+=cnt; row_enfcat[enf]+=cnt
            row_health[health]+=cnt; row_code[code]+=cnt
            if not vid:
                blank_rows+=cnt; blank_pws.add(pws)
                blank_enf[enf]+=cnt; blank_cat[cat]+=cnt; continue
            key=(pws,vid)
            if key!=cur_key:
                if cur is not None: yield cur_key,cur
                cur_key=key; n_uniq+=1; cur=[cnt,cat,code,health,year,status]
            else:
                cur[0]+=cnt
                if cur[1]!=cat: inconsistent["category"]+=cnt
                if cur[2]!=code: inconsistent["viol_code"]+=cnt
                if cur[4]!=year: inconsistent["begin_year"]+=cnt
    if cur is not None: yield cur_key,cur
vio_items = grouped()
# --- aggregate unique violations ---
def agg():
    return dict(rows=0, uniq=0, hist=Counter())
by_state, by_cat, by_era, by_code, by_health, by_size, by_systype = (
    defaultdict(agg) for _ in range(7))
by_state_recent = defaultdict(agg)   # begin >= 2019
by_state_2021 = defaultdict(agg)     # begin >= 2021
state_health_cws_1524 = Counter(); state_health_rows_1524 = Counter()
hist_all = Counter()
for (pws, vid), (cnt, cat, code, health, year, status) in vio_items:
    st = pws[:2]; hist_all[cnt] += 1
    pop, ptype, act = systems.get(pws, (None, "(no system row)", ""))
    for d, k in [(by_state, st), (by_cat, cat), (by_era, era(year)),
                 (by_code, code), (by_health, health),
                 (by_size, size_bin(pop)), (by_systype, ptype or "(blank)")]:
        d[k]["rows"] += cnt; d[k]["uniq"] += 1; d[k]["hist"][cnt] += 1
    if year and year >= 2019:
        by_state_recent[st]["rows"] += cnt; by_state_recent[st]["uniq"] += 1
    if year and year >= 2021:
        by_state_2021[st]["rows"] += cnt; by_state_2021[st]["uniq"] += 1
    if health == "Y" and ptype == "CWS" and year and 2015 <= year <= 2024:
        state_health_cws_1524[st] += 1; state_health_rows_1524[st] += cnt

rows_with_vid = total_rows - blank_rows
print(f"rows={total_rows} blank_vid_rows={blank_rows} blank_pws={len(blank_pws)} "
      f"unique_real={n_uniq} factor_excl_blank={rows_with_vid/n_uniq:.4f} "
      f"factor_allrows={total_rows/n_uniq:.4f} "
      f"d5_compatible_unique={n_uniq+len(blank_pws)} "
      f"d5_factor={total_rows/(n_uniq+len(blank_pws)):.4f}", flush=True)
print("inconsistent within key:", dict(inconsistent), flush=True)
def med_share(hist):
    n = sum(hist.values()); cum = 0; med = None
    for m in sorted(hist):
        cum += hist[m]
        if med is None and cum >= (n + 1) / 2: med = m
    return med, (round(1 - hist.get(1, 0) / n, 4) if n else None)

def write_table(name, d, keyname, extra=None):
    rows = []
    for k in sorted(d, key=lambda k: -d[k]["uniq"]):
        a = d[k]; med, share = med_share(a["hist"]) if a["hist"] else (None, None)
        row = {keyname: k, "rows_with_violation_id": a["rows"],
               "unique_violations": a["uniq"],
               "rows_per_violation": round(a["rows"] / a["uniq"], 4) if a["uniq"] else "",
               "inflation_pct": round(100 * (a["rows"] / a["uniq"] - 1), 1) if a["uniq"] else "",
               "median_rows_per_violation": med if med is not None else "",
               "share_violations_multirow": share if share is not None else ""}
        if extra: row.update(extra(k, a))
        rows.append(row)
    with open(os.path.join(OUT, name), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    return rows

# state denominators + ranks/rates (all rows incl. blank-vid = naive file row count)
sys_by_state = Counter(); pop_by_state = Counter(); act_by_state = Counter()
for pws, (pop, ptype, act) in systems.items():
    st = pws[:2]; sys_by_state[st] += 1
    if act == "A": act_by_state[st] += 1
    if pop: pop_by_state[st] += pop

def rank_map(counter):
    order = sorted(counter, key=lambda k: -counter[k])
    return {k: i + 1 for i, k in enumerate(order)}, order

states = [s for s in by_state if by_state[s]["uniq"] >= 1000]
naive_rank, _ = rank_map({s: row_state[s] for s in states})
uniq_rank, _ = rank_map({s: by_state[s]["uniq"] for s in states})
rate_naive = {s: row_state[s] / act_by_state[s] * 1000 for s in states if act_by_state[s]}
rate_uniq = {s: by_state[s]["uniq"] / act_by_state[s] * 1000 for s in states if act_by_state[s]}
rn_rank, _ = rank_map(rate_naive); ru_rank, _ = rank_map(rate_uniq)
# spearman via rank correlation (no ties expected at this scale; average-rank not needed for headline, note in README)
def spearman(a, b):
    ks = list(a); n = len(ks)
    ma = sum(a[k] for k in ks) / n; mb = sum(b[k] for k in ks) / n
    num = sum((a[k] - ma) * (b[k] - mb) for k in ks)
    den = (sum((a[k] - ma) ** 2 for k in ks) * sum((b[k] - mb) ** 2 for k in ks)) ** 0.5
    return round(num / den, 4)

def state_extra(st, a):
    mcl_rows = row_state_cat[st]["MCL"]
    return dict(
        all_file_rows_incl_blank_vid=row_state[st],
        naive_allrows_per_real_violation=round(row_state[st] / a["uniq"], 4),
        systems_in_file=sys_by_state[st], active_systems=act_by_state[st],
        population_served_sum=pop_by_state[st],
        naive_rows_per_1000_active_systems=round(rate_naive.get(st, 0), 1),
        deduped_violations_per_1000_active_systems=round(rate_uniq.get(st, 0), 1),
        naive_rank_by_rows=naive_rank.get(st, ""), deduped_rank_by_violations=uniq_rank.get(st, ""),
        rank_shift_naive_minus_deduped=(naive_rank[st] - uniq_rank[st]) if st in naive_rank else "",
        naive_rank_by_rate=rn_rank.get(st, ""), deduped_rank_by_rate=ru_rank.get(st, ""),
        rate_rank_shift=(rn_rank[st] - ru_rank[st]) if st in rn_rank else "",
        mcl_share_of_all_rows_pct=round(100 * mcl_rows / row_state[st], 2) if row_state[st] else "",
        recent2019plus_rows_per_violation=(round(by_state_recent[st]["rows"] / by_state_recent[st]["uniq"], 4)
                                           if by_state_recent[st]["uniq"] else ""),
        recent2019plus_unique=by_state_recent[st]["uniq"],
        y2021plus_rows_per_violation=(round(by_state_2021[st]["rows"] / by_state_2021[st]["uniq"], 4)
                                      if by_state_2021[st]["uniq"] else ""),
        y2021plus_unique=by_state_2021[st]["uniq"],
        health_cws_2015_2024_unique=state_health_cws_1524[st],
        health_cws_2015_2024_rows=state_health_rows_1524[st])

state_rows = write_table("table1_by_state.csv", by_state, "state_pwsid_prefix", state_extra)
write_table("table2_by_category.csv", by_cat, "violation_category")
write_table("table3_by_era.csv", by_era, "noncompliance_begin_era")
write_table("table4_by_system_size.csv", by_size, "population_served_bin_current_system_file")
write_table("table5_by_system_type.csv", by_systype, "pws_type_code")
write_table("table6_by_health_flag.csv", by_health, "is_health_based")
top_codes = {k: by_code[k] for k in sorted(by_code, key=lambda k: -by_code[k]["uniq"])[:25]}
write_table("table7_top_violation_codes.csv", top_codes, "violation_code")

med, share = med_share(hist_all)
summary = dict(
    quarters=dict(quarters), total_file_rows=total_rows, lines_with_field_count_ne_9_after_cut=bad_nf,
    blank_violation_id_rows=blank_rows, blank_violation_id_distinct_pws=len(blank_pws),
    blank_rows_by_category=dict(blank_cat), blank_rows_by_enf_category=dict(blank_enf),
    rows_with_violation_id=rows_with_vid, unique_real_violations=n_uniq,
    rows_per_violation_excl_blank=round(rows_with_vid / n_uniq, 4),
    naive_all_rows_per_real_violation=round(total_rows / n_uniq, 4),
    d5_compatible_unique_incl_blank_key=n_uniq + len(blank_pws),
    d5_compatible_factor=round(total_rows / (n_uniq + len(blank_pws)), 4),
    median_rows_per_violation=med, max_rows_one_violation=max(hist_all),
    share_violations_multirow=share,
    multiplicity_hist_1_to_21={str(k): hist_all[k] for k in sorted(hist_all)[:21]},
    inconsistent_rows_within_key=dict(inconsistent),
    row_counts_by_enf_category=dict(row_enfcat),
    systems_in_file=len(systems),
    states_ge1000_unique=len(states),
    state_factor_range_ge1000=[min(by_state[s]["rows"]/by_state[s]["uniq"] for s in states),
                               max(by_state[s]["rows"]/by_state[s]["uniq"] for s in states)],
    spearman_count_rank=spearman(naive_rank, uniq_rank),
    spearman_rate_rank=spearman(rn_rank, ru_rank),
    max_abs_count_rank_shift=max(abs(naive_rank[s]-uniq_rank[s]) for s in states),
    max_abs_rate_rank_shift=max(abs(rn_rank[s]-ru_rank[s]) for s in states),
    focal={s: dict(rows_all=row_state[s], unique=by_state[s]["uniq"],
                   factor_excl_blank=round(by_state[s]["rows"]/by_state[s]["uniq"], 4),
                   naive_factor=round(row_state[s]/by_state[s]["uniq"], 4))
           for s in ["FL", "TX", "OH", "CA", "RI", "MP"]})
json.dump(summary, open(os.path.join(OUT, "summary.json"), "w"), indent=1)
print(json.dumps(summary, indent=1))
