import re,glob,subprocess,collections,concurrent.futures as cf
ids={}
for f in sorted(glob.glob('_music/*.md')):
    if '/_' in f: continue
    m=re.search(r'^youtube:.*?([\w-]{11})(?:[?&][^"\s]*)?"?\s*$',open(f).read(),re.M); ids[f]=m and m[1]
print('files',len(ids),'no id',[f for f,i in ids.items() if not i])
def g(x):
    f,i=x
    r=subprocess.run(['curl','-s','-m','15','-o','/dev/null','-w','%{http_code} %{redirect_url}','https://www.youtube.com/shorts/'+i],capture_output=True,text=True).stdout
    h=subprocess.run(['curl','-s','-m','20','https://www.youtube.com/watch?v='+i],capture_output=True,text=True).stdout
    d=re.search(r'"lengthSeconds":"(\d+)"',h)
    return f,i,r[:60],int(d[1]) if d else None
R=list(cf.ThreadPoolExecutor(12).map(g,[(f,i) for f,i in ids.items() if i]))
print(collections.Counter(re.sub(r'v=.*','v=ID',r[2]) for r in R))
print('200 on /shorts/:',[r for r in R if r[2].startswith('200')])
L=[r for r in R if r[3] is not None];print('durations read',len(L),'shortest',sorted((r[3],r[0]) for r in L)[:6])
