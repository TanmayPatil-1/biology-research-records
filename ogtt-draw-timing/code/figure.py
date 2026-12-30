import pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt, os
base=os.path.join(os.path.dirname(__file__),'..')
b=pd.read_csv(os.path.join(base,'results','by_timing_bin.csv')); c=pd.read_csv(os.path.join(base,'results','by_cycle.csv'))
fig,ax=plt.subplots(1,2,figsize=(9,3.6))
ax[0].errorbar(b['bin'],b['ge140'],yerr=1.96*b['ge140_se'],marker='o',capsize=3); ax[0].set_ylabel('2-h glucose ≥140 mg/dL (%)'); ax[0].set_xlabel('Minutes, challenge to second draw'); ax[0].tick_params(axis='x',rotation=30)
x=range(len(c)); ax[1].errorbar([i-.15 for i in x],c['ge140_obs'],yerr=1.96*c['ge140_obs_se'],marker='o',capsize=3,label='Observed')
ax[1].errorbar([i+.15 for i in x],c['ge140_std120'],yerr=1.96*c['ge140_std120_se'],marker='s',capsize=3,label='Standardised to 120 min')
ax[1].set_xticks(list(x)); ax[1].set_xticklabels(c['cycle'],rotation=30); ax[1].set_ylabel('≥140 mg/dL (%)'); ax[1].legend(fontsize=8)
fig.tight_layout(); fig.savefig(os.path.join(base,'figures','ogtt_timing.png'),dpi=200)
