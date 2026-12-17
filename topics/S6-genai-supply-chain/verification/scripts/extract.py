import json,os,subprocess,re,sys,html
from bs4 import BeautifulSoup
P='pages/'
idx=json.load(open(P+'index.json'))
ok=0
for u,d in idx.items():
    raw=P+d['h']+'.raw'; txt=P+d['h']+'.txt'
    t=''
    if os.path.exists(raw) and os.path.getsize(raw)>0:
        b=open(raw,'rb').read(8)
        if b.startswith(b'%PDF'):
            subprocess.run(['pdftotext','-q','-layout',raw,txt]); 
            t=open(txt,encoding='utf-8',errors='ignore').read() if os.path.exists(txt) else ''
        else:
            s=open(raw,'rb').read().decode('utf-8',errors='ignore')
            try:
                so=BeautifulSoup(s,'html.parser')
                for x in so(['script','style','noscript']): x.decompose()
                t=so.get_text(' ')
            except Exception: t=re.sub('<[^>]+>',' ',s)
            # also keep meta descriptions / json-ld text
            t+=' '+' '.join(re.findall(r'content="([^"]{30,})"',s))
            t=html.unescape(re.sub(r'\s+',' ',t))
            open(txt,'w',encoding='utf-8').write(t)
    d['len']=len(t)
    d['ok']=len(t)>1500 and not re.search(r'(Access Denied|Just a moment|captcha|Enable JavaScript and cookies|are you a robot)',t[:3000],re.I)
    ok+=d['ok']
json.dump(idx,open(P+'index.json','w'),indent=0)
print('usable',ok,'of',len(idx))
