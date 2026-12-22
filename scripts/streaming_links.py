#!/usr/bin/env python3
"""
Fill empty streaming links in _music/*.md. Runs in the daily job (check_new_music.py).

Each service is asked once for all singles by the artist, by artist ID. A link is
stored only when exactly one single has the same title as the song. A link that is
already in the file is never changed. Amazon Music has no public catalogue API, so
that link is entered by hand.

    python3 scripts/streaming_links.py [--dry-run]
"""
import base64, json, os, re, sys, unicodedata
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

MUSIC_DIR = Path(__file__).parent.parent / "_music"
APPLE_ARTIST = 1800973059
SPOTIFY_ARTIST_ID = "5EudoaqqEbDpOqusPcWCJN"


def get_json(url, data=None, headers=None):
    with urlopen(Request(url, data=data, headers=headers or {}), timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def title_key(title):
    """'Can’t Feel' and "Can't feel" are equal; 'Be Still (RMX)' and 'Be Still' are not."""
    t = re.sub(r"['’‘]", "", unicodedata.normalize("NFKC", title).casefold())
    return " ".join(re.sub(r"[^\w]", " ", t).split())


def unique(pairs):
    """{title key: url}, without titles that more than one release has."""
    found = {}
    for title, url in pairs:
        found.setdefault(title_key(title), set()).add(url)
    return {k: next(iter(v)) for k, v in found.items() if len(v) == 1}


def apple_links():
    q = urlencode({"id": APPLE_ARTIST, "entity": "album", "limit": 200, "country": "us"})
    rows = get_json(f"https://itunes.apple.com/lookup?{q}")["results"]
    if len(rows) >= 200:
        print("::warning::apple_music: the 200-result limit is reached; some singles may be missing")
    return unique((re.sub(r" - Single$", "", a["collectionName"]), a["collectionViewUrl"].split("?")[0])
                  for a in rows if a.get("wrapperType") == "collection"
                  and a.get("artistId") == APPLE_ARTIST and a.get("trackCount") == 1)


def spotify_links():
    cid, secret = (os.environ.get(k, "").strip() for k in ("SPOTIFY_CLIENT_ID", "SPOTIFY_CLIENT_SECRET"))
    if not (cid and secret):
        raise RuntimeError("SPOTIFY_CLIENT_ID or SPOTIFY_CLIENT_SECRET is not set")
    basic = base64.b64encode(f"{cid}:{secret}".encode()).decode()
    token = get_json("https://accounts.spotify.com/api/token", b"grant_type=client_credentials",
                     {"Authorization": f"Basic {basic}"})["access_token"]
    q = urlencode({"include_groups": "single", "market": "US", "limit": 10})
    url, albums = f"https://api.spotify.com/v1/artists/{SPOTIFY_ARTIST_ID}/albums?{q}", []
    while url and len(albums) < 1000:
        page = get_json(url, headers={"Authorization": f"Bearer {token}"})
        albums, url = albums + page["items"], page.get("next")
    return unique((a["name"], a["external_urls"]["spotify"]) for a in albums if a["total_tracks"] == 1)


def set_link(text, field, url):
    """Write `field: "url"` in the front matter if the field is empty or absent."""
    parts = re.match(r"(---[ \t]*\n)(.*?\n)(---[ \t]*(?:\n.*)?)\Z", text, re.S)
    if not parts:  # no front matter
        return text
    head, front, body = parts.groups()
    line = f'{field}: "{url}"'
    current = re.search(rf"^{field}:[ \t]*(.*)$", front, re.M)
    if not current:
        front += line + "\n"
    elif current.group(1).strip() in ("", '""', "''"):
        front = front[:current.start()] + line + front[current.end():]
    return head + front + body


def fill_links(dry_run=False):
    """Returns (names of changed files, warnings)."""
    sources, warnings, changed = {}, [], []
    for field, load in (("spotify", spotify_links), ("apple_music", apple_links)):
        try:
            sources[field] = load()
            if not sources[field]:
                warnings.append(f"{field}: the service returned no singles")
        except Exception as e:
            warnings.append(f"{field}: lookup failed: {e}")
    for path in sorted(MUSIC_DIR.glob("[!_]*.md")):
        text = new = path.read_text(encoding="utf-8")
        title = re.search(r'^title:\s*"?(.*?)"?\s*$', text, re.M)
        video = re.search(r'^youtube:.*?(?:youtu\.be/|v=)([\w-]{11})', text, re.M)
        if video:
            new = set_link(new, "youtube_music", f"https://music.youtube.com/watch?v={video.group(1)}")
        for field, links in sources.items():
            if title and title_key(title.group(1)) in links:
                new = set_link(new, field, links[title_key(title.group(1))])
        if new != text:
            changed.append(path.name)
            if not dry_run:
                path.write_text(new, encoding="utf-8")
    return changed, warnings


if __name__ == "__main__":
    files, problems = fill_links("--dry-run" in sys.argv)
    print(f"{len(files)} files:", *files)
    print(*(f"::warning::{p}" for p in problems), sep="\n")
