#!/usr/bin/env python3
"""Reproduce benzoyl-peroxide OTC census counts via openFDA drug/label.
Universe: effective 2024-2026, original packager. Aggregates only."""
import json,urllib.parse,urllib.request,urllib.error,time
U='effective_time:[20240101 TO 20261231] AND openfda.is_original_packager:true'
OTC=f'{U} AND openfda.generic_name:"benzoyl peroxide" AND openfda.product_type:"HUMAN OTC DRUG"'
RX=f'{U} AND openfda.generic_name:"benzoyl peroxide" AND openfda.product_type:"HUMAN PRESCRIPTION DRUG"'
def total(s):
    time.sleep(0.35)
    u='https://api.fda.gov/drug/label.json?'+urllib.parse.urlencode({'search':s,'limit':1})
    try:
        with urllib.request.urlopen(u,timeout=45) as r:
            return json.loads(r.read())['meta']['results']['total']
    except urllib.error.HTTPError as e:
        return 0 if e.code==404 else -e.code
for name,q in [("otc_frame",OTC),("otc_allergic",OTC+' AND "allergic"'),
 ("otc_hypersensitivity",OTC+' AND "hypersensitivity"'),
 ("otc_allergy_alert",OTC+' AND "allergy alert"'),
 ("otc_shortness_of_breath",OTC+' AND "shortness of breath"'),
 ("otc_sensitivity_test",OTC+' AND "sensitivity test for a new user"'),
 ("otc_sensitive_to_benzoyl",OTC+' AND "sensitive to benzoyl peroxide"'),
 ("otc_stop_use",OTC+' AND "stop use"'),
 ("rx_frame",RX),("rx_hypersensitivity",RX+' AND "hypersensitivity"'),
 ("rx_allergic",RX+' AND "allergic"')]:
    print(name,total(q))
