export const meta = {
  name: 'site-fixes-review',
  description: 'Independent review of the fixes on branch task/site-fixes before publication',
  phases: [{ title: 'Review' }],
}
const REPO = '/Users/jnskm/Documents/Code/jnskm.github.io'
const TMP = '/private/tmp/claude-501/s/294565796411/scratchpad'
const S = { type: 'object', required: ['defects', 'checked_ok', 'not_checked'], properties: {
  defects: { type: 'array', maxItems: 8, items: { type: 'object', required: ['file', 'line', 'defect', 'evidence', 'reproduced', 'introduced_by_branch', 'blocks_publication', 'reason'],
    properties: { file: { type: 'string' }, line: { type: 'integer' }, defect: { type: 'string' }, evidence: { type: 'string' }, reproduced: { type: 'boolean' },
      introduced_by_branch: { type: 'boolean' }, blocks_publication: { type: 'boolean' }, reason: { type: 'string' } } } },
  checked_ok: { type: 'array', items: { type: 'string' } }, not_checked: { type: 'array', items: { type: 'string' } } } }
const common = (n, k) => `
Compare branch task/site-fixes with its base c7be473: git -C ${REPO} diff c7be473 task/site-fixes -- <paths>. A push to main publishes the site, so find anything that is wrong or worse than before. Run the code; do not rely on the author's tests or commit messages. Work in your own clone: git clone -q -b task/site-fixes ${REPO} ${TMP}/rv-${n}. Do not modify ${REPO} except your record file. No commits, no pushes, no workflow triggers, no secrets, no reading .env or .env.local. Mock network calls, except public GETs to jnskm.com and itunes.apple.com (at most 10). A Python environment with the job's packages is at ${TMP}/venv/bin/python. Do not use ports 4000, 4001 or 4310-4320.
Record file: ${REPO}/work/site-fixes/${n}-review-${k}-V01.md, created with your FIRST tool call and updated after each check, with YAML front matter (task: site-fixes; chunk; version: V01; description; status; created; started; finished; produced_by; inputs with sha256 and commit; method; verification; limits; supersedes: none), a "VERDICT UP FRONT" block, then evidence. Mirror the result to the same name with .partial.json. Time limit about 5 minutes. State separately whether a defect is true and whether it blocks publication. Skip style preferences. State facts plainly.`
const r = await parallel([
  () => agent(`Review the daily import job for correctness and safety. PATHS: scripts/check_new_music.py scripts/streaming_links.py .github/workflows/check-new-music.yml .music-tracker.json docs/MUSIC-AUTOMATION.md _music. Consider: a run with a new song, with nothing new, with a push conflict, with a missing or invalid Spotify secret, with partial or malformed API replies; the removed video ID T-UIgR08q_k and what the next run will create for it; titles with unusual characters, including the value written to GITHUB_OUTPUT; files whose front matter has CRLF line ends, comments, or '---' in the body; whether any existing link or song text changed in _music; whether two songs can receive the same or a wrong Apple link; references to removed functions or files.${common('11', 'import-job')}`,
    { label: 'review:import-job', phase: 'Review', agentType: 'adversary-operational', schema: S }),
  () => agent(`Review the public site changes. PATHS: _layouts _includes _config.yml _posts _data assets scripts/build_moments.py scripts/build_song_library.py data/library. Consider: GitHub Pages uses Jekyll 3.10 with Liquid 4, while local builds use 4.4.1 (jekyll 3.9.5 and github-pages 231 are installed; move Gemfile and Gemfile.lock aside in your clone and try 'jekyll _3.9.5_ build'); song pages where the section filter in _layouts/music.html could hide or damage real text, tested with your own fixture songs (h2 with attributes, text that contains '<h2' or '(Add', a partly filled template, no headings, h3 inside sections); the development build still shows every section for the inline editor; playlist links equal the links on the song page for all songs; the 33 changed homepage passages read correctly; Back, Forward, reload and direct loading on the homepage; CSS that depended on removed markup.${common('12', 'public-site')}`,
    { label: 'review:public-site', phase: 'Review', agentType: 'verifier', schema: S }),
])
return r
