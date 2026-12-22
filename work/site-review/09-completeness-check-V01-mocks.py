import sys,types,json,re,io,contextlib,os,pathlib,copy
C=pathlib.Path(sys.argv[1]); sys.path.insert(0,str(C/'scripts')); os.environ['ANTHROPIC_API_KEY']='dummy'
N=types.SimpleNamespace; reply=[None]; cap=[]
class A:
    def __init__(s,**k): s.messages=s
    def create(s,**k): cap.append(k); return N(content=[N(type='text',text=reply[0](k))],usage=N(input_tokens=1,output_tokens=1))
sys.modules['anthropic']=N(Anthropic=A)
def run(fn,*a):
    o=io.StringIO()
    try:
        with contextlib.redirect_stdout(o),contextlib.redirect_stderr(o): fn(*a); r='ok'
    except BaseException as e: r=type(e).__name__
    return r,o.getvalue()
import tag_song_themes as t; P=t.SONGS_JSON; o=P.read_text(); th=lambda:sum(bool(s.get('themes')) for s in json.loads(P.read_text())['songs'] if s.get('is_released'))
slugs=lambda k:re.findall(r'<song slug="([^"]+)"',k['messages'][0]['content'])
full=lambda k:json.dumps([{'slug':s,'themes':['hope']} for s in slugs(k)])
print('tag before',th())
for l,g in (('full',full),('fenced',lambda k:'```json\n'+full(k)+'\n```'),('fence+prose',lambda k:'```json\n'+full(k)+'\n```\nDone.'),('half',lambda k:json.dumps(json.loads(full(k))[::2])),('truncated',lambda k:full(k)[:900])):
    P.write_text(o); reply[0]=g; r=run(t.main); print('tag',l,r[0],'with themes',th(),'file unchanged',P.read_text()==o,[x for x in r[1].splitlines() if 'WARN' in x])
P.write_text(o)
rel=[s['slug'] for s in json.loads(o)['songs'] if s.get('is_released')]; print('released slugs with no _music file of that slug',[s for s in rel if not (t.MUSIC_DIR/f'{s}.md').exists()])
import filter_chunks as f
B=f.LIBRARY_DIR/'09-the-third-strand.json'; bo=B.read_text(); ids=lambda k:re.findall(r'<chunk id="([^"]+)"',k['messages'][0]['content'])
allk=lambda k:json.dumps([{'id':i,'keep':True,'themes':['hope']} for i in ids(k)])
sys.argv=['x','09-the-third-strand']; st=lambda:(lambda c:dict(n=len(c),keep=sum(bool(x.get('keep')) for x in c),missing_flag=sum('filter_missing' in x for x in c)))(json.loads(B.read_text())['chunks'])
print('filter before',st())
reply[0]=lambda k:json.dumps(json.loads(allk(k))[:-5]); print('filter 5 missing',run(f.main)[0],st())
reply[0]=allk; print('filter rerun complete',run(f.main)[0],st())
B.write_text(bo); reply[0]=lambda k:allk(k)[:500]; print('filter truncated',run(f.main)[0],'unchanged',B.read_text()==bo)
import draft_inspiration as d
m0={p:p.read_text() for p in d.MUSIC_DIR.glob('*.md')}
reply[0]=lambda k:'DRAFT'; cap.clear(); r=run(d.main,['--all']); print('draft',r[0],'calls',len(cap),'files',[p.name for p in d.DRAFTS_DIR.glob('*')] if d.DRAFTS_DIR.exists() else [],'_music unchanged',all(p.read_text()==x for p,x in m0.items()))
