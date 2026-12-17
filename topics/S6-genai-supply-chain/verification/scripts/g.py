import hashlib,os,sys,re
u=sys.argv[1]; pats=sys.argv[2:]
p=os.path.join('pages',hashlib.md5(u.encode()).hexdigest()[:12]+'.txt')
t=open(p,encoding='utf-8',errors='replace').read()
t=re.sub(r'\s+',' ',t)
for pat in pats:
    ms=list(re.finditer(pat,t,re.I))
    print(f'== {pat}: {len(ms)}')
    for m in ms[:3]:
        print('   ...',t[max(0,m.start()-200):m.end()+200])
