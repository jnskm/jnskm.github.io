import json,re,sys
sys.path.insert(0,'scripts');sys.dont_write_bytecode=True
import build_moments as b, yaml
P=json.load(open('assets/data/moments.json'))['passages'];L={e['id']:e for e in json.load(open('data/library/library.json'))['excerpts']}
n=0
print('== interior paragraph breaks mid-sentence')
r=[]
for i,p in P.items():
  for s in p['segments']:
    if s['t']!='text':continue
    ps=s['v'].split('\n\n')
    for x,y in zip(ps,ps[1:]):
      if y[0].islower() or not re.search(r'[.!?:…,;—][”"’\')]*$',x): r.append((i,x[-50:],'||',y[:50]))
print(len(r),len({x[0] for x in r}));[print(' ',x) for x in r[:25]]
print('== segments after a quote starting with punctuation/lowercase')
r=[(i,b_['v'][:60]) for i,p in P.items() for a,b_ in zip(p['segments'],p['segments'][1:]) if b_['t']=='text' and not re.match(r'[A-Z“"‘]',b_['v'])]
print(len(r));[print(' ',x) for x in r[:12]]
print('== all digit runs not in refs')
r=[(i,s['v'][max(0,m.start()-30):m.end()+25].replace('\n','/')) for i,p in P.items() for s in p['segments'] for m in re.finditer(r'(?<![\d:–-])\b\d{1,3}\b(?![:\d–-])',s['v'])]
print(len(r));[print(' ',x) for x in r[:45]]
print('== numbers removed by cleanup')
for i,p in P.items():
  raw=L[i]['text'];new=' '.join(s['v']+' '+s.get('ref','') for s in p['segments'])
  a=re.findall(r'\d+',raw);c=re.findall(r'\d+',new)
  if len(a)>len(c):
    n+=1
    for m in re.finditer(r'(?<![\d:–-])\b\d{1,3}\b(?![:\d–-])',raw):
      if m.group()!=str(L[i].get('page')) and str(int(m.group())-1)!=str(L[i].get('page')) : 
        ctx=raw[max(0,m.start()-30):m.end()+25].replace('\n','/')
        if c.count(m.group())<a.count(m.group()): print(' ',i,'page',L[i].get('page'),repr(ctx))
print('passages with a removed number',n)
print('lower raw start',sum(L[i]['text'].lstrip()[:1].islower() for i in P))
