#!/usr/bin/env python3
"""Build lyrics for song pages from Keynote files and lyrics text files (chunk 43).

    python3 work/site-fixes/43_lyrics_sources.py            print each song, source and stanza count
    python3 work/site-fixes/43_lyrics_sources.py --json F   write {slug: {source, sha256, lyrics}}
    python3 work/site-fixes/43_lyrics_sources.py --write F  put the lyrics in F on pages that have the placeholder
"""
import hashlib, json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R / "scripts"), str(R / "work/site-fixes")]
import build_song_library as b
from keynote_text import slides
from streaming_links import title_key
D = Path(b.SONGS_DIR); P = "Christian_Songs_"
# Versions chosen by hand: the file saved last before the song's video was made.
CHOSEN = {"go-to-him": "Go_To_Him_inspired_by_Psalm_100_4-5_BlueBlack.key", "home": "Home_inspired_by_Isaiah_26_3_v02.key",
          "yours": "Yours_inspired_by_Ephesians_2_8_v02.key", "be-still-rmx20250501": "Be_Still_RMX20250501_inspired_by_Psalm_46_LoRez.key",
          "my-shepherd-rmx-ko-20250414": "My_Shepherd_RMX_KO_inspired_by_Psalm_23.key",
          "the-new-has-come": "The_New_Has_Come_inspired_by_2_Corinthians_5_17_Lyrics.txt", "walk-humbly": "Walk_Humbly_inspired_by_Micah_6_8_Lyrics.txt"}
# These files hold the lyrics of another song, or only a part of their own.
WRONG = {"first-love": "text of You Stayed", "in-his-love": "text of Exactly As You Are",
         "life-will-change": "text of Real Love and Exactly As You Are", "real-love": "a part of the song, then text of Exactly As You Are",
         "check-the-heart": "the recording has other verses", "either-way": "verses of the recording are missing"}
DROP = {"surrender": range(14, 17)}  # slides with the text of Hold On

# Typing errors in the files, and lines joined where the slide shows a line break (chunk 45).
FIX = {"home": [("You’re hands in mine", "Your hands in mine")], "choice": [("Whose been", "Who’s been")],
       "done": [("step,breathin", "step, breathin")], "fear-not": [("You hand holds", "Your hand holds")],
       "yours": [("’bout what I lack", "’Bout what I lack")], "more-than-sparrows": [("“child, you", "“Child, you")],
       "come-and-rest": [("The bravest thing\n\nIs", "The bravest thing\nIs"), ("No guilt no shame", "No guilt, no shame")],
       "faithful-and-true": [("Faithful and true", "Faithful and True")], "shine": [("the ending\n\n끝처럼", "the ending\n끝처럼")],
       "cant-feel": [("night Tryna", "night\nTryna"), ("promise But", "promise\nBut"), ("way You’re workin", "way\nYou’re workin"),
                     ("quiet When", "quiet\nWhen"), ("feelYou", "feel You"), ("love Even if", "love\nEven if")],
       "you-stayed": [("night When my", "night\nWhen my"), ("care Sweating", "care\nSweating"), ("away You held", "away\nYou held"),
                      ("away You’re the", "away\nYou’re the"), ("chaos You still", "chaos\nYou still")]}


def source(slug, title):
    if slug in CHOSEN: return D / (P + CHOSEN[slug])
    for f in sorted(D.glob("*.key")):
        q = b.parse_filename(f.stem + ".wav")
        if q and not q[2]["is_remix"] and title_key(b.normalize(q[0])) == title_key(title) and not re.search(r"_(LoRez|HiRez|Cover|Animated|Short)$|copy", f.stem): return f


def lyrics(slug, f):
    if f.suffix == ".txt":
        t = f.read_text(encoding="utf-8")
    else:
        # One slide is one stanza, also when its lines are double-spaced.
        t = "\n\n".join(re.sub(r"\n\s*\n", "\n", x) for n, s in enumerate(slides(f), 1) if n not in DROP.get(slug, ()) for x in s["texts"]
                        if not re.search(r"inspired by|based on", "\n".join(s["texts"]), re.I) and x != "\\" and not x.startswith("RMX"))
    lines = [re.sub(r"[ \t\u00a0]+", " ", l).strip() for l in t.replace("\u2028", "\n").replace("\v", "\n").split("\n")]
    t = re.sub(r"\n{3,}", "\n\n", "\n".join(l[:1].upper() + l[1:] for l in lines)).strip()
    if f.suffix == ".txt": t = re.sub(r"(\[[^\]]+\])\n\n", r"\1\n", t)
    if slug == "walk-humbly": t = re.sub(r"\n\n(?!\[)", "\n", t)  # single spaced lines; the sections stay apart
    t = re.sub(r"(^|\s)‘(cause|em|bout)\b", r"\1’\2", t, flags=re.I).replace("callin' my", "callin’ my")
    for old, new in FIX.get(slug, ()):
        assert old in t, (slug, old); t = t.replace(old, new)
    assert "<" not in t and "&" not in t and "{" not in t, slug
    return t


def collect():
    out, none = {}, {}
    for p in sorted((R / "_music").glob("[!_]*.md")):
        t = p.read_text(encoding="utf-8")
        if "(Add lyrics here)" not in t: continue
        f = source(p.stem, re.search(r'^title:\s*"?(.*?)"?\s*$', t, re.M)[1])
        if p.stem in WRONG or not f: none[p.stem] = WRONG.get(p.stem, "no lyrics file"); continue
        l = lyrics(p.stem, f)
        if l.count("\n") < 5: none[p.stem] = f"file has only {l!r}"; continue
        out[p.stem] = {"source": f.name, "sha256": hashlib.sha256(f.read_bytes()).hexdigest(), "lyrics": l}
    return out, none


if __name__ == "__main__":
    if sys.argv[1:2] == ["--write"]:
        for slug, x in json.loads(Path(sys.argv[2]).read_text()).items():
            p = R / f"_music/{slug}.md"; t = p.read_text(encoding="utf-8")
            new, n = re.subn(r'(<pre class="lyrics-content">\n)(?:(?!</pre>).)*?\(Add lyrics here\).*?(\n</pre>)', lambda m: m[1] + x["lyrics"] + m[2], t, flags=re.S)
            assert n == 1, slug; p.write_text(new, encoding="utf-8")
        sys.exit()
    out, none = collect()
    if sys.argv[1:2] == ["--json"]: Path(sys.argv[2]).write_text(json.dumps(out, ensure_ascii=False, indent=1))
    for s, x in out.items(): print(f'{s}: {x["source"][16:]}, {x["lyrics"].count(chr(10) * 2) + 1} stanzas')
    print(len(out), "songs with lyrics; without:", json.dumps(none, ensure_ascii=False, indent=1))
