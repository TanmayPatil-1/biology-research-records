#!/usr/bin/env python3
"""NOAA Storm Events join-deletion recompute. Aggregates only.
Usage: python3 code/analyze.py <scratch_dir> <out_dir> --download
Fetches the 51 pinned vintage files from NCEI into <scratch_dir> (raw bulk,
not packaged) and writes aggregate CSVs only to <out_dir>. See ../README.md
and ../DATA_PROVENANCE.md. Delete the scratch directory afterwards."""
import sys, os, glob, re, csv, urllib.request
import pandas as pd

BASE = "https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/"
FILES = """StormEvents_details-ftp_v1.0_d1996_c20260323.csv.gz
StormEvents_locations-ftp_v1.0_d1996_c20260707.csv.gz
StormEvents_fatalities-ftp_v1.0_d1996_c20260323.csv.gz
StormEvents_details-ftp_v1.0_d2000_c20260323.csv.gz
StormEvents_locations-ftp_v1.0_d2000_c20260707.csv.gz
StormEvents_fatalities-ftp_v1.0_d2000_c20260323.csv.gz
StormEvents_details-ftp_v1.0_d2005_c20260323.csv.gz
StormEvents_locations-ftp_v1.0_d2005_c20260707.csv.gz
StormEvents_fatalities-ftp_v1.0_d2005_c20260323.csv.gz
StormEvents_details-ftp_v1.0_d2010_c20261119.csv.gz
StormEvents_locations-ftp_v1.0_d2010_c20261119.csv.gz
StormEvents_fatalities-ftp_v1.0_d2010_c20261119.csv.gz
StormEvents_details-ftp_v1.0_d2015_c20260323.csv.gz
StormEvents_locations-ftp_v1.0_d2015_c20260707.csv.gz
StormEvents_fatalities-ftp_v1.0_d2015_c20260323.csv.gz
StormEvents_details-ftp_v1.0_d2020_c20261119.csv.gz
StormEvents_locations-ftp_v1.0_d2020_c20261119.csv.gz
StormEvents_fatalities-ftp_v1.0_d2020_c20261119.csv.gz
StormEvents_details-ftp_v1.0_d2022_c20261119.csv.gz
StormEvents_locations-ftp_v1.0_d2022_c20261119.csv.gz
StormEvents_fatalities-ftp_v1.0_d2022_c20261119.csv.gz
StormEvents_details-ftp_v1.0_d2023_c20261119.csv.gz
StormEvents_locations-ftp_v1.0_d2023_c20261119.csv.gz
StormEvents_fatalities-ftp_v1.0_d2023_c20261119.csv.gz
StormEvents_details-ftp_v1.0_d2024_c20261119.csv.gz
StormEvents_locations-ftp_v1.0_d2024_c20261119.csv.gz
StormEvents_fatalities-ftp_v1.0_d2024_c20261119.csv.gz
StormEvents_details-ftp_v1.0_d2025_c20261119.csv.gz
StormEvents_locations-ftp_v1.0_d2025_c20261119.csv.gz
StormEvents_fatalities-ftp_v1.0_d2025_c20261119.csv.gz
StormEvents_details-ftp_v1.0_d2006_c20261119.csv.gz
StormEvents_locations-ftp_v1.0_d2006_c20261119.csv.gz
StormEvents_fatalities-ftp_v1.0_d2006_c20261119.csv.gz
StormEvents_details-ftp_v1.0_d2007_c20261119.csv.gz
StormEvents_locations-ftp_v1.0_d2007_c20261119.csv.gz
StormEvents_fatalities-ftp_v1.0_d2007_c20261119.csv.gz
StormEvents_details-ftp_v1.0_d2008_c20260323.csv.gz
StormEvents_locations-ftp_v1.0_d2008_c20260707.csv.gz
StormEvents_fatalities-ftp_v1.0_d2008_c20260323.csv.gz
StormEvents_details-ftp_v1.0_d2009_c20261119.csv.gz
StormEvents_locations-ftp_v1.0_d2009_c20261119.csv.gz
StormEvents_fatalities-ftp_v1.0_d2009_c20261119.csv.gz
StormEvents_details-ftp_v1.0_d2018_c20261119.csv.gz
StormEvents_locations-ftp_v1.0_d2018_c20261119.csv.gz
StormEvents_fatalities-ftp_v1.0_d2018_c20261119.csv.gz
StormEvents_details-ftp_v1.0_d2019_c20261119.csv.gz
StormEvents_locations-ftp_v1.0_d2019_c20261119.csv.gz
StormEvents_fatalities-ftp_v1.0_d2019_c20261119.csv.gz
StormEvents_details-ftp_v1.0_d2021_c20261119.csv.gz
StormEvents_locations-ftp_v1.0_d2021_c20261119.csv.gz
StormEvents_fatalities-ftp_v1.0_d2021_c20261119.csv.gz""".split()

PINNED = {}
for _f in FILES:
    _m = re.match(r"StormEvents_(\w+)-ftp_v1\.0_d(\d+)_", _f)
    PINNED[(_m.group(1), int(_m.group(2)))] = _f

def find(scratch, kind, year):
    # exact pinned filename only; never glob-last vintage in scratch
    return os.path.join(scratch, PINNED[(kind, year)])

def main():
    scratch = sys.argv[1] if len(sys.argv) > 1 else "scratch"
    out = sys.argv[2] if len(sys.argv) > 2 else "results"
    if "--download" in sys.argv:
        os.makedirs(scratch, exist_ok=True)
        for f in FILES:
            p = os.path.join(scratch, f)
            if not os.path.exists(p):
                print("fetch", f); urllib.request.urlretrieve(BASE + f, p)
    os.makedirs(out, exist_ok=True)
    years = [1996, 2000, 2005, 2006, 2007, 2008, 2009, 2010, 2015, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]
    rows, typerows, czrows, staterows = [], [], [], []
    for y in years:
        d = pd.read_csv(find(scratch, "details", y), low_memory=False,
                        usecols=["EVENT_ID","EPISODE_ID","STATE","EVENT_TYPE","CZ_TYPE",
                                 "INJURIES_DIRECT","INJURIES_INDIRECT","DEATHS_DIRECT","DEATHS_INDIRECT",
                                 "BEGIN_LAT","BEGIN_LON"])
        loc = pd.read_csv(find(scratch, "locations", y), usecols=["EVENT_ID","LOCATION_INDEX"])
        fat = pd.read_csv(find(scratch, "fatalities", y), usecols=["EVENT_ID","FATALITY_TYPE"])
        d.columns = [c.lower() for c in d.columns]
        d["deaths"] = d.deaths_direct + d.deaths_indirect
        d["injuries"] = d.injuries_direct + d.injuries_indirect
        nloc = loc.groupby("EVENT_ID").size().rename("nloc")
        nfat = fat.groupby("EVENT_ID").size().rename("nfat")
        d = d.join(nloc, on="event_id").join(nfat, on="event_id")
        d["nloc"] = d.nloc.fillna(0); d["nfat"] = d.nfat.fillna(0)
        has = d.nloc > 0
        heat = d.event_type.isin(["Heat", "Excessive Heat"])
        # naive summed measures under each join (multiplicity applied)
        inner_loc_deaths = (d.deaths * d.nloc).sum()          # inner join rows, sum details col
        left_loc_deaths = (d.deaths * d.nloc.clip(lower=1)).sum()
        fat_join_deaths = (d.deaths * d.nfat).sum()           # inner join fatalities
        double_deaths = (d.deaths * d.nfat * d.nloc).sum()    # R merge() twice
        rows.append(dict(
            year=y, details_events=len(d), details_unique_event_id=d.event_id.nunique(),
            locations_rows=len(loc), locations_distinct_events=loc.EVENT_ID.nunique(),
            fatalities_rows=len(fat), fatalities_distinct_events=fat.EVENT_ID.nunique(),
            loc_orphan_rows=int((~loc.EVENT_ID.isin(set(d.event_id))).sum()),
            fat_orphan_rows=int((~fat.EVENT_ID.isin(set(d.event_id))).sum()),
            max_nloc=int(d.nloc.max()), max_nfat=int(d.nfat.max()),
            events_with_loc_share=has.mean(),
            total_deaths=int(d.deaths.sum()), total_injuries=int(d.injuries.sum()),
            deaths_retained_distinct_share=d.loc[has, "deaths"].sum() / d.deaths.sum(),
            injuries_retained_distinct_share=d.loc[has, "injuries"].sum() / d.injuries.sum(),
            inner_loc_summed_deaths=int(inner_loc_deaths),
            inner_loc_summed_deaths_factor=inner_loc_deaths / d.deaths.sum(),
            left_loc_summed_deaths_factor=left_loc_deaths / d.deaths.sum(),
            left_loc_summed_injuries_factor=(d.injuries * d.nloc.clip(lower=1)).sum() / d.injuries.sum(),
            fat_join_summed_deaths=int(fat_join_deaths),
            fat_join_summed_deaths_factor=fat_join_deaths / d.deaths.sum(),
            double_merge_summed_deaths=int(double_deaths),
            double_merge_summed_deaths_factor=double_deaths / d.deaths.sum(),
            heat_events=int(heat.sum()), heat_deaths=int(d.loc[heat, "deaths"].sum()),
            heat_death_share=d.loc[heat, "deaths"].sum() / d.deaths.sum(),
            heat_loc_coverage=has[heat].mean() if heat.sum() else None,
            types_total=d.event_type.nunique(),
            types_zero_loc=int((d.groupby("event_type").nloc.max() == 0).sum()),
            begin_lat_nonnull_share=d.begin_lat.notna().mean(),
            heat_begin_lat_nonnull_share=d.loc[heat, "begin_lat"].notna().mean() if heat.sum() else None,
            fat_direct_rows=int((fat.FATALITY_TYPE == "D").sum()),
            fat_indirect_rows=int((fat.FATALITY_TYPE == "I").sum()),
            details_deaths_direct=int(d.deaths_direct.sum()),
            details_deaths_indirect=int(d.deaths_indirect.sum()),
        ))
        g = d.groupby("event_type").agg(events=("event_id","count"), deaths=("deaths","sum"),
                injuries=("injuries","sum"), loc_cov=("nloc", lambda s: (s > 0).mean()),
                deaths_retained=("deaths", lambda s: 0))
        g["deaths_retained"] = d[has].groupby("event_type").deaths.sum().reindex(g.index).fillna(0)
        g["double_merge_deaths"] = (d.deaths * d.nfat * d.nloc).groupby(d.event_type).sum()
        g["year"] = y; typerows.append(g.reset_index())
        c = d.groupby("cz_type").agg(events=("event_id","count"), deaths=("deaths","sum"),
                injuries=("injuries","sum"), loc_cov=("nloc", lambda s: (s > 0).mean()))
        c["year"] = y; czrows.append(c.reset_index())
        s = d.groupby("state").agg(deaths_recorded=("deaths","sum"))
        s["deaths_inner_loc_distinct"] = d[has].groupby("state").deaths.sum().reindex(s.index).fillna(0)
        s["deaths_double_merge"] = (d.deaths * d.nfat * d.nloc).groupby(d.state).sum()
        s["year"] = y; staterows.append(s.reset_index())
        print(y, "deaths", int(d.deaths.sum()), "retained %.3f" % rows[-1]["deaths_retained_distinct_share"],
              "heat_share %.3f cov %s" % (rows[-1]["heat_death_share"], rows[-1]["heat_loc_coverage"]),
              "fat_factor %.2f double %.2f" % (rows[-1]["fat_join_summed_deaths_factor"], rows[-1]["double_merge_summed_deaths_factor"]))
    pd.DataFrame(rows).to_csv(os.path.join(out, "by_year.csv"), index=False)
    pd.concat(typerows).to_csv(os.path.join(out, "by_year_event_type.csv"), index=False)
    pd.concat(czrows).to_csv(os.path.join(out, "by_year_cz_type.csv"), index=False)
    pd.concat(staterows).to_csv(os.path.join(out, "by_year_state.csv"), index=False)
    # pooled headline scope: 13 sampled years 2007-2025 only
    R = pd.DataFrame(rows)
    R = R[R.year.between(2007, 2025)]
    print("POOLED 13 sampled years 2007-2025: deaths", R.total_deaths.sum(),
          "retained share %.4f" % ((R.deaths_retained_distinct_share * R.total_deaths).sum() / R.total_deaths.sum()),
          "heat deaths", R.heat_deaths.sum(), "heat share %.4f" % (R.heat_deaths.sum() / R.total_deaths.sum()))

if __name__ == "__main__":
    main()
