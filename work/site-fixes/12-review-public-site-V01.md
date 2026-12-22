---
task: site-fixes
chunk: 12-review-public-site
version: V01
description: Independent review of the public site changes on task/site-fixes against c7be473
status: done
created: 2026-12-22 11:46 PST
started: 2026-12-22 11:46:35 PST
finished: 2026-12-22 11:49:33 PST
produced_by: {model: claude-opus-5-6, kind: workflow agent, role: verifier, tools: [Bash, Read], session: 4247f0bd-bb49-4b6f-ba20-7695c44bdff4, run_and_agent_id: not available to the agent}
inputs:
  - {file: _layouts/music.html, sha256: cf474870b76052bf96bed03124df3bf3e5df84678462641439a5d7675313a936, commit: 78869ae}
  - {file: _layouts/playlist.html, sha256: a46f44fe1f5b8608befdb9ff891cbac8933ce21a0ae535cebd306812a6bf1ada, commit: 78869ae}
  - {file: _includes/header.html, sha256: 9e30e150bb86f0814eb2d59fed38eaa3174691111089f49f812710340d967951, commit: 78869ae}
  - {file: _config.yml, sha256: ef9ae625f718a1191ee0ae5a9b81938052a9055e842dc6b102c2bd0a55b9221e, commit: 78869ae}
  - {file: assets/js/stay-a-moment.js, sha256: 440b5a2f7927b1042f2c1a8f8d78c92207d81b297d81a194ff938e1ae424e010, commit: 78869ae}
  - {file: assets/data/moments.json, sha256: 367ad1632ea2972a7c8e40b60dd4be9fd581a2792176fa839b7336b3d4286e00, commit: 78869ae}
  - {file: _data/songs_lite.json, sha256: a77c66db20d1e0165c35124a540a8f20b5887ec2a2ea5adf25d993bc2f62b7f2, commit: 78869ae}
  - {file: _data/playlists.json, sha256: de5304dc5c8a1feba89cd43de187fef00de2ebffbe1357cefd7388a027650c42, commit: 78869ae}
  - {file: scripts/build_moments.py, sha256: 96e0cddfc15b5525614b89daa1e0fc2212f753e4f2d9aa9e509cf78992ebb294, commit: 78869ae}
  - {file: scripts/build_song_library.py, sha256: 82724449ffdde7d2215a47abdf2803baba0ea7b1ba4e056207fabbc3699ff5d7, commit: 78869ae}
method: Cloned the branch and c7be473, built both with two Jekyll versions, compared output, built fixture songs, rebuilt moments.json, ran headless Chrome, made 2 iTunes lookups and 1 jnskm.com GET. Prompt text is in the workflow script.
verification: Each defect was reproduced in built output by this agent; not checked by a second reviewer
limits: See "Not checked"
supersedes: none
---

## VERDICT UP FRONT

No defect found that blocks publication. Three defects in the section filter of `_layouts/music.html` are true and reproduced with fixture songs. No current song page loses unique content because of them.

## Defects

### 1. `_layouts/music.html:40`

The production build omits a whole section when its only content is an iframe, image, or other tag without text.

- True: yes, reproduced. Introduced by the branch: yes.
- Blocks publication: no. None of the current song pages has such a section, so no published content is lost now. It would affect a future page, and the local development build would still show the section.
- Evidence: Fixture song with "## Video" + YouTube iframe and "## Photo" + image: both headings and both elements are absent from the Jekyll 3.9.5 production output. Cause: strip_html returns an empty string for the section.

### 2. `_layouts/music.html:45`

All content typed under "Listen On" is discarded in the production build, including links or text that are not in the front matter.

- True: yes, reproduced. Introduced by the branch: yes.
- Blocks publication: no. The layout comment states this is intended, and the three current pages lose only duplicate links. A future link without a front matter field would not appear.
- Evidence: Fixture with a Bandcamp link and an h3 under Listen On: both absent from output. On current pages, body links are dropped on 99-and-one, he-knows-your-name and the-new-has-come; each has the same YouTube and YouTube Music URLs in front matter, which are printed below.

### 3. `_layouts/music.html:35`

The text "<h2" inside an HTML comment is treated as a section start, which leaves an unclosed "<!--" in the page and drops text after it.

- True: yes, reproduced. Introduced by the branch: yes.
- Blocks publication: no. No published song page contains an HTML comment; only _music/_template.md does, and it has no "<h2" in its comment.
- Evidence: Fixture "<!-- <h2 hidden --> REAL3 after comment": output ends at "<!-- " and REAL3 is missing. "<h2" in inline code or written as an entity was preserved.

## Checked, no defect

- Base and branch build without errors on Jekyll 3.9.5 and 4.4.1; for the branch only feed.xml differs between versions (the first differing line has the generator version).
- Across all song pages, the production output lost only template text, its headings and duplicate Listen On links; no "(Add " text remains.
- Fixtures preserved: h2 with attributes, "<h2" in code or as an entity, "(Add" inside real text, partly filled template, no headings, h3 inside sections, empty page.
- Development build: all 76 song pages show 4 h2 sections and load inline-edit.js.
- 184 playlist rows on all playlist pages: links equal the matching song page links; no listed slug is missing and no song was dropped.
- Song library: 9 songs added, none removed; golden (Psalm 27:14) and persist (Galatians 6:9-10) references now match their pages; be-still-remix now has the YouTube link of its own page, be-still-rmx20250501.
- 33 homepage passages differ; I read the changed parts, starts and ends: page numbers removed, unfinished last sentences cut, 4 verses restored before their citations. Rebuilding with build_moments.py gives an identical moments.json.
- Homepage in Chrome: direct load, tap, reload, Back, Forward, Back from a song page, hash change; no page errors. Base failed Forward (showed chips). The author test file also passed all its checks.
- Internal links: 3 broken on base, 0 on branch.
- CSS: the .post-content h2 first-child and first-of-type rules still match when leading sections are omitted; one song page screenshot viewed.
- Apple Music: 53 song links resolve in the iTunes lookup, all by JNSKM with the song title in the release name.

## Not checked

- The exact GitHub Pages build (Jekyll 3.10 and its default plugins): github-pages 231 is installed but bundler could not resolve it, so 3.9.5 without those plugins was used.
- Safari and Firefox: Playwright WebKit did not start.
- Real phones and narrow screen widths.
- After Back from a song page in Chrome, the feeling is kept but the random passage can differ; the code comments describe a new passage in that case. Not counted as a defect.
- Whether YouTube, YouTube Music, Spotify and Amazon links open the correct songs.
- Full reading of the 298 unchanged passages.

Scripts and builds: `/private/tmp/claude-501/s/294565796411/scratchpad` (`rv12_*.py`, `out-*`); this folder can be cleared.
