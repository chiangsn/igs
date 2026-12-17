import requests, re, sys, html
H={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36','Accept-Language':'en,zh-TW'}
for u in open(sys.argv[1],encoding='utf-8').read().split():
    try:
        r=requests.get(u,headers=H,timeout=20,allow_redirects=True)
        t=r.text
        ti=re.search(r'<title[^>]*>(.*?)</title>',t,re.S|re.I)
        md=re.search(r'<meta[^>]+(?:name|property)=["\'](?:og:description|description)["\'][^>]+content=["\'](.*?)["\']',t,re.S|re.I) or re.search(r'<meta[^>]+content=["\'](.*?)["\'][^>]+(?:name|property)=["\'](?:og:description|description)["\']',t,re.S|re.I)
        dt=re.search(r'(?:datePublished|article:published_time|publish_date|pubdate)["\']?\s*[:=]\s*["\']([^"\']{8,30})',t)
        print('==',r.status_code,u,'->',r.url if r.url!=u else '')
        print('   T:',html.unescape(' '.join(ti.group(1).split())) if ti else '')
        print('   D:',html.unescape(' '.join(md.group(1).split()))[:500] if md else '')
        if dt: print('   DATE:',dt.group(1))
    except Exception as e:
        print('== ERR',u,e)
