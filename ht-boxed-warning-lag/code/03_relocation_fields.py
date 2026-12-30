#!/usr/bin/env python3
"""Field-level relocation breakdown: in labels whose BOX is clean, which
label sections still contain 'probable dementia' verbatim? Distinguishes
warning relocation (warnings/precautions) from retained WHIMS study
description (clinical_studies). Also same for cardiovascular/breast cancer.
Downloads only clean-box labels in frame (small)."""
import urllib.request, urllib.parse, json, os, re
from collections import Counter
GEN=('(openfda.generic_name:"estradiol" OR openfda.generic_name:"conjugated estrogens" '
     'OR openfda.generic_name:"esterified estrogens" OR openfda.generic_name:"progesterone" '
     'OR openfda.generic_name:"medroxyprogesterone acetate" '
     'OR openfda.generic_name:"norethindrone acetate" OR openfda.generic_name:"drospirenone")')
IND=('(indications_and_usage:"menopause" OR indications_and_usage:"vasomotor" '
     'OR indications_and_usage:"vulvar" OR indications_and_usage:"vaginal atrophy")')
BASE=f'{GEN} AND {IND} AND openfda.product_type:"HUMAN PRESCRIPTION DRUG"'
# clean = frame minus old-box; fetch frame page-wise is slow, so query NOT form
for q in [BASE+' AND NOT boxed_warning:"probable dementia"',
          BASE+' AND -boxed_warning:"probable dementia"']:
    url="https://api.fda.gov/drug/label.json?"+urllib.parse.urlencode({"search":q,"limit":1})
    try:
        with urllib.request.urlopen(url,timeout=60) as r:
            print(q[-60:], json.load(r)["meta"]["results"]["total"]); Q=q; break
    except Exception as e: print("fail",e)
url="https://api.fda.gov/drug/label.json?"+urllib.parse.urlencode({"search":Q,"limit":100})
with urllib.request.urlopen(url,timeout=180) as r: recs=json.load(r)["results"]
print("clean downloaded",len(recs))
FIELDS=["boxed_warning","warnings_and_cautions","warnings","precautions",
        "adverse_reactions","information_for_patients","patient_medication_information",
        "clinical_studies","contraindications","use_in_specific_populations",
        "recent_major_changes","description","clinical_pharmacology"]
out={"n_clean":len(recs),"by_field":{}}
for phrase in ["probable dementia","cardiovascular","breast cancer"]:
    out["by_field"][phrase]={f:sum(phrase in " ".join(r.get(f,[])).lower() for r in recs)
                            for f in FIELDS}
    # any field at all (incl. unlisted)
    out["by_field"][phrase]["ANY_FIELD"]=sum(
        phrase in " ".join(" ".join(v) if isinstance(v,list) else str(v)
                           for v in r.values()).lower() for r in recs)
# Per-label rows are not written out: aggregates only.
HERE=os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(os.path.dirname(HERE),"results","relocation_fields.json"),"w") as f:
    json.dump(out,f,indent=1)
print(json.dumps(out["by_field"],indent=1))
