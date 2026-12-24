#!/usr/bin/env python3
"""Make song pages for releases that are on Spotify and Apple Music but had no page (chunk 38).
An existing page or cover is never overwritten. Verse references were read from the release covers.

    python3 work/site-fixes/38_make_release_pages.py APPLE_LOOKUP.json COVER_DIR VERSE_DIR
"""
import glob, hashlib, json, re, shutil, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / "scripts"))
from streaming_links import title_key
SONGS = """All I Got|Mark 12:44
Check The Heart|1 Samuel 16:7
Either Way|Romans 8:28
Everything To Me|Psalm 73:25-26
God With Us|Psalm 16:11
God's Got Me|John 16:33
In His Love|Romans 8:38-39
Keep Going|Philippians 1:6
Lean|Proverbs 29:25
Life Will Change|2 Corinthians 5:17
Literally Serious|
Look To Jesus|Isaiah 26:3
Love Is Not Easy|John 15:13
Need Time Alone|Mark 1:35
New Perspective|2 Corinthians 4:17-18
Not My Will|Luke 22:42
Real Love|1 John 4:10
Set Free|Galatians 5:1
Show Up|1 Corinthians 4:2
Unlovable|Romans 5:8
Walk Humbly|Micah 6:8
You See Me|Isaiah 43:1"""
apple = {title_key(re.sub(r" - Single$", "", a["collectionName"])): a for a in json.load(open(sys.argv[1]))["results"] if a.get("wrapperType") == "collection"}
spotify = {title_key(t): i for i, t in (l.split("|", 1) for l in (R / "work/site-fixes/26-spotify-public-singles-V01.txt").read_text().splitlines())}
verses = {k: v["asv"]["verses"] for k, v in json.load(open(R / "data/library/scripture.json"))["references"].items() if v.get("asv")}
for f in glob.glob(sys.argv[3] + "/v_*.json"):
    d = json.load(open(f)); verses[d["reference"]] = d["verses"]
covers = []
for title, ref in (l.split("|") for l in SONGS.splitlines()):
    slug = re.sub(r"\W+", "-", title.lower().replace("'", "")); a = apple[title_key(title)]
    page, cover = R / f"_music/{slug}.md", R / f"assets/images/music/{slug}.jpg"
    assert not page.exists() and not cover.exists(), slug
    src = Path(sys.argv[2]) / f"{slug}.jpg"; shutil.copyfile(src, cover)
    covers.append({"file": f"assets/images/music/{slug}.jpg", "bytes": src.stat().st_size, "sha256": hashlib.sha256(src.read_bytes()).hexdigest(), "source": re.sub(r"\d+x\d+bb", "1000x1000bb", a["artworkUrl100"])})
    verse = f"{ref} (ASV)\n\n" + " ".join(" ".join(v["text"].split()) for v in verses[ref]) if ref else "(Add Bible verse here)"
    page.write_text(f'''---
title: "{title}"
date: {a["releaseDate"][:10]}
cover_image: "/assets/images/music/{slug}.jpg"
youtube: ""
youtube_music: ""
spotify: "https://open.spotify.com/album/{spotify[title_key(title)]}"
apple_music: "{a["collectionViewUrl"].split("?")[0]}"
amazon_music: ""
---
## Bible Verse
{verse}

## Inspiration

(Add inspiration and background for this song)

## Lyrics
<pre class="lyrics-content">
[Verse 1]
(Add lyrics here)

[Chorus]
(Add lyrics here)
</pre>

## Listen On
''', encoding="utf-8")
print(json.dumps(covers, indent=1))
