export const meta = {
  name: 'streaming-link-sources',
  description: 'Test which services can supply streaming links automatically for the songs on jnskm.com',
  phases: [{ title: 'Test sources' }, { title: 'Verify' }],
}
const REPO = '/Users/jnskm/Documents/Code/jnskm.github.io'
const OUT = REPO + '/work/streaming-links'
const TMP = '/private/tmp/claude-501/s/294565796411/scratchpad'
const S = { type: 'object', required: ['verdict', 'usable_unattended', 'credentials_needed', 'songs_tested', 'songs_matched', 'wrong_match_risk', 'recommended_call', 'evidence', 'not_checked'],
  properties: { verdict: { type: 'string' }, usable_unattended: { type: 'string', enum: ['yes', 'yes-with-credentials', 'no', 'unknown'] },
    credentials_needed: { type: 'string' }, songs_tested: { type: 'integer' }, songs_matched: { type: 'integer' }, wrong_match_risk: { type: 'string' },
    recommended_call: { type: 'string', description: 'exact endpoint, parameters and acceptance rule' }, evidence: { type: 'string' }, not_checked: { type: 'array', items: { type: 'string' } } } }
const rules = (n, name) => `
CONTEXT: ${REPO} is a public Jekyll site of Christian songs. scripts/check_new_music.py runs daily in a GitHub Action and must find, for each song in _music/*.md, its page on Spotify, Apple Music, Amazon Music and YouTube Music. The Odesli public API it used now returns 401 PUBLIC_API_ACCESS_DEPRECATED. The songs are distributed through DistroKid. The Spotify client credentials return invalid_client. The owner wants as much automation as possible. The artist name on the services is not confirmed: establish it from the links already in _music/*.md.
RULES
- Read ${REPO} but modify nothing in it except your own record files. No commits, no pushes, no account or key creation, no sign-ins, no reading of .env or .env.local. Public GET requests only, at most 1 per second per service and 100 in total. Do not work around bot detection or rate limits; report them.
- Record file: ${OUT}/${n}-${name}-V01.md, created with your FIRST tool call and updated after every check. YAML front matter: task: streaming-links; chunk: "${n} ${name}"; version: V01; description; status; created; started; finished; produced_by; inputs (with sha256 and commit); method; verification; limits; supersedes: none. Then a "VERDICT UP FRONT" block, rewritten after each check, then evidence with URLs. Mirror the structured result to ${OUT}/${n}-${name}-V01.partial.json.
- Time limit about 5 minutes. List all song files first, then choose which to test, and report counts only from commands you ran.
- A wrong link is worse than no link. Titles are generic ("Rest", "Joy"): a match must be by the same artist and the same title or version (remixes and Korean versions are separate recordings).
- If this brief is factually wrong, report it and stop that item.
- State facts plainly; no figurative language.`
const JOBS = [
  { n: '01', key: 'apple', scope: 'SOURCE: Apple Music. Test the keyless iTunes Search and Lookup APIs (itunes.apple.com/search, /lookup by artist id with entity=song, limit up to 200). Find the artist id from existing links, get the complete track list, and match it to all song files. Report how many songs match, ambiguous cases, stated rate limits and terms, and the exact link form to store. Save the proposed mapping as ' + OUT + '/01-apple-V01-map.json (slug, title, url, match basis).' },
  { n: '02', key: 'spotify', scope: 'SOURCE: Spotify. Read the current Spotify Web API documentation: which apps can use the client-credentials flow, search and artist-albums endpoints today, any account or subscription requirement, and what invalid_client means. State the exact steps the owner must take to restore access. Then check what can be obtained without credentials within the published terms (for example the oEmbed endpoint to validate a known link). Check that the Spotify links already in _music resolve to the correct title by oEmbed.' },
  { n: '03', key: 'amazon-and-aggregators', scope: 'SOURCE: Amazon Music, YouTube Music and aggregators. Check: whether Amazon has a public catalogue API that an individual can use; DistroKid HyperFollow pages for this artist; whether Odesli offers keys; MusicBrainz, Deezer (keyless api.deezer.com, with ISRC) and similar. For YouTube Music, check whether music.youtube.com/watch?v=<YouTube id> opens for the site songs, so the link can be formed without a lookup. For Amazon, compare the option of an artist-page or search link with leaving it out.' },
]
phase('Test sources')
const r = await parallel(JOBS.map(j => () => agent(`Test one source of streaming links.\n${j.scope}\n${rules(j.n, j.key)}`,
  { label: 'source:' + j.key, phase: 'Test sources', agentType: 'general-purpose', schema: S })))
phase('Verify')
const v = await agent(`Three agents tested sources of streaming links. Their results: ${JSON.stringify(r)}. Their records are in ${OUT}. Try to refute the claims that a daily unattended job would rely on, by making your own requests with different songs: endpoint works without credentials, artist match is correct, no wrong song is matched, link form opens the right page. Answer separately whether each claim is true and whether it affects the design. Then state, per platform, the most automated design supported by the evidence and what the owner has to do once.\n${rules('04', 'verify-sources')}`,
  { label: 'verify:sources', phase: 'Verify', agentType: 'general-purpose' })
return { sources: r, verify: v }
