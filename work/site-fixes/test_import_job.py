"""Import job tests: real functions, temporary copy, no network. Run from the repository root."""
import json, os, re, shutil, subprocess, sys, tempfile, yaml, io, contextlib
from pathlib import Path
from urllib.error import HTTPError
R = Path.cwd(); sys.path.insert(0, str(R / "scripts"))
import check_new_music as m, streaming_links as sl
fails = 0
def ok(name, c):
    global fails; fails += not c; print("PASS" if c else "FAIL", name)
def vid(i, t, d="", s=200): return dict(video_id=i, title=t, published="2026-12-20T00:00:00Z", description=d, thumbnail="", secs=s)
def boom(*a, **k): raise HTTPError("u", 503, "down", {}, None)
def run(videos, tracker=(), pages=(), cover=True, durations=True, apple=None):
    d = Path(tempfile.mkdtemp()); (d / "_music").mkdir(); m.REPO_ROOT = d; m.MUSIC_DIR = sl.MUSIC_DIR = d / "_music"
    m.TRACKER_FILE = d / "t.json"; m.TRACKER_FILE.write_text(json.dumps({"processed_videos": list(tracker)}))
    for p in pages: shutil.copy(R / "_music" / p, d / "_music" / p)
    m.YOUTUBE_API_KEY = "x"; m.fetch_playlist_videos_api = lambda *a: [dict(v) for v in videos]
    m.get_video_durations = (lambda ids, k: {v["video_id"]: v["secs"] for v in videos}) if durations else REAL_DUR
    m.download_and_resize_thumbnail = lambda *a: cover
    sl.apple_links = lambda: apple or {"x": "y"}; os.environ["GITHUB_OUTPUT"] = str(d / "out"); code = 0
    log = io.StringIO()
    with contextlib.redirect_stdout(log):
        try: m.main()
        except SystemExit as e: code = e.code
    out = (d / "out").read_text() if (d / "out").exists() else ""
    return d, code, set(json.loads(m.TRACKER_FILE.read_text())["processed_videos"]), out, log.getvalue()
front = lambda p: yaml.safe_load(p.read_text().split("---\n")[1])
REAL_DUR, REAL_LIST = m.get_video_durations, m.fetch_playlist_videos_api
A, B, C = "A" * 11, "B" * 11, "C" * 11
for t in ('He Said "Come"', "Back\\slash", "Plain: colon", "Ends with quote\"", "한국어 노래"):
    d, code, tr, out, _ = run([vid(A, t)]); p = list((d / "_music").glob("*.md"))
    ok(f"title {t!r} gives valid front matter", len(p) == 1 and front(p[0])["title"] == t and tr == {A})
d, code, tr, *_ = run([vid(A, "Private video"), vid(B, "Song")]); ok("private video is skipped and not tracked", tr == {B} and len(list((d / "_music").iterdir())) == 1)
d, *_ = run([vid(A, "Song", "## Bible Verse\nJohn 1:1 {{ site.x }} {% raw %}")]); t = (d / "_music/song.md").read_text(); ok("Liquid in a description is escaped", "{{" not in t and "{%" not in t)
d, *_ = run([vid(A, "Song")], cover=False); ok("no cover_image line without an image", "cover_image" not in front(d / "_music/song.md"))
d, *_ = run([vid(A, "Song")], apple={"song": "https://music.apple.com/1"}); f = front(d / "_music/song.md")
ok("new page gets Apple and YouTube Music links in the same run", f["apple_music"].endswith("/1") and A in f["youtube_music"]); ok("links are not repeated in the page body", "](http" not in (d / "_music/song.md").read_text())
d, *_ = run([vid(A, "Song", s=50), vid(B, "Song", s=240)]); ok("the full song is kept, not the Short", B in (d / "_music/song.md").read_text() and len(list((d / "_music").iterdir())) == 1)
m.urlopen = boom; d, code, tr, *_ = run([vid(A, "Song", s=50), vid(B, "Song")], durations=False); ok("duration failure stops the run, nothing written", bool(code) and not tr and not list((d / "_music").iterdir()))
try: REAL_LIST("p", "k"); ok("playlist failure stops the run", False)
except SystemExit as e: ok("playlist failure stops the run", "503" in str(e.code))
real = m.create_music_entry; m.create_music_entry = lambda v: boom() if v["video_id"] == A else real(v)
d, code, tr, out, _ = run([vid(A, "Bad"), vid(B, "Good")]); m.create_music_entry = real
ok("failed page is reported and not tracked", tr == {B} and "failed=true" in out)
names = [p.name for p in (R / "_music").glob("[!_]*.md")]; d, code, tr, out, log = run([vid(A, "Private video"), vid("b3Lo4a_wahY", "99 and One")], pages=names)
ok("run with nothing new leaves all real pages unchanged", all((R / "_music" / n).read_bytes() == (d / "_music" / n).read_bytes() for n in names)); ok("missing Spotify credentials give a warning, not a failure", code == 0 and "::warning::spotify" in log)
page = lambda items, nxt=None: {"items": items, "next": nxt}; alb = lambda n, u, k=1: {"name": n, "total_tracks": k, "external_urls": {"spotify": u}}
os.environ.update(SPOTIFY_CLIENT_ID="i", SPOTIFY_CLIENT_SECRET="s"); seq = iter([{"access_token": "t"}, page([alb("Rest", "u1"), alb("Joy", "a"), alb("Set", "z", 9)], "n"), page([alb("Joy", "b"), alb("Rest In Me", "u2")])])
sl.get_json = lambda *a, **k: next(seq); ok("Spotify: all pages read, duplicate titles and albums left out", sl.spotify_links() == {"rest": "u1", "rest in me": "u2"})
sh = re.search(r'git commit -m .*', (R / ".github/workflows/check-new-music.yml").read_text()).group(0).replace("git commit -m", "printf %s")
ok("a title is not run as shell code", "$(echo X)" in subprocess.run(["bash", "-c", sh], env={"TITLES": '`id` $(echo X) "q"'}, capture_output=True, text=True).stdout)
U = "https://m/1"; f = '---\ntitle: "S"\n# part ---\nyoutube: "x"\n---\nbody\n---\nmore\n'
ok("set_link: '---' in a comment and in the body", sl.set_link(f, "spotify", U) == f.replace('"x"\n', f'"x"\nspotify: "{U}"\n'))
ok("set_link: page without front matter is unchanged", sl.set_link("youtube: x\n", "spotify", U) == "youtube: x\n")
d, code, tr, *_ = run([vid(A, "🎵🎵")]); ok("emoji-only title gets a file name", (d / "_music" / f"{A.lower()}.md").exists())
def with_page(videos, youtube):
    keep = m.fill_links; seen = []
    def fill(): seen.append({p.name: p.read_text() for p in m.MUSIC_DIR.iterdir()}); return keep()
    real_load = m.load_tracked_videos
    def load(): (m.MUSIC_DIR / "gods-got-me.md").write_text(f'---\ntitle: "God\'s Got Me"\nyoutube: "{youtube}"\nspotify: "{U}"\n---\nbody\n'); return real_load()
    m.load_tracked_videos, m.fill_links = load, fill
    try: return run(videos)
    finally: m.load_tracked_videos, m.fill_links = real_load, keep
d, code, tr, *_ = with_page([vid(A, "Christian Songs - God’s Got Me (inspired by John 16:33)")], ""); t = (d / "_music/gods-got-me.md").read_text()
ok("a video for a song page without a video goes on that page", len(list((d / "_music").iterdir())) == 1 and f'youtu.be/{A}"' in t and f"watch?v={A}" in t and U in t and t.endswith("---\nbody\n") and tr == {A})
d, *_ = with_page([vid(A, "God's Got Me")], f"https://youtu.be/{B}"); ok("a page that has another video keeps it; the new video gets its own page", B in (d / "_music/gods-got-me.md").read_text() and len(list((d / "_music").iterdir())) == 2)
d, *_ = with_page([vid(A, "God's Got Me", s=50), vid(B, "God’s Got Me", s=240)], ""); ok("titles that differ in the apostrophe: one page, with the full song", len(list((d / "_music").iterdir())) == 1 and B in (d / "_music/gods-got-me.md").read_text())
page_text = (R / "_music/you-see-me.md").read_text(); ok("another song with the same title is recognised by its Bible reference", m.other_reference("Christian Songs - You See Me (inspired by Psalm 139:1-2)", page_text) and not m.other_reference("You See Me (inspired by Isaiah 43:1)", page_text) and not m.other_reference("You See Me", page_text))
def new_you_see_me(ref): d = Path(run([vid(A, f"You See Me (inspired by {ref})")], pages=["you-see-me.md"])[0]); return A in (d / "_music/you-see-me.md").read_text(), len(list((d / "_music").iterdir()))
ok("only the video with the page's reference goes on the page", (new_you_see_me("Isaiah 43:1"), new_you_see_me("Psalm 139:1-2")) == ((True, 1), (False, 2)))
d, *_ = with_page([vid(A, "God's Got Me Too")], ""); ok("a different title gets its own page", A not in (d / "_music/gods-got-me.md").read_text() and len(list((d / "_music").iterdir())) == 2)
print("failures:", fails); sys.exit(bool(fails))
