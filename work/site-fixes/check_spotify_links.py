#!/usr/bin/env python3
"""Compare Spotify links in _music/*.md with the public discography list (chunk 26). Writes nothing.

    python3 work/site-fixes/check_spotify_links.py
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
sys.dont_write_bytecode = True
from streaming_links import title_key, unique

rows = [l.split("|", 1) for l in (Path(__file__).parent / "26-spotify-public-singles-V01.txt").read_text().splitlines()]
links = unique((t, "https://open.spotify.com/album/" + i) for i, t in rows)
print(len(rows), "public singles,", len(links), "unique titles")
same, differ, fillable, absent, used = [], [], [], [], set()
for p in sorted((ROOT / "_music").glob("[!_]*.md")):
    text = p.read_text(encoding="utf-8")
    get = lambda k: (re.search(rf'^{k}:\s*"?(.*?)"?\s*$', text, re.M) or [0, ""])[1]
    key, have = title_key(get("title")), get("spotify").split("?")[0]
    used.add(key)
    group = (same if have == links.get(key) else differ) if have else (fillable if key in links else absent)
    group.append(p.name)
for name, g in (("link equals public list", same), ("LINK DIFFERS", differ), ("empty, match exists", fillable), ("no public release", absent)):
    print(f"{name}: {len(g)}", *g)
print("releases without a song page:", sorted(set(links) - used))
sys.exit(bool(differ))
