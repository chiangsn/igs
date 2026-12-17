"""檢查 timeline.csv 與 readings.csv 的網址（GET、跟隨轉址）。
用法：python -I urlcheck.py <topic資料夾> <輸出csv>"""
import csv, re, sys, urllib.request, concurrent.futures as cf, ssl
root, out = sys.argv[1:3]
urls = {}
for f, col in [('data/timeline.csv', 'sources'), ('readings.csv', 'url')]:
    for r in csv.DictReader(open(f'{root}/{f}', encoding='utf-8')):
        for u in re.split(r'\s*;\s+|\s+;\s*', r[col]):
            u = u.strip()
            if u.startswith('http'): urls.setdefault(u, []).append(r['id'])
ctx = ssl.create_default_context()
def check(u):
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
        with urllib.request.urlopen(req, timeout=25, context=ctx) as resp:
            return u, resp.status
    except urllib.error.HTTPError as e:
        return u, e.code
    except Exception as e:
        return u, 'ERR:' + type(e).__name__
with cf.ThreadPoolExecutor(16) as ex:
    res = list(ex.map(check, urls))
with open(out, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['url', 'status', 'ids'])
    for u, s in res: w.writerow([u, s, ';'.join(urls[u])])
from collections import Counter
print(len(res), Counter(str(s) if not str(s).startswith('ERR') else 'ERR' for _, s in res))
