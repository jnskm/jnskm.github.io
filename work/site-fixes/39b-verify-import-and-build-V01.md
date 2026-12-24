---
task: site-fixes
chunk: 39b verify-import-and-build
version: V01
description: Verification of the import job change (site-fixes 37), the 22 pages (38) in the daily job, the build, and the disabled setup script (35)
status: done
created: 2026-12-24 09:51:40 PST
started: 2026-12-24 09:51:40 PST
finished: 2026-12-24 09:53:32 PST
produced_by: {how: workflow agent (verifier), model: claude-opus-5-6, tools: [Bash]}
inputs:
  - {commit: 972d91a, files: "_music/*.md (99 pages), layouts, music.md"}
  - {file: scripts/check_new_music.py, sha256: 2f8ef1bdff778b3d4e3f2362791a8ffffea721e16c063e26df8005ce49df99a2}
  - {file: scripts/streaming_links.py, sha256: 97958005deda7f75e239d2362b5f43ee1007d7c5c36acf6698f7df3d5946f910}
  - {file: work/site-fixes/test_import_job.py, sha256: 5051e2b865ca86c1a6991238d8a261d61afaba0b50097324d1f5faf3146aad39}
  - {file: work/site-fixes/check_site.py, sha256: 632ae2276e3794ecd9dafe8f8e19f55232b1b514b86b11fe1e1d5e48f9a01eb5}
  - {file: work/site-fixes/build.sh, sha256: 3f3dfbf7ddf7f68dab370149c5043f49e44d4d7a9e93a18612c2acf9caf5ddf8}
  - {file: .music-tracker.json, sha256: f1d3b48b0374c0900bbae6290fe9dfed60cb3b77e05978eef2e4b93a63dd7362}
  - {file: /Users/jnskm/Documents/Code/jnskm.com/scripts/setup_local_compression.sh, sha256: e8d6e25f3da392ec33c9280e2ea5b72145eafeaf8380cdae7eed99c4b33639ea}
method: Ran the committed tests, a scenario script on a scratch copy of the real pages, a production build with check_site.py, and the setup script in two scratch folders. Scenario script /private/tmp/claude-501/s/398902232225/scratchpad/39b-verify-import-and-build/scen.py (scratch, not kept).
verification: Results are from runs in this chunk unless a finding says "from reading". Not checked by a second agent.
limits: See "Not checked".
supersedes: none
---

## VERDICT UP FRONT

No blocking defect. All 4 checks ran. The 22 pages take a new video correctly in 110 of 110 title cases, the build has 150 pages and 0 problems, and the old setup script stops before writing. Five findings are true; none changes the current pages. The two that can put a wrong or duplicate video on the site (findings 1 and 2) need a particular playlist state.

## Results

1. `test_import_job.py`: 24 PASS, failures 0, exit 0.
2. Import on the 99 real pages:
   - `youtube` is set on 76 pages, empty on 22, absent on 1 (`come-and-rest.md`). No CRLF, no duplicate title keys.
   - No new video: 0 files changed, 0 tracked.
   - 22 songs x 5 title formats (prefix and suffix, curly apostrophe, upper case, lower case with en dash, extra spaces): 110 of 110 correct. Each run changed one page, kept the body bytes and other front matter values, tracked one ID; a second run changed nothing. Titles without an apostrophe are unchanged by the curly format.
   - Two new videos with the same title: the longer one is attached, no second page.
   - Tracked ID, or ID already on another page: no change.
   - Absent `youtube` field: both links added, valid front matter.
   - The two tracked IDs without a page are videos of More Than Sparrows and Christ in Me, which have pages; not of the 22 songs.
3. Build: exit 0, 150 pages, 1608 internal links, 0 problems. No `href=""`, `src=""` or template text. The three pages viewed (gods-got-me, lean, literally-serious) show only Apple Music and Spotify. `music.md` does not read the field. `edit_server.py` and `build_song_library.py` functions: 0 problems on the 22 pages.
4. Setup script: exit 1 on line 3, before any write. `.env` unchanged in one test folder; an empty folder stayed empty. Without the two added lines the sha256 equals the original in chunk 35.

## Findings

### 1. Two new videos whose titles differ only in apostrophe or letter case are both imported; the first one in the playlist, even a Short, goes on the song page

- True defect: yes
- Evidence: check_new_music.py filter_duplicates_keep_longest groups by clean_title (exact text); add_video_to_existing_page matches by title_key. Run with "God's Got Me" (50 s) then "God’s Got Me" (240 s): the 50 s video is on gods-got-me.md, the 240 s video makes gods-got-me-1.md, both IDs tracked. Same result for "LEAN" / "Lean". With identical titles in one run the 240 s video is kept and no second page is made. If the 50 s video is imported on one day and the 240 s video with the same title is added later, the second run makes lean-1.md and lean.md keeps the 50 s video.
- Effect: Duplicate song page and the short video on the main page, only if the playlist holds such a pair. The live playlist was not read.
- Fix: Group by title_key(clean_title(title)) or video_id. Tested in a scratch copy: both pairs then give one changed page with the 240 s video, and the 110 title cases still pass. Add a regression test. The fix does not cover the case of a Short imported on an earlier day. The committed test suite was not run against this change.

### 2. A video of a different song with the same title is attached to the existing page

- True defect: yes
- Evidence: Run with "Christian Songs - You See Me (inspired by Psalm 139:1-2)": the video goes on you-see-me.md, whose verse is Isaiah 43:1. The verse in the title is removed before matching and is not compared. Chunk 38 records a second local song "You See Me" (Psalm 139:1-2, Breakthru Me&You). With "Breakthru Me&You - " in the title, the video gets its own page.
- Effect: Wrong video on one song page if that second song is published without the collaborator name in the title. No such video was confirmed to exist.
- Fix: When the video title has an "inspired by" reference and the page has a different one, do not attach; or print a ::warning:: with the page name for each attached video.

### 3. The Bible verse in the description is not used when a video is added to an existing page

- True defect: yes
- Evidence: Run with title "Literally Serious" and a description with "## Bible Verse / John 3:16": literally-serious.md gets the links, but still has "(Add Bible verse here)". add_video_to_existing_page changes only the youtube field.
- Effect: No text is lost and the public build leaves the empty section out. Among the 22, only Literally Serious has a placeholder verse, so it needs manual entry.
- Fix: Optional: replace the placeholder with the extracted verse, or enter it by hand.

### 4. The playlist page does not show a video added later to a song that had none at the last library build

- True defect: yes
- Evidence: _layouts/playlist.html finds the song page only through song.streaming.youtube. "come-and-rest" is the one playlist song without that value in _data/songs_lite.json, and its page has no youtube field. From reading the template, not from a build with a video added.
- Effect: After an import, the song page shows YouTube and the playlist does not, until the library data is rebuilt. None of the 22 is in songs_lite.json, so they are not affected now. The layout is older than commits 37 and 38.
- Fix: Look up the song page by slug instead of by YouTube link, or rebuild the library data after such an import.

### 5. CRLF line endings become LF when a video is added

- True defect: yes
- Evidence: lean.md converted to CRLF in the scratch copy: 29 CRLF before, 0 after; front matter and link correct. read_text/write_text convert line endings.
- Effect: None now: 0 of 99 pages have CRLF. A CRLF page would show every line as changed in the commit; no text is lost.
- Fix: None needed, or open files with newline=''.

### 6. Titles with text outside the known prefix and suffix get a separate page

- True defect: no
- Evidence: "Lean | JNSKM", "Lean (inspired by Proverbs 3:5) - Official Video" and "... [Lyric Video]" each create a new page next to lean.md. "Lean (RMX)" does too, which is right for a remix.
- Effect: A second page for the song if such a title is used. The matching rule is exact by design; the two playlist titles read (oEmbed) use the known format.
- Fix: None needed while titles keep the format "Christian Songs - X (inspired by ...)".

## Not checked

- Live playlist: not read (no API key used), so whether it holds title pairs that differ by case or apostrophe, or a video for one of the 22 songs, is unknown.
- The workflow on GitHub Actions (Python 3.11, git add/commit/push) was not run; the job was run locally with network functions replaced.
- build_song_library.py main() was not run; its page reader was run on the 22 pages.
- edit_server.py was not started; its read and write functions were run on the 22 pages in memory.
- The duplicate-title fix was not run against work/site-fixes/test_import_job.py.
- Content of the 22 pages (verses, dates, covers, links) is outside this chunk (39a).
- The agent transcript was not copied: the brief allows only two record files.
