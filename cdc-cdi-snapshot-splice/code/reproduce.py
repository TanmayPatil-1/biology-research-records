#!/usr/bin/env python3
"""Aggregates only. CDC CDI Socrata hksd-2xuw snapshot-splice census.
One command: python3 reproduce.py  (prints JSON; compare results.json)"""
import urllib.request, json, urllib.parse
def soc(soql):
    u = "https://data.cdc.gov/resource/hksd-2xuw.json?" + urllib.parse.urlencode({'$query': soql})
    req = urllib.request.Request(u, headers={'User-Agent': 'OpenBiology-hunt/1.0'})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.load(r)
out = {}
out['by_year'] = soc("SELECT yearstart, count(distinct questionid) as questions, count(distinct topicid) as topics, count(distinct locationabbr) as locations, count(*) as rows, sum(case(datavalue IS NULL,1,true,0)) as missing_value GROUP BY yearstart ORDER BY yearstart")
out['totals'] = soc("SELECT count(distinct questionid) as questions, count(distinct topicid) as topics, count(distinct locationabbr) as locations, count(*) as rows")
out['span'] = soc("SELECT yearend-yearstart as span, count(*) as rows GROUP BY span ORDER BY span")
out['strat'] = soc("SELECT stratificationcategoryid1, count(*) as rows GROUP BY stratificationcategoryid1 ORDER BY rows DESC")
out['source_by_year'] = soc("SELECT yearstart, datasource, count(distinct questionid) as q, count(*) as rows GROUP BY yearstart, datasource ORDER BY yearstart, rows DESC")
out['us_rows'] = soc("SELECT count(*) as rows WHERE locationabbr='US'")
out['valuetype'] = soc("SELECT datavaluetypeid, count(*) as rows GROUP BY datavaluetypeid ORDER BY rows DESC")
out['meta_rows'] = soc("SELECT count(*) as rows WHERE yearstart='2023' AND datasource='NVSS'")
print(json.dumps(out, indent=1))
