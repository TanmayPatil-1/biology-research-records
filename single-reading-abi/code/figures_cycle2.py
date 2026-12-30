import pandas as pd, numpy as np, json, os, tempfile
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
SCRATCH = (os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
           or os.path.join(tempfile.gettempdir(), "single-reading-abi-scratch"))
RES=os.path.join(BASE,"results"); FIG=os.path.join(BASE,"figures"); os.makedirs(FIG,exist_ok=True)
o=json.load(open(os.path.join(RES,"results_cycle2.json")))
plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False})

# Fig1 RD binned by 6-month bins, weighted, protocol ABI
frames=[]
for cyc,lex,dem in [(1999,"LEXABPI","DEMO"),(2001,"LEXAB_B","DEMO_B"),(2003,"LEXAB_C","DEMO_C")]:
    l=pd.read_sas(os.path.join(SCRATCH,"data",lex+".xpt"))
    d=pd.read_sas(os.path.join(SCRATCH,"data",dem+".xpt"))[["SEQN","RIDAGEYR","RIDAGEEX","WTMEC2YR"]+(["WTMEC4YR"] if cyc<2003 else [])]
    m=l.merge(d,on="SEQN",how="left"); m["cycle"]=cyc; frames.append(m)
df=pd.concat(frames,ignore_index=True)
df["wt6"]=np.where(df.cycle<=2001,(2/3)*df.WTMEC4YR,(1/3)*df.WTMEC2YR)
for s in["L","R"]: df[f"abip_{s}"]=df[f"LEX{s}PTSM"]/df.LEXBRPM
df["minp"]=df[["abip_L","abip_R"]].min(axis=1,skipna=False)
df["PADbord"]=(df.minp<1.00).astype(float); df["borderline"]=((df.minp>0.90)&(df.minp<1.00)).astype(float)
s=df[df.RIDAGEEX.between(660,779)&df.minp.notna()].copy()
s["bin"]=((s.RIDAGEEX-660)//6)*6+663  # bin centers months
g=s.groupby("bin").apply(lambda t: pd.Series({
  "n":len(t),
  "PADbord":100*np.average(t.PADbord,weights=t.wt6),
  "borderline":100*np.average(t.borderline,weights=t.wt6),
  "sd":t.minp.std()})).reset_index()
g.to_csv(os.path.join(RES,"fig1_rd_bins.csv"),index=False)
fig,ax=plt.subplots(1,2,figsize=(9,3.6),sharex=True)
for a,col,lab in[(ax[0],"PADbord","PAD/borderline (min ABI<1.00) %"),(ax[0],"borderline","Borderline (0.90<min ABI<1.00) %")]:
    a.scatter((g.bin-720)/12,g[col],s=np.sqrt(g.n)*3,label=lab)
ax[0].axvline(0,color="k",ls="--",lw=1); ax[0].set_xlabel("Age at exam - 60 (years)"); ax[0].set_ylabel("Weighted %")
ax[0].legend(frameon=False,fontsize=8); ax[0].set_title("Protocol ABI prevalence around age-60 cliff")
ax[1].scatter((g.bin-720)/12,g.sd,s=np.sqrt(g.n)*3,color="darkred")
ax[1].axvline(0,color="k",ls="--",lw=1); ax[1].set_xlabel("Age at exam - 60 (years)"); ax[1].set_ylabel("SD of min ABI")
ax[1].set_title("Dispersion of min ABI")
fig.tight_layout(); fig.savefig(os.path.join(FIG,"fig1_RD_age60.png"),dpi=200); plt.close(fig)

# Fig2 decomposition prevalence
Dec=o["2_decomposition"]
labels=[("reading1","Reading 1 only\n(>=60 protocol)"),("debias_brach_minus1.83","R1, brachial\n-1.83 mmHg"),
("brachfix_ankle1_brmean","Ankle R1 /\nmean brachial"),("ankfix_ankmean_brach1","Mean ankle /\nbrachial R1"),
("reading2","Reading 2 only"),("mean","Mean of two\n(40-59 protocol)"),("maxankle","Max ankle /\nmean brachial")]
x=np.arange(len(labels)); pad=[Dec[k]["prev_pct"]["PAD"] for k,_ in labels]
pb=[Dec[k]["prev_pct"]["PAD"]+Dec[k]["prev_pct"]["borderline"] for k,_ in labels]
fig,ax=plt.subplots(figsize=(9,3.8))
ax.bar(x-0.2,pad,0.4,label="PAD (<=0.90)"); ax.bar(x+0.2,pb,0.4,label="PAD/borderline (<1.00)")
for i,(a,b) in enumerate(zip(pad,pb)):
    ax.text(i-0.2,a+0.15,f"{a:.2f}",ha="center",fontsize=8); ax.text(i+0.2,b+0.15,f"{b:.2f}",ha="center",fontsize=8)
ax.set_xticks(x); ax.set_xticklabels([l for _,l in labels],fontsize=8); ax.set_ylabel("Unweighted prevalence % (ages 40-59, n=2721)")
ax.set_title("Decomposition (UNWEIGHTED): brachial first-reading bias drives PAD excess\nweighted headline PAD 2.42%->1.59%; -1.83 mmHg is unweighted alerting"); ax.legend(frameon=False)
fig.tight_layout(); fig.savefig(os.path.join(FIG,"fig2_decomposition.png"),dpi=200); plt.close(fig)

# Fig3 mortality forest. Without the NCHS mortality files (see
# DATA_PROVENANCE.md), skip this figure and leave the committed one
# untouched instead of regenerating it from old results.
MORT_FILES=["NHANES_1999_2000_MORT_2019_PUBLIC.dat",
            "NHANES_2001_2002_MORT_2019_PUBLIC.dat",
            "NHANES_2003_2004_MORT_2019_PUBLIC.dat"]
MISSING_MORT=[f for f in MORT_FILES
              if not (os.path.exists(os.path.join(SCRATCH,"data_cycle2",f))
                      and os.path.getsize(os.path.join(SCRATCH,"data_cycle2",f))>0)]
if MISSING_MORT:
    print("WARNING: NCHS mortality files missing from scratch data_cycle2/: "
          +", ".join(MISSING_MORT)
          +" - skipping mortality forest figure; committed figure left untouched.")
    print("figs done (partial, no mortality figure)"); print(g.to_string())
    raise SystemExit(0)
M=o["5_mortality"]["dup_40_59_models"]
rows=[("PAD/bord: single reading",M["allcause_PADbord_single"]),("PAD/bord: mean of two",M["allcause_PADbord_mean"]),
("Both single+mean PAD/bord",M["allcause_concordance_groups"]["both_PADbord"]),
("Single-only (reclassified down)",M["allcause_concordance_groups"]["single_only_reclass_down"]),
("Mean-only (missed by single)",M["allcause_concordance_groups"]["mean_only"]),
("PAD: single (24 deaths)",M["allcause_PAD_single"]),("PAD: mean (21 deaths)",M["allcause_PAD_mean"])]
# Fuller-adjustment single-only HR comes from the appendix results so the
# in-image label always carries the labeled range with its CI, never a
# bare base HR (README quote-the-range rule). Wrapped title/x-label and
# bbox_inches="tight" keep every label inside the image (the previous
# single-line labels clipped at the right edge, hiding the fuller HR).
app=json.load(open(os.path.join(RES,"results_appendix.json")))
full=app["3_mortality"]["M1_fuller_allcause"]["concordance"]["single_only"]
base=M["allcause_concordance_groups"]["single_only_reclass_down"]
fig,ax=plt.subplots(figsize=(9,4.4))
y=np.arange(len(rows))[::-1]
for yi,(lab,r) in zip(y,rows):
    ax.errorbar(r["HR"],yi,xerr=[[r["HR"]-r["ci95_HR"][0]],[r["ci95_HR"][1]-r["HR"]]],fmt="o",capsize=3)
    ax.text(r["ci95_HR"][1]*1.05,yi,f'{r["HR"]:.2f} [{r["ci95_HR"][0]:.2f}, {r["ci95_HR"][1]:.2f}]',va="center",fontsize=8)
ax.axvline(1,color="k",ls="--",lw=1); ax.set_xscale("log"); ax.set_yticks(y); ax.set_yticklabels([l for l,_ in rows],fontsize=8)
ax.set_xlabel("All-cause mortality HR, base adjustment M0\n"
              "(age/sex/race/cycle, survey-weighted Cox)\n"
              f'Single-only: {base["HR"]:.2f} [{base["ci95_HR"][0]:.2f}, {base["ci95_HR"][1]:.2f}] base; '
              f'{full["HR"]:.2f} [{full["ci95_HR"][0]:.2f}, {full["ci95_HR"][1]:.2f}] fuller adjustment\n'
              "— quote the labeled range, never either alone")
ax.set_xlim(0.35,11)
ax.set_title("Ages 40-59 duplicates, mortality through 2019 (407 deaths)\n— base adjustment (M0)")
fig.tight_layout(); fig.savefig(os.path.join(FIG,"fig3_mortality_forest.png"),dpi=300,bbox_inches="tight"); plt.close(fig)
print("figs done"); print(g.to_string())
