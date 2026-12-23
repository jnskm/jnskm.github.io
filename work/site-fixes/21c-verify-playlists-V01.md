---
task: site-fixes
chunk: 21c-verify-playlists
version: V01
description: Independent check of commits site-fixes 18 and 19 (playlist data and Music page links)
status: done
created: 2026-12-23 11:55:25 PST
started: 2026-12-23 11:55:25 PST
finished: 2026-12-23 11:57:53 PST
produced_by: {model: claude-opus-5-6, kind: workflow agent, tools: "Bash, Read, StructuredOutput", session_run_and_agent_id: not available to this agent}
inputs:
  - {file: scripts/playlists_manifest.yml, sha256: a7e8b8a9ce48adaa12c46a8171675ea30b54b8a804300e1744206586eda2e9c0, commit: 81b1ff5}
  - {file: _data/playlists.json, sha256: 1e8e2b59f2325a29400251ffe6f2fffaf537e27e88119ad6ca9f580c35fa5b12, commit: 81b1ff5}
  - {file: data/library/playlists.json, sha256: 3bc5580d3f248d39cd8c7c53529bb278d0c60f8c02eb6dfea38dd26002372baf, commit: 81b1ff5}
  - {file: data/library/library.json, sha256: 0f093fede84f8eecd267417165f55f392018cfe27d33e830f9b3bad211f53abd, commit: 81b1ff5}
  - {file: data/library/songs.json, sha256: d7ba098018accd0eaff2517dc8189d6b878118d6ecfa4b1eb8c04b9db9f8e1a1, commit: 78869ae}
  - {file: music.md, sha256: 4113dc4e12dbe00bf320cb68c12011a981b58c9f3402b5dcd9f8914b9ef1e44f, commit: 42f58ef}
  - {file: scripts/build_playlists.py, sha256: 6d485c97448e4733d6bd84fc9da73afe70c4c1ade106c02e8635fca58cdec04a, commit: c39e918}
  - {file: scripts/build_library.py, sha256: 5896e353490eee4fee59ad165f46faa13bbb9a8057081d7512fbba7a1cee46ae, commit: c39e918}
  - {file: scripts/build_moments.py, sha256: 96e0cddfc15b5525614b89daa1e0fc2212f753e4f2d9aa9e509cf78992ebb294, commit: b677321}
  - {file: work/site-fixes/build.sh, sha256: 903c1afb2c2713d9a6272daa94ebaaf155ae2db2344150775e95a4b3c7613207, commit: cca2280}
  - {file: 'https://jnskm.com/music/ (GET)', sha256: dde1c90ddb934a009ef9770ebd228b0dc7dff2252203d1152062a44d4e5a1f8c}
method: "Compared a231afe (before) with ec5d20c (HEAD) in clones; reran the build scripts in a clone; built both versions with build.sh production; tested in headless Chrome through Playwright. The prompt is in the agent transcript and workflow script held by the coordinator."
verification: "Checks run by this agent; not verified by a second party"
limits: "See Not checked"
supersedes: none
---

## VERDICT UP FRONT

All claims hold for commits 81b1ff5 (18) and 42f58ef (19), with one qualification: 'released' means is_released in songs.json (76 songs). The Music page lists 77 songs; 'Exactly As You Are' is marked unreleased there and is in no playlist, before and after this change. No blocking defect. Two low-impact defects come from the change: the drawing-near description still names trust and love, and the Music page now has h2 headings without an h1.

## Claims

- Only the drawing-near playlist changed: 60 to 15 songs, themes trusting and loved removed: holds. Compared a231afe with HEAD in all three JSON files: 7 playlists identical; drawing-near differs only in themes_include, song_slugs, song_count (60 to 15); the 15 are a subset of the 60. Manifest diff is one line. An independent recomputation of all 8 playlists from manifest and songs.json gives the same song sets.
- Every released song is still in at least one playlist: holds. 76 of 76 songs with is_released true are in 1 to 3 playlists. By the Music page's list, 76 of 77 are covered; exactly-as-you-are is the exception (is_released false, no themes).
- Rerunning the three build scripts reproduces the committed files apart from timestamps: holds. All three exited 0 in a clone; git diff showed one changed line, built_at in data/library/library.json.
- Homepage Stay a Moment data and results are unchanged: holds. moments.json and index.html built from a231afe and HEAD are byte-identical, and identical to jnskm.com. Chrome: 8 feelings x 3 fixed random values gave identical result HTML in 24 of 24, with the expected song and no page errors.
- Built Music page links to all 8 playlist pages and the links open: holds. Clicked all 8 links at 360 and 1366 px: each opened the matching page with the right h1 and song count (14, 18, 11, 11, 9, 34, 27, 15), no HTTP or script errors, no horizontal overflow.
- Song list is the same as on https://jnskm.com/music/: holds. 77 songs on each; date, URL, title and order identical.
- Heading order and accessible names: holds. Headings are h2 Playlists, h2 Songs; no skipped level between them, but no h1 on the page. Chrome finds a list named Playlists (8 items) and a list named Songs (77 items). Every playlist link is found by its title. No duplicate ids.

## Defects

- `scripts/playlists_manifest.yml:65 (also _playlists/drawing-near.md, _data/playlists.json)`: The drawing-near description reads 'Songs of surrender, trust, and love', but the playlist no longer selects by the themes trusting or loved.
  - True: reproduced. Introduced by the change: True.
  - Matters: Low. Visitors see this text; the songs are now chosen by surrendered, called, restored. Wording is the owner's decision.
  - Suggested fix: Ask the owner whether to change the description, for example to name surrender, calling and restoration; then rerun build_playlists.py and build_library.py.
- `music.md:8`: The Music page has two h2 headings and no h1.
  - True: reproduced. Introduced by the change: True.
  - Matters: Low. Screen reader users find no page-level heading. The live page has no headings at all, so the change improves navigation; the Books page also has an h2 and no h1.
  - Suggested fix: Optional: add an h1 'Music' (visible or visually hidden) above Playlists.
- `data/library/songs.json:590`: 'Exactly As You Are' has a page on the site dated 2026-02-22 but is marked is_released false with no themes, so no playlist includes it.
  - True: reproduced. Introduced by the change: False.
  - Matters: Low to moderate. Visitors cannot find this song through any playlist. It was also in no playlist before the change.
  - Suggested fix: After owner approval of themes, set is_released, streaming links and themes in songs.json, then rebuild.

## Not checked

- Safari, Firefox and real screen readers (only headless Chrome's accessibility roles)
- External streaming links on the playlist pages
- Colour contrast, keyboard focus order and link underline colour
- GitHub Pages' own build (built locally without Bundler through build.sh)
- Whether the 15 songs suit the playlist theme; that is the owner's decision

## Note on the test

The first homepage test reused one tab. The page restores the last feeling from history state, so the second click timed out on a hidden button. This was a test error. The second test used a new browser context for each case and passed.

## Evidence

Before: a231afe. After: HEAD ec5d20c. Work folder: /private/tmp/claude-501/s/897870615757/scratchpad/21c

Data comparison (`python3 data.py` in the clone):

```
drawing-near ['themes_include', 'song_slugs', 'song_count'] 60 -> 15, subset True; 7 others same
reverse index non-drawing-near differences []
songs 108 released 76 uncovered [] unknown set()
playlists per released song: 47 in 2, 21 in 1, 8 in 3
```

Rebuild (`python3 scripts/build_playlists.py; build_library.py; build_moments.py`, then `git diff`):

```
-  "built_at": "2026-12-23T19:52:24Z",
+  "built_at": "2026-12-23T19:55:45Z",
```

Built sites (`diff -rq site siteold`): only `music/index.html` and `music/playlist/drawing-near/index.html` differ.

Scripts:

### data.py

```python
import json,subprocess as sp,yaml
def g(r,p): return sp.run(['git','show',f'{r}:{p}'],capture_output=True,check=True).stdout
B,H='a231afe','HEAD'
print('files changed B..42f58ef:',sp.run(['git','diff','--name-status',B,'42f58ef'],capture_output=True,text=True).stdout.split('\n'))
for p in ['data/library/playlists.json','_data/playlists.json','data/library/library.json']:
    o,n=json.loads(g(B,p)),json.loads(g(H,p))
    lo=o if isinstance(o,list) else o['playlists']; ln=n if isinstance(n,list) else n['playlists']
    print(p,'order same',[x['slug'] for x in lo]==[x['slug'] for x in ln])
    for a,b in zip(lo,ln):
        if a!=b: print('  changed',a['slug'],[k for k in a if a[k]!=b[k]],a['song_count'],'->',b['song_count'],len(b['song_slugs']),a['themes_include'],b['themes_include'],'subset',set(b['song_slugs'])<=set(a['song_slugs']))
        else: print('  same',a['slug'],a['song_count'])
    if isinstance(o,dict):
        print('  toplevel keys differing',[k for k in o if o[k]!=n.get(k)], 'new keys',set(n)-set(o))
        s,t=o['song_to_playlists'],n['song_to_playlists']
        # which memberships differ apart from drawing-near
        print('  reverse index non-drawing-near differences',[k for k in set(s)|set(t) if sorted(set(s.get(k,[]))-{'drawing-near'})!=sorted(set(t.get(k,[]))-{'drawing-near'})])
songs=[s for s in json.loads(g(H,'data/library/songs.json'))['songs']]
rel=[s for s in songs if s.get('is_released')]
pl=json.loads(g(H,'_data/playlists.json'))
cov={x for p in pl for x in p['song_slugs']}
print('songs',len(songs),'released',len(rel),'uncovered',[s['slug'] for s in rel if s['slug'] not in cov],'unknown',cov-{s['slug'] for s in rel})
# independent recomputation from manifest
m=yaml.safe_load(g(H,'scripts/playlists_manifest.yml'))['playlists']
for p,q in zip(m,pl):
    exp={s['slug'] for s in rel if set(s['themes'])&set(p['themes_include'])}
    print(' recompute',p['slug'],len(exp),exp==set(q['song_slugs']))
import collections
print('smallest membership',collections.Counter(sum(s['slug'] in p['song_slugs'] for p in pl) for s in rel))
import glob,os
mus={os.path.basename(f)[:-3] for f in glob.glob('_music/*.md')}
print('_music files',len(mus),'not in songs.json released',sorted(mus-{s['slug'] for s in rel})[:20],'playlist songs without page',sorted(cov-mus)[:20])
```

### page.py

```python
import re,html,json,threading,http.server,functools,sys
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
def serve(d):
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=d));threading.Thread(target=s.serve_forever,daemon=True).start();return s.server_port
P=serve('site'); O=serve('siteold')
def songs(t):
    return [(re.sub(r'\s+',' ',html.unescape(d)).strip(),h,html.unescape(x)) for d,h,x in re.findall(r'<div class="post-item">\s*(?:<span class="post-date">(.*?)</span>)?\s*<a class="post-title" href="(.*?)">(.*?)</a>',t,re.S)]
L=open('live.html').read();N=open('site/music/index.html').read()
a,b=songs(L),songs(N); print('live songs',len(a),'built',len(b),'identical ordered',a==b, 'live has playlists heading','id="playlists"' in L)
print('live-only',set(a)-set(b),'built-only',set(b)-set(a))
data=json.load(open('clone/_data/playlists.json'))
ax='''()=>({sw:document.documentElement.scrollWidth,iw:innerWidth,heads:[...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].map(h=>h.tagName+':'+h.textContent.trim()),dupIds:[...document.querySelectorAll('[id]')].map(e=>e.id).filter((x,i,a)=>a.indexOf(x)!=i),
links:[...document.querySelectorAll('ul[aria-labelledby=playlists] a')].map(e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);return [e.textContent,e.getAttribute('href'),Math.round(r.left),Math.round(r.right),Math.round(r.height),c.color,c.display]}),
li:[...document.querySelectorAll('ul[aria-labelledby=playlists] li')].map(e=>Math.round(e.getBoundingClientRect().height)), landmarks:document.querySelectorAll('main,[role=main]').length})'''
with sync_playwright() as p:
    br=p.chromium.launch(channel='chrome',headless=True)
    for w,h in((360,740),(1366,820)):
        pg=br.new_context(viewport={'width':w,'height':h}).new_page();err=[]
        pg.on('pageerror',lambda e:err.append(str(e)));pg.on('response',lambda r:err.append((r.status,r.url)) if r.status>=400 else None)
        pg.goto(f'http://127.0.0.1:{P}/music/');r=pg.evaluate(ax);print('\nWIDTH',w,json.dumps(r,ensure_ascii=False,indent=0) if w==360 else {k:r[k] for k in('sw','iw','heads','dupIds','li')});print('errors',err)
        for n in('Playlists','Songs'): print(' role list named',n,pg.get_by_role('list',name=n,exact=True).count(),'items',pg.get_by_role('list',name=n,exact=True).get_by_role('listitem').count(),'heading',pg.get_by_role('heading',name=n,level=2,exact=True).count())
        pg.screenshot(path=f'm{w}.png')
        for d in data:
            pg.goto(f'http://127.0.0.1:{P}/music/')
            pg.get_by_role('link',name=d['title'],exact=True).click();pg.wait_for_load_state()
            print('  ',d['slug'],pg.url.split('/',3)[3],'h1',pg.locator('h1.playlist-title').inner_text()==d['title'],'songs',pg.locator('.playlist-song').count(),'exp',d['song_count'],'overflow',pg.evaluate('document.documentElement.scrollWidth>innerWidth'))
        print('errors after clicks',err)
    # homepage old vs new, each feeling, fixed random
    res={}
    for nm,port in(('new',P),('old',O)):
        c=br.new_context();c.add_init_script('Math.random=()=>0.37');pg=c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)));pg.goto(f'http://127.0.0.1:{port}/');ks=pg.evaluate("[...document.querySelectorAll('[data-key]')].map(e=>e.dataset.key)");out={}
        for k in ks:
            pg.goto(f'http://127.0.0.1:{port}/');pg.wait_for_load_state('networkidle');before=pg.locator('body').inner_text();pg.locator(f'[data-key={k}]').click();pg.wait_for_timeout(1500);t=pg.locator('body').inner_text();hr=pg.evaluate("[...document.querySelectorAll('a')].map(a=>a.getAttribute('href'))");out[k]=(t,hr,t!=before)
        res[nm]=out;print(nm,ks,'text changed on click',[v[2] for v in out.values()],'lens',[len(v[0]) for v in out.values()],er)
    print('homepage results equal',res['new']==res['old']); print(res['new'][ks[0]][0][:500])
    br.close()
```

### home.py

```python
import json
src=open('page.py').read().split("a,b=songs(L)")[0].rsplit('L=open',1)[0]; exec(src)
with sync_playwright() as p:
    br=p.chromium.launch(channel='chrome',headless=True); D=json.load(open('siteold/assets/data/moments.json')); tot=0
    for k in D['moments']:
      for x in (0.11,0.63,0.98):
        o=[]
        for port in(P,O):
            c=br.new_context();c.add_init_script(f'Math.random=()=>{x}');pg=c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)));pg.goto(f'http://127.0.0.1:{port}/');pg.locator(f'[data-key={k}]').click();pg.locator('#sam-result .sam-song').wait_for();o.append((pg.locator('#sam-result').inner_html(),tuple(er)));c.close()
        tot+=o[0]==o[1] and D['moments'][k]['song']['slug'] in o[0][0] and not o[0][1]
    print('feeling x random combinations with identical result, correct song, no error:',tot,'of',3*len(D['moments']))
    br.close()
```

