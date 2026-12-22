---
task: streaming-links
chunk: "04 verify-sources"
version: V01
description: Independent attempt to refute the source claims in records 01, 02 and 03
status: done
created: 2026-12-22 11:43:31 PST
started: 2026-12-22 11:43:31 PST
finished: 2026-12-22 11:46:54 PST
produced_by: workflow subagent; model claude-opus-5-6; session 4247f0bd-bb49-4b6f-ba20-7695c44bdff4; run and agent id not visible to the agent; tools Bash (python3, curl)
inputs:
  - 01-apple-V01.md sha256 a3a3f71571d3f19a5a86910cb9eb175a1f03931153445bcaaa5990cf66be8410 (uncommitted)
  - 01-apple-V01-map.json sha256 dc76e28fa4777b02b00c5959e6594e0923b86ca69fbde168e89c8aa920842c7d (uncommitted)
  - 02-spotify-V01.md sha256 255f4fbb964bfc4aa139d1df7d02e08e29c0d833171c614846e1a0cd08e1742b (uncommitted; read as the summary in the prompt, not in full)
  - 03-amazon-and-aggregators-V01.md sha256 79ebb4bf42ae6ffd098bc786a2e8dec44e212ed2ee39eccf3f46e16853a8691b (uncommitted)
  - scripts/streaming_links.py sha256 528a10e69a3e283ca0728f8362e5c05b3c512a2b783f1004296e57ed3a655a45 commit 46e36fc
  - _music/*.md, 76 songs, read at commit fe28932 or later and before e97d52e
method: Own matcher written from the stated rule, new sample songs, control requests with invalid ids, comparison with the committed links. About 50 GET requests. The full prompt is in the agent transcript and the workflow script, not copied here.
verification: not verified by another party
limits: see Not checked. The record was not updated after each check; it was written once at the end, which departs from the brief. No transcript copy.
supersedes: none
---
# VERDICT UP FRONT
No claim that the daily job relies on was refuted. Apple Music and YouTube Music can run unattended without credentials. Spotify can run once the owner restores credentials (untested). Amazon Music stays manual.

The brief is out of date: while I worked, another task committed scripts/streaming_links.py (5f57773, 46e36fc) and 96 links (e97d52e), and check_new_music.py no longer uses Odesli. The committed code follows this design. Its 53 Apple links equal my 53 derived links. Remaining gaps in it: no duration comparison, so a later different recording with the same title would be accepted; no truncation warning at 200 results (76 now); a failed lookup gives a warning and does not fail the job.

# Claims
| Claim | True? | Affects design? | Evidence |
|---|---|---|---|
| Apple lookup works without credentials | true | yes | HTTP 200 for song and album lookups: 76 tracks, 76 albums, all artistId 1800973059 / JNSKM. Tested from this computer only, not from GitHub Actions. |
| Apple artist match is correct | true | yes | The 3 Apple links stored before today equal the links derived by artist id. |
| Exact-title matching gives no wrong song | not refuted; not proven for all 53 | yes | My matcher gives the same 53 links as record 01. Titles are unique on the site and in the catalog. Three songs not timed before (Steadiness, Christ in Me, Forever) differ from YouTube by 1 to 2 s; with record 01's 10, 13 of 53 have durations compared. Rest, Joy and Peace correctly get no match, although Apple has Rest in Me and Perfect Peace. No audio was compared. |
| Apple link form opens the right page | true | yes | 5 of 5 new samples returned 200, the right title, artist JNSKM and an equal canonical URL; an invalid id returned 404. |
| Deezer and UPC lookup add Apple matches | UPC lookup works; it adds no matches | no: leave Deezer out | Deezer and Apple hold the same 76 titles. For 7 further UPCs the expected album was returned. UPC 199344330161 (Be Still) also returns Be Still (RMX20250501), so UPC alone is not a safe key. |
| YouTube Music link can be formed from the YouTube id | true | yes | 6 of 6 new songs returned og:title with the song name. All 28 real watch links stored before today had the same id as the youtube field. Playback was not tested. |
| Spotify needs working credentials | true | yes | Artist albums without a token: 401. Spotify's raw documentation pages say the app owner needs Premium. Personal tier is for a 'personal, non-commercial project'. |
| Spotify artist id 5EudoaqqEbDpOqusPcWCJN is JNSKM | true | yes | oEmbed for the artist URL returns title JNSKM. No authenticated call was made; the Spotify matching is untested. |
| Amazon Music has no usable unattended source | not refuted | yes | The stored album page returns the same 11,474-byte shell record 03 got for a nonexistent id. The 'closed beta' text was not in the raw HTML of the cited page, so I could not confirm that quote. |
| Odesli public API is closed | true | yes | HTTP 401 PUBLIC_API_ACCESS_DEPRECATED. |

# Design per platform
- apple_music: One album lookup by artist id per run; exact title, exactly one single; never overwrite; check every song page on every run, with no 14-day limit (7 of 53 matches were released 16 to 62 days after the site date). Owner, once: Nothing. For the 23 unmatched songs, check in DistroKid whether they were released, or under another title.
- youtube_music: Form https://music.youtube.com/watch?v=<YouTube id> with no lookup. Owner, once: Nothing. Add a youtube link to come-and-rest.md, the only song without one.
- spotify: Client-credentials token, then all singles by artist id with the same title rule; write nothing if the token fails. Owner, once: Confirm Premium on the account that owns the app and that the site fits the Personal tier; copy a Client ID and secret from the same app into the GitHub secrets SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET; run the workflow by hand and check for a Spotify warning.
- amazon_music: No automatic link. Leave empty and keep links entered by hand. Owner, once: No one-time step enables it. Links are entered by hand per song.

# URLs
- https://itunes.apple.com/lookup?id=1800973059&limit=200&country=us&entity=song (and entity=album)
- https://api.deezer.com/artist/307890001/albums?limit=200
- https://itunes.apple.com/lookup?country=US&upc=199344330161
- https://api.spotify.com/v1/artists/5EudoaqqEbDpOqusPcWCJN/albums
- https://open.spotify.com/oembed?url=https://open.spotify.com/artist/5EudoaqqEbDpOqusPcWCJN
- https://developer.spotify.com/documentation/web-api/concepts/access-tiers
- https://developer.amazon.com/docs/music/API_web_overview.html

# Not checked
- GitHub Actions requests: none were made
- Durations for 40 of 53 Apple matches: YouTube returned a bot check for right-now and he-knows-your-name, and I stopped
- Any authenticated Spotify call
- YouTube Music playback
- Why 23 songs are not in the Apple and Deezer catalogs
- Audio identity of any match
- I did not run scripts/streaming_links.py; I read it and compared its committed Apple links
