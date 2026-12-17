import hashlib,os,sys,re
d='pages'
def f(u): return os.path.join(d,hashlib.md5(u.encode()).hexdigest()[:12]+'.txt')
import io
txt=open('link_cand_b.md',encoding='utf-8').read()
urls=sorted(set(re.findall(r'https?://[^\s;]+',txt)))
for u in urls:
    p=f(u); print(('OK %7d'%os.path.getsize(p)) if os.path.exists(p) else 'MISSING', u)
