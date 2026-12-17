import csv,json,re,sys
P='pages/'
idx=json.load(open(P+'index.json'))
def text(u):
    d=idx.get(u)
    if not d or not d.get('ok'): return None
    return open(P+d['h']+'.txt',encoding='utf-8',errors='ignore').read()
def norm(t): return re.sub(r'(?<=\d),(?=\d{3})','',t).replace('\u202f',' ')
def fmt(x):
    s=('%.3f'%x).rstrip('0').rstrip('.')
    return s
def variants(num,unit):
    v={num}
    try: x=float(num)
    except: return v
    if unit=='億': v|={fmt(x/10)+' billion',fmt(x/10)+'bn',fmt(x/10)+' bn',fmt(x/10)+'b ',fmt(x*100)+' million',num+'億',num+' 億'}
    if unit=='兆': v|={fmt(x)+' trillion',fmt(x*1000)+' billion',num+'兆',num+' 兆'}
    if unit=='萬': v|={fmt(x*10000),fmt(x*10)+',000',fmt(x/100)+' million',num+'万',num+'萬',fmt(x*10)+' thousand',fmt(x*10)+'k'}
    if unit=='%': v|={num+'%',num+' %',num+' percent',num+' per cent',num+'％'}
    return v
def nums(t):
    t=norm(t)
    out=[]
    for m in re.finditer(r'(\d+(?:\.\d+)?)\s*(億|兆|萬|万|%|％)?',t):
        n,u=m.group(1),m.group(2) or ''
        u={'万':'萬','％':'%'}.get(u,u)
        if not u and (len(n)<=2 or re.fullmatch(r'(19|20)\d\d',n)): continue  # skip small ints & years
        out.append((n,u))
    return list(dict.fromkeys(out))
rows=list(csv.DictReader(open('C:/research/IGS_course_development/topics/S6-genai-supply-chain/data/timeline.csv',encoding='utf-8')))
res={}
for r in rows:
    srcs=[s.strip() for s in r['sources'].split(' ; ') if s.strip()]
    texts=[norm(t) for t in (text(s) for s in srcs if 'wikipedia' not in s) if t]
    alltxt=' '.join(texts).lower()
    ns=nums(r['outcome'])
    found=[n for n,u in ns if any(v.lower() in alltxt for v in variants(n,u))]
    miss=[n+u for n,u in ns if n not in found]
    en=re.search(r'\(([^()]*)\)\s*$',r['name'])
    keys=[w for w in re.findall(r'[A-Z][A-Za-z0-9\-]{3,}',en.group(1) if en else '')]
    kf=[k for k in keys if k.lower() in alltxt]
    if not texts: cls='NOFETCH'
    elif miss or (keys and len(kf)/len(keys)<0.5): cls='CHECK'
    else: cls='PASS'
    res[r['id']]={'cls':cls,'nsrc':len(srcs),'usable':len(texts),'nums':len(ns),'miss':miss,'keys':f'{len(kf)}/{len(keys)}','pending':'待查證' in r['outcome']}
json.dump(res,open('match_result.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
import collections
print(collections.Counter(v['cls'] for v in res.values()))
