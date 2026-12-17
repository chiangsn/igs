import csv,re,json
ORDER="materials equipment chips hardware datacenter energy capital data labor models consumer waste governance".split()
rows=[]
for g in '1234':
    rows+=list(csv.DictReader(open(f'g{g}_timeline.csv',encoding='utf-8-sig')))
byid={r['id']:r for r in rows}
# duplicates: drop -> keep
DUP={'G4-014':'G2-052','G4-034':'G3-036','G4-035':'G3-034','G3-038':'G4-017'}
for d,k in DUP.items():
    srcs=[s for s in byid[k]['sources'].split(' ; ')]
    for s in byid[d]['sources'].split(' ; '):
        if s not in srcs: srcs.append(s)
    byid[k]['sources']=' ; '.join(srcs)
rows=[r for r in rows if r['id'] not in DUP]
COUNTRY={'G2-038':'France','G4-036':'Switzerland','G4-041':'Switzerland','G4-051':'Belgium','G4-061':'Belgium','G4-068':'Switzerland','G4-069':'Belgium'}
for r in rows:
    if r['id'] in COUNTRY and not r['country'].strip(): r['country']=COUNTRY[r['id']]
    if r['id']=='G3-044' and '待查證' not in r['outcome']: r['outcome']+='（只有 Wikipedia 來源，待查證）'
rows.sort(key=lambda r:(ORDER.index(r['issue'].split(';')[0].strip()),int(r['year_start']),r['id']))
m={}
for i,r in enumerate(rows,1): m[r['id']]=f'S6-T{i:03d}'
for d,k in DUP.items(): m[d]=m[k]
for r in rows:
    r['id']=m[r['id']]
    ids=[]
    for x in re.split(r'\s*;\s*',r['linked_ids'].strip()):
        if not x: continue
        x=m.get(x,x)
        if x!=r['id'] and x not in ids: ids.append(x)
    r['linked_ids']=';'.join(ids)
    r['country']=';'.join(c.strip() for c in r['country'].split(';') if c.strip())
    # normalize spaces in country separators like S1/S3 style
cols="id,year_start,year_end,region,country,lat,lon,name,type,issue,actors,outcome,linked_ids,sources".split(',')
import os
out='C:/research/IGS_course_development/topics/S6-genai-supply-chain/data'
os.makedirs(out,exist_ok=True)
with open(out+'/timeline.csv','w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
json.dump(m,open('idmap.json','w'),indent=0)
bad=[x for r in rows for x in r['linked_ids'].split(';') if x.startswith('G')]
print(len(rows),'unresolved',bad)
import collections;print(collections.Counter(r['issue'].split(';')[0] for r in rows))
print(collections.Counter(r['region'] for r in rows))
print('pending',sum('待查證' in r['outcome'] for r in rows))
