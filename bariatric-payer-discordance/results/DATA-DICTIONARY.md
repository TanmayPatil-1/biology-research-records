# Data dictionary
| file | column pattern | definition | unit |
|---|---|---|---|
| headline/payer_x_definition/osa | comorbidity_def | narrow/medium/broad/planlist_dx/medium_masld/medium_masld274/medium_osa_masld/broad_masld_osa (see README) | — |
| headline/payer_x_definition/osa | group | insured_known_payer, payer type, or ALL | — |
| headline/payer_x_definition/osa | *_M, *_ci_lo_M, *_ci_hi_M, *_n | weighted estimate, Taylor 95% CI, unweighted n for pop/asmbs_recommend/asmbs_consider/asmbs_any/template_eligible/discordant_total/discordant_recommend_tier/discordant_consider_tier | millions |
| headline/payer_x_definition/osa | discordant_share_of_asmbs_any_pct (+CI) | discordant / ASMBS-any within group | % |
| planmix_sensitivity | scenario, asmbs_adopted_share, no_benefit_share | scenario shares s and b (see README) | share |
| planmix_sensitivity | *_discordant_M | scenario-adjusted discordant totals | millions |
| pooled_small_cells | cell, pop_*, asmbs_any_medium_*, discordant_medium_*, discordant_share_* | pooled-cycle cell estimates with design CIs; Asian rows report BMI 27.5-34.9 count in discordant_medium_* columns | millions / % |
| meta.json | — | n, population, design df, CAP/OSA availability, headline scalars | — |
