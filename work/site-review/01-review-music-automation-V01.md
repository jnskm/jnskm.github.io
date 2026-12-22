---
task: site-review
chunk: "01 review-music-automation"
version: V01
description: Correctness review of the music automation scripts, workflow and data
status: done
created: 2026-12-22 11:25:42 PST
started: 2026-12-22 11:25:42 PST
finished: 2026-12-22 11:28:33 PST
produced_by: "session 4247f0bd-bb49-4b6f-ba20-7695c44bdff4; model claude-opus-5-6; workflow agent (verifier); run ID and agent ID not visible to the agent; tools: Bash"
inputs:
  - file: scripts/check_new_music.py
    sha256: e6cfa2f8532a3e560ef4d1e7ec792aadb1d1345786a883badab7eb65d8e1f607
    commit: 5273d7d
  - file: scripts/fetch_streaming_urls.py
    sha256: 128b923b224064aecac8e7030627576eb7e34d557a56d1c39185e7d0ce9c4eea
    commit: c39e918
  - file: .github/workflows/check-new-music.yml
    sha256: 5199d418493489e64d367dcff323b13ec7bda0ed7f86be6cb8c0de373b2c9cd0
    commit: 294c92a
  - file: .music-tracker.json
    sha256: 57255d46564acced19dfa8727d8d9116223a62cd58d0fdfae78b7900bef1edab
    commit: d5f452e
  - file: .streaming-links-retry.json
    sha256: b3bdaee6b228c06db8f9c0687bc0a38e67b35404dc82f6c32551690fe2930935
    commit: d5f452e
  - file: docs/MUSIC-AUTOMATION.md
    sha256: 940509af239facba4687599a434077e649d93224c44b184e644ed809ce9fb835
    commit: cbda38b
  - file: _music/99-and-one.md
    sha256: 73a8c608f7ab2242b1388470abd389f71d17437e59075f9e90de6d3c716c0174
    commit: d5f452e
  - file: _music/_template.md
    sha256: b658192b29184c52fbbfbd52c9cf4cff471bfde5d93adbc5653e5af759fd8f45
    commit: 7a62c8a
  - file: _music/a-place-for-me.md
    sha256: e9742167743fa36b450a2fb0d1da491269e0c33ecfc1cefaf1c82f87759de51c
    commit: 7a62c8a
  - file: _music/be-still-rmx20250501.md
    sha256: 304272b4babb66c6956c7c99a07e0a9a30ab342f60424c59f1fa498eacbf9898
    commit: 4c5e1c0
  - file: _music/be-still.md
    sha256: 7928d7ff8137eeda44b378aec3443ed9c99eeb503bf7bcd35dd5c362cca8fa97
    commit: 4c5e1c0
  - file: _music/beauty-greater.md
    sha256: edb21cc541e0b6748d0d9eef93ef5b966fb15ff0c4b20d73dcb3ff35529265da
    commit: 4c5e1c0
  - file: _music/beloved.md
    sha256: f895c03dc4ec87e4f662c1e4ac3f7c85f79cf4ef6b30bbe69877a2c4381f1eb5
    commit: 4c5e1c0
  - file: _music/beyond.md
    sha256: 2797cfa20b64d0ac3662c5474486d471da62dd47f93f2c00526e93db7dd84bf0
    commit: 4c5e1c0
  - file: _music/blessed.md
    sha256: 0da7ddec5462161d2db4530590beab19ef19d6a93180dc7c20d7ba8e755c5fb3
    commit: 4c5e1c0
  - file: _music/breathe-my-soul.md
    sha256: 15371b6a61baea6527a9eb637b40d9613aa912af1224edff025e6a22dddb3ddc
    commit: 4c5e1c0
  - file: _music/cant-feel.md
    sha256: a5819ea9a6772f0ff74467d5af52d3f076882ae4cdb43c81e2c8ca86ae72f2dd
    commit: 4c5e1c0
  - file: _music/center.md
    sha256: d1d3f5b75e167a0b141f93e84d4b0d1e689ef39d65d5a0e783004c1d301d2bba
    commit: 4c5e1c0
  - file: _music/choice.md
    sha256: 9b26865f7db856a847beba5869d44f779624cace8fb6b6b9922d3d2a3701e533
    commit: 4c5e1c0
  - file: _music/christ-in-me.md
    sha256: 3bfe3162bbe82d641bb6a71dc0eede83e29778b1b7017ca4f21fe5629b858574
    commit: 4c5e1c0
  - file: _music/closer.md
    sha256: 97771a61a1b3b45ed48de18d2c8c5c091e22a9e4ad9e027819fe6089c233878d
    commit: 4c5e1c0
  - file: _music/come-and-rest.md
    sha256: 6141e0e07f476389ef989a877338e8aeed4bf261c7ac79ddd889adff4b70335a
    commit: 4c5e1c0
  - file: _music/dance-sing-celebrate.md
    sha256: ace6c8e5a14f43c0ec42562c62e3aee959de2c9c7778d7e0fe69494df10301f8
    commit: 4c5e1c0
  - file: _music/dance.md
    sha256: c78bcaa8e259b37e3c1185d1869cb1430a55a50193609df9b1d6efbada3b259e
    commit: 4c5e1c0
  - file: _music/done.md
    sha256: ea71ba790a9856183a7801fde38e343d82fe1d5db04a7e5ff613e81b7ce2ca5e
    commit: 4c5e1c0
  - file: _music/eternal.md
    sha256: 7ef897a95bfb1140bb791b656e0bdf73429d6368b5d50452f3c0a4f696f41c66
    commit: 4c5e1c0
  - file: _music/every-moment.md
    sha256: 8a32ae3c6d0486b93c32ac9b08c9293b593b270f0e401196874adce6aafb0832
    commit: 4c5e1c0
  - file: _music/faithful-and-true.md
    sha256: 2284bb1b61e0eea836b01075739a62666c45d6362803101a8635ad9bf1e9e56f
    commit: 4c5e1c0
  - file: _music/fear-not.md
    sha256: bf20bfb5b9c7f6e6fcdfdf28abdd12e0465ce1bc4bb216f3b1f34ef2c24eb795
    commit: 4c5e1c0
  - file: _music/first-love.md
    sha256: 889941058b5cbc3bc46d54b917cab10d5274967c5c2a17fa77643735d8b7faf4
    commit: 4c5e1c0
  - file: _music/first-of-all.md
    sha256: c0d9fe6c8572828d02674edab5e1e632f74d965669bbb14a75d06537019a7c9b
    commit: 03eff28
  - file: _music/follow-me.md
    sha256: 304085e5e2aa12e3b608217a6b0919a55eaab1019fd021baa1f43ab219bdd0c9
    commit: 4c5e1c0
  - file: _music/forever.md
    sha256: 921aeb02a41f96404da0283265d7477c9091cb00fe746818b34c6f2c9d634454
    commit: 4c5e1c0
  - file: _music/forgiven.md
    sha256: 9c0576fdd6635b44a25eea2bdf582d0b60090106c11dd2650063d53753904899
    commit: 7a62c8a
  - file: _music/full-of-mercy.md
    sha256: 5f86512ebf3dd1adb8b88646d7a18c67d6985fa4a856d4e9d42c810511f48f2a
    commit: 4c5e1c0
  - file: _music/go-to-him.md
    sha256: 8dc927e818c5e4488650c34f55fe6f3ae5c878723724efcb20a3f1e01be27539
    commit: 4c5e1c0
  - file: _music/gold-in-the-fire.md
    sha256: 10055a822efc79c9cc3d6e9e4ddd82726ad62464c6bf20ac4862cea27d437112
    commit: 4c5e1c0
  - file: _music/golden.md
    sha256: 8da94efc846cc7d970580edad23d335cae4a527820802d64f7def42cbff58ae2
    commit: 4c5e1c0
  - file: _music/guide-me.md
    sha256: 8d2c67450d926454cc17728f0b4d97e4b4375acc56a95828020c64cf8ebc4265
    commit: 4c5e1c0
  - file: _music/he-knows-your-name.md
    sha256: 8dfd7831f33813e028d0f910570d288e966554e8358da9790a1936ba64a5fc0d
    commit: 5e67b32
  - file: _music/he-will-provide.md
    sha256: 0b9171e8e80e7f860c9b88b4daa0085bccf6c8613a4a0aa2159d5a5e5b9aa434
    commit: 4c5e1c0
  - file: _music/hidden.md
    sha256: 803db2a976cd1e36832735be5c559549689e639252183b26a3ef1d2b671a132d
    commit: 4c5e1c0
  - file: _music/home.md
    sha256: caa2fbef9aa7dbb000a3ca3de6f5cbbc225b874f63fe4a78ad3e4cbb65acf5fb
    commit: 4c5e1c0
  - file: _music/joy.md
    sha256: 37b9a9309ee55498f8e458d2040f18e8ce82c0dc18e152cb1f5f61e39646cd44
    commit: 4c5e1c0
  - file: _music/king-of-kings.md
    sha256: dcb1b1b3d84da4054b6c9a032d56d73c71a4b4432ceacdafd48bb73db93be18d
    commit: 9d598af
  - file: _music/light.md
    sha256: e9fe36fd42ec9c7b061864974783321d89a7000f0700e65a95cfcee2f480854e
    commit: 4c5e1c0
  - file: _music/more-of-you.md
    sha256: 648e3177a33e5cc5ce401edd1e1c5b21753de3173e8756ae1a9e2ac70e4e1d6d
    commit: 4c5e1c0
  - file: _music/more-than-sparrows.md
    sha256: bdbaa4a1bf652af2a1dbaeb1ad89c80d778da7a377eb0ecded02423120cefcdf
    commit: 4c5e1c0
  - file: _music/my-shepherd-rmx-ko-20250414.md
    sha256: 06671963147a235ff97569c20d5fe5260d0b70ecf947c6b1ad87381874713aca
    commit: 7a62c8a
  - file: _music/my-shepherd.md
    sha256: ebd634fcbabffce2b8ecad64e3d7ad74355f49a84fbb45eec43f2ba7c99577a2
    commit: 7a62c8a
  - file: _music/never-alone.md
    sha256: 84ed6e33b4eab6e44db56f61be40e5a252b74ed7f2abdaca4bdd0460db70cc79
    commit: 4c5e1c0
  - file: _music/never-changes.md
    sha256: b0a9d713d589da47acd5b211379608a8ef4930454519222866a34a5de49e3d60
    commit: 4c5e1c0
  - file: _music/never-let-go.md
    sha256: 92f91c13c07cd09dca1f33766a8a807c2c14958fb8f6897459b9aee29250c5b3
    commit: 4c5e1c0
  - file: _music/no-limit-no-end.md
    sha256: 1e95327691a74516c5121f7ee5460d8d92ab6f5bd61f1f06017bcc902f5285e0
    commit: 7a62c8a
  - file: _music/one-more-step.md
    sha256: 2ffa4295d925c33f6d43076a5d36644354973133a8698acd5f350a8dc3e5f5f2
    commit: 4c5e1c0
  - file: _music/only-jesus.md
    sha256: 15a75dbac042e40c55d68b1d6690ec25d158c7eb823c38b4132c040e55e42bad
    commit: 4c5e1c0
  - file: _music/peace.md
    sha256: a3789c893d9a8def23037db92d011ad39bb0330b446a92311b072690f65e9e0c
    commit: 4c5e1c0
  - file: _music/perfect-peace.md
    sha256: 17600f0db47b5b3b038fd8446c0cb91229a7cd73c544c5175a287b77cdf364f5
    commit: 4c5e1c0
  - file: _music/persist.md
    sha256: 2b9013e46d5d38f530a64dc97989ea4810016f8dbfc902fcff1a8dc8b838bc82
    commit: 4c5e1c0
  - file: _music/rest-in-me.md
    sha256: 11028a4786dbccca90fe92edecb5e096293060218a3857023661633498f64b98
    commit: 4c5e1c0
  - file: _music/rest-in-the-lord.md
    sha256: 82ff187fbca6a21ba4f88df9a7436fd753bc3deef56cfc76ad0760b5c81f7e57
    commit: 4c5e1c0
  - file: _music/rest.md
    sha256: f1133cbe9302fd3aa1ef8a604b9c4bc89fabfd337608d4bf400f04895ecead85
    commit: 4c5e1c0
  - file: _music/right-now.md
    sha256: 4150e80a1c25b3c07813dbf2d18b6ae89ac3e48b047d9cecdf7140203e140de6
    commit: 4c5e1c0
  - file: _music/rise.md
    sha256: 42147c6ead55aaae6c6ca53de24203cbc172ef0dc7cebd87bb3f38abdb5ed37c
    commit: 4c5e1c0
  - file: _music/shine.md
    sha256: 9d6eb1dc078e9e1cbce7151769e779896d0bf0b852c6225904c77e6b30bf57bd
    commit: 4c5e1c0
  - file: _music/stars.md
    sha256: 7c30d482ff9d87ca88a07559c5976b61f37bceaf9e2467e61b7e464353e87d2e
    commit: 4c5e1c0
  - file: _music/steadiness.md
    sha256: 19eda9caec0db75cdf2f471f911701e588e04076754d11b131283885857b9354
    commit: 4c5e1c0
  - file: _music/step-by-step.md
    sha256: 8697f16d7970875a62ec0b0282bfe40dee0c4f429ab03311dd36b82870fc10a9
    commit: 4c5e1c0
  - file: _music/still-you-see-me.md
    sha256: c126f13abf386d6e991699cb562598b7814963974953f74776a24ac61974c174
    commit: 4c5e1c0
  - file: _music/strength-in-weakness.md
    sha256: 8e453a9b52852d9245579249d45e1d3771090f7073f24e150cc6747151e76ba7
    commit: 4c5e1c0
  - file: _music/surrender.md
    sha256: 9c5cb5dcd7f37deca80046235cfab74e423f330416f0f1a984a83fc56a0fe87c
    commit: 4c5e1c0
  - file: _music/take-me.md
    sha256: 6da458669801f386e8ebe295b83c6dc4d75b47ab4af1e7e05dd5f2439075ead6
    commit: 4c5e1c0
  - file: _music/thank-you-Jesus.md
    sha256: 68d581a9f1334438e2acea74ccd60ca0ca3ba7600c2b8499089a3b1799e61862
    commit: d833324
  - file: _music/the-little-things.md
    sha256: 53b9d6e6f60b365be3f666342eb02e79e4e4d4691be4847ffc54146c35a83f80
    commit: 7a62c8a
  - file: _music/the-new-has-come.md
    sha256: e2cfc0289645cb016acffe88bbe45d28cab401cb7c747f361a4d18cd351f7d24
    commit: b66e085
  - file: _music/the-word-made-flesh.md
    sha256: 8a81b4d10b2b7b02e0c08035716894bedce879097d1e545abe69172442b21b61
    commit: 4c5e1c0
  - file: _music/three-days.md
    sha256: f318944a1842f1474d0c7240b9bdac9abe806cb715fd0cbc29532c22f3cc1ff5
    commit: 7a62c8a
  - file: _music/trust-first.md
    sha256: f24d3661a69948685c654b32d78cc98ba59852bb02871a0162bfc5aa4cb2336f
    commit: 4c5e1c0
  - file: _music/two-fish.md
    sha256: 9990d48f3b79879304b018f5d965c46ac6f97e0299b53e94cd0df23db8a88e4a
    commit: 4c5e1c0
  - file: _music/you-know-me.md
    sha256: 70ff934c981b2d5be3ff11bf344cbbfdb64499b6c4b468777645a03b8ae322df
    commit: 4c5e1c0
  - file: _music/you-stayed.md
    sha256: 86e2b7fd0c7fcb0aa46cb16a52ba2958ab35ff607f7d4591e076b125474f8ea9
    commit: 4c5e1c0
  - file: _music/your-peace.md
    sha256: 8566611e166ba0ad489c69d26b4fbed52bc27444ed5c77e99b186086383dbca4
    commit: 4c5e1c0
  - file: _music/yours.md
    sha256: 9afd4af4b08010c8d4a3f69c9d1a60ee8791f30b14032a0db8795a166fd0e821
    commit: 4c5e1c0
method: "Private clone at 99059d1; real functions called on fixtures with urlopen mocked (scratchpad t.py, t2.py, t3.py); gh run view logs; public GETs to YouTube oembed, Odesli and jnskm.com"
verification: "Each finding reproduced by this agent as described in its evidence; not verified by a second party"
limits: "See Not checked. The full prompt and transcript are not copied here."
supersedes: none
---
# VERDICT UP FRONT
The workflow runs daily and adds new songs, but it is not fully correct. Four defects are active now (MUS-1, 2, 3, 7); MUS-4, 5, 6 and 8 need a specific input or a working link API to occur.

## MUS-1 scripts/check_new_music.py:1346
- Defect: The song "Exactly As You Are" (video T-UIgR08q_k) has no page on the site and will never be imported. It was imported on 2026-02-22 while private, as "Private video"; that page was deleted on 2026-07-13, but the ID stayed in .music-tracker.json. main() skips every tracked ID, and the script neither skips private videos at import nor retries them.
- Evidence: 78 tracked IDs minus 75 IDs in _music = T-UIgR08q_k, GXwPy0zu94k, ZEc1GFo_Ndw. YouTube oembed for T-UIgR08q_k: "Christian Songs - Exactly As You Are (inspired by Ephesians 1:4-5)", author JNSKM. git show 9e97d60:_music/private-video.md contains youtu.be/T-UIgR08q_k and title "Private video"; f6e2292 removed it. grep of https://jnskm.com/music/ for the title: 0 matches.
- Affected: Visitors: one public song is missing. Happening now: yes.
- Fix: Remove T-UIgR08q_k from the tracker so the next run imports it (first confirm it is still in the playlist). Skip titles "Private video" and "Deleted video" without adding them to the tracker.

## MUS-2 scripts/check_new_music.py:921
- Defect: Generated pages publish template text to visitors: "(Add lyrics here)", "(Add inspiration and background for this song)" and "(Add Bible verse here)". PARTLY KNOWN: SESSION_HANDOFF.md open item 2 lists the Bible verse text only. Lines 927, 935 and 938 write the other two.
- Evidence: grep over 76 song files: lyrics text in 69, inspiration text in 69, Bible verse text in 3. curl https://jnskm.com/music/99-and-one/ shows all three; /music/first-love/ shows the lyrics and inspiration text.
- Affected: Visitors to 69 of 76 song pages. Happening now: yes.
- Fix: Leave out sections that have no content, in create_music_entry and update_existing_music_entry, and remove the text from existing pages (or hide it in the layout).

## MUS-3 scripts/check_new_music.py:122
- Defect: Streaming link lookup cannot work: the public Odesli API has been withdrawn, so every lookup returns 401. The code prints "song may not be distributed yet" and the job succeeds. scripts/fetch_streaming_urls.py:35 calls the same endpoint. The Spotify step also fails; its invalid_client error is KNOWN (handoff open item 1).
- Evidence: GET api.song.link/v1-alpha.1/links returned 401 {"code":"PUBLIC_API_ACCESS_DEPRECATED"}. Run 51110779863 (2026-12-22): 70 songs looked up, 70 responses 401. The oldest readable log, 2026-09-24, already has 71; earlier logs return HTTP 410. Bot commits without a song file stopped after 2026-08-18, which suggests the API stopped about 2026-08-19 (inference). Front matter without a link, of 76: Amazon 75, Apple 73, Spotify 57, YouTube Music 47.
- Affected: Visitors: the three songs added since 2026-08-17 have no Spotify, Apple Music or Amazon Music link. The owner gets no failure notice. Happening now: yes.
- Fix: Choose another link source (Odesli key if offered, Spotify and Apple APIs, or manual entry). Stop on the first 401 and emit a workflow warning or failure.

## MUS-4 scripts/check_new_music.py:902
- Defect: Titles and Bible verse text are written without escaping. A title with a double quote or a backslash produces invalid YAML front matter. Unescaped Liquid in descriptions is KNOWN (handoff).
- Evidence: create_music_entry with title He Said "Come": yaml.safe_load fails "expected <block end>, but found <scalar>". Title Back\slash: "found unknown escape character". Title Normal parses. Effect on the Jekyll page was not run.
- Affected: Visitors, when such a title is uploaded. The three newest pages do not have such titles. Happening now: no.
- Fix: Write front matter values with json.dumps(value, ensure_ascii=False) or yaml.safe_dump; wrap description text in raw tags or escape Liquid.

## MUS-5 .github/workflows/check-new-music.yml:77
- Defect: A video title is placed directly in a shell command, so $(...) or backticks in a title run on the runner, in a job with contents: write. Quotes in a title also change the commit command.
- Evidence: Harmless local demonstration of the same quoting: "Add new music: He said $(echo SUBSTITUTED)" printed "He said SUBSTITUTED". The workflow itself was not run.
- Affected: The repository, if a playlist video has such a title. Whoever controls titles in the playlist controls this input. Happening now: no.
- Fix: Pass the title through env: TITLES and use git commit -m "Add new music: $TITLES".

## MUS-6 scripts/check_new_music.py:323
- Defect: A failed duration request is ignored. All durations count as 0, so the first of two same-titled videos is kept, which can be the Short. The next successful run then adds the full song as a second page.
- Evidence: main() on fixtures, Short listed first. Run 1 with no durations: song-x.md = Short. Run 2 with durations: song-x.md = Short, song-x-1.md = full song. Separately, a 500 on playlist page 2 returned only page 1 with no error; that delays songs on later pages.
- Affected: Visitors would see a Short as the song and a duplicate page. No current case was identified. Happening now: unknown.
- Fix: Raise an error when the duration or playlist request fails, so the run stops before writing and shows as failed.

## MUS-7 scripts/check_new_music.py:1369
- Defect: new_music is set to true only for a new song or an updated file. A change to the retry queue alone is not committed, so the expired entry is removed again on every run.
- Evidence: main() with a 60-day-old entry: printed "Retry period expired", queue became {}, output new_music=false. Run 51110779863 printed "99 and One: Retry period expired (60 days), removing from queue", and .streaming-links-retry.json still holds that entry.
- Affected: Repository data only; no visitor effect. Happening now: yes.
- Fix: Set the output when the queue or tracker contents changed, and save the tracker sorted, without rewriting last_updated when nothing changed.

## MUS-8 scripts/check_new_music.py:1139
- Defect: update_existing_music_entry fills the empty Listen On section in content, but builds the file from body_content captured at line 1074. The links are lost, yet it returns True. While Odesli worked, this is the likely cause of daily commits with no song change.
- Evidence: Fixture with empty Listen On and four links: returned True, file unchanged, no "spotify" in it. Git history: 206 bot commits contain no _music file, 2026-01-17 to 2026-08-18. The link to those commits is inferred; their logs have expired.
- Affected: Repository history. Visitors still get links from the front matter through _layouts/music.html. Happening now: no.
- Fix: Remove the Listen On filling, because the layout already prints the links; fixing it to write would print them twice.

## Works
- create_music_entry writes parseable front matter for an ordinary title (fixture, yaml.safe_load).
- filter_duplicates_keep_longest keeps the 240 s video over the 50 s video when durations are present (fixture).
- Expired retry entries are removed from the queue file on disk (fixture; the commit is what is missing, MUS-7).
- All 75 video IDs found in _music are in the tracker, and the tracker has no duplicate IDs (78 of 78 unique).
- GXwPy0zu94k and ZEc1GFo_Ndw are second videos titled More Than Sparrows and Christ in Me; both songs have pages using other video IDs.
- The scheduled workflow is running: 268 runs listed since 2026-04-03, 267 successful, 1 failed (2026-05-27).

## Not checked
- Exact date the 401 responses began: logs before 2026-09-24 return HTTP 410.
- Cause of the failed run on 2026-05-27: log expired.
- Current playlist membership of T-UIgR08q_k (needs the API key).
- How Jekyll 3.10 renders a page with invalid front matter.
- docs/MUSIC-AUTOMATION.md was not compared line by line with the code.
- Thumbnail download and cover images; accuracy of existing streaming links.
- fetch_streaming_urls.py main(); its render_md, run on 99-and-one.md, dropped the three front matter comment lines and quoted the date. Not counted as a finding.
