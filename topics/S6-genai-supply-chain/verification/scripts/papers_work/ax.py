import requests, re, sys, xml.etree.ElementTree as ET
ns={'a':'http://www.w3.org/2005/Atom','x':'http://arxiv.org/schemas/atom'}
ids=','.join(sys.argv[1:])
r=requests.get('http://export.arxiv.org/api/query',params={'id_list':ids,'max_results':20},timeout=60)
root=ET.fromstring(r.content)
for e in root.findall('a:entry',ns):
    t=' '.join(e.find('a:title',ns).text.split())
    au='; '.join(a.find('a:name',ns).text for a in e.findall('a:author',ns))
    pub=e.find('a:published',ns).text[:10]
    jr=e.find('x:journal_ref',ns); doi=e.find('x:doi',ns)
    print('==',e.find('a:id',ns).text,'|',t,'|',pub,'|',au[:400],'| JR:',jr.text if jr is not None else '', '| DOI:',doi.text if doi is not None else '')
    print('  ',' '.join(e.find('a:summary',ns).text.split())[:1000])
