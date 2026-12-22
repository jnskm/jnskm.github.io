---
task: site-review
chunk: "02 review-site-build"
version: V01
description: Build the site in a clone and check generated HTML against source and live site
status: done
created: 2026-12-22 11:25:38 PST
started: 2026-12-22 11:25:38 PST
finished: 2026-12-22 11:28:13 PST
produced_by: "workflow agent (verifier), model claude-opus-5-6; tools Bash; session, run and agent ids not visible to the agent"
inputs:
  - {file: _config.yml, sha256: 6bdf5412901f2b3798abcf488b9edb108ed97b6057c3ccbf90f26e357ce9c20a, commit: 99059d1}
  - {file: index.html, sha256: e7181b1a7b3ea1151674387b03d7c3c8c56904d93a366d11a7fa544ecf84a1e6, commit: 99059d1}
  - {file: podcasts.md, sha256: 2eea24dd0c1d717ad54fba905d62cb209a711681846b35abc76d17d8839f1c1a, commit: 99059d1}
  - {file: videos.md, sha256: 3c04126ce5d04723b770d747470dfb9c143a56bdd05d69abbd0bfd2bd2ee8ae5, commit: 99059d1}
  - {file: _data/songs_lite.json, sha256: f2cf08c0b3e464866ce3304fc103bba3df1ad78f8379fdd204c32fdc382e4613, commit: 99059d1}
  - {file: _data/playlists.json, sha256: 91d0ade700b5da263f42e907baa0093a4e4cefa24f595c8a542cb8b16a4955c8, commit: 99059d1}
  - {file: assets/data/moments.json, sha256: 74d9d524c4f12a772cdcd8888b2f388393d79d7a78611cfe1d61b32213952013, commit: 99059d1}
  - {file: scripts/check_new_music.py, sha256: e6cfa2f8532a3e560ef4d1e7ec792aadb1d1345786a883badab7eb65d8e1f607, commit: 99059d1}
  - {file: SESSION_HANDOFF.md, sha256: e49542e37bffe4ac1c82e031a5dfcee1f3c10a7170a8c1df386409a44d0b7e2a, commit: 99059d1}
  - {file: _layouts/bible_study.html, sha256: c7b131f901acffe0c0f10b291988b0165305ceef3f8dd1e13cdabee61ff6b33e, commit: 99059d1}
  - {file: _layouts/book.html, sha256: bd039a0ccf8c8acbe09972677e20667bed30b0a1371d9d366992728ebd1e3ca4, commit: 99059d1}
  - {file: _layouts/default.html, sha256: 6c0b91ef473d9331514dc8373fb1af6754e165a2f550a146e17d5015a7b01413, commit: 99059d1}
  - {file: _layouts/music.html, sha256: 09b726087e65fc0b7f7a1cb163117668e6a9aa426f133a9ebf0ee37da8cb1263, commit: 99059d1}
  - {file: _layouts/playlist.html, sha256: 3a500a04f94814c8e901044236ea887105e1138b2286b68b31eb3ff625958990, commit: 99059d1}
  - {file: _layouts/post.html, sha256: e64999c2d2ef1d21d45c429fb07b5d12f22fd32e4e9b62d39e2efdd9b4a6c5af, commit: 99059d1}
  - {file: _layouts/video.html, sha256: d0c1ef887786402024840a8ddf2d13b6b16db4ba14b359d7f6f26a8189190977, commit: 99059d1}
  - {file: _includes/footer.html, sha256: 316aa372417e82a56150ac88a211453bcc58a6134230b7d16855f81999b861ee, commit: 99059d1}
  - {file: _includes/header.html, sha256: 796a16876c8cae46e7bf5d11e2e7dd5b343ced29dc7c56c9c05ac68f821dab56, commit: 99059d1}
  - "all other files under _music, _books, _posts, _playlists, _bible_studies, _videos, assets at commit 99059d1; not hashed individually"
method: "Clone, move Gemfile and Gemfile.lock aside, jekyll build, parse all HTML with a script, fetch all 128 pages live and diff main text, check assets and YouTube ids. The prompt text is in the workflow script."
verification: "Each finding reproduced by a command run by this agent; not independently verified"
limits: "Visual layout, CSS and JavaScript behaviour in a browser; Jekyll 3.10 build locally (the live output was compared instead); Date correctness against an external source (YouTube publish dates); Non-YouTube external links (Spotify, Apple, Amazon and others); Correctness of verse text and lyrics; Whether any script or page reads videos.json"
supersedes: none
---
# VERDICT UP FRONT

The site builds and all 128 pages are live with the same text as the local build. Eight defects are recorded; all are on the live site.

## 02-1 _data/songs_lite.json:33
"Be Still (Remix)" links to the original song video, not the remix. Shown on playlists afraid and drawing-near.

Evidence: songs_lite be-still-remix = RoFy80UpDV4 (line 33) = be-still; _music/be-still-rmx20250501.md:5 = 3kHcGGNn7Y4. YouTube oembed titles: "Be Still" vs "Be Still: RMX20250501". Live playlist main text equals the local build.

Affected: Visitors who click the remix on two playlists

Fix: Set the youtube and youtube_music URLs to 3kHcGGNn7Y4 in the songs data source and regenerate.

## 02-2 _data/songs_lite.json:273
"First Of All" has no listening links on playlists weary, grateful and drawing-near, although its song page has a YouTube link.

Evidence: songs_lite first-of-all streaming = {}; it is the only one of 67 entries with no links; _music/first-of-all.md has a youtube URL.

Affected: Visitors on three playlists

Fix: Fill streaming for first-of-all from its _music front matter; add a check for empty streaming.

## 02-3 scripts/check_new_music.py:921
69 of 76 song pages show template placeholders to visitors. The generator writes them for new songs. Partly known: the handoff lists only the Bible verse placeholder.

Evidence: Live HTML: "(Add lyrics here)" 138 times on 69 pages; "(Add inspiration and background for this song)" on 69; "(Add Bible verse here)" on 3: 99-and-one, he-knows-your-name, the-new-has-come. Generator writes them at lines 921, 927, 935 and 938.

Affected: Visitors to 69 song pages

Fix: Hide sections whose content is only a placeholder in the layout or stop generating them; fill the three verses.

## 02-4 scripts/check_new_music.py:943
Newly generated song pages show each listening link twice: once in the body list and once from _layouts/music.html:29-51.

Evidence: Live: 3 of 76 pages have the same URL in both places (99-and-one, he-knows-your-name, the-new-has-come); the other 73 have an empty body list. Commit 7a62c8a (2026-07-25) de-duplicated existing pages; these three songs are dated after it.

Affected: Visitors to the 3 newest songs, and each future song

Fix: Write only the heading in the generator and in the updater at line 775, as existing pages have.

## 02-5 podcasts.md:5
The Podcasts page in the main menu has no content. /videos/ is also empty but is not in the menu.

Evidence: Live main-element word count: podcasts 0, videos 0. _includes/header.html:14 links to /podcasts. _videos holds only _template.md.

Affected: Every visitor who selects Podcasts

Fix: Remove the menu link until there is content, or add content.

## 02-6 _posts/blog/2023-07-26-test-image-embed.md:9
A published test post has a missing image, and one nylon post has two broken links to source filenames.

Evidence: Live HTTP 404: /assets/images/Apple_AirPods_Pro_2_01.JPG and /synthetic/materials/blog/2023/01/06/2023-01-06-nylon-diamine.markdown. Also 404: .../2023-01-06-nylon-diamine-alkyl-halide. Source: 2023-01-06-nylon-diamine-alkyl-halide-methane-chloride.markdown:11,13. "Test Image Embed" is also in the live feed.

Affected: Blog and feed readers

Fix: Unpublish the test post or add the image; use post_url links in the nylon post.

## 02-7 _includes/header.html:11
14 live pages have no inbound link in site HTML: 8 playlists, bible-studies, devotionals, videos and 3 older book posts.

Evidence: Compared all href values in 128 live pages with page URLs. stay-a-moment.js and moments.json have 0 matches for playlist, bible-studies or devotionals paths. Whether the omission is intended is unknown.

Affected: Visitors, who cannot browse to these pages

Fix: Add links to playlists, Bible Studies and Devotionals, or confirm they are deliberately unlinked.

## 02-8 _config.yml:79
Repository files are served publicly because the exclude list omits them. bin/serve is known in the handoff; the others are not listed there.

Evidence: Live HTTP 200: /bin/serve, /docs/MUSIC-AUTOMATION.md (also .html), /videos.json, /Gemfile, /Gemfile.lock. The repository is already public, so this is not a new disclosure.

Affected: No visitor-facing malfunction; internal files are reachable

Fix: Add bin/, docs/, videos.json, Gemfile and Gemfile.lock to exclude, after confirming no page reads videos.json.

## Confirmed working
- Build completes with jekyll 4.4.1: 128 HTML pages
- All 128 page URLs return 200 live; main-element text equals the local build on 128 of 128 (a control pair differs)
- No unrendered Liquid, duplicate ids, malformed nesting, empty titles or leftover Markdown found by the script
- Internal links resolve except 3 targets; 91 of 93 checked live asset and link paths return 200
- All 79 YouTube ids return 200 from oembed
- moments.json: 8 feelings, 331 passages, no missing passage ids, all 9 book URLs resolve; live file is byte-identical
- live feed.xml parses, 10 entries
- _template files are absent from the local build (not requested live); work/, scripts/, data/library/, site-steward/, .env, CLAUDE.md, SESSION_HANDOFF.md, .music-tracker.json, .streaming-links-retry.json are not served (404 for the URL tested in each)
- sitemap.xml and robots.txt are absent (404); unknown URLs return the default GitHub Pages 404 page

## Findings left out (3)
- Three older book posts in _posts/books duplicate book pages and appear in the feed.
- 10 song pages have no entry under their slug in songs_lite.json.
- No custom 404 page.

## Checker scripts

### chk02.py
```python
import os,re,sys,json,urllib.parse as u,collections as C
from html.parser import HTMLParser
R=sys.argv[1]
VOID=set('area base br col embed hr img input link meta source track wbr'.split())
OPT=set('p li td tr th tbody thead dt dd option'.split())
class P(HTMLParser):
    def __init__(s): super().__init__(); s.l=[];s.ids=[];s.st=[];s.err=[];s.t=[];s.title='';s.dt=0
    def handle_starttag(s,t,a):
        d=dict(a)
        if d.get('id'): s.ids.append(d['id'])
        for k in('href','src'):
            if k in d: s.l.append((t,k,d[k] or ''))
        if t not in VOID: s.st.append((t,s.getpos()[0]))
    def handle_startendtag(s,t,a): s.handle_starttag(t,a); (t not in VOID) and s.st.pop()
    def handle_endtag(s,t):
        if t in VOID: return
        if s.st and s.st[-1][0]==t: s.st.pop(); return
        if any(x[0]==t for x in s.st):
            while s.st[-1][0]!=t: s.err.append('unclosed %s@%d'%s.st.pop())
            s.st.pop()
        else: s.err.append('stray /%s@%d'%(t,s.getpos()[0]))
    def handle_data(s,d):
        c=[x[0] for x in s.st]
        if 'title' in c: s.title+=d
        elif 'script' not in c and 'style' not in c: s.t.append(d)
files=[os.path.join(a,f) for a,_,b in os.walk(R) for f in b]
allf={os.path.relpath(f,R) for f in files}
print('files',len(files),C.Counter(os.path.splitext(f)[1] for f in files))
schemes=C.Counter();bad=C.defaultdict(list);ph=C.defaultdict(list);tit=C.defaultdict(list);dates={}
pg={}
for f in sorted(files):
    if not f.endswith('.html'): continue
    n=os.path.relpath(f,R);h=open(f,encoding='utf8').read();p=P();p.feed(h);pg[n]=p
for n,p in pg.items():
    x=''.join(p.t);tit[p.title.strip()].append(n)
    if '{{' in x or '{%' in x: print('LIQUID',n,re.findall(r'.{0,30}(?:\{\{|\{%).{0,40}',x)[:3])
    d=[i for i,c in C.Counter(p.ids).items() if c>1]
    if d: print('DUPID',n,d)
    e=p.err+['open %s@%d'%q for q in p.st]
    if e: print('MALFORMED',n,e[:6])
    for m in re.findall(r'\((?:Add|TODO|Your|Insert|Coming)[^)\n]*\)|lorem ipsum|TODO|coming soon|\[(?:Add|Insert|Your)[^\]]*\]',x,re.I): ph[m].append(n)
    m=re.findall(r'(?<!\d)\d{4}\.\d\d\.\d\d',x)
    if m: dates[n]=m[:3]
    for t,k,v in p.l:
        q=u.urlparse(v);schemes[(q.scheme,q.netloc if q.scheme in('','https') and 'jnskm' in q.netloc else '')]+=1
        if v.strip()=='' : bad['EMPTY %s %s'%(t,k)].append(n);continue
        if q.scheme not in('','http','https') or (q.netloc and 'jnskm.com' not in q.netloc): continue
        path=u.unquote(q.path)
        if not path: tgt=n
        else:
            r=path.lstrip('/') if path[0]=='/' else os.path.normpath(os.path.join(os.path.dirname(n),path))
            c=[r,r.rstrip('/')+'/index.html',r+'.html'] if r not in('','.') else ['index.html']
            tgt=next((i for i in c if i in allf),None)
        if tgt is None: bad[v].append(n)
        elif q.fragment and tgt in pg and u.unquote(q.fragment) not in pg[tgt].ids: bad['FRAG '+v].append(n)
print('pages',len(pg),'schemes',dict(schemes))
print('BROKEN',len(bad));[print(' ',k,len(v),v[:4]) for k,v in bad.items()]
print('PLACEHOLDERS pages',len({i for v in ph.values() for i in v}));[print(' ',k,len(v),v) for k,v in sorted(ph.items(),key=lambda z:-len(z[1]))]
print('TITLES dup/empty');[print(' ',repr(k),v) for k,v in tit.items() if len(v)>1 or not k or k in('JNSKM',)]
print('DATES');[print(' ',k,v) for k,v in dates.items()]

```

### live02.py
```python
import sys,re,os,html,concurrent.futures as f,subprocess
S=sys.argv[1]
def g(n):
    u='https://jnskm.com/'+re.sub(r'index\.html$','',n)
    o=S+'/live-02/'+n; os.makedirs(os.path.dirname(o),exist_ok=True)
    c=subprocess.run(['curl','-s','-m','20','-o',o,'-w','%{http_code}',u],capture_output=True,text=True).stdout
    return n,c
def txt(h):
    m=re.search(r'<main.*?</main>',h,re.S); h=m.group(0) if m else h
    return [x for x in re.split(r'\s+',html.unescape(re.sub(r'<[^>]+>',' ',h))) if x]
ps=open(S+'/pages02.txt').read().split('\n')[:-1]
import difflib,collections
r=list(f.ThreadPoolExecutor(12).map(g,ps)); print(collections.Counter(c for _,c in r))
for n,c in r:
    if c!='200': print(c,n); continue
    a=txt(open(S+'/site-02/'+n).read());b=txt(open(S+'/live-02/'+n).read())
    if a!=b:
        d=[x for x in difflib.unified_diff(a,b,'local','live',n=0,lineterm='') if x[0] in '+-' and x[:3] not in('+++','---')]
        print('DIFF',n,len(d),d[:12])

```

### x02.py
```python
import json,re,os,glob,html,subprocess,collections as C,concurrent.futures as cf
S='/private/tmp/claude-501/s/294565796411/scratchpad';L=S+'/live-02/'
exec(open(S+'/live02.py').read().split('def txt')[1].join(['def txt','']).split('ps=')[0]) if 0 else None
def main(h):
    m=re.search(r'<main.*?</main>',h,re.S);return html.unescape(re.sub(r'<[^>]+>',' ',m.group(0)))
P=[os.path.relpath(f,L) for f in glob.glob(L+'**/*.html',recursive=True)]
H={n:open(L+n).read() for n in P};G={n:open(S+'/site-02/'+n).read() for n in P}
print('main text equal',sum(main(H[n]).split()==main(G[n]).split() for n in P),'of',len(P),'min words',sorted((len(main(H[n]).split()),n) for n in P)[:8])
print('control differs:',main(H['music/rest/index.html']).split()!=main(H['music/rise/index.html']).split())
for k in ['(Add lyrics here)','(Add inspiration','(Add Bible verse here)']: print('LIVE',k,sum(k in main(h) for h in H.values()),'pages',sum(main(h).count(k) for h in H.values()),'times')
print('raw md live',[(n,re.findall(r'(?:^|\n)\s*#{1,6} .{0,30}|\*\*.{0,30}|\]\(http.{0,20}',main(h))[:3]) for n,h in H.items() if re.search(r'(?:^|\n)\s*#{1,6} |\*\*|\]\(http',main(h))])
# orphan pages
linked=set()
for n,h in H.items():
    for v in re.findall(r'href="(/[^"#?]*)"',h): linked.add(v.rstrip('/') if v!='/' else v)
print('ORPHANS',[n for n in P if ('/'+re.sub(r'/?index\.html$','',n)) not in linked and n!='index.html'])
m=json.load(open('assets/data/moments.json'));mm=m['moments'];print('moments',len(mm),len(m['passages']))
for k,v in (mm.items() if isinstance(mm,dict) else enumerate(mm)): print(k,json.dumps(v.get('song'))[:220],v['scripture'].get('reference',v['scripture'].get('ref')),[i for i in v['passage_ids'] if str(i) not in m['passages']] if isinstance(m['passages'],dict) else len(v['passage_ids']))
ids=C.defaultdict(set)
for n,h in H.items():
    for i in re.findall(r'(?:youtu\.be/|[?&]v=|/embed/)([\w-]{11})(?![\w-])',h): ids[i].add(n)
def o(i): return i,subprocess.run(['curl','-s','-m','10','-o','/dev/null','-w','%{http_code}','https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v='+i],capture_output=True,text=True).stdout
r=list(cf.ThreadPoolExecutor(12).map(o,ids));print('youtube ids',len(r),C.Counter(c for _,c in r));[print(c,i,sorted(ids[i])[:5]) for i,c in r if c!='200']
a=sorted({html.unescape(v) for h in H.values() for v in re.findall(r'(?:src|href)="(/assets/[^"]+)"',h)}|{'/bible-studies/','/synthetic/materials/blog/2023/01/06/2023-01-06-nylon-diamine.markdown'})
def q(p): return p,subprocess.run(['curl','-s','-m','10','-I','-o','/dev/null','-w','%{http_code}','https://jnskm.com'+p],capture_output=True,text=True).stdout
r=list(cf.ThreadPoolExecutor(12).map(q,a));print('live assets',len(r),C.Counter(c for _,c in r),[x for x in r if x[1]!='200'])
ext=C.Counter(re.match(r'https?://([^/"]+)',v).group(1) for h in H.values() for v in re.findall(r'(?:src|href)="(https?://[^"]+)"',h));print(ext)

```

### y02.py
```python
import re,glob,os,json,subprocess,xml.dom.minidom as x,collections as C
S='/private/tmp/claude-501/s/294565796411/scratchpad';L=S+'/live-02/'
dup=[];empty=[];n=0;src={}
for f in sorted(glob.glob(L+'music/*/index.html')):
    h=open(f).read();s=f.split('/')[-2];n+=1
    b,_,a=h.partition('<div class="music-links">')
    body=re.findall(r'<a [^>]*href="(https://[^"]+)"',b[b.find('post-content"'):]);foot=re.findall(r'href="(https://[^"]+)"',a)
    src[s]=set(body)|set(foot)
    if set(body)&set(foot): dup.append(s)
    if re.search(r'Listen On</h2>\s*</div>',b): empty.append(s)
print('song pages',n,'same link twice',len(dup),dup[:5],'empty Listen On heading',len(empty),empty)
sl=json.load(open('_data/songs_lite.json'));print('not in songs_lite',sorted(set(src)-{k.lower() for k in sl}),'no page',[k for k in sl if k.lower() not in src])
print('songs_lite links not on page',[(k,[u for u in v['streaming'].values() if u and u not in src.get(k.lower(),())]) for k,v in sl.items() if any(u and u not in src.get(k.lower(),()) for u in v['streaming'].values())][:8])
print('songs_lite no links',[k for k,v in sl.items() if not v['streaming']])
f=subprocess.run(['curl','-s','https://jnskm.com/feed.xml'],capture_output=True).stdout;d=x.parseString(f);print('feed entries',len(d.getElementsByTagName('entry')),[e.getElementsByTagName('title')[0].firstChild.data for e in d.getElementsByTagName('entry')])
for c in glob.glob('assets/css/*.css'): 
    for u in set(re.findall(r'url\([\'"]?([^\'")]+)',open(c).read())): print(c,u, os.path.exists(os.path.normpath(os.path.join('assets/css',u)) if u[0]!='/' else u[1:]))

```
