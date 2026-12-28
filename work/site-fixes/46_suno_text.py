import re,sys,json,glob
def prompt(p):
    t=open(p).read(); s=''.join(json.loads('"'+m+'"') for m in re.findall(r'self\.__next_f\.push\(\[1,"((?:[^"\\]|\\.)*)"\]\)',t))
    ms=[x for x in re.finditer(r'"prompt":"((?:[^"\\]|\\.)*)"',s) if x[1]!='Prompt' and x[1]]
    if not ms: return None
    m=ms[0]
    v=json.loads('"'+m[1]+'"')
    if re.fullmatch(r'\$[0-9a-f]+',v):
        k=v[1:]; b=s.encode(); q=re.search(rb'(?:^|\n|(?<=[\]}"]))'+k.encode()+rb':T([0-9a-f]+),',b) or re.search(k.encode()+rb':T([0-9a-f]+),',b)
        v=b[q.end():q.end()+int(q[1],16)].decode()
    return v
if __name__=='__main__':
    for f in sorted(glob.glob('*.html')):
        if f=='profile.html': continue
        v=prompt(f); print('#####',f[:-5],len(v or '')); print(v)
