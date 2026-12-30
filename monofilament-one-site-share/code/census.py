import json, urllib.request, re, csv, os, html
os.makedirs('scratch/fulltext',exist_ok=True)
d=json.load(open('scratch/europepmc_q1.json'))
rows=[]
for r in d['resultList']['result']:
    ab=r.get('abstractText') or ''
    if not ('NHANES' in ab or 'National Health' in ab): continue
    pmcid=r.get('pmcid'); text=ab; source='abstract'
    if pmcid:
        path=f'scratch/fulltext/{pmcid}.txt'
        if not os.path.exists(path):
            try:
                url=f'https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/'
                xml=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read().decode('utf-8','ignore')
                txt=re.sub(r'<[^>]+>',' ',xml); txt=html.unescape(re.sub(r'\s+',' ',txt))
                open(path,'w').write(txt)
            except Exception as e:
                print('FAIL',pmcid,e)
        if os.path.exists(path):
            text=open(path).read(); source='fulltext'
    low=text.lower()
    # definition snippets around insensate
    snippets=[]
    for m in re.finditer(r'insensate|insensitive areas|insensitive sites',low):
        s=text[max(0,m.start()-220):m.start()+220]
        if any(k in s.lower() for k in ['defined','definition','at least','one or more','≥','>=','two or more','three or more']):
            snippets.append(re.sub(r'\s+',' ',s))
    # coding heuristics, manual review follows
    ge1 = bool(re.search(r'(at least (one|1)|one or more|≥\s*1|>=\s*1|1 or more)\s+(insensate|insensitive)',low)) or bool(re.search(r'defined as[^.]{0,80}(one|1)[^.]{0,40}insensate',low))
    ge2sens = bool(re.search(r'(two or more|≥\s*2|>=\s*2|at least (two|2))\s+(insensate|insensitive)',low))
    ge3 = bool(re.search(r'(three or more|≥\s*3|>=\s*3|at least (three|3))\s+(insensate|insensitive)',low))
    exact1 = bool(re.search(r'exactly (one|1)\s+(insensate|insensitive)',low))
    rows.append(dict(year=r.get('pubYear'),pmid=r.get('pmid'),pmcid=pmcid,doi=r.get('doi'),title=r.get('title'),source=source,ge1=ge1,ge2_mention=ge2sens,ge3_mention=ge3,exact1_mention=exact1,snippets=' || '.join(snippets[:4])))
    print(rows[-1]['year'],rows[-1]['pmid'],source,'ge1',ge1,'ge2',ge2sens,'ge3',ge3,'exact1',exact1,'|',(r.get('title') or '')[:90])
with open('results/census_raw.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print('n NHANES-abstract rows',len(rows))
