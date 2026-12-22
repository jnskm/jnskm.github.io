import sys,threading,json,urllib.request,urllib.error,re,collections,pathlib,difflib
sys.dont_write_bytecode=True
sys.path.insert(0,'clone-03/scripts')
import edit_server as s
from http.server import ThreadingHTTPServer
srv=ThreadingHTTPServer((s.HOST,4177),s.Handler);threading.Thread(target=srv.serve_forever,daemon=True).start()
print('bound',srv.server_address,s.MUSIC_DIR.resolve())
U='http://127.0.0.1:4177/api/section'
def req(url,data=None,h={}):
  try:
    r=urllib.request.urlopen(urllib.request.Request(url,data=data,headers=h));return r.status,dict(r.headers).get('Access-Control-Allow-Origin'),r.read()[:80]
  except urllib.error.HTTPError as e:return e.code,None,e.read()[:80]
for sl in ['../README','..%2FREADME','/etc/passwd','.env','a/../be-still','be-still%0a']: print('slug',sl,req(U+f'?slug={sl}&section=Lyrics'))
f=s.MUSIC_DIR/'be-still.md';o=f.read_bytes()
print('evil GET',req(U+'?slug=be-still&section=Lyrics',h={'Origin':'https://evil.example'}))
print('evil POST text/plain',req(U,json.dumps({'slug':'be-still','section':'Inspiration','content':'WRITTEN BY OTHER ORIGIN'}).encode(),{'Origin':'https://evil.example','Host':'evil.example','Content-Type':'text/plain'}))
print('file changed',f.read_bytes()!=o, b'WRITTEN BY OTHER' in f.read_bytes());f.write_bytes(o)
print('no slug',end=' ')
try: print(req(U,b'[]'))
except Exception as e: print('list body ->',type(e).__name__,e)
# load/save round trip for every file & section
files=sorted(s.MUSIC_DIR.glob('*.md'));C=collections.Counter();ex=collections.defaultdict(list)
heads=collections.Counter()
for p in files:
  raw=p.read_bytes()
  if b'\r' in raw: C['has CR']+=1
  t=p.read_text()
  heads.update(h.strip() for h in re.findall(r'(?m)^#{1,6}[ \t].*$',t))
  for sec in sorted(s.EDITABLE_SECTIONS):
    ct=s.read_section(t,sec)
    if ct is None: C[sec,'absent']+=1;continue
    n=len(s.section_regex(sec).findall(t))
    if n>1: C[sec,'dup']+=1;ex['dup'].append((p.name,sec))
    new=s.write_section(t,sec,s.normalize_lyrics(ct) if sec=='Lyrics' else ct)
    if new==t: k='identical'
    elif re.sub(r'\s+','',new)==re.sub(r'\s+','',t): k='whitespace only'
    elif re.sub(r'\s+','',new).lower()==re.sub(r'\s+','',t).lower(): k='case'
    else: k='CONTENT'
    C[sec,k]+=1;ex[k].append((p.name,sec))
    # outside the section unchanged?
    m=s.section_regex(sec).search(t)
    if not(new.startswith(t[:m.end(1)]) and new.endswith(t[m.end(2):])): C[sec,'OUTSIDE CHANGED']+=1
    m2=s.write_section(t,sec,'x\n# Chorus line\ny')
print(len(files));[print(k,v) for k,v in sorted(C.items(),key=str)]
print({k:v[:4] for k,v in ex.items()});print(heads.most_common(25))
for nm,sec in ex['whitespace only'][:2]+ex['case'][:1]:
  t=(s.MUSIC_DIR/nm).read_text();c=s.read_section(t,sec);c=s.normalize_lyrics(c) if sec=='Lyrics' else c
  print(nm,sec);print('\n'.join(map(repr,list(difflib.unified_diff(t.splitlines(1),s.write_section(t,sec,c).splitlines(1),n=0))[:8])))
srv.shutdown()
