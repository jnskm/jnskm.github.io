export const meta = {
  name: 'site-review',
  description: 'Review the jnskm.com code in four areas, verify each finding by running it, then check coverage',
  phases: [{ title: 'Review' }, { title: 'Verify' }, { title: 'Coverage' }],
}
const REPO = '/Users/jnskm/Documents/Code/jnskm.github.io'
const OUT = REPO + '/work/site-review'
const TMP = '/private/tmp/claude-501/s/294565796411/scratchpad'
const FINDINGS = { type: 'object', required: ['findings', 'works', 'not_checked', 'dropped_count'], properties: {
  findings: { type: 'array', maxItems: 8, items: { type: 'object',
    required: ['id', 'file', 'line', 'defect', 'evidence', 'reproduced', 'who_is_affected', 'happening_now', 'suggested_fix'],
    properties: { id: { type: 'string' }, file: { type: 'string' }, line: { type: 'integer' }, defect: { type: 'string' },
      evidence: { type: 'string', description: 'command run and its actual output, shortened' }, reproduced: { type: 'boolean' },
      who_is_affected: { type: 'string' }, happening_now: { type: 'string', enum: ['yes', 'no', 'unknown'] }, suggested_fix: { type: 'string' } } } },
  works: { type: 'array', items: { type: 'string' }, description: 'behaviour confirmed correct by running it, with the check used' },
  not_checked: { type: 'array', items: { type: 'string' } }, dropped_count: { type: 'integer' } } }
const VERDICTS = { type: 'object', required: ['verdicts', 'missed'], properties: {
  verdicts: { type: 'array', items: { type: 'object', required: ['id', 'is_true', 'is_true_evidence', 'impact', 'impact_reason', 'correction'],
    properties: { id: { type: 'string' }, is_true: { type: 'string', enum: ['confirmed', 'refuted', 'undetermined'] },
      is_true_evidence: { type: 'string' }, impact: { type: 'string', enum: ['visitor-visible', 'automation-or-data', 'local-tool-only', 'none'] },
      impact_reason: { type: 'string' }, correction: { type: 'string', description: 'corrected statement, or "none"' } } } },
  missed: { type: 'array', maxItems: 3, items: { type: 'string' } } } }

const rules = (n, name, dir) => `
RULES
- Never modify ${REPO} except your own record files. Never push, commit, trigger a workflow run, or call a write API. Work in a private clone: git clone -q ${REPO} ${TMP}/${dir}
- Never print secret values. Do not read or echo .env or .env.local. Do not run scripts that call paid APIs; replace network calls with mocks. Public GETs and read-only gh commands are allowed.
- Do not start a server on port 4000 or 4001, and stop only processes you started, by PID.
- Record file: ${OUT}/${n}-${name}-V01.md. Create it with your FIRST tool call and update it after every check, never only at the end. YAML front matter: task: site-review; chunk: "${n} ${name}"; version: V01; description; status; created; started; finished (from the date command); produced_by; inputs (each file with sha256 and commit); method; verification; limits; supersedes: none. Below it, a "VERDICT UP FRONT" block that you rewrite after each check, then the evidence. Mirror the structured result so far to ${OUT}/${n}-${name}-V01.partial.json.
- Time limit: about 5 minutes. Stop starting new checks after that and list what was not checked.
- Enumerate before you filter: when counting or selecting files or records, first list all of them and the distinct values, then filter. Report counts only from commands you ran.
- If this brief is factually wrong, report that and stop that item; do not correct it silently.
- State facts plainly with file:line. No figurative language.`

const context = `
CONTEXT: ${REPO} is a public Jekyll site deployed by the GitHub Pages legacy build (Jekyll 3.10, ignores Gemfile.lock) at https://jnskm.com. The owner asked: "Let's take a good look at our code. Is it working correctly?" Report defects that produce wrong behaviour, with evidence from running the code. Skip style preferences. At most 8 findings, those affecting site visitors or committed data first; put the number you left out in dropped_count. SESSION_HANDOFF.md describes intended behaviour and known open items; mark a finding that is already listed there as known.`

const AREAS = [
  { n: '01', v: '05', key: 'music-automation', scope: `
SCOPE: scripts/check_new_music.py, scripts/fetch_streaming_urls.py, .github/workflows/check-new-music.yml, .music-tracker.json, .streaming-links-retry.json, docs/MUSIC-AUTOMATION.md, and the _music/*.md files these write.
Candidate defects from my reading. I have not tested them; confirm or refute each by calling the real functions on fixture files with network functions mocked:
 a) update_existing_music_entry changes 'content' for an empty Listen On section, but builds the output from 'body_content' captured earlier, so the new links may be lost while it returns True.
 b) The latest scheduled run logs "Could not fetch streaming links: HTTP Error 401: Unauthorized" for many songs, and the job still succeeds. Use gh run list and gh run view --log on a few older runs to find the period in which this began, and list how many songs are affected.
 c) A run in which only the retry queue or the tracker changes sets new_music=false, so those changes may never be committed and the same expired entry may be processed daily.
 d) Titles go through GITHUB_OUTPUT and are then interpolated into a shell command in the workflow; titles also go into YAML front matter without escaping quotes. Test a title containing a double quote, and reason about shell substitution without running anything harmful.
 e) An API failure midway through playlist pagination or in the duration lookup returns partial data. Establish what wrong output can follow.
Also check the 78 tracked versus 75 existing video IDs reported by the log: list the 3 or more IDs without a song page and say what they are if public data shows it.` },
  { n: '02', v: '06', key: 'site-build', scope: `
SCOPE: _config.yml, _layouts, _includes, top-level pages, assets/css, _music, _books, _bible_studies, _videos, _posts, _playlists, _data as rendered.
In your clone, move Gemfile and Gemfile.lock aside and run 'jekyll build' (4.4.1 works this way). Write a script over ALL generated HTML: every internal href and src resolves to a generated file or page; missing images; duplicate ids; unrendered Liquid; malformed HTML; placeholder text such as "(Add ...)" visible to visitors, counted by page and by placeholder; pages with an empty title or a wrong date; templates or test posts published. Then compare a sample against the live site with curl, because Pages uses an older Jekyll. Check that files that should not be public are not served (bin/serve, docs/, videos.json, .music-tracker.json, CLAUDE.md is new and not deployed yet). Check the 404 page, and that sitemap.xml and robots.txt are absent. State separately which broken items are on the live site.` },
  { n: '03', v: '07', key: 'homepage-and-editor', scope: `
SCOPE: index.html, assets/js/stay-a-moment.js, assets/css/stay-a-moment.css, assets/data/moments.json, _data/moments.yml, scripts/build_moments.py, assets/js/inline-edit.js, scripts/edit_server.py, bin/serve.
Check: every feeling chip in index.html has a matching entry in moments.json; every passage id resolves in the pool; every song and book link resolves on the site; rebuilding moments.json with build_moments.py in your clone gives the same file as the committed one (diff it and explain differences); passages that start or end mid-sentence or contain extraction errors, with counts from a script and a few examples. Run stay-a-moment.js under node with a small DOM stub or jsdom if already available: chip click, Back button, fetch failure, malformed entry. Check HTML escaping of data inserted into the page. For edit_server.py: bind address, origin or CSRF checks, path traversal in the file parameter, and whether saving a section keeps the rest of the file byte-identical; test against your clone on port 4177 or higher only. Check that inline-edit.js does not activate on the live domain.` },
  { n: '04', v: '08', key: 'authoring-scripts', scope: `
SCOPE: scripts/build_library.py, build_playlists.py, build_song_library.py, build_scripture_library.py, extract_book.py, filter_chunks.py, normalize_lyrics.py, populate_bible_verse.py, split_lesson_titles.py, tag_song_themes.py, draft_inspiration.py, apply_frontback_filter.py, compress_images.rb/.sh, watch_images.rb, the migrate_*.sh scripts, and site-steward/.
Check: every script compiles; every file or path each one reads exists; the deterministic builders (build_library, build_playlists, and any other without a network or paid API call) re-run in your clone produce the committed outputs (diff, and explain differences: for example, songs in _music missing from data/library/songs.json or library.json); functions that rewrite _music files do not damage content, tested on copies; running twice gives the same result. Run the site-steward test suite (create a venv under ${TMP} if needed; do not install into the system Python) and report the exact result. Check that site-steward's CLI starts. Check whether any script has an absolute path or a model name that no longer resolves.` },
]

phase('Review')
const reviewed = await pipeline(AREAS,
  a => agent(`You are reviewing one area of a website codebase for correctness.${context}\n${a.scope}\n${rules(a.n, 'review-' + a.key, 'clone-' + a.n)}`,
    { label: 'review:' + a.key, phase: 'Review', agentType: 'verifier', schema: FINDINGS }),
  (r, a) => {
    if (!r) return { area: a.key, error: 'reviewer returned nothing; see its record file' }
    if (r.dropped_count) log(`${a.key}: ${r.dropped_count} further findings are only counted, not listed`)
    return agent(`Independently check another reviewer's findings. Try to refute each one by running the code yourself with different inputs from theirs; do not accept their output as evidence.${context}
The findings are in ${OUT}/${a.n}-review-${a.key}-V01.md, and as JSON here: ${JSON.stringify(r.findings)}
Their claims of correct behaviour: ${JSON.stringify(r.works)}
Return one verdict per finding id. Answer two separate questions: is the statement true, and what is its impact. Use "undetermined" when you could not test it. Re-measure every number. Also run one check on the two claims of correct behaviour you consider most likely to be wrong, and list up to 3 defects they missed.
${rules(a.v, 'verify-' + a.key, 'clone-' + a.v)}`,
      { label: 'verify:' + a.key, phase: 'Verify', agentType: 'verifier', schema: VERDICTS })
      .then(v => ({ area: a.key, review: r, verify: v }))
  })
phase('Coverage')
const coverage = await agent(`Four reviews and four verifications of ${REPO} are recorded in ${OUT} (files 01 to 08). Read them, list all tracked files with git ls-files, and identify code or behaviour that no review covered, findings whose verdict is missing or undetermined, and contradictions between files. Then run the checks that close the largest gaps, up to 3, within the time limit. Return a plain list: gaps, checks run with results, contradictions.
${rules('09', 'completeness-check', 'clone-09')}`, { label: 'completeness-check', phase: 'Coverage', agentType: 'verifier' })
return { reviewed, coverage }
