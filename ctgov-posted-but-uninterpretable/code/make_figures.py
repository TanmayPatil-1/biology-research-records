#!/usr/bin/env python3
"""Figure from results/summary.json only: composite legs, original vs validation vs pooled."""
import json, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(os.path.join(PKG, 'results', 'summary.json')))
legs = [('Phase 3 RCT primary:\nzero analyses', 'phase3_rct_no_analysis'),
        ('Limitations &\nCaveats empty', 'limitations_empty'),
        ('Subgroup outcome/AE\ngroup title (proxy)', 'subgroup_title')]
fig, ax = plt.subplots(figsize=(8, 4.2))
for i, (label, key) in enumerate(legs):
    for j, (src, color, marker) in enumerate([
            ('original_seed42', '#7f7f7f', 's'), ('validation_seed20261229', '#1f77b4', 'o'),
            ('pooled', '#d62728', 'D')]):
        d = S[src][key]; y = i + (j - 1) * 0.22
        ax.errorbar(d['pct'], y, xerr=[[d['pct'] - d['wilson95'][0]], [d['wilson95'][1] - d['pct']]],
                    fmt=marker, color=color, capsize=3, markersize=5,
                    label=['Original (n=600, seed 42)', 'Validation (n=600, disjoint)', 'Pooled'][j] if i == 0 else None)
        ax.annotate(f"{d['k']}/{d['n']} = {d['pct']:.1f}%", (d['wilson95'][1] + 1.5, y),
                    va='center', fontsize=8, color=color)
ax.set_yticks(range(len(legs))); ax.set_yticklabels([l for l, _ in legs], fontsize=9)
ax.set_xlabel('Percent of trials (Wilson 95% CI)'); ax.set_xlim(0, 118)
ax.invert_yaxis(); ax.grid(axis='x', alpha=0.3); ax.legend(fontsize=8, loc='lower right')
ax.set_title('ClinicalTrials.gov "posted but uninterpretable" composite\nPhase 2/3, completed, results posted, primary completion 2018-2023', fontsize=10)
fig.tight_layout()
fig.savefig(os.path.join(PKG, 'figures', 'fig1_composite_legs.png'), dpi=200)
print('wrote figures/fig1_composite_legs.png')
