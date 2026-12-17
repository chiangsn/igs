import csv,sys,re
REG={"East Asia","Southeast Asia","South Asia","Middle East & North Africa","Sub-Saharan Africa","Europe","North America","Latin America & Caribbean","Oceania & Pacific","Arctic","Global"}
TYP=set("movement disaster lawsuit policy treaty conference publication war institution program technology other".split())
FIRST=set("materials equipment chips hardware datacenter energy capital data labor models consumer waste governance".split())
COLS="id,year_start,year_end,region,country,lat,lon,name,type,issue,actors,outcome,linked_ids,sources".split(",")
for f in sys.argv[1:]:
    rows=list(csv.DictReader(open(f,encoding='utf-8-sig')))
    print(f,len(rows))
    for r in rows:
        e=[]
        if list(r.keys())!=COLS: e.append('cols')
        if r['region'] not in REG: e.append('region='+r['region'])
        if r['type'] not in TYP: e.append('type='+r['type'])
        if r['issue'].split(';')[0].strip() not in FIRST: e.append('issue='+r['issue'][:20])
        try:
            int(r['year_start']);int(r['year_end']);float(r['lat']);float(r['lon'])
        except: e.append('num')
        src=[s for s in r['sources'].split(' ; ') if s.strip()]
        if not any('wikipedia' not in s for s in src): e.append('nowiki-src')
        if e: print(' ',r['id'],e)
