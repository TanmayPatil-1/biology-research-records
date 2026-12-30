#!/usr/bin/env python3
"""ISP ECG Zenodo v1->v2 renumbering audit. Aggregates only.
Usage: python3 code/01_renumbering_audit.py V1.zip V2.zip [--out summary.json]
Keys are (split, file_name) parsed from zip paths, never full zip paths
(the top folder was renamed between versions). No waveforms or
record-level data are written.
"""
import argparse, collections, csv, hashlib, io, json, os, sys, zipfile
EXPECTED = {"v1_records":499,"v2_records":475,"dropped":24,"added":0,
 "different_waveform_same_id":432,"identity_kept":43,"age_changed_same_id":422,
 "sex_changed_same_id":210,"target_changed_same_id":432,"exact_v1_match":475}

def load(path):
    z=zipfile.ZipFile(path); recs,dat,hea,other={},{},{},[]
    for n in z.namelist():
        parts=n.split("/")
        if len(parts)==3 and parts[1] in ("train_data","test_data") and parts[2].endswith((".dat",".hea")):
            split=parts[1].replace("_data",""); stem,ext=os.path.splitext(parts[2])
            h=hashlib.sha256(z.read(n)).hexdigest()
            (dat if ext==".dat" else hea)[(split,stem)]=h
        elif n.endswith(".csv"):
            split="train" if "train_" in parts[-1] else "test"
            for r in csv.DictReader(io.TextIOWrapper(z.open(n),encoding="utf-8")):
                recs[(split,str(r["file_name"]))]={"age":r["age"],"sex":r["sex"],"target":r["target"]}
        elif not n.endswith("/"): other.append(n)
    for k in recs: recs[k]["dat"]=dat.get(k); recs[k]["hea"]=hea.get(k)
    return recs,dat,hea,sorted(other)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("v1"); ap.add_argument("v2"); ap.add_argument("--out")
    a=ap.parse_args()
    v1,d1,h1,o1=load(a.v1); v2,d2,h2,o2=load(a.v2); common=set(v1)&set(v2)
    by=collections.defaultdict(list)
    for k,r in v1.items(): by[(r["dat"],r["age"],r["sex"],r["target"])].append(k)
    matched,offsets=[],collections.Counter()
    for k,r in v2.items():
        bk=by.get((r["dat"],r["age"],r["sex"],r["target"]),[])
        if len(bk)==1:
            matched.append(bk[0]); offsets[int(bk[0][1])-int(k[1])]+=1
    out={"record":"isp-ecg-renumbering","status":"Preliminary",
     "sources":["https://zenodo.org/api/records/11472366","https://zenodo.org/api/records/14679837"],
     "v1_records":len(v1),"v2_records":len(v2),
     "v1_train":sum(1 for s,_ in v1 if s=="train"),"v1_test":sum(1 for s,_ in v1 if s=="test"),
     "v2_train":sum(1 for s,_ in v2 if s=="train"),"v2_test":sum(1 for s,_ in v2 if s=="test"),
     "dropped":len(v1)-len(set(matched)),"added":len(set(v2)-set(v1)),
     "different_waveform_same_id":sum(1 for k in common if v1[k]["dat"]!=v2[k]["dat"]),
     "identity_kept":sum(1 for k in common if v1[k]["dat"]==v2[k]["dat"]),
     "age_changed_same_id":sum(1 for k in common if v1[k]["age"]!=v2[k]["age"]),
     "sex_changed_same_id":sum(1 for k in common if v1[k]["sex"]!=v2[k]["sex"]),
     "target_changed_same_id":sum(1 for k in common if v1[k]["target"]!=v2[k]["target"]),
     "hea_changed_same_id":sum(1 for k in common if v1[k]["hea"]!=v2[k]["hea"]),
     "exact_v1_match":len(matched),
     "unique_dat_hashes_v1":len(set(d1.values())),"unique_dat_hashes_v2":len(set(d2.values())),
     "unique_age_sex_target_v1":len({(r["age"],r["sex"],r["target"]) for r in v1.values()}),
     "unique_age_sex_target_v2":len({(r["age"],r["sex"],r["target"]) for r in v2.values()}),
     "id_offset_range":[min(offsets),max(offsets)],"id_offset_17_count":offsets[17],
     "offset_distribution":{str(k):offsets[k] for k in sorted(offsets)},
     "non_record_files_v1":o1,"non_record_files_v2":o2}
    out["different_waveform_share"]=round(out["different_waveform_same_id"]/out["v2_records"],4)
    for k,v in EXPECTED.items(): assert out[k]==v, f"{k}: got {out[k]} expected {v}"
    print(json.dumps(out,indent=2,sort_keys=True))
    if a.out:
        with open(a.out,"w") as f: json.dump(out,f,indent=2,sort_keys=True); f.write("\n")
    print("HEADLINE_ASSERTS=PASS"); return 0
if __name__=="__main__": sys.exit(main())
