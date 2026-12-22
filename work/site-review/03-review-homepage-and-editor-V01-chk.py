import json,re,collections,pathlib,yaml
d=json.load(open('assets/data/moments.json'));P=d['passages'];M=d['moments']
chips=re.findall(r'data-key="(\w+)"',open('index.html').read())
print('chips',chips,'moments',list(M),'equal',set(chips)==set(M))
ids=[i for m in M.values() for i in m['passage_ids']]
print('refs',len(ids),'unique',len(set(ids)),'pool',len(P),'missing',[i for i in ids if i not in P],'unused',len(set(P)-set(ids)))
print({k:len(m['passage_ids']) for k,m in M.items()})
for k,m in M.items(): print(k,m['song']['url'],pathlib.Path('_music/'+m['song']['slug']+'.md').exists(),m['song']['title'],'|',m['song']['scripture_ref'],'|',m['scripture']['display'],'|',m['scripture']['text'],m['scripture']['excerpted'])
print(collections.Counter(p['book_url'] for p in P.values()))
print(sorted(str(x) for x in pathlib.Path('_books').rglob('*.md')))
def full(p): return p['segments']
first=collections.Counter();last=collections.Counter();S=[];E=[]
for i,p in P.items():
  a=p['segments'][0];z=p['segments'][-1]
  first[(a['t'],a['v'][:1])]+=1; last[(z['t'],z['v'][-1:])]+=1
  if a['t']=='text' and not (a['v'][0].isupper() or a['v'][0] in '“"‘\''): S.append((i,a['v'][:90]))
  if z['t']=='text' and not re.search(r'[.!?…][”"’\')\]]*$',z['v']): E.append((i,z['v'][-90:]))
print('FIRST',first);print('LAST',last)
print('start suspicious',len(S));[print(' ',*x) for x in S[:25]]
print('end not terminal',len(E));[print(' ',*x) for x in E[:30]]
pats={'digits line':r'(?m)^\d+$','bare num before lower':r'[a-z,] \d{1,3} [a-z]','replacement':'\ufffd','ligature':'[\ufb00-\ufb06]','nospace':r'[a-z][.!?,][A-Z]','dblspace':'  ','split hyphen':r'\w- \w','allcaps head':r'\b[A-Z]{4,}(?: [A-Z]{3,})+','html':'[<>&]','empty':r'^$','LESSON':r'(?i)\blesson \d+','ctrl':'[\x00-\x08\x0b-\x1f\u00ad]','spaced letters':r'\b(?:\w ){4,}'}
for n,r in pats.items():
  h=[(i,s['v'][max(0,m.start()-40):m.end()+40]) for i,p in P.items() for s in p['segments'] for m in [re.search(r,s['v'])] if m]
  print('==',n,len(h));[print('   ',x) for x in h[:8]]
