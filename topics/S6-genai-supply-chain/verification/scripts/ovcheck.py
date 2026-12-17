import re,json,sys
sys.path.insert(0,'.')
exec(open('match.py',encoding='utf-8').read().split('rows=list')[0])
ov=open('C:/research/IGS_course_development/topics/S6-genai-supply-chain/overview.md',encoding='utf-8').read()
body=ov.split('---',1)[1] if '---' in ov else ov
# split into clauses ending with a URL
tot=okc=0;bad=[];nofetch=0
for para in body.split('\n'):
    for m in re.finditer(r'([^。；]*?)(https?://[^\s）)，、]+)',para):
        clause,u=m.group(1),m.group(2).rstrip('.,;）)')
        ns=nums(clause)
        if not ns: continue
        t=text(u)
        tot+=1
        if t is None: nofetch+=1; continue
        tl=norm(t).lower()
        miss=[n+un for n,un in ns if not any(v.lower() in tl for v in variants(n,un))]
        if miss: bad.append((miss,clause[-80:],u))
        else: okc+=1
print('clauses',tot,'pass',okc,'nofetch',nofetch,'check',len(bad))
json.dump(bad,open('ov_bad.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
