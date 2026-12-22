---
task: site-review
chunk: "06 verify-site-build"
version: V01
description: Independent check of findings 02-1 to 02-8
status: done
created: 2026-12-22 11:28:47 PST
started: 2026-12-22 11:28:47 PST
finished: 2026-12-22 11:31:23 PST
produced_by: "workflow agent (verifier), model claude-opus-5-6; tools Bash; session, run and agent ids not visible to the agent"
inputs:
  - {file: "_data/songs_lite.json", sha256: f2cf08c0b3e464866ce3304fc103bba3df1ad78f8379fdd204c32fdc382e4613, commit: 99059d1}
  - {file: "scripts/check_new_music.py", sha256: e6cfa2f8532a3e560ef4d1e7ec792aadb1d1345786a883badab7eb65d8e1f607, commit: 99059d1}
  - {file: "podcasts.md", sha256: 2eea24dd0c1d717ad54fba905d62cb209a711681846b35abc76d17d8839f1c1a, commit: 99059d1}
  - {file: "_includes/header.html", sha256: 796a16876c8cae46e7bf5d11e2e7dd5b343ced29dc7c56c9c05ac68f821dab56, commit: 99059d1}
  - {file: "_config.yml", sha256: 6bdf5412901f2b3798abcf488b9edb108ed97b6057c3ccbf90f26e357ce9c20a, commit: 99059d1}
  - {file: "_layouts/music.html", sha256: 09b726087e65fc0b7f7a1cb163117668e6a9aa426f133a9ebf0ee37da8cb1263, commit: 99059d1}
  - {file: "_posts/blog/2023-07-26-test-image-embed.md", sha256: 6a30371a4df15f19ba3c71724250f268672cd9724e97203e41a5a14a16ec3df1, commit: 99059d1}
  - {file: "_posts/blog/2023-01-06-nylon-diamine-alkyl-halide-methane-chloride.markdown", sha256: 907a7fb41dd79a7771aab71a911e52380529e91dd482375dced25e2ae1e1560c, commit: 99059d1}
  - {file: "SESSION_HANDOFF.md", sha256: e49542e37bffe4ac1c82e031a5dfcee1f3c10a7170a8c1df386409a44d0b7e2a, commit: 99059d1}
  - {file: "_music/thank-you-jesus.md", sha256: 68d581a9f1334438e2acea74ccd60ca0ca3ba7600c2b8499089a3b1799e61862, commit: 99059d1}
  - {file: "/Users/jnskm/Documents/Code/jnskm.github.io/work/site-review/02-review-site-build-V01.md", sha256: a277ed80905371cb08a55d11bb175c879bbdd0f74cfaebf97069fb6b78f51827, commit: not committed}
method: "Private clone, jekyll 4.4.1 build with Gemfile moved aside, own scripts (below) that fetched every built page live, counted links and placeholders, crawled from the homepage, and ran the generator and updater with network calls mocked. The prompt text is in the workflow script."
verification: "Commands run by this agent; not checked by another party"
limits: "Not checked: browser rendering, non-YouTube external links, malformed nesting, moments.json passage ids, a Jekyll 3.10 build, live run logs of the updater, whether anything outside the repository reads videos.json. The record file was written at the start and at the end, not after every check."
supersedes: none
---

# VERDICT UP FRONT

All 8 findings are confirmed. 02-7 needs an addition: 20 pages, not 14, are unreachable from the homepage. 02-8 has no visitor impact. Two missed defects are listed.

# Evidence

## 02-1: confirmed, visitor-visible

songs_lite.json:33 be-still-remix and be-still both use RoFy80UpDV4; _music/be-still-rmx20250501.md uses 3kHcGGNn7Y4. YouTube oembed titles them "Christian Songs - Be Still (inspired by Psalm 46)" and "Christian Songs - Be Still: RMX20250501 (inspired by Psalm 46)". The live afraid and drawing-near pages contain "Be Still (Remix)".

Impact: A visitor who selects the remix on 2 playlists gets the original song.

Correction: none. The same wrong URL is in data/library/library.json:6433-6434, from which scripts/build_library.py writes songs_lite.json; correct it there too.

## 02-2: confirmed, visitor-visible

songs_lite first-of-all has streaming {}; it is the only one of 67 entries with no links. _music/first-of-all.md has youtube id sEK3xADjW2M. The title is on the live weary, grateful and drawing-near pages.

Impact: The song is listed with no listening link on 3 playlists.

Correction: none. library.json:6833 is also empty.

## 02-3: confirmed, visitor-visible

Fetched all 76 live song pages: "(Add lyrics here)" 138 times on 69 pages, inspiration placeholder 69 times on 69 pages, verse placeholder on 3 pages (the three named). Running create_music_entry with network calls mocked wrote all three placeholders. Lines 921, 927, 935, 938 match.

Impact: 69 of 76 song pages show template text.

Correction: none. The updater also writes these placeholders (check_new_music.py:1085, 1093, 1099, 1102) when a section is missing, so a fix to the generator lines alone is incomplete.

## 02-4: confirmed, visitor-visible

Compared body links with the music-links block on 76 live pages: 3 pages share 2 URLs each (the three named); 73 have no body links. The mocked generator wrote body links and front matter links for the same URLs; update_music_file_streaming_links also added a body link to a page whose list was empty.

Impact: 3 pages show the YouTube and YouTube Music links twice; new pages will too.

Correction: none. "De-duplicated existing pages" is supported by the 7a62c8a commit subject and diff (it changed 7 song pages).

## 02-5: confirmed, visitor-visible

Live main element of /podcasts/ and /videos/ has 0 words. header.html:14 links to /podcasts. _videos contains only _template.md.

Impact: A main menu link opens a page with no content.

Correction: none

## 02-6: confirmed, visitor-visible

Live requests returned 404 for the image and for both nylon URLs. Requesting 206 distinct root-relative targets from 128 pages gave 205 with 200 and 1 with 404 (the image); the 2 nylon links are relative. "Test Image Embed" is one of 10 feed entries.

Impact: One missing image and two broken links on old blog posts.

Correction: none. The two target pages exist at /synthetic/materials/blog/2023/01/06/nylon-diamine.html and nylon-diamine-alkyl-halide.html.

## 02-7: confirmed, visitor-visible

Inbound-link count over 128 live pages gives the same 14 pages. A crawl from / (including moments.json URLs) reaches 108 of 128 pages.

Impact: Visitors cannot browse to these pages. Whether that is intended was not established; the 3 book posts are in the feed.

Correction: 14 pages have no inbound link, but 20 cannot be reached from the homepage: the other 6 are 4 Bible studies and 2 devotionals, linked only from the unlinked index pages.

## 02-8: confirmed, none

Live 200 for /bin/serve, /docs/MUSIC-AUTOMATION.md, /docs/MUSIC-AUTOMATION.html, /videos.json, /Gemfile, /Gemfile.lock. SESSION_HANDOFF.md lists only bin/serve.

Impact: No page links to these files and the repository is public.

Correction: none

## Claims of correct behaviour checked

- "128 pages, all 200, text equals the local build": 128 of 128 returned 200 and 0 differed. The live site also has /docs/MUSIC-AUTOMATION.html, which is not in the local build.
- "Internal links resolve except 3 targets" and "79 YouTube ids return 200": both reproduced. No unrendered Liquid, leftover Markdown or duplicate ids found on the 128 pages.

## Missed defects

- scripts/check_new_music.py:1114-1136: the daily updater discards the Listen On text it builds. It changes `content`, then writes the file from `body_content`, which was copied earlier. Run offline on a copy of _music with mocked links, update_all_existing_files reported 70 files updated and 0 files differed. The log is wrong, and link lookups run for those pages on each run. Repairing only this bug would put duplicate links (02-4) on those pages.
- The live site has an HTML page that the local build does not produce: /docs/MUSIC-AUTOMATION.html, titled "Music Automation System | JNSKM", in the site layout. The claim of 128 pages is correct for the local build only. The reviewer listed the URL in 02-8 but did not count it as a page.

## Script v06.py

```python
import os,re,json,sys,collections,urllib.request,urllib.error,html
from concurrent.futures import ThreadPoolExecutor as T
S='/private/tmp/claude-501/s/294565796411/scratchpad/';C=S+'clone-06/';B=S+'site-06/'
def get(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=25);return r.status,r.read().decode('utf8','replace')
    except urllib.error.HTTPError as e:return e.code,''
    except Exception as e:return str(e)[:60],''
allf=[os.path.relpath(os.path.join(d,f),B) for d,_,fs in os.walk(B) for f in fs]
print('build ext',collections.Counter(os.path.splitext(f)[1] for f in allf))
pages=['/'+(f[:-10] if f.endswith('index.html') else f) for f in allf if f.endswith('.html')]
with T(16) as p: live=dict(zip(pages,p.map(lambda u:get('https://jnskm.com'+u),pages)))
json.dump(live,open(S+'live06.json','w'))
print('pages',len(pages),collections.Counter(v[0] for v in live.values()))
def main(h):
    m=re.search(r'<main.*?</main>',h,re.S);t=m.group(0) if m else h
    t=re.sub(r'<(script|style).*?</\1>','',t,flags=re.S);return ' '.join(html.unescape(re.sub(r'<[^>]+>',' ',t)).split())
diff=[u for u in pages if main(live[u][1])!=main(open(B+(u[1:]+'index.html' if u.endswith('/') else u[1:])).read())]
print('no main',[u for u in pages if '<main' not in live[u][1]][:9]);print('text differs',diff)
print('short main',[(u,len(main(live[u][1]).split()),main(live[u][1])[:80]) for u in pages if len(main(live[u][1]).split())<12])
song=[u for u in pages if re.fullmatch(r'/music/[^/]+/',u)];print('song pages',len(song))
for s in ['(Add lyrics here)','(Add inspiration and background for this song)','(Add Bible verse here)','(Add streaming links here)']:
    h=[u for u in pages if s in live[u][1]];print(s,sum(live[u][1].count(s) for u in pages),len(h),[u for u in h if u not in song],h if len(h)<6 else '')
print('all (Add',collections.Counter(x for u in pages for x in re.findall(r'\(Add[^)]*\)',live[u][1])))
dup=[];empty=0
for u in song:
    h=live[u][1];i=h.find('class="music-links"');b=set(re.findall(r'href="(http[^"]+)"',main and h[h.find('<main'):i]));l=set(re.findall(r'href="(http[^"]+)"',h[i:h.find('</article')]))
    if b&l:dup.append((u,len(b&l)))
    if not l:print('no links',u)
    empty+=not b
print('dup',dup,'empty body',empty)
hr=collections.Counter()
tg=collections.defaultdict(set)
for u in pages:
    for x in re.findall(r'(?:href|src)="([^"]*)"',live[u][1]):
        x=html.unescape(x)
        x=re.sub(r'^https?://(www\.)?jnskm\.com','',x)
        if x.startswith('/') and not x.startswith('//'):tg[x.split('#')[0].split('?')[0]].add(u)
        else:hr[x.split(':')[0] if ':' in x else 'rel:'+x[:40]]+=1
print('nonroot kinds',hr)
norm=lambda x:x.rstrip('/') or '/'
inb=collections.defaultdict(set)
for x,us in tg.items():
    for u in us:
        if norm(u)!=norm(x):inb[norm(x)].add(u)
print('orphans',[u for u in pages if norm(u) not in inb])
js=''.join(open(B+f,errors='replace').read() for f in allf if f.endswith(('.js','.json')))
print('orphans in js/json',[u for u in pages if norm(u) not in inb and norm(u) in js])
with T(16) as p: st=dict(zip(tg,p.map(lambda x:get('https://jnskm.com'+urllib.request.quote(x,safe='/%'))[0],tg)))
print('targets',len(tg),collections.Counter(st.values()),[(x,s,list(tg[x])[:2]) for x,s in st.items() if s!=200])
ex=['/bin/serve','/docs/MUSIC-AUTOMATION.md','/docs/MUSIC-AUTOMATION.html','/docs/MUSIC-AUTOMATION','/videos.json','/Gemfile','/Gemfile.lock','/.env','/.env.local','/_config.yml','/CLAUDE.md','/SESSION_HANDOFF.md','/.music-tracker.json','/data/library/library.json','/work/PROGRESS.md','/scripts/build_moments.py','/site-steward/README.md','/sitemap.xml','/robots.txt','/.github/workflows/','/CONTENT_GUIDE.md','/_music/_template.md','/feed.xml','/nope-xyz']
print([(x,get('https://jnskm.com'+x)[0]) for x in ex])
print('non-asset built files',[f for f in allf if not f.endswith('.html') and not f.startswith('assets/')])
f=get('https://jnskm.com/feed.xml')[1];print('feed',f.count('<entry'),re.findall(r'<title[^>]*>([^<]*)',f))
# data
d=json.load(open(C+'_data/songs_lite.json'));it=list(d.items()) if isinstance(d,dict) else [(x.get('id') or x.get('slug'),x) for x in d]
print('songs',len(it),it[0]);pl=json.load(open(C+'_data/playlists.json'))
yid=lambda s:(re.search(r'(?:v=|youtu\.be/)([\w-]{11})',s or '') or [0,None])[1]
fm={}
for f in os.listdir(C+'_music'):
    t=open(C+'_music/'+f).read();m=re.search(r'^youtube:\s*"?([^"\n]*)',t,re.M);ti=re.search(r'^title:\s*"?([^"\n]*)',t,re.M);fm[f]=(ti and ti[1],yid(m and m[1]))
ids=collections.defaultdict(list)
for k,x in it:
    s=x.get('streaming') or {};y=yid(s.get('youtube'));ym=yid(s.get('youtube_music'));ids[y].append(k)
    if not any(s.values()):print('EMPTY',k,x)
    if y!=ym:print('yt!=ytm',k,y,ym)
    if y and y not in [v[1] for v in fm.values()]:print('id not in _music',k,y)
    same=[f for f,v in fm.items() if v[0] and v[0].lower()==x.get('title','').lower()]
    if same and y not in [fm[f][1] for f in same]:print('title match, id differs',k,y,[(f,fm[f]) for f in same])
print('shared ids',{k:v for k,v in ids.items() if len(v)>1})
print('be-still/first files',{f:v for f,v in fm.items() if 'be-still' in f or 'first-of' in f})
for u in pages:
    if '/playlist/' in u:
        m=main(live[u][1]);print(u,[t for t in('Be Still (Remix)','First Of All') if t in m])
for i in ['RoFy80UpDV4','3kHcGGNn7Y4']:print(i,get(f'https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={i}&format=json')[1][:120])
allid=sorted({i for u in pages for i in re.findall(r'(?:v=|youtu\.be/|embed/)([\w-]{11})',live[u][1])})
with T(12) as p:o=list(p.map(lambda i:get(f'https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={i}&format=json')[0],allid))
print('yt',len(allid),collections.Counter(o))
```

## Script w06.py

```python
import json,re,os,sys,types,collections,html,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor as T
S='/private/tmp/claude-501/s/294565796411/scratchpad/';C=S+'clone-06/';B=S+'site-06/'
L=json.load(open(S+'live06.json'))
def st(u):
    try:r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20);return r.status,r.read().decode('utf8','replace')
    except urllib.error.HTTPError as e:return e.code,''
nb='https://jnskm.com/synthetic/materials/blog/2023/01/06/'
print('nylon',[(x,st(nb+x)[0]) for x in ('2023-01-06-nylon-diamine.markdown','2023-01-06-nylon-diamine-alkyl-halide')],[u for u in L if 'nylon' in u])
songs=json.load(open(C+'_data/songs_lite.json'));pl=json.load(open(C+'_data/playlists.json'))
print('come-and-rest',songs['come-and-rest']);print('playlists',[(p['slug'],len(p['song_slugs']),[s for s in p['song_slugs'] if s not in songs],'come-and-rest' in p['song_slugs'],p.get('streaming_playlists')) for p in pl])
print(json.dumps([ (p['slug'],s) for p in pl for s in p['song_slugs'] if s in('be-still-remix','first-of-all','come-and-rest')]))
mt=json.load(open(B+'assets/data/moments.json'));raw=json.dumps(mt)
print('moments keys',list(mt)[:9],[ (k,len(v)) for k,v in mt.items() if hasattr(v,'__len__')])
def walk(o,p=''):
    if isinstance(o,dict):
        if any(k in o for k in('youtube','streaming','song')) or o.get('slug') in('be-still-remix','first-of-all'):
            if any(x in json.dumps(o) for x in('Be Still','First Of All')) and len(json.dumps(o))<1500:print(p,json.dumps(o)[:500]);return
        for k,v in o.items():walk(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o):walk(v,p+'/%d'%i)
walk(mt)
for f in('assets/js/stay-a-moment.js',):
    t=open(B+f).read();print('js words',{w:t.count(w) for w in('playlist','bible-stud','devotional','/music')});print([l.strip()[:160] for l in t.splitlines() if 'youtube' in l.lower() or 'song' in l.lower()][:15])
tt=collections.Counter(re.search(r'<title>(.*?)</title>',v[1],re.S)[1].strip() for v in L.values());print('titles',tt.most_common(5))
print('desc',sum('name="description"' in v[1] for v in L.values()),'viewport',sum('viewport' in v[1] for v in L.values()))
norm=lambda s:re.sub(r'[^a-z0-9가-힣]','',html.unescape(s).lower())
rows=[]
for u,v in L.items():
    if re.fullmatch('/music/[^/]+/',u):
        t=re.search(r'post-title-page">(.*?)</h1>',v[1])[1];a=re.findall(r'href="([^"]+)"[^>]*class="music-link">([^<]+)',v[1]);ids={n:re.search(r'([\w-]{11})(?:[?&].*)?$',h)[1] for h,n in a if 'You' in n}
        if len(set(ids.values()))>1:print('yt/ytm differ',u,ids)
        if 'YouTube' in ids:rows.append((u,t,ids['YouTube']))
print('dup video on song pages',[(k,n) for k,n in collections.Counter(r[2] for r in rows).items() if n>1])
def oe(i):return json.loads(st(f'https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={i}&format=json')[1])['title']
with T(12) as p:o=list(p.map(lambda r:oe(r[2]),rows))
print('song title not in video title',[(r[0],r[1],x) for r,x in zip(rows,o) if norm(r[1]) not in norm(x)])
lst=re.findall(r'(\d{4}\.\d\d\.\d\d)',L['/music/'][1]);print('music list',len(lst),lst==sorted(lst,reverse=True),lst[:5])
print('dates future',[ (u,d) for u,v in L.items() for d in re.findall(r'post-date">([\d.]+)',v[1]) if d>'2026.12.22'])
```

## Script g06.py

```python
import sys,types,re,json,os,html,collections,urllib.request
from pathlib import Path
S='/private/tmp/claude-501/s/294565796411/scratchpad/';C=S+'clone-06/';L=json.load(open(S+'live06.json'))
import urllib.request as U
def oe(i):
    try:return json.loads(U.urlopen(f'https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={i}&format=json',timeout=15).read())['title']
    except Exception as e:return repr(e)
print('tyj',[(i,oe(i)) for i in('XK3q1j6z3-s','d5CqsPKkQLU')])
print('home titles',[u for u,v in L.items() if '<title>Home | JNSKM' in v[1]])
for u,v in L.items():
    m=re.search(r'<main.*?</main>',v[1],re.S)[0];t=html.unescape(re.sub(r'<[^>]+>','\n',m))
    r=re.findall(r'\*\*[^*\n]+|^#{1,6} .*|\]\(http[^)]*|\{\{.*|\{%.*|^\s*[-*] .*',t,re.M)
    if r:print('leftover',u,len(r),r[:3])
    ids=re.findall(r'\sid="([^"]+)"',v[1]);d=[k for k,n in collections.Counter(ids).items() if n>1]
    if d:print('dup ids',u,d)
sl=json.load(open(C+'_data/songs_lite.json'));fm={}
for f in sorted(os.listdir(C+'_music')):
    t=open(C+'_music/'+f).read();fm[f[:-3]]={k:v.strip().strip('"') for k,v in re.findall(r'^(youtube|youtube_music|spotify|apple_music|amazon_music):(.*)$',t,re.M)}
print('music not in songs_lite',[k for k in fm if k not in sl]);print('songs_lite not in _music',[k for k in sl if k not in fm])
c=lambda x:(x or '').split('?')[0] if 'spotify' in (x or '') else (x or '')
miss=collections.Counter();bad=[]
for k,s in sl.items():
    for p,v in fm.get(k,{}).items():
        a=s['streaming'].get(p)
        if v and not a:miss[p]+=1
        elif v and a and c(a)!=c(v):bad.append((k,p,a,v))
print('platform links on song page but absent from songs_lite',miss);print('conflict',len(bad),bad[:8])
# generator with network mocked
from unittest import mock
try:import slugify
except ImportError:
    m=types.ModuleType('slugify');m.slugify=lambda s,max_length=50:re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')[:max_length];sys.modules['slugify']=m
sys.path.insert(0,C+'scripts');import check_new_music as g
g.MUSIC_DIR=Path(S+'gen06');g.MUSIC_DIR.mkdir(exist_ok=True);g.download_and_resize_thumbnail=lambda *a,**k:None
g.resolve_streaming_links=lambda *a,**k:{'spotify':'https://open.spotify.com/album/TESTTEST'}
g.urlopen=mock.Mock(side_effect=RuntimeError('net'))
p=g.create_music_entry({'title':'Zebra Song','published':'2026-11-02T03:00:00Z','video_id':'AAAAAAAAAAA','description':'no verse here'});print(p.read_text())
q=g.MUSIC_DIR/'clean.md';q.write_text('---\ntitle: "C"\nyoutube: "https://youtu.be/AAAAAAAAAAA"\nspotify: ""\n---\n## Listen On\n')
print(g.update_music_file_streaming_links(q,{'spotify':'https://open.spotify.com/album/X'}));print(q.read_text())
```

## Script h06.py

```python
import sys,shutil,re,types;m=types.ModuleType("slugify");m.slugify=lambda s,**k:s;sys.modules["slugify"]=m
from pathlib import Path
S='/private/tmp/claude-501/s/294565796411/scratchpad/';C=S+'clone-06/'
sys.path.insert(0,C+'scripts');import check_new_music as g
d=Path(S+'upd06');shutil.rmtree(d,ignore_errors=True);shutil.copytree(C+'_music',d);g.MUSIC_DIR=d
f=d/'be-still.md';a=f.read_text()
print(g.update_existing_music_entry(f,'',{'youtube_music':'https://music.youtube.com/watch?v=RoFy80UpDV4'}))
import difflib;print('\n'.join(difflib.unified_diff(a.splitlines(),f.read_text().splitlines(),lineterm='',n=0)))
b={p:p.read_text() for p in d.glob('*.md') if p.name[0]!='_'}
g.resolve_streaming_links=lambda *a,**k:{'youtube_music':'https://music.youtube.com/watch?v=TEST','spotify':'https://open.spotify.com/album/TEST'}
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):n=g.update_all_existing_files([])
print('update_all changed',n,'of',len(b),'real diffs',sum(p.read_text()!=t for p,t in b.items()))
```
