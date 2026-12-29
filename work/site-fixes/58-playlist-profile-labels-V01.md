---
task: site-fixes
chunk: 58 playlist-profile-labels
version: V01
description: The Suno profile names "Mareon" and "KA Choir" no longer appear on the playlist pages.
status: done
created: 2026-12-29 07:46
started: 2026-12-29 07:46
finished: 2026-12-29 07:46
produced_by: {session: 4a10dd66-1763-45b2-b927-be77278bb3c2, model: claude-opus-5-6, how: inline, tools: [Bash]}
inputs:
  - _layouts/playlist.html at 5fbc188, sha256 a46f44fe1f5b8608befdb9ff891cbac8933ce21a0ae535cebd306812a6bf1ada
  - _data/songs_lite.json at 5fbc188, sha256 16a4698159d8e64c3076fb4bf50aded27be342c71cc36843419cee4af1e7887a
method: |
  Deleted the line of _layouts/playlist.html that printed song.collaboration. The user asked for the removal of "Mareon" and
  answered on 2026-12-29 that "KA Choir" is to be removed too. The "Remix" and "Korean" labels stay in the template.
verification: |
  Own checks only. build.sh was run before and after the edit and the two builds were compared. Ten labels were removed:
  Mareon 6 (afraid, drawing-near, grateful, grieving, waiting, weary) and KA Choir 4 (grateful, grieving, stumbled, waiting).
  No other page text changed. No built file contains Mareon, KA Choir or Breakthru. Korean (2) and Remix (3) labels remain.
  check_site.py: 149 pages, 1597 internal links, no problems.
limits: The pages were not viewed in a browser.
supersedes: none
---
The names remain in the `collaboration` field of _data/songs_lite.json, data/library/songs.json and data/library/library.json and in
scripts/build_song_library.py, which reads them from the recording file names. No page of the site prints that field.
