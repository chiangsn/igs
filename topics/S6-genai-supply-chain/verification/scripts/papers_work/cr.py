import requests, json, sys, re
H={'User-Agent':'readings-check/1.0'}
dois=sys.argv[1:]
out={}
for d in dois:
    r=requests.get('https://api.crossref.org/works/'+d,headers=H,timeout=30)
    if r.status_code!=200:
        print(d,'HTTP',r.status_code);continue
    m=r.json()['message']
    au='; '.join((a.get('given','')+' '+a.get('family','')).strip() for a in m.get('author',[]))
    yr=(m.get('published-print') or m.get('published-online') or m.get('issued'))['date-parts'][0][0]
    ab=re.sub('<[^>]+>','',m.get('abstract',''))[:900]
    print('==',d,'|',m['title'][0],'|',yr,'|',(m.get('container-title') or [''])[0],'|',au[:300])
    print('   ABS:',ab)
