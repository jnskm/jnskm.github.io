---
task: site-review
chunk: "08 verify-authoring-scripts"
version: V01
description: Independent check of findings A1-A8 from chunk 04
status: done
created: 2026-12-22 11:31:52 PST
started: 2026-12-22 11:31:52 PST
finished: 2026-12-22 11:34:40 PST
produced_by: workflow agent (verifier), model claude-opus-5-6, tools Bash; session, run and agent IDs not available to the agent
inputs:
  - file: data/library/songs.json
    sha256: 654b302cd4e4034c8616f75c787ee423b34e8479cb936a89f324eccac8b665cb
    commit: c39e918
  - file: _data/songs_lite.json
    sha256: f2cf08c0b3e464866ce3304fc103bba3df1ad78f8379fdd204c32fdc382e4613
    commit: c39e918
  - file: scripts/build_song_library.py
    sha256: 4bd46e7f2b36b58f13e086c93ee5a25d39ba073d30fcdd0a2e31af6c81b2a867
    commit: c39e918
  - file: scripts/migrate_to_github_io.sh
    sha256: 86f9560f956411d8a0c12fdb1769b797391c2963cdc58d53ba73b139bc40d3ba
    commit: 7393a0f
  - file: scripts/migrate_to_github_io_simple.sh
    sha256: 61f24eca1c0812ba2f733c07177dd7b580b67c3cf384e7ef2135706981528778
    commit: 7393a0f
  - file: scripts/split_lesson_titles.py
    sha256: 846b0a539197149368946b3be6f2c284b4610f3dac40fefc1c093570e3f74a74
    commit: c39e918
  - file: scripts/compress_images.rb
    sha256: 06409f17fb3f8836782a1c0e29c2565289531ec926088f10c4a290aeafd888be
    commit: 7393a0f
  - file: scripts/watch_images.rb
    sha256: 5c30cd216dd763ddac3502c1b45ae5e7d65a7d328f7cd79a24a18ad641ba3ce5
    commit: 7393a0f
  - file: scripts/compress_images.sh
    sha256: 8c74bdafd1159ec286fda345fb6cc72cd571ab22094f4c0836e881223b8c6b8c
    commit: 7393a0f
  - file: scripts/extract_book.py
    sha256: 6dd8e9fb886e55b3ab464bfd47b7ec9b3990bac3bf278cacf6f8cc711251083a
    commit: 69dad01
  - file: scripts/setup_local_compression.sh
    sha256: e29c739cd0506b64844e26e18f5a85a1dfe6d4952a5d0e04fcf023eceaecd941
    commit: 7393a0f
  - file: work/site-review/04-review-authoring-scripts-V01.md
    sha256: 67825ec4bf55c8f4454cf5ebd0af0e29f0630c6268a5ed1a287579b1d7c673b4
    commit: not committed
method: ran each script in clones of commit ffb0036 with inputs different from the reviewer's; paid APIs mocked; live pages read by GET. Full prompt text not copied here.
verification: this file is the verification of chunk 04; its own results were not checked by a second agent
limits: TinyPNG and Anthropic APIs not called; normalize_lyrics, populate_bible_verse, site-steward tests and model status not re-run; tag_song_themes.py read, not run
supersedes: none
---

# VERDICT UP FRONT

A1-A8: all confirmed. Visitor-visible: A1, A2, A3. Data: A5. Local tools: A4, A6, A7, A8.

- **A1** confirmed; impact visitor-visible. Matched by YouTube video ID: 76 pages, 100 songs in songs.json, 67 released. The nine named pages have no released entry. Rebuild in a clone: 107 songs, 75 released, step-by-step unmatched (no .wav with "step by step" in its name), 8 songs in no playlist, all themes=[]. songs.json last commit c39e918, 2026-04-23. Live weary and drawing-near pages list First Of All with no link. Impact reason: The nine songs are missing from the playlist pages, and First Of All has no YouTube link in three playlists. Their song pages still exist. Correction: A tenth page, be-still-rmx20250501, is also unreferenced: its video is not in songs.json (see A2).
- **A2** confirmed; impact visitor-visible. Live afraid and drawing-near pages: Be Still (Remix) links youtu.be/RoFy80UpDV4, the original. _music/be-still-rmx20250501.md has 3kHcGGNn7Y4. After a rebuild my-shepherd-remix-ko gets RvgXSXn_ay8; its page has EAuRYtIdosA. Cause read at build_song_library.py:419-425. Impact reason: Visitors who select the remix get the original recording. Correction: none
- **A3** confirmed; impact visitor-visible. Parsed live pages: Golden "Psalm 24:17" on waiting and drawing-near; Persist "Galatians 6 9-10" on weary, waiting and doubting. A regex over all 67 released references found only Persist malformed. Rebuild: Golden becomes Psalm 27:14, Persist unchanged. Impact reason: A nonexistent verse and a malformed reference are shown on four playlist pages. Partly known: SESSION_HANDOFF.md open item 2. Correction: The Persist text is now confirmed on live pages, which the reviewer had not fetched.
- **A4** confirmed; impact local-tool-only. Ran both scripts against clones. Simple: 74 tracked files changed, 278 insertions, 1352 deletions, 269 untracked files added, 0 files in the backup folder. Full (answered y): 77 files changed, 359 insertions, 1507 deletions; backups of _config.yml, header.html and index.html only. Impact reason: Damage occurs only if the owner runs a script again; committed files are recoverable from git until pushed. Correction: The full script was run here and also replaces _config.yml, _includes/header.html and index.html. The simple script also adds 266 _bible_studies files and 3 _books files.
- **A5** confirmed; impact automation-or-data. Mocked client. Null subtitle for every title: 954 subtitles before, 0 after. Null for every other title, the rest omitted: 954 to 487. Real model not called, so the actual loss is unknown. Impact reason: Overwrites committed book data on a second run. No layout or script in the site reads the field for display; build_library.py:108 and filter_chunks.py:225 read it. Correction: The overwrite path is confirmed; how many subtitles the real model would return as null was not measured.
- **A6** confirmed; impact local-tool-only. Mocked HTTP with real PNG bytes: /books/ and /music/ paths fail with "unexpected character", file size unchanged; another path went from 16358 to 1898 bytes. The TinyPNG reference shows the resize response as Content-Type image/jpeg with a binary body. Real API not called. Impact reason: Covers stay uncompressed, which increases page weight but does not break a page. Correction: none
- **A7** confirmed; impact local-tool-only. Watcher with a mock compressor (0.7 s delay, 10% smaller each pass): 5 detections in about 14 s, and .backup held the previous pass, not the original. With the current compress_images.rb: 1 detection. Impact reason: Has no effect on covers until A6 is fixed; then it repeats API calls and loses the original. Correction: none
- **A8** confirmed; impact local-tool-only. No arguments, dummy key, /bin/bash 3.2.57: syntax error at line 86, "No images found in", exit 0. A nonexistent file argument gave the same output, so no compression branch runs. Impact reason: The script compresses nothing in either mode; the Ruby version is separate. Correction: Passing file arguments fails too, not only running with no arguments.

Missed defects:
- scripts/extract_book.py: re-extracting a book also reverts lesson_title to the merged title (162 of 174 chunks in book 09) and drops lesson_subtitle. SESSION_HANDOFF.md:92-93 says only the text is refreshed and mentions re-applying only keep/themes. Restoring the titles means re-running split_lesson_titles.py, which triggers A5.
- scripts/setup_local_compression.sh: 'echo ... > .env' replaces the whole .env file. In a temporary folder, a .env with two other fake keys ended with only TINYPNG_API_KEY. It runs only when TINYPNG_API_KEY is not set in the shell. The script also tells the owner to copy scripts/pre-commit, which does not exist.

# Evidence


## A1-A3, A8
Matched by YouTube video ID instead of slug: 76 pages, 67 released songs of 100; nine pages plus be-still-rmx20250501 have no released entry. Rebuild in clone: 107 songs, 75 released, 8 in no playlist. Live afraid and drawing-near: Be Still (Remix) links RoFy80UpDV4; page be-still-rmx20250501 has 3kHcGGNn7Y4. Live drawing-near shows 'Psalm 24:17'; live weary, waiting, doubting show 'Galatians 6 9-10'. compress_images.sh with no arguments: syntax error line 86, 'No images found in', exit 0.

## A5-A7, lesson split
A5: mock omitting half of titles and returning subtitle null: 954 to 487 subtitles; null for all: 954 to 0. A6: real PNG bytes from mocked resize POST: books and music fail with 'unexpected character', file unchanged; other path compressed. TinyPNG reference shows resize response Content-Type image/jpeg, binary. A7: mock with 0.7 s delay and 10% shrink: 5 detections in 14 s, .backup overwritten; current compressor: 1 detection.
## Correct-behaviour checks
build_library + build_playlists: only built_at differs. extract_book 09: ids and text equal, but lesson_title differs in 162 of 174 chunks as well as keep/themes. build_scripture_library.py on the committed tree changes scripture.json (+14 -3).
