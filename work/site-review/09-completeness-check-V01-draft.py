import sys,types,os; sys.path.insert(0,'scripts'); N=types.SimpleNamespace; calls=[]
class A:
    def __init__(s,**k): s.messages=s
    def create(s,**k): calls.append(k); return N(content=[N(type='thinking'),N(type='text',text='DRAFT TEXT')])
sys.modules['anthropic']=N(Anthropic=A); os.environ['ANTHROPIC_API_KEY']='dummy'
import draft_inspiration as d
p=d.MUSIC_DIR/'zz-fixture.md'; t='---\ntitle: "Zz"\n---\n## Bible Verse\nPsalm 1:1\n\n## Inspiration\n\n(Add inspiration and background for this song)\n\n## Lyrics\n<pre class="lyrics-content">\n[Verse]\nReal words\n</pre>\n'; p.write_text(t)
d.main(['zz-fixture']); print('calls',len(calls),'song file unchanged',p.read_text()==t); print((d.DRAFTS_DIR/'zz-fixture.md').read_text())
