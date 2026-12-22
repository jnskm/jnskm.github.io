---
task: site-fixes
chunk: 11-review-import-job
version: V01
description: Review of the daily music import job, branch task/site-fixes against c7be473
status: done
created: 2026-12-22 11:46:34 PST
started: 2026-12-22 11:46:34 PST
finished: 2026-12-22 11:49:33 PST
produced_by: workflow agent adversary-operational; model claude-opus-5-6; tools Bash; session, run and agent IDs not available to the agent
inputs:
  - {file: scripts/check_new_music.py, sha256: c213d12870266206022d377a7ffb9250199accfa78a40ce45bffc4ce432534e3, commit: 78869ae}
  - {file: scripts/streaming_links.py, sha256: 528a10e69a3e283ca0728f8362e5c05b3c512a2b783f1004296e57ed3a655a45, commit: 78869ae}
  - {file: .github/workflows/check-new-music.yml, sha256: 510ea0afc55101c30cf22ecb03630d328ba57ebde762cd001f0abf4fab216f09, commit: 78869ae}
  - {file: .music-tracker.json, sha256: bd2a49abd9176185b2909ca9f4e1a28d39b6faf86dd679b90af074037024e2c3, commit: 78869ae}
  - {file: docs/MUSIC-AUTOMATION.md, sha256: 8cbcd827f88a7f2c1c867d95da6b50de441103db3410a8e60cf8d942c740db9a, commit: 78869ae}
  - {file: _music/, git_tree: f2117084e00652d3d76bf647d192b92d04d47a01, commit: 78869ae}
method: Cloned the branch at 78869ae. Compared every _music page with c7be473. Ran main() with urlopen replaced by mocked replies in 17 scenarios. Ran the workflow's commit step against a local bare repository. Built the site with Jekyll. Sent one GET to itunes.apple.com and one to jnskm.com. Scripts are in /private/tmp/claude-501/s/294565796411/scratchpad/ (rv11_links.py, rv11_apple.py, rv11_job.py, rv11_job2.py, rv11_step.sh); that folder is temporary.
verification: results come from the runs listed under Evidence; not checked by a second reviewer
limits: see "Not checked". The prompt text is not copied here; it is in the workflow script.
supersedes: none
---

## VERDICT UP FRONT

No defect found that blocks publication. Six defects are true and reproduced: two in
streaming_links.py come from this branch and need a page form that no current page has;
two in check_new_music.py and two in the document were present before.

## Defects

### 1. scripts/streaming_links.py:66

- Defect (true): set_link splits the page at the first two occurrences of '---' plus newline anywhere, not at delimiter lines. A front matter line that ends in '---' (for example the comment '# section ---') is taken as the closing delimiter, and the job writes a damaged page.
- Evidence: Page with title, '# section ---' and youtube in front matter. After the run: '# section youtube_music: "https://music.youtube.com/watch?v=ccccccccccc"' then '---', then the youtube line outside the front matter. The commit step would publish it.
- Introduced by branch: True
- Blocks publication: no. No current file in _music has such a line: the script's split and a delimiter-line parse give the same front matter for every page.

### 2. scripts/streaming_links.py:66

- Defect (true): A _music page with a 'youtube:' line and no front matter raises ValueError in set_link. fill_links does not catch errors per page, so the job stops before the commit step and new songs are not published until the page is corrected.
- Evidence: Added such a page and one new video: the new page was created, then 'ValueError: not enough values to unpack (expected 3, got 1)'; GITHUB_OUTPUT was empty.
- Introduced by branch: True
- Blocks publication: no. No current page has this form. The job fails visibly and publishes nothing.

### 3. scripts/check_new_music.py:572

- Defect (true): When a longer video with the same title as an existing song enters the playlist, the job creates a second page for that song. Both pages then get the same Apple Music link.
- Evidence: Mocked playlist with b3Lo4a_wahY (3 min, existing page 99-and-one.md) and ddddddddddd (4 min, same title): created 99-and-one-1.md and filled its links.
- Introduced by branch: False
- Blocks publication: no. The base has the same new-video selection logic (read, not run). It needs a re-upload with the same title.

### 4. scripts/check_new_music.py:418

- Defect (true): A title with only emoji gives an empty slug. The page is written as _music/.md, the video is tracked, and Jekyll publishes no page for it. fill_links also skips that file.
- Evidence: Title of three music-note emoji: created _music/.md and assets/images/music/.png. A Jekyll build with _music/.md present produced no page from it.
- Introduced by branch: False
- Blocks publication: no. The base also calls slugify (read, not run). No current title has this form.

### 5. docs/MUSIC-AUTOMATION.md:157

- Defect (true): The section 'Filtering Videos' tells the reader to edit MUSIC_KEYWORDS, NON_MUSIC_KEYWORDS and is_music_video(). None of them exists in check_new_music.py.
- Evidence: A search of the repository finds these names only in this document, lines 157-163. They are absent from the base script too.
- Introduced by branch: False
- Blocks publication: no. Documentation only.

### 6. docs/MUSIC-AUTOMATION.md:203

- Defect (true): The document says that deleting .music-tracker.json creates entries for all videos. The job also skips every video ID found in _music, so only videos without a page are created.
- Evidence: Run with the tracker deleted and the 77 tracked IDs in the playlist: 2 pages were created, for the two tracked IDs that have no page.
- Introduced by branch: False
- Blocks publication: no. Documentation only. The base combines the two ID sets in the same way.

## Evidence: checks with the expected result

- _music: 67 pages changed; 50 Apple Music and 46 YouTube Music links added; no non-empty link changed, no page body changed, no other front matter changed (script comparison with c7be473).
- Apple links: every stored Apple link matches a single in the live Apple catalogue (76 singles, artist 1800973059) with the same title; no two pages share a link in any of the five link fields; no two pages have the same title key. Four pages (done, eternal, follow-me, light) have a page date more than 45 days before the Apple release date; the titles match.
- T-UIgR08q_k: if it is in the playlist, the next run creates _music/exactly-as-you-are.md, a cover image, the YouTube, YouTube Music and Apple Music (id 1878722313) links and one tracker line. No existing page has that title. The page renders in a Jekyll production build; empty sections are hidden.
- Nothing new: no file changes, and the commit step exits 0.
- Push conflict (real commit step, local bare remote): the push is rejected and the job exits 1; a new clone with the same page then commits and pushes. No data is lost.
- Missing or rejected Spotify secrets, malformed Spotify JSON, a null Spotify item, Apple HTTP 503, Apple HTML, an Apple row without a URL: a warning, exit 0, no wrong links.
- YouTube HTTP 403 and a read timeout: the job stops with an error and no file changes. A playlist with only private videos: no page.
- Titles with quotes, backslash, shell syntax, Korean, CR/LF, tab, Liquid and '---': valid YAML; the GITHUB_OUTPUT value stays on one line, and 'failed=true' inside a title does not set the output. Shell syntax in TITLES was not executed by the commit step.
- CRLF page with a comment and '---' in the body: content is kept and the link is added; line ends change to LF.
- No remaining references to removed functions, the retry file, SPOTIFY_ARTIST, force_check or --self-test-spotify outside work/.
- Liquid in a YouTube description is printed as text.
- The author's test_import_job.py also passes (0 failures).

## Not checked

- Current playlist membership, publish date and real description of T-UIgR08q_k (needs the YouTube key). The date in the mocked run is invented.
- Real YouTube and Spotify replies, and whether the Spotify secrets are set in GitHub.
- The workflow on a GitHub runner, and the GitHub Pages build started by its push. Jekyll ran locally without Bundler because public_suffix 7.0.5 is not installed.
- Whether the audio behind each Apple link is the same song; only titles, artist ID and dates were compared.
- A title with a DEL control character gives invalid YAML; not checked whether YouTube accepts such a title.
- The base job was read, not run.
