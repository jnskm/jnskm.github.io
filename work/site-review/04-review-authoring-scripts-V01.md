---
task: site-review
chunk: "04 review-authoring-scripts"
version: V01
description: Correctness review of the authoring scripts and site-steward
status: done
created: 2026-12-22 11:25:38 PST
started: 2026-12-22 11:25:38 PST
finished: 2026-12-22 11:31:21 PST
produced_by: "workflow agent (verifier), model claude-opus-5-6, session 4247f0bd-bb49-4b6f-ba20-7695c44bdff4; run ID and agent ID not visible to the agent; tools: Bash"
inputs:
  - {file: data/library/songs.json, sha256: 654b302cd4e4034c8616f75c787ee423b34e8479cb936a89f324eccac8b665cb, commit: 99059d1}
  - {file: scripts/README.md, sha256: 34ddba4be424a803e528ef20ed0b319d200641cdc65ca9d7f39d2be6289ad654, commit: 99059d1}
  - {file: scripts/apply_frontback_filter.py, sha256: adc0f182c6b5c5d35b0ac5e3e5d1dedd246e1e27c88b0bc793efa9899cb72a91, commit: 99059d1}
  - {file: scripts/books_manifest.yml, sha256: 66c7636b255e05f25ad1efd9b43740afb8b3c3cecaf4522fea6fd493f9b43a5e, commit: 99059d1}
  - {file: scripts/build_library.py, sha256: 5896e353490eee4fee59ad165f46faa13bbb9a8057081d7512fbba7a1cee46ae, commit: 99059d1}
  - {file: scripts/build_moments.py, sha256: bb476489b050ef7e6f01a4eb0480399642c1140167b28f29ed458f40d065d91d, commit: 99059d1}
  - {file: scripts/build_playlists.py, sha256: 6d485c97448e4733d6bd84fc9da73afe70c4c1ade106c02e8635fca58cdec04a, commit: 99059d1}
  - {file: scripts/build_scripture_library.py, sha256: 58b81df1688768f20798272c839103fb5a9c5c6d576b11ccd9ac8a9f1c369378, commit: 99059d1}
  - {file: scripts/build_song_library.py, sha256: 4bd46e7f2b36b58f13e086c93ee5a25d39ba073d30fcdd0a2e31af6c81b2a867, commit: 99059d1}
  - {file: scripts/check_new_music.py, sha256: e6cfa2f8532a3e560ef4d1e7ec792aadb1d1345786a883badab7eb65d8e1f607, commit: 99059d1}
  - {file: scripts/compress_images.rb, sha256: 06409f17fb3f8836782a1c0e29c2565289531ec926088f10c4a290aeafd888be, commit: 99059d1}
  - {file: scripts/compress_images.sh, sha256: 8c74bdafd1159ec286fda345fb6cc72cd571ab22094f4c0836e881223b8c6b8c, commit: 99059d1}
  - {file: scripts/draft_inspiration.py, sha256: 986c33133d47a10f5726d2d2cbba6fa0d736218be4776e482344dbbcfe4b2600, commit: 99059d1}
  - {file: scripts/edit_server.py, sha256: a7cbc88b5eacdd9800be354780e668a20616c6cfa4820eaff9e48ad6dda7d603, commit: 99059d1}
  - {file: scripts/extract_book.py, sha256: 6dd8e9fb886e55b3ab464bfd47b7ec9b3990bac3bf278cacf6f8cc711251083a, commit: 99059d1}
  - {file: scripts/fetch_streaming_urls.py, sha256: 128b923b224064aecac8e7030627576eb7e34d557a56d1c39185e7d0ce9c4eea, commit: 99059d1}
  - {file: scripts/filter_chunks.py, sha256: bb728162ebe77bb4e8d367f10e012792ecb8458a6bb1860fcb1c21017bb156a5, commit: 99059d1}
  - {file: scripts/migrate_to_github_io.sh, sha256: 86f9560f956411d8a0c12fdb1769b797391c2963cdc58d53ba73b139bc40d3ba, commit: 99059d1}
  - {file: scripts/migrate_to_github_io_simple.sh, sha256: 61f24eca1c0812ba2f733c07177dd7b580b67c3cf384e7ef2135706981528778, commit: 99059d1}
  - {file: scripts/normalize_lyrics.py, sha256: b1f12a11022398f3e4cd9a53c8922f033302f785c1ceb8469af9c02206ca46ce, commit: 99059d1}
  - {file: scripts/playlists_manifest.yml, sha256: 496bd8788c7d4a3a5156f95dd03f5abd8b4b85dce2e34d8514f88029ca021619, commit: 99059d1}
  - {file: scripts/populate_bible_verse.py, sha256: ca140eb37a4a59eb2458c1860db9e59a07ef1b124ef79d5788484c49d3b655c6, commit: 99059d1}
  - {file: scripts/setup_local_compression.sh, sha256: e29c739cd0506b64844e26e18f5a85a1dfe6d4952a5d0e04fcf023eceaecd941, commit: 99059d1}
  - {file: scripts/split_lesson_titles.py, sha256: 846b0a539197149368946b3be6f2c284b4610f3dac40fefc1c093570e3f74a74, commit: 99059d1}
  - {file: scripts/tag_song_themes.py, sha256: ae65af1303b814efb04d30410c7405933378a5daa3b68b8f53bcf2156e139105, commit: 99059d1}
  - {file: scripts/watch_images.rb, sha256: 5c30cd216dd763ddac3502c1b45ae5e7d65a7d328f7cd79a24a18ad641ba3ce5, commit: 99059d1}
  - {file: site-steward/site_steward/__init__.py, sha256: ff07e848d048bf512cf1d6414652e65e04fc1b8c4e1bd04cc9063b0470225f2b, commit: 99059d1}
  - {file: site-steward/site_steward/browser.py, sha256: 252da2a8dfd646059bdd5c6abf07f77bb21ae463d8a8f0b772c87980d993f7f8, commit: 99059d1}
  - {file: site-steward/site_steward/cli.py, sha256: 6d7be9b10a55c69b86503baa4b87957a8a26a8a6e5dabbdf57fcc9ae13c59aeb, commit: 99059d1}
  - {file: site-steward/site_steward/extractors.py, sha256: 006db4ad59b0472b18c1d22b7f4c9b053650989d2eb348dfc97fd6b1cab0a489, commit: 99059d1}
  - {file: site-steward/site_steward/reporters.py, sha256: c5db4474a02cb06908338583448ce2c9bf52ecb9fae18bcf73e2682fa0f2a301, commit: 99059d1}
  - {file: site-steward/site_steward/reviewer.py, sha256: dbd50d68ebd2aea5d43599896401346d8ca3a3cb2a25efaf4501b3e9bd5062c8, commit: 99059d1}
  - {file: site-steward/site_steward/schemas.py, sha256: dd0e44ba97ae59e2ab175a17d573040e5ab4cb1537b453c3996db768d36956f6, commit: 99059d1}
  - {file: site-steward/site_steward/taxonomy.py, sha256: 43b7d2bb7b650af36fd387c1d5d673ab3058993b017ddcce70e628cd2eb26c64, commit: 99059d1}
method: "Private clones clone-04 and clone-04m of commit 99059d1; scripts read, compiled, and run; paid APIs mocked; public GETs to jnskm.com and vendor docs. Commands: c04a.sh to c04i.sh in the session scratchpad. The prompt text is in the workflow script."
verification: "Findings reproduced by the reviewing agent as stated in each; not independently verified"
limits: "See Not checked. The work ran past the 5-minute limit."
supersedes: none
---

## VERDICT UP FRONT

Eight findings; two lower-priority ones left out (listed at the end). A1, A2 and A3 affect the live playlist pages. A8 fails today. A6 fails under a mock that follows the vendor documentation. A4, A5 and A7 occur only when a script is run again or after A6 is fixed. The deterministic builders reproduce the committed output.

## Findings

### A1 data/library/songs.json:1

- defect: songs.json was last committed 2026-04-23. Nine song pages in _music are missing from the released set, so they are absent from library.json, _data/songs_lite.json and every playlist page: 99-and-one, forgiven, he-knows-your-name, king-of-kings, my-shepherd, my-shepherd-rmx-ko-20250414, step-by-step, the-new-has-come, three-days. first-of-all is listed in three playlists with no link, although _music/first-of-all.md has a YouTube URL.
- evidence: Compared _music slugs with songs.json: 67 released. Re-running build_song_library.py in a clone gave 107 songs, 75 released (step-by-step still unmatched). After rebuild, build_playlists.py printed 'Songs in no playlist (8)', all with themes=[].
- reproduced: True
- who_is_affected: Visitors to the playlist pages
- happening_now: yes
- suggested_fix: Run build_song_library.py, build_scripture_library.py, tag_song_themes.py (paid API; it replaces the themes of all released songs), build_playlists.py, build_library.py, then review the diff. Check step-by-step by hand.

### A2 scripts/build_song_library.py:419

- defect: A remix gets the original song's links. Line 419 tries the base slug before the '-rmx' fallback on lines 420-425, so the fallback is skipped whenever the original has a page. 'Be Still (Remix)' links to the original recording. After a rebuild, 'My Shepherd' remix/Korean would get the original's link too.
- evidence: Live /music/playlist/drawing-near/: both 'Be Still' and 'Be Still (Remix)' link to youtu.be/RoFy80UpDV4. _music/be-still-rmx20250501.md has youtu.be/3kHcGGNn7Y4. Rebuild: my-shepherd-remix-ko gets RvgXSXn_ay8; its page has EAuRYtIdosA.
- reproduced: True
- who_is_affected: Visitors to the 'afraid' and 'drawing-near' playlists
- happening_now: yes
- suggested_fix: For remixes, search '<base>-rmx*' (including the ko form) before falling back to the base slug; then rebuild.

### A3 data/library/songs.json:1

- defect: Known in part (SESSION_HANDOFF open item 2). Playlist pages show invalid references: Golden 'Psalm 24:17' (Psalm 24 has 10 verses) and Persist 'Galatians 6 9-10' (no colon). Golden's own song page shows Psalm 27:14.
- evidence: Live drawing-near page: 'Golden inspired by Psalm 24:17'. _data/songs_lite.json: persist = 'Galatians 6 9-10'. build_library.py warns 'Psalm 24:17' has no ASV text. A rebuild changes Golden to Psalm 27:14 because the .wav was renamed; Persist does not change.
- reproduced: True
- who_is_affected: Visitors to the waiting, drawing-near, weary and doubting playlists
- happening_now: yes
- suggested_fix: Rebuild fixes Golden. For Persist, rename the .wav or make the parser handle 'Galatians 6_9-10' with a space separator.

### A4 scripts/migrate_to_github_io_simple.sh:28

- defect: Re-running either migration script overwrites current songs, layouts and scripts with older copies from ~/Documents/Code/jnskm.com, which still exists. The simple version asks for no confirmation, and it creates a backup folder (line 22) but never writes to it. The full version asks y/n and backs up only _config.yml, header and index.
- evidence: Ran the simple script with TARGET_DIR changed to a throwaway clone: '74 files changed, 278 insertions(+), 1352 deletions(-)', including _layouts/music.html and _music/a-place-for-me.md; backup folder had 0 files. Full script: read only.
- reproduced: True
- who_is_affected: The owner, if the script is run again; git can restore committed files
- happening_now: no
- suggested_fix: Remove both scripts, or exit at the top with a message that the migration is finished.

### A5 scripts/split_lesson_titles.py:153

- defect: A second run can erase saved lesson subtitles. The script sends titles that are already split; when the model returns subtitle null for a short title, line 153 overwrites the saved subtitle with null.
- evidence: With a mocked client returning subtitle null: 954 chunks with a subtitle before, 0 after. The mock follows the prompt rule for titles without a subtitle; the real model was not called.
- reproduced: True
- who_is_affected: Committed book data, if the script is run again (for example for a tenth book)
- happening_now: no
- suggested_fix: Skip chunks that already have a lesson_subtitle key.

### A6 scripts/compress_images.rb:76

- defect: Compressing any book or album cover fails. TinyPNG returns the resized image bytes from the resize POST, but line 76 parses the response as JSON, raises, and the rescue returns false. The file is unchanged and the command exits normally.
- evidence: Mocked HTTP with a binary 200 response: books/a.jpg gave 'Error: unexpected character', size unchanged; an image outside /books/ and /music/ was compressed. The TinyPNG reference shows 'Content-Type: image/jpeg ... [binary]' for this request. Real API not called.
- reproduced: True
- who_is_affected: The owner when adding covers; larger images then reach visitors
- happening_now: unknown
- suggested_fix: Write the resize response body to the file instead of parsing it. Fix A7 in the same change.

### A7 scripts/watch_images.rb:69

- defect: The watcher re-compresses its own output repeatedly. Line 69 stores the modification time from before compression, so the rewritten file counts as modified. Each pass also overwrites the .backup file, so the original image is lost. A6 currently prevents this for covers, because no file is written.
- evidence: Watcher with a mock compressor that removes one byte per pass: one 17-byte file was detected 6 times in 13 seconds; the .backup ended at 12 bytes.
- reproduced: True
- who_is_affected: The owner, once A6 is fixed
- happening_now: no
- suggested_fix: Store File.mtime(image_path) after compression, and do not overwrite an existing .backup.

### A8 scripts/compress_images.sh:86

- defect: Syntax error: '2>/dev/null' inside an array assignment. Running the script with no arguments, as README.md:96 instructs, compresses nothing.
- evidence: bash -n: 'line 86: syntax error near unexpected token `2''. A run with a dummy key and one nonexistent file argument printed the same syntax error, then 'No images found in', exit 0.
- reproduced: True
- who_is_affected: The owner when using the shell version
- happening_now: yes
- suggested_fix: Remove '2>/dev/null' and use 'shopt -s nullglob', or delete the script and keep the Ruby version.

## Works

- All scripts/*.py and site-steward .py files parse (ast.parse); both Ruby scripts pass ruby -c; every .sh except compress_images.sh passes bash -n
- build_library.py and build_playlists.py, run twice in a clone: the only difference from the committed files is the built_at line in library.json
- build_song_library.py run twice gives the same md5 (its output differs from the committed file, see A1)
- normalize_lyrics.py --all and populate_bible_verse.py --all, two runs each on a clone: no file changed; populate reports 3 songs without a scripture_ref
- extract_book.py on 09-the-third-strand: 174 chunks, same ids and text as committed. It removes keep/themes, as SESSION_HANDOFF.md describes
- All 10 source PDFs, all 10 cover images, the .wav folder and the three prompt files exist
- claude-sonnet-4-6 and claude-opus-4-8 are listed as Active on Anthropic's model deprecations page
- site-steward test suite: 2 passed in 0.50s (Python 3.14 venv). The CLI --help starts, and a review of https://jnskm.com completed with 2 issues, score 4.9/5

## Not checked

- Real calls to Anthropic, TinyPNG and bible-api.com; build_scripture_library.py was read but not run
- filter_chunks.py and tag_song_themes.py with a mocked client; draft_inspiration.py beyond --all --list
- extract_book.py on the other nine books
- Verse filling and lyric capitalization on a song that needs a change: no current song triggered a write
- migrate_to_github_io.sh was read, not run; setup_local_compression.sh had a syntax check only
- site-steward screenshots (Playwright) and whether its 2 reported issues are correct

## Left out of the eight

- `09-the-third-strand-174` ("about the authors") is kept and ships in assets/data/moments.json, although apply_frontback_filter.py would drop it; nine data/library/review/*.md files are also out of date.
- `either-way` appears twice in songs.json (unreleased).

## Check 1: syntax and builders (clone at 99059d1)
- ast.parse on scripts/*.py and site-steward: no failures. ruby -c: both OK. bash -n: compress_images.sh FAILS at line 86.
- build_library.py + build_playlists.py run twice: only data/library/library.json changed, 1 line.

## Check 2: site-steward, _music rewriters
- built_at is the only line that differs after build_library/build_playlists.
- site-steward: "2 passed in 0.50s" (venv, Python 3.14); CLI --help starts.
- normalize_lyrics --all and populate_bible_verse --all, two runs each: empty git diff.
- apply_frontback_filter.py: 1 chunk dropped in 09-the-third-strand; 9 review/*.md files change.
- songs.json: 67 released of 100; 7 real _music pages (plus _template) have no exact slug in songs.json; 4 _music pages are is_released=false.
