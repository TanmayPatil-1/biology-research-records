import pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
import os
res=os.environ.get('RESULTS_DIR','results'); out=os.environ.get('FIG_DIR','figures'); os.makedirs(out,exist_ok=True)
d=pd.read_csv(f'{res}/prevalence.csv')
sub=d[d.group.isin(['pooled','cycle'])]
fig,axes=plt.subplots(1,2,figsize=(10,4.2))
x=range(len(sub)); w=0.25
for i,(col,se,lab) in enumerate([('ge1_pct','ge1_se','≥1 site'),('ge2_pct','ge2_se','≥2 sites'),('ge3_pct','ge3_se','≥3 sites')]):
    axes[0].bar([v+(i-1)*w for v in x],sub[col],width=w,yerr=sub[se],capsize=3,label=lab)
axes[0].set_xticks(list(x)); axes[0].set_xticklabels(['1999-2004\npooled','1999-2000','2001-2002','2003-2004'],fontsize=8)
axes[0].set_ylabel('Prevalence (%)'); axes[0].set_title('PN prevalence by site-count definition'); axes[0].legend(fontsize=8)
axes[1].bar(list(x),sub.exact1_share_pos_pct,yerr=sub.exact1_share_pos_se,capsize=3,color='#4477aa')
axes[1].axhline(50,color='k',ls='--',lw=1); axes[1].set_ylim(0,70)
axes[1].set_xticks(list(x)); axes[1].set_xticklabels(['1999-2004\npooled','1999-2000','2001-2002','2003-2004'],fontsize=8)
axes[1].set_ylabel('% of ≥1 positives'); axes[1].set_title('Exactly-1-site share of positives')
fig.tight_layout(); fig.savefig(f'{out}/figure1.png',dpi=200)
print('figure written')
