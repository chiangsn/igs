import re,sys,html,glob,os
sys.stdout.reconfigure(encoding="utf-8")
d=sys.argv[1]
for f in glob.glob(d+"/*.html"):
    t=open(f,encoding="utf-8",errors="ignore").read()
    t=re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>"," ",t)
    t=re.sub(r"(?s)<[^>]+>"," ",t); t=html.unescape(t); t=re.sub(r"\s+"," ",t)
    open(f[:-5]+".txt","w",encoding="utf-8").write(t)
