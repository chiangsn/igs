import json,sys,urllib.request,urllib.parse
qs=[l.strip() for l in open(sys.argv[1],encoding='utf-8') if l.strip()]
for q in qs:
    url='https://openlibrary.org/search.json?'+urllib.parse.urlencode({'q':q,'limit':3,'fields':'key,title,author_name,first_publish_year,publisher,isbn,edition_count'})
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'course-readings-check/1.0'}),timeout=30))
    except Exception as e:
        print(q,'ERR',e);continue
    print('##',q,d.get('numFound'))
    for x in d.get('docs',[]):
        pubs=[p for p in (x.get('publisher') or [])][:6]
        print('  ',x.get('key'),'|',x.get('title'),'|',x.get('author_name'),'|',x.get('first_publish_year'),'|',pubs,'| isbn',(x.get('isbn') or [])[:4])
