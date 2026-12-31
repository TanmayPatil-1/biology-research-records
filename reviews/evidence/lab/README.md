# Five choices that change a research result

Download [Research_explorer.html](../Research_explorer.html) and open the saved file in a browser. GitHub displays HTML as source. The file needs no server. It uses aggregate tables embedded at build time, makes no external requests as you work, and offers optional links to the source material. Reset any exhibit to restore its defaults.

1. **National benchmarks.** Test [six percentage and count pairs](../brfss_pairs/README.md) from the 2023 report against seven populations. In the second panel, try [90 national subgroup comparisons](../brfss_benchmarks/README.md) over five editions. These are separate controls.
2. **Hearing.** Compare eligibility rules at two severity cutoffs, check the influence of upper limits at 8 kHz and vary unresolved outcomes. The range experiment is at ≥35 dB. The missing-outcome sliders use ≥20 dB. They are separate questions and have their own assumptions.
3. **Obesity trends.** Change the survey measure and age distribution, then ask how much the four incompletely observed states would have to change for a flat fixed-reference result. The second exercise always refers to obesity.
4. **Uninsured rates.** Search by area name or five-digit county code. The [public prototype review](https://github.com/TanmayPatil-1/biology-research-records/tree/e8ed4d25692040d9b27617d06e6ca9046abd7c6b/reviews/places/summary) supplies [two aggregate CSVs](../places/summary/results/) for this exhibit. The display compares tract medians and shows where two names pooled separate county codes. A tract median gives each tract equal influence.
5. **Medication costs.** Compare eight reconstructions or scenarios. All values are model outputs. The workbook and actual spending remain unknown.

This is an AI-assisted methods review. The choices are sensitivity analyses. They do not recommend treatment, reconstruct unobserved outcomes or establish priority.

## Rebuild and test offline

From the parent directory, on Python 3.11 or later, the first command compares the exact bytes. The second writes a new local copy. The optional third command uses Python Playwright and a locally installed Chromium browser, with the context offline. Set the CHROMIUM environment variable to override /usr/bin/chromium.

~~~sh
python -B lab/make.py --check
python -B lab/make.py copy.html
python -B lab/check_browser.py copy.html
~~~

The browser check exercises the controls at three viewport widths, inspects rendered results and checks that all name groups reproduce their saved reference values. It is a software test. The separate study folders explain the data, calculations and limitations.
