#!/usr/bin/env python3
"""Assert README headline numbers against committed results CSVs.
Preliminary record: this checks transcription, not validity."""
import os, pandas as pd
RES=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","results")
cal=pd.read_csv(os.path.join(RES,"t_calibration_2011.csv"))
w=cal[(cal.group=="women20-44")&(cal.cut==20)].iloc[0]
assert abs(w.pct_below_raw-35.9)<0.15 and abs(w.pct_below_calibrated-0.0)<0.01, w
assert abs(w.median_raw-23.4)<0.15 and abs(w.median_cal-42.1)<0.15, w
lab=pd.read_csv(os.path.join(RES,"hormone_labels.csv"))
def v(label,cycle):
    return lab[(lab.label==label)&(lab.cycle==cycle)].iloc[0].pct_age_std
assert abs(v("women20-44 SHBG>140","2015-16")-13.88)<0.01
assert abs(v("women20-44 SHBG>140","2017-Mar2020")-6.13)<0.01
assert abs(v("women20-44 FAI>5","2015-16")-2.30)<0.01
assert abs(v("women20-44 FAI>5","2021-23")-7.24)<0.01
print("HEADLINE_CHECKS=PASS (transcription only; Preliminary, not peer reviewed)")
