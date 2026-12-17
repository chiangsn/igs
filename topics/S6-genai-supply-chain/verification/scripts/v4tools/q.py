import re,sys
sys.stdout.reconfigure(encoding="utf-8")
f,pat=sys.argv[1],sys.argv[2]; n=int(sys.argv[3]) if len(sys.argv)>3 else 5
t=open(f,encoding="utf-8",errors="ignore").read()
for m in list(re.finditer(pat,t,re.I))[:n]:
    print("...",t[max(0,m.start()-220):m.end()+220].replace("\n"," "))
