import re,hashlib,os,sys
txt=open('link_cand_a.md',encoding='utf-8').read()
urls=set(re.findall(r'https?://[^\s;]+',txt))
for u in sorted(urls):
    h=hashlib.md5(u.encode()).hexdigest()[:12]
    p='pages/'+h+'.txt'
    sz=os.path.getsize(p) if os.path.exists(p) else -1
    print(h,sz,u)
