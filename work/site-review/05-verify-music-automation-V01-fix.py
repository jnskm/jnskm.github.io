import sys,os,io,json,tempfile,contextlib,yaml,datetime,re
from pathlib import Path
R=sys.argv[1]; sys.path.insert(0,R+'/scripts')
import check_new_music as m
from urllib.error import HTTPError
T=Path(tempfile.mkdtemp());print({k:str(v) for k,v in vars(m).items() if isinstance(v,Path)})
def reset():
    global D;D=Path(tempfile.mkdtemp());(D/'_music').mkdir()
    for k,v in list(ORIG.items()): setattr(m,k,D/v.relative_to(ROOT))
    os.environ['GITHUB_OUTPUT']=str(D/'out')
ORIG={k:v for k,v in vars(m).items() if isinstance(v,Path)}
ROOT=Path(os.path.commonpath([str(v) for v in ORIG.values()]))
if ROOT.name=='_music':ROOT=ROOT.parent
def boom(*a,**k):raise AssertionError('network')
m.urlopen=boom; m.download_and_resize_thumbnail=lambda *a:True
m.resolve_streaming_links=lambda *a,**k:{}
m.YOUTUBE_API_KEY='x'
def vid(i,t,d=''):return dict(video_id=i,title=t,published='2026-12-01T00:00:00Z',description=d)
def run():
    b=io.StringIO()
    with contextlib.redirect_stdout(b):m.main()
    return b.getvalue(),(D/'out').read_text() if (D/'out').exists() else ''
print('== MUS-4')
for t in ['The "I Am" Song','A\\B','Plain: colon','Ends with quote"']:
    reset()
    with contextlib.redirect_stdout(io.StringIO()):p=m.create_music_entry(vid('aaaaaaaaaaa',t))
    try:print(repr(t),'OK',yaml.safe_load(p.read_text().split('---')[1])['title'])
    except Exception as e:print(repr(t),'FAIL',str(e).split('\n')[2:3],type(e).__name__)
print('== private title / MUS-1')
reset();m.fetch_playlist_videos_api=lambda *a:[vid('ppppppppppp','Private video')];m.get_video_durations=lambda *a:{'ppppppppppp':0}
run();print(sorted(x.name for x in (D/'_music').iterdir()))
next((D/'_music').iterdir()).unlink();(D/'out').unlink()
m.fetch_playlist_videos_api=lambda *a:[vid('ppppppppppp','Christian Songs - Now Public')]
o,g=run();print('after going public:',[x.name for x in (D/'_music').iterdir()],g)
print('== MUS-6 real get_video_durations with HTTPError')
import importlib.util
src=importlib.util.spec_from_file_location('m2',R+'/scripts/check_new_music.py');m2=importlib.util.module_from_spec(src);src.loader.exec_module(m2)
def err(*a,**k):raise HTTPError('u',503,'unavail',{},None)
m2.urlopen=err;m.get_video_durations=m2.get_video_durations
for order in (['sssssssssss','fffffffffff'],['fffffffffff','sssssssssss']):
    reset();m.get_video_durations=m2.get_video_durations
    m.fetch_playlist_videos_api=lambda *a,o=order:[vid(i,'Christian Songs - Grace') for i in o]
    run();a={x.name:re.search(r'youtu\.be/(\w+)',x.read_text())[1] for x in (D/'_music').iterdir()}
    m.get_video_durations=lambda *a:{'sssssssssss':55,'fffffffffff':200}
    run();b={x.name:re.search(r'youtu\.be/(\w+)',x.read_text())[1] for x in (D/'_music').iterdir()}
    print(order[0][0],'first',a,b)
print('== MUS-7')
reset();q=next(v for k,v in ORIG.items() if 'RETRY' in k);qp=D/q.relative_to(ROOT)
m.fetch_playlist_videos_api=lambda *a:[vid('fffffffffff','Grace')]
with contextlib.redirect_stdout(io.StringIO()):p=m.create_music_entry(vid('fffffffffff','Grace'))
for days in (45,5):
    qp.write_text(json.dumps({'fffffffffff':dict(title='Grace',filepath=str(p),first_added=(datetime.date.today()-datetime.timedelta(days)).isoformat(),missing_platforms=['spotify'])}))
    (D/'out').write_text('');o,g=run();print(days,[l for l in o.splitlines() if 'Retry' in l or 'xpired' in l],qp.read_text(),g)
print('== MUS-8')
for body in ['## Bible Verse\nx\n\n## Inspiration\ny\n\n## Lyrics\nz\n\n## Listen On\n','## Bible Verse\nx\n## Listen On\n(Add streaming links here)\n\n## Inspiration\ny\n\n## Lyrics\nz\n']:
    f=D/'_music'/'t.md';s='---\ntitle: "T"\n---\n'+body;f.write_text(s)
    with contextlib.redirect_stdout(io.StringIO()):r=m.update_existing_music_entry(f,'',{'spotify':'https://open.spotify.com/x','youtube':'https://youtu.be/a'})
    print('returned',r,'unchanged',f.read_text()==s,'has link','open.spotify' in f.read_text())
print('== MUS-8 on the real 76 files, links mocked as a YouTube-only Odesli reply')
reset();import shutil,glob
for f in glob.glob(R+'/_music/*.md'):shutil.copy(f,D/'_music')
before={x.name:x.read_text() for x in (D/'_music').iterdir()}
m.resolve_streaming_links=lambda *a,**k:{'youtube':'https://youtu.be/a','spotify':'https://open.spotify.com/x'}
with contextlib.redirect_stdout(io.StringIO()):n=m.update_all_existing_files([])
print('reported updated',n,'files changed',sum(before[x.name]!=x.read_text() for x in (D/'_music').iterdir()))
m.resolve_streaming_links=lambda *a,**k:{}
with contextlib.redirect_stdout(io.StringIO()):n=m.update_all_existing_files([])
print('empty reply: reported updated',n)
print('== MISSED: create failure for one of two new songs')
reset();m.fetch_playlist_videos_api=lambda *a:[vid('aaaaaaaaaaa','Good'),vid('bbbbbbbbbbb','Bad')]
m.get_video_durations=lambda *a:{}
real=m.create_music_entry
def cr(v):
    if v['title']=='Bad':raise OSError('simulated failure')
    return real(v)
m.create_music_entry=cr;o,g=run();print(g);print([l for l in o.splitlines() if 'Error' in l])
m.create_music_entry=real;(D/'out').unlink();o,g=run();print('next run',g,[x.name for x in (D/'_music').iterdir()])
print('== MISSED: playlist request fails')
reset();m.fetch_playlist_videos_api=m2.fetch_playlist_videos_api
try:o,g=run();print('main returned normally',g,o[-150:])
except BaseException as e:print('raised',repr(e))
print('== MISSED: thumbnail fails')
reset();m.fetch_playlist_videos_api=lambda *a:[vid('aaaaaaaaaaa','Good')];m.download_and_resize_thumbnail=lambda *a:False
run();t=next((D/'_music').iterdir()).read_text();print(re.findall('cover_image.*',t),(D/'assets').exists())
