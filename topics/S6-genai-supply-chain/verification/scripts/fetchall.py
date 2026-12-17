import csv,hashlib,subprocess,concurrent.futures as cf,os,json,re,sys
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36"
P='pages/'
urls=set()
for r in csv.DictReader(open('C:/research/IGS_course_development/topics/S6-genai-supply-chain/data/timeline.csv',encoding='utf-8')):
    urls|={s.strip() for s in r['sources'].split(' ; ') if s.strip().startswith('http')}
ov=open('C:/research/IGS_course_development/topics/S6-genai-supply-chain/overview.md',encoding='utf-8').read()
urls|={u.rstrip('.,;）)') for u in re.findall(r'https?://[^\s）)，、]+',ov)}
idx={}
def get(u):
    h=hashlib.md5(u.encode()).hexdigest()[:12]
    raw=P+h+'.raw'
    if not os.path.exists(raw):
        o=subprocess.run(['curl','-s','-L','-m','45','--max-filesize','30000000','-A',UA,'-H','Accept-Language: en,zh-TW;q=0.8','-o',raw,'-w','%{http_code} %{content_type}',u],capture_output=True,text=True).stdout
    else: o='cached'
    return u,h,o
with cf.ThreadPoolExecutor(12) as ex:
    for u,h,o in ex.map(get,sorted(urls)): idx[u]={'h':h,'status':o}
json.dump(idx,open('pages/index.json','w'),indent=0)
print(len(urls))
