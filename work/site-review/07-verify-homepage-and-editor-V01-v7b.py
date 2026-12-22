import json,re,sys,collections,glob
sys.path.insert(0,'scripts');import build_moments as B, edit_server as E
d=json.load(open('assets/data/moments.json'));L=json.load(open('data/library/library.json'));ex={e['id']:e for e in L['excerpts']}
print('all bare numbers outside para start');
for i,p in d['passages'].items():
  for s in p['segments']:
    for m in re.finditer(r'(?<!^)(?<!\n)(?<![\w:.,$-])\b\d{1,3}\b(?![\w:%-]|[.,]\d)',s['v']): print(' ',i,ex[i]['page'],s['v'][max(0,m.start()-30):m.end()+20].replace('\n','|'))
n=0
for i,p in d['passages'].items():
  for k,s in enumerate(p['segments']):
    if s['t']=='text' and re.search(r'(^|\n)[—–-]\s*(?:[1-3]\s)?[A-Z][a-z]+ \d+:\d+',s['v']): n+=1;print('dangling cite',i,k)
r=[i for i in d['passages'] if B._LEADING_CITE.match(' '.join(re.split(r'\n\s*\n',ex[i]['text'].strip())[0].split()))]
print('citation stripped by regex',len(r),r[:5])
q=[(i,s['v'].count('“'),s['v'].count('”')) for i,p in d['passages'].items() for s in p['segments'] if s['v'].count('“')!=s['v'].count('”')]
print('unbalanced quotes segments',len(q),q[:8])
for i in ('06-paws-and-reflect-059','07-torn-but-still-loved-090'): print(repr(ex[i]['text'][:150]))
for f,m in d['moments'].items(): print(f,m['scripture']['display'],'|',m['scripture']['text'][:110],'|',m['scripture']['excerpted'],m['song']['scripture_ref'])
c=collections.Counter()
for p in glob.glob('_music/*.md'):
  t=open(p).read()
  for s in E.EDITABLE_SECTIONS:
    if E.write_section(t,s,E.read_section(t,s))!=t: c[s]+=1
print('roundtrip not byte identical',c)
print(*sorted({p['book_url'] for p in d['passages'].values()}))
