import requests, sys
for d in sys.argv[1:]:
    r=requests.get('https://api.openalex.org/works/doi:'+d,timeout=30)
    if r.status_code!=200: print(d,r.status_code); continue
    m=r.json(); ii=m.get('abstract_inverted_index') or {}
    pos={}
    for w,ps in ii.items():
        for p in ps: pos[p]=w
    ab=' '.join(pos[i] for i in sorted(pos))
    print('==',d,m.get('title'),'| OA:',m.get('open_access',{}).get('is_oa'),m.get('open_access',{}).get('oa_url'))
    print('  ',ab[:900])
