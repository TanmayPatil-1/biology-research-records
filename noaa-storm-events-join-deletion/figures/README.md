# Figures

## fig1-deaths-retained.svg

Alt text: Bar chart of the percentage of deaths retained after an
inner join of NOAA Storm Events details to locations, for 16 sampled
years. 1996, 2000 and 2005 retain 100 percent. Every sampled year
from 2007 onward retains far less: 36 percent in 2007, 47 percent in
2015 (the highest since 2007), 12 percent in 2021, 8 percent in 2022,
7 percent in 2023, 10 percent in 2024, and 27 percent in 2025. 2006
is excluded because its locations file is anomalous. Bars are
directly labelled with percentages, so colour is not the sole
encoding.

Data: `../results/by_year.csv`
(`deaths_retained_distinct_share`). Regenerated offline by
`python3 ../code/make_figure.py` (also run by `bash ../reproduce.sh`).
License: CC BY 4.0.
