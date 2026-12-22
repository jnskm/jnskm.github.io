import json,re,collections
d=json.load(open('assets/data/moments.json'));L=json.load(open('data/library/library.json'))
ex={e['id']:e for e in L['excerpts']};P=d['passages']
print('passages',len(P),'segment types',collections.Counter(s['t'] for p in P.values() for s in p['segments']))
start=[];other=[]
for i,p in P.items():
  for si,s in enumerate(p['segments']):
    ps=[x.strip() for x in s['v'].split('\n\n') if x.strip()]
    for k,x in enumerate(ps):
      for m in re.finditer(r'(?<![\w:.,$-])\d{1,3}(?![\w:%-]|[.,]\d)',x):
        r=(i,si,k,m.group(),ex[i]['page'],x[max(0,m.start()-35):m.end()+30],(ps[k-1][-40:] if k else ''))
        (start if m.start()==0 else other).append(r)
print('numbers opening a paragraph',len(start), 'equal page',sum(r[3]==str(r[4]) for r in start),'digits',collections.Counter(len(r[3]) for r in start))
for r in start: print(' ',r)
print('other bare numbers',len(other),'equal/adjacent page')
for r in other:
  if abs(int(r[3])-int(r[4] or -99))<=2: print('  ',r[:6])
bad={r[0] for r in start if r[3]==str(r[4])}
for f,m in d['moments'].items(): print(f,len(bad&set(m['passage_ids'])),len(m['passage_ids']))
print('--first segs w/ dash/digit/lower/punct')
for i,p in P.items():
  v=p['segments'][0]['v']
  if not re.match(r'[A-Z“"‘\'\[(]',v): print('  ',i,repr(v[:90]))
print('--last char values')
c=collections.Counter((p['segments'][-1]['t'],p['segments'][-1]['v'][-1]) for p in P.values());print(c)
n=0
for i,p in P.items():
  s=p['segments'][-1]
  if s['t']=='text' and not re.search(r'[.!?…][”"’\')\]]*$',s['v']): n+=1;print('  ',i,repr(s['v'][-70:]))
print('nonterminal',n)
print('book_url empty',sum(not p['book_url'] for p in P.values()))
print('songs',{f:m['song']['slug'] for f,m in d['moments'].items()})
