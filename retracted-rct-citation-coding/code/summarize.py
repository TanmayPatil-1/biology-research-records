#!/usr/bin/env python3
"""Recompute headline counts from results/coded_pairs.csv (aggregates only)."""
import csv, pathlib
rows=list(csv.DictReader(open(pathlib.Path(__file__).parent.parent/"results/coded_pairs.csv")))
cod=[r for r in rows if r["role"]!="UNCODABLE"]
pooled=[r for r in cod if r["role"]=="POOLED"]
flag=[r for r in pooled if r["knowability"]=="search_after_retraction" and r["ack"] in ("none","ref_title")]
print(f"pairs={len(rows)} codable={len(cod)} pooled={len(pooled)} excluded={sum(r['role']=='EXCLUDED' for r in cod)} cited_only={sum(r['role']=='CITED_ONLY' for r in cod)} unclear={sum(r['role']=='UNCLEAR' for r in cod)}")
print(f"flagged={len(flag)} pair_ids={[r['pair_id'] for r in flag]}")
assert (len(rows),len(cod),len(pooled),len(flag))==(114,66,29,13)
print("MATCH")
