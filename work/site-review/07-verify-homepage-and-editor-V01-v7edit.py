import sys,threading,http.client,json,glob,collections,re
sys.path.insert(0,sys.argv[1]+'/scripts');import edit_server as E
from http.server import ThreadingHTTPServer
from pathlib import Path
srv=ThreadingHTTPServer(('127.0.0.1',4283),E.Handler);threading.Thread(target=srv.serve_forever,daemon=True).start()
f=Path(sys.argv[1])/'_music/persist.md';o=f.read_text()
def post(h,b):
  c=http.client.HTTPConnection('127.0.0.1',4283);c.request('POST','/api/section',b,h);r=c.getresponse();return r.status,r.read(),r.getheader('Access-Control-Allow-Origin')
print(post({'Origin':'https://attacker.test','Host':'attacker.test:4283','Content-Type':'text/plain;charset=UTF-8','Sec-Fetch-Site':'cross-site'},json.dumps({'slug':'persist','section':'Inspiration','content':'V7 MARK'})))
print('mark in file','V7 MARK' in f.read_text());f.write_text(o)
# form enctype text/plain style body
print('form-style',post({'Origin':'null','Content-Type':'text/plain'},'{"slug":"persist","section":"Inspiration","content":"V7 FORM","x":"="}\r\n'),'V7 FORM' in f.read_text());f.write_text(o)
srv.shutdown()
# round trip through GET/POST logic incl. lyrics normalisation, outside-text comparison
st=collections.Counter();ex=[]
for p in sorted(glob.glob(sys.argv[1]+'/_music/*.md')):
  t=open(p).read()
  for s in sorted(E.EDITABLE_SECTIONS):
    heads=len(re.findall(rf'^#{{1,6}}[ \t]*{s}[ \t]*$',t,re.M));c=E.read_section(t,s)
    if c is None: st[s,'absent']+=1;continue
    if heads>1: st[s,'dupheading']+=1
    c2=E.normalize_lyrics(c) if s=='Lyrics' else c
    n=E.write_section(t,s,c2);m=E.section_regex(s).search(t);m2=E.section_regex(s).search(n)
    st[s,'outside same',t[:m.start()]==n[:m2.start()] and t[m.end():]==n[m2.end():]]+=1
    if E.read_section(n,s)!=c: st[s,'body changed']+=1;ex.append((p.split('/')[-1],[ (a,b) for a,b in zip(c.split('\n'),E.read_section(n,s).split('\n')) if a!=b][:2]))
for k,v in sorted(st.items(),key=str): print(k,v)
print(ex[:6])
# content containing heading
t=o;n=E.write_section(t,'Inspiration','First\n# Note\nsecond');n2=E.write_section(n,'Inspiration','Edited');print('heading in content: leftover after re-edit', '# Note' in n2, 'read back', E.read_section(n,'Inspiration'))
