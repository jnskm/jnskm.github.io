---
task: streaming-links
chunk: "03 amazon-and-aggregators"
version: V01
description: Test Amazon Music, YouTube Music, Deezer, MusicBrainz, HyperFollow and Odesli as link sources
status: done
created: 2026-12-22 11:40:18 PST
started: 2026-12-22 11:40:18 PST
finished: 2026-12-22 11:43:10 PST
produced_by: "workflow agent; model claude-opus-5-6; session 4247f0bd-bb49-4b6f-ba20-7695c44bdff4; run and agent id not visible to the agent; tools Bash, WebSearch, WebFetch"
inputs:
  - "scripts/check_new_music.py sha256 e6cfa2f8532a3e560ef4d1e7ec792aadb1d1345786a883badab7eb65d8e1f607 commit c7be4735b0ba4e736fc1b3225542e6a9a4e85c60"
  - "_music/ git tree 248b6fd39a5b9070f70d4fe0e92b35cd98c7d44e commit c7be4735b0ba4e736fc1b3225542e6a9a4e85c60"
method: "Listed songs, took the artist name from stored links, sent public GET requests, compared normalized titles. Prompt: the workflow's SOURCE brief for amazon-and-aggregators; full text is in the workflow script, not copied here."
verification: "3 Apple ids from UPC lookup equal ids already stored on the site; invalid-id controls for YouTube Music and Amazon. No independent review."
limits: "See Not checked"
supersedes: none
---
# VERDICT UP FRONT
YouTube Music: usable without a lookup or key; form https://music.youtube.com/watch?v=<YouTube id>. Amazon Music: no source usable by an individual was found (Web API is closed beta); leave the link out. Odesli: public API returns 401; a search summary of its docs says no new keys, allowlisting by form only. Additional result: keyless Deezer album list gives a UPC, and keyless iTunes lookup by UPC gave the correct Apple Music album for 5 of 5 songs tested. MusicBrainz has no artist JNSKM.

Amazon options: a search link cannot be checked by GET and does not identify a song; an artist link needs an id that was not found. Leaving it out avoids an unverified link.

## Recommended call
1) youtube_music = https://music.youtube.com/watch?v=<id from youtube field>; optional check: GET it and require an og:title meta tag (HTTP status is 200 even for an invalid id). 2) GET https://api.deezer.com/artist/307890001/albums?limit=200; accept only one album whose title equals the song title after NFKC, lowercase, removal of a trailing ' - Single' and of non-alphanumerics; keep version text such as RMX or KO. 3) GET https://api.deezer.com/album/<id> for upc. 4) GET https://itunes.apple.com/lookup?upc=<upc>&country=US; accept only one result with artistId 1800973059 and the same normalized title; use its collectionViewUrl. 5) amazon_music: leave empty; keep links entered by hand.

## Wrong-match risk
Deezer/iTunes: low when limited to Deezer artist 307890001 and Apple artistId 1800973059 with exact normalized title. One UPC (199333023104) returned two Apple albums, 'Be Still (RMX20250501)' and 'Be Still', so the title must be checked after the UPC lookup too. Some matched release dates differ from the site date by about 7 weeks (Done, Eternal, Follow Me, Light); whether these are the same recordings was not checked. YouTube Music: same video id, so no wrong-song risk; the link opens the YouTube video, not the distributed audio release.

## Evidence
- 77 `_music/*.md` files (`ls | wc -l`).
- Odesli `api.song.link/v1-alpha.1/links`: HTTP 401 `PUBLIC_API_ACCESS_DEPRECATED`.
- Two guessed name queries were sent before the artist name was established: Deezer with the git user name, MusicBrainz with the repo account name. Not used as evidence about this artist.
- Artist name JNSKM: iTunes lookup of the 3 stored Apple albums (artistId 1800973059) and og tags of 2 stored Spotify albums (artist 5EudoaqqEbDpOqusPcWCJN).
- MusicBrainz artist search `jnskm`: count 0.
- Amazon Web API: closed beta, approved developers only (developer.amazon.com/docs/music/API_web_overview.html, via search).
- music.youtube.com/watch?v= for `rest` and `99-and-one`: HTTP 200, og:title equals the YouTube title.
- Deezer artist search `JNSKM`: one exact name, id 307890001, 76 albums.
- music.youtube.com control: invalid id AAAAAAAAAAA also returns 200, but has no og:title. HTTP status is not a test; og:title is.
- Amazon album page: a nonexistent album id returns the same 200 shell (11474 bytes); no title or artist in HTML. Validity cannot be checked by GET.
- HyperFollow: /jnskm/persist and /jnskm/a-place-for-me 200 with og:title "<song> by JNSKM"; /jnskm and /jnskm/rest 403 "Just a moment..." (bot challenge). Requests to distrokid.com stopped there.
- 76 song files (77 _music/*.md less _template.md). Deezer: 76 singles by JNSKM, 53 songs matched by exact normalized title, 23 not matched, none with multiple matches. UPC to Apple: 5/5 returned the right title and artist; 3 of the 5 equal the Apple ids already stored on the site. YouTube Music: 19/19 sampled songs returned og:title with the song name; invalid-id control returned none. Amazon album pages return the same 200 shell for a nonexistent id. HyperFollow: persist and a-place-for-me 200 with the right title; artist root and /rest returned a 403 bot challenge, so requests stopped. Artist name JNSKM from 3 stored Apple and 2 stored Spotify albums. About 57 direct requests.
- UPC results: 99 and One 700364008680 -> 6823836133; A Place For Me 199519040741 -> 1821578312; Be Still (RMX20250501) 199333023104 -> 1812112936 and 1801049114 (Be Still); Persist 199342957148 -> 1802387783; Thank You, Jesus 199942530963 -> 1861694052.
- Odesli key and retirement statements (31 July 2026) come from a search summary of https://linktree.notion.site/API-d0ebe08a5e304a55928405eb682f6741
- HyperFollow updates its links on release day, per a search summary of https://support.distrokid.com/hc/en-us/articles/360013647913-What-Is-HyperFollow ; no API was found.

## Not checked
- YouTube Music playback in a browser; only server HTML was read, for 19 of 75 songs with a youtube field (come-and-rest.md has none)
- UPC to Apple for the other 48 Deezer matches
- Why 23 songs have no Deezer match (including Rest and Joy)
- Whether 'My Shepherd [RMX KO 20250414]' is released under another title
- Audio identity of any match
- Whether HyperFollow pages contain an Amazon link: no direct service URL matched in the two pages read, and they were not examined further
- Whether an Amazon search link renders results in a browser; an artist-page id was not found
- Odesli's own notice text: the Notion page did not render to the fetcher
- Deezer and Apple terms of use for this purpose
- Runs from a GitHub Actions address
