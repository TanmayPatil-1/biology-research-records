"""AHA PREVENT 10-year base-model coefficients (Khan et al., Circulation 2024, supplement Table S12), transcribed and verified against the published worked example (50-year-old woman: total CVD 5.4%, ASCVD 3.6%, HF 2.5%). Coefficients are published model parameters, reproduced for computation."""
import numpy as np

COEF = {
 'cvd':{
  'female':dict(age=0.7939329,non_hdl=0.0305239,hdl=-0.1606857,sbp_lt110=-0.2394003,sbp_gte110=0.3600781,dm=0.8667604,smk=0.5360739,bmi_lt30=0,bmi_gte30=0,egfr_lt60=0.6045917,egfr_gte60=0.0433769,bptx=0.3151672,statin=-0.1477655,bptx_sbp=-0.0663612,statin_non_hdl=0.1197879,age_non_hdl=-0.0819715,age_hdl=0.0306769,age_sbp=-0.0946348,age_dm=-0.2705700,age_smk=-0.0787150,age_bmi=0,age_egfr=-0.1637806,const=-3.3077280),
  'male':dict(age=0.7688528,non_hdl=0.0736174,hdl=-0.0954431,sbp_lt110=-0.4347345,sbp_gte110=0.3362658,dm=0.7692857,smk=0.4386871,bmi_lt30=0,bmi_gte30=0,egfr_lt60=0.5378979,egfr_gte60=0.0164827,bptx=0.2888790,statin=-0.1337349,bptx_sbp=-0.0475924,statin_non_hdl=0.1502730,age_non_hdl=-0.0517874,age_hdl=0.0191169,age_sbp=-0.1049477,age_dm=-0.2251948,age_smk=-0.0895067,age_bmi=0,age_egfr=-0.1543702,const=-3.0311680)},
 'ascvd':{
  'female':dict(age=0.7198830,non_hdl=0.1176967,hdl=-0.1511850,sbp_lt110=-0.0835358,sbp_gte110=0.3592852,dm=0.8348585,smk=0.4831078,bmi_lt30=0,bmi_gte30=0,egfr_lt60=0.4864619,egfr_gte60=0.0397779,bptx=0.2265309,statin=-0.0592374,bptx_sbp=-0.0395762,statin_non_hdl=0.0844423,age_non_hdl=-0.0567839,age_hdl=0.0325692,age_sbp=-0.1035985,age_dm=-0.2417542,age_smk=-0.0791142,age_bmi=0,age_egfr=-0.1671492,const=-3.8199750),
  'male':dict(age=0.7099847,non_hdl=0.1658663,hdl=-0.1144285,sbp_lt110=-0.2837212,sbp_gte110=0.3239977,dm=0.7189597,smk=0.3956973,bmi_lt30=0,bmi_gte30=0,egfr_lt60=0.3690075,egfr_gte60=0.0203619,bptx=0.2036522,statin=-0.0865581,bptx_sbp=-0.0322916,statin_non_hdl=0.1145630,age_non_hdl=-0.0300005,age_hdl=0.0232747,age_sbp=-0.0927024,age_dm=-0.2018525,age_smk=-0.0970527,age_bmi=0,age_egfr=-0.1217081,const=-3.5006550)},
 'hf':{
  'female':dict(age=0.8998235,non_hdl=0,hdl=0,sbp_lt110=-0.4559771,sbp_gte110=0.3576505,dm=1.0383460,smk=0.5839160,bmi_lt30=-0.0072294,bmi_gte30=0.2997706,egfr_lt60=0.7451638,egfr_gte60=0.0557087,bptx=0.3534442,statin=0,bptx_sbp=-0.0981511,statin_non_hdl=0,age_non_hdl=0,age_hdl=0,age_sbp=-0.0946663,age_dm=-0.3581041,age_smk=-0.1159453,age_bmi=-0.0038780,age_egfr=-0.1884289,const=-4.3104090),
  'male':dict(age=0.8972642,non_hdl=0,hdl=0,sbp_lt110=-0.6811466,sbp_gte110=0.3634461,dm=0.9237760,smk=0.5023736,bmi_lt30=-0.0485841,bmi_gte30=0.3726929,egfr_lt60=0.6926917,egfr_gte60=0.0251827,bptx=0.2980922,statin=0,bptx_sbp=-0.0497731,statin_non_hdl=0,age_non_hdl=0,age_hdl=0,age_sbp=-0.1289201,age_dm=-0.3040924,age_smk=-0.1401688,age_bmi=0.0068126,age_egfr=-0.1797778,const=-3.9463910)}}

def prevent(df, outcome):
    age=(df.RIDAGEYR-55)/10; nh=(df.tc-df.hdl)*0.02586-3.5; hd=(df.hdl*0.02586-1.3)/0.3
    sl=(df.sbp.clip(upper=110)-110)/20; sg=(df.sbp.clip(lower=110)-130)/20
    bl=(df.bmi.clip(upper=30)-25)/5; bg=(df.bmi.clip(lower=30)-30)/5
    el=(df.egfr.clip(upper=60)-60)/-15; eg=(df.egfr.clip(lower=60)-90)/-15
    out=np.full(len(df),np.nan)
    for sex,lab in [(2,'female'),(1,'male')]:
        m=(df.RIAGENDR==sex).values; c=COEF[outcome][lab]
        lp=(c['const']+c['age']*age+c['non_hdl']*nh+c['hdl']*hd+c['sbp_lt110']*sl+c['sbp_gte110']*sg
            +c['dm']*df.dm+c['smk']*df.smk+c['bmi_lt30']*bl+c['bmi_gte30']*bg
            +c['egfr_lt60']*el+c['egfr_gte60']*eg+c['bptx']*df.bptx+c['statin']*df.statin
            +c['bptx_sbp']*sg*df.bptx+c['statin_non_hdl']*nh*df.statin
            +c['age_non_hdl']*age*nh+c['age_hdl']*age*hd+c['age_sbp']*age*sg
            +c['age_dm']*age*df.dm+c['age_smk']*age*df.smk
            +c['age_bmi']*age*((df.bmi-25)/5)+c['age_egfr']*age*el)
        out[m]=1/(1+np.exp(-lp.values[m]))
    return out*100
