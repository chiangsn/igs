import requests,re,html,sys
H={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'}
u=sys.argv[1]; kw=sys.argv[2:]
r=requests.get(u,headers=H,timeout=40)
t=re.sub(r'<(script|style)[^>]*>.*?</\1>','',r.text,flags=re.S|re.I)
t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=' '.join(t.split())
print(r.status_code,len(t))
for k in kw:
    for m in re.finditer(k,t):
        print('..',t[max(0,m.start()-300):m.start()+500]); break
