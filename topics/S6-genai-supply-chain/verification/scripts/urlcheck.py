import csv,sys,subprocess,concurrent.futures as cf
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36"
urls={}
for f in sys.argv[2:]:
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        for s in r['sources'].split(' ; '):
            s=s.strip()
            if s.startswith('http'): urls.setdefault(s,[]).append(r['id'])
def chk(u):
    try:
        o=subprocess.run(['curl','-s','-L','-o','/dev/null','-m','25','-r','0-4095','-A',UA,'-w','%{http_code}',u],capture_output=True,text=True,timeout=40).stdout
    except Exception: o='TO'
    return u,o
with cf.ThreadPoolExecutor(12) as ex, open(sys.argv[1],'w',encoding='utf-8') as out:
    for u,c in ex.map(chk,urls):
        out.write(f"{c}\t{';'.join(urls[u])}\t{u}\n")
