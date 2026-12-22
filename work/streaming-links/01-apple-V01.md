---
task: streaming-links
chunk: "01 apple"
version: V01
description: Test of the keyless iTunes Search and Lookup APIs as the source of Apple Music links
status: done
created: 2026-12-22 11:40:15 PST
started: 2026-12-22 11:40:15 PST
finished: 2026-12-22 11:42:39 PST
produced_by: workflow subagent; model claude-opus-5-6; session 4247f0bd-bb49-4b6f-ba20-7695c44bdff4; run ID, agent ID and label not visible to the agent; tools Bash (curl, python3)
inputs:
  - 76 song files; path and sha256 of each in 01-apple-V01-map.json, meta.inputs
  - scripts/check_new_music.py sha256 e6cfa2f8532a3e560ef4d1e7ec792aadb1d1345786a883badab7eb65d8e1f607
  - commit c7be473 at start, b677321 at end (another task committed; _music and check_new_music.py have no committed change between them)
method: |
  Look up the 3 stored Apple album ids to get the artist; get all songs and albums by artist id; match by title;
  compare durations with YouTube pages for songs with large date gaps; open sample links. 26 GET requests in total
  (itunes.apple.com 8, Apple documentation 2, music.apple.com 4, youtube.com 12).
  Prompt (task part): Test one source of streaming links. SOURCE Apple Music, keyless iTunes Search and Lookup APIs. Find the
  artist id from existing links, get the complete track list, match it to all song files, report matches, ambiguous cases,
  rate limits and terms, and the exact link form; save the mapping. The full prompt is in the agent transcript.
verification: checked by the same agent only (stored links, durations, sample pages); no independent check
limits: see "Not checked"; full prompt text and transcript copy are not included here
supersedes: none
---
# VERDICT UP FRONT
The iTunes Lookup API returns the JNSKM catalog (artist id 1800973059) without a key: 76 tracks. 53 of 76 song files match exactly one track by title; 23 have no same-title track; 0 have more than one candidate. No credentials are needed. Tested from this computer, not from GitHub Actions.

Wrong-match risk: Low with exact title equality inside artist id 1800973059. All 3 stored Apple links equal the proposed links. For 10 matched songs the Apple and YouTube durations differ by at most 3 seconds. Substring or fuzzy matching is unsafe: "You See Me" is a separate track from "Still You See Me", and "My Shepherd" exists on Apple while "My Shepherd [RMX KO 20250414]" does not. Release date cannot be a rule: it differs from the site date in 24 of 53 matches, by -14 to +62 days.

Recommended call: GET https://itunes.apple.com/lookup?id=1800973059&entity=song&limit=200&country=us once per run, plus the same URL with entity=album. Accept a track only if artistId == 1800973059, trackCount == 1, and its title equals the song title after NFKC, casefold, apostrophe removal and replacement of other punctuation by spaces, with exactly one candidate. Join on collectionId and store collectionViewUrl from the ALBUM response without the query string: https://music.apple.com/us/album/<name>-single/<collectionId>. Otherwise store nothing. If resultCount reaches 200, report possible truncation.

# Evidence
Lookup of the 3 stored album ids returned artist JNSKM, id 1800973059. US and KR lookups returned the same 76 track ids. Searches "JNSKM never let go" and "JNSKM the word made flesh" returned no JNSKM track. 3 proposed or equivalent links opened with HTTP 200 and the right title. Apple states a limit of approximately 20 calls per minute, subject to change (https://performance-partners.apple.com/search-api). Records: /Users/jnskm/Documents/Code/jnskm.github.io/work/streaming-links/01-apple-V01.md and /Users/jnskm/Documents/Code/jnskm.github.io/work/streaming-links/01-apple-V01-map.json

- Link form: the song response gives `/album/done/1811311798`; the album response and Apple's canonical tag give `/album/done-single/1811311798`. The second form equals all 3 stored links.
- https://itunes.apple.com/search?term=JNSKM&media=music&entity=song&attribute=artistTerm&limit=200&country=us returned 199 tracks, 76 by JNSKM; the others are by other artists such as Jns. Lookup by id avoids those.
- Terms (same Apple page, and https://developer.apple.com/library/archive/documentation/AudioVideo/Conceptual/iTuneSearchAPI/index.html): previews and album art may be used only to promote the store content, near a store badge. The proposal stores links only.
- YouTube returned a bot-check page for 2 of 12 watch pages (closer, persist). No retry was made.

# Song files with no same-title track (23)
- Beyond (beyond)
- Blessed (blessed)
- Can't Feel (cant-feel)
- Center (center)
- Choice (choice)
- Dance (dance)
- First Love (first-love)
- Golden (golden)
- Guide Me (guide-me)
- He Will Provide (he-will-provide)
- Joy (joy)
- My Shepherd [RMX KO 20250414] (my-shepherd-rmx-ko-20250414)
- Never Alone (never-alone)
- Never Let Go (never-let-go)
- Peace (peace)
- Rest (rest)
- Rise (rise)
- Surrender (surrender)
- Take Me (take-me)
- The Word Made Flesh (the-word-made-flesh)
- Two Fish (two-fish)
- You Stayed (you-stayed)
- Yours (yours)

# Apple tracks with no song file of the same title (23)
- God's Got Me, 2025-05-08, https://music.apple.com/us/album/gods-got-me-single/1813474745
- Unlovable, 2026-05-17, https://music.apple.com/us/album/unlovable-single/6770671911
- Life Will Change, 2026-03-16, https://music.apple.com/us/album/life-will-change-single/1885764920
- Set Free, 2026-04-05, https://music.apple.com/us/album/set-free-single/1891247265
- Literally Serious, 2025-04-09, https://music.apple.com/us/album/literally-serious-single/1807662926
- Look To Jesus, 2025-05-06, https://music.apple.com/us/album/look-to-jesus-single/1813030249
- Not My Will, 2026-06-12, https://music.apple.com/us/album/not-my-will-single/6779968132
- All I Got, 2025-05-02, https://music.apple.com/us/album/all-i-got-single/1812246640
- Keep Going, 2026-04-06, https://music.apple.com/us/album/keep-going-single/1891875040
- Everything To Me, 2026-04-02, https://music.apple.com/us/album/everything-to-me-single/1890710609
- Walk Humbly, 2026-08-10, https://music.apple.com/us/album/walk-humbly-single/6800320791
- Need Time Alone, 2025-04-26, https://music.apple.com/us/album/need-time-alone-single/1810802650
- Show Up, 2025-05-09, https://music.apple.com/us/album/show-up-single/1813646358
- In His Love, 2026-02-25, https://music.apple.com/us/album/in-his-love-single/1880983390
- Lean, 2025-05-02, https://music.apple.com/us/album/lean-single/1812240965
- You See Me, 2026-08-30, https://music.apple.com/us/album/you-see-me-single/6806892453
- Exactly As You Are, 2026-02-16, https://music.apple.com/us/album/exactly-as-you-are-single/1878722313
- Love Is Not Easy, 2026-03-18, https://music.apple.com/us/album/love-is-not-easy-single/1886396437
- Real Love, 2026-03-08, https://music.apple.com/us/album/real-love-single/1883539672
- New Perspective, 2026-04-26, https://music.apple.com/us/album/new-perspective-single/1895571015
- Either Way, 2026-04-25, https://music.apple.com/us/album/either-way-single/1895861589
- Check The Heart, 2025-04-25, https://music.apple.com/us/album/check-the-heart-single/1810812621
- God With Us, 2025-05-05, https://music.apple.com/us/album/god-with-us-single/1812793967

# Not checked
- Requests from a GitHub Actions runner; all requests came from this computer
- Whether the 23 unmatched songs were ever released through DistroKid or are on Apple under another title or artist; only 2 were searched by title, and the search for a third (My Shepherd RMX KO) returned only My Shepherd
- Durations for 43 of the 53 matches; YouTube returned a bot-check page for closer and persist, and I made no retry
- HTTP status of the other 50 proposed links
- Delay between a release and its appearance in the API (responses carry cache-control max-age=86400)
- Audio was not compared
