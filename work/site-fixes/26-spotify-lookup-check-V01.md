---
task: site-fixes
chunk: 26 spotify-lookup-check
version: V01
description: Check of the 35 Spotify links that the next import run will add, against the public Spotify discography
status: done
created: 2026-12-24T07:42:29-0800
started: 2026-12-24T07:39:56-0800
finished: 2026-12-24T07:42:29-0800
produced_by: {session: 44bd8422-5731-4d28-b585-b02ba0981077, model: claude-opus-5-6, mode: inline, tools: [Bash, claude-in-chrome]}
inputs:
  - {file: scripts/streaming_links.py, sha256: 97958005deda7f75e239d2362b5f43ee1007d7c5c36acf6698f7df3d5946f910, commit: 1ef5cec}
  - {file: work/site-fixes/26-spotify-public-singles-V01.txt, sha256: ac804366ca07b4221ede087dd4db709360b060145ea185870d224161f1784f2d, source: "https://open.spotify.com/artist/5EudoaqqEbDpOqusPcWCJN/discography/single, read 2026-12-24"}
  - {run: "GitHub Actions 51434433533, manual, 2026-12-23T20:46:55Z, commit 46d84d0, test_spotify=true"}
method: Read the log of the run; scrolled the public discography page and saved each release id and title; ran check_spotify_links.py, which uses title_key and unique from streaming_links.py.
verification: The 35 file names from the public list equal the 35 file names in the run log. All 19 Spotify links already in _music equal the public list. Not reviewed by a second agent.
limits: The run log contains file names only, so the URLs it found were not read. The committed links are to be checked after the scheduled run. No track was played.
supersedes: none
---

# Spotify lookup check

- The Spotify secrets in GitHub were replaced on 2026-12-23 at 12:43 and 12:46 PST. The test run at 12:46 PST had no
  Spotify error and saved nothing. The earlier runs failed with HTTP 400.
- The next scheduled run is expected to add 35 Spotify links and commit them to `main`. Recent runs started
  between 14:54 and 18:44 UTC. Afterwards run `git pull` and `python3 work/site-fixes/check_spotify_links.py`:
  the expected result is 54 equal, 0 different, 23 without a public release.
- 23 songs have no single on Spotify. Apple Music (77 rows, 76 releases, all with one track) also has none of them.
- 22 releases are on Spotify and have no song page. The script prints their titles.
