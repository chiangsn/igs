import requests,re,html,sys,json
H={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'}
for u in open(sys.argv[1]).read().split():
    try: r=requests.get(u,headers=H,timeout=20)
    except Exception as e: print('ERR',u,e); continue
    t=r.text
    a=set(re.findall(r'"author"\s*:\s*\[?\s*\{[^}]*?"name"\s*:\s*"([^"]+)"',t))
    a|=set(re.findall(r'<meta[^>]+name=["\'](?:author|parsely-author|article:author)["\'][^>]+content=["\']([^"\']+)',t))
    d=set(re.findall(r'"date(?:Published|Created)"\s*:\s*"([^"]{8,25})',t))
    d|=set(re.findall(r'(20\d\d[/.-]\d{1,2}[/.-]\d{1,2})',t)[:3])
    print(r.status_code,u,'\n   A:',list(a)[:6],'\n   D:',sorted(d)[:6])
