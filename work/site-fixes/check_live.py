# usage: python3 work/site-fixes/check_live.py BUILD_DIR ; compares every built page with jnskm.com
import sys,os,re,html,urllib.request,urllib.error,concurrent.futures as cf
B=sys.argv[1]; pages=[]
for d,_,fs in os.walk(B):
    for f in fs:
        if f.endswith('.html') or f in('moments.json','stay-a-moment.js'): pages.append(os.path.relpath(os.path.join(d,f),B))
def norm(s):
    s=re.sub(r'<(script|style)\b.*?</\1>','',s,flags=re.S) ; hrefs=sorted(re.findall(r'href="(https?://[^"]*(?:spotify|apple|youtube|amazon)[^"]*)"',s))
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip(),hrefs
def g(p):
    u='https://jnskm.com/'+(p[:-10] if p.endswith('index.html') else p)
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Cache-Control':'no-cache'}),timeout=20); t=r.read().decode('utf8','replace')
    except urllib.error.HTTPError as e: return p,e.code,False
    except Exception as e: return p,repr(e),False
    l=open(os.path.join(B,p),encoding='utf8').read()
    return p,200,(t==l if not p.endswith('.html') else norm(t)==norm(l))
with cf.ThreadPoolExecutor(8) as x: r=list(x.map(g,pages))
print(len(r),'files; not 200:',[(a,b) for a,b,_ in r if b!=200],'; content differs:',[a for a,b,c in r if b==200 and not c][:20])
